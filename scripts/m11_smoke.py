"""Fixed M11 project checks on the inventory dataset. Not a compatibility certification.

Every statement, script and Python file here appears verbatim in an M11
project, as a starting script, a reference solution or a validation query.
Validation queries run through the shared case runner after the reference
solution, each on a fresh copy of the dataset: SQLite in memory, PostgreSQL
through psql in rolled-back transactions in the session's temporary schema,
where the projects' tables and views are temporary. Order transactions run as
sessions on a throwaway SQLite file and in one rolled-back psql session. Plan
checks assert only stable plan fragments. The Python data access layer runs in
a temporary folder without PYTHON* variables or user site packages. The
PostgreSQL roles session needs a role that may create roles; elsewhere it is
reported as SKIP, unless SQL_GUIDE_REQUIRE_PG_ROLES=1 makes it required.
Project Markdown is never executed.
"""
import os
import platform
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path

from scripts import m09_smoke
from scripts.m07_smoke import sqlite_session
from scripts.m00_smoke import dataset_sql
from scripts.m09_smoke import LAB, plan
from scripts.m10_smoke import PRACTICE_FILE, practice_directory, psql_executable, run_roles_session
from scripts.sql_cases import Error, SEPARATOR, postgres_prelude, psql, run_postgres, run_sqlite


def case(name, sql, setup=(), sqlite=None, postgresql=None):
    return {"name": name, "setup": tuple(setup), "sql": sql, "sqlite": sqlite, "postgresql": postgresql}


def both(rows):
    return {"sqlite": rows, "postgresql": rows}


def errors(sqlite, postgresql):
    return {"sqlite": Error(sqlite), "postgresql": Error(postgresql)}


# 1. Inventory catalog database ------------------------------------------------
CATALOG = (
    "DROP TABLE IF EXISTS catalog_items",
    "DROP TABLE IF EXISTS catalog_brands",
    "CREATE TABLE catalog_brands (brand_id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE)",
    "CREATE TABLE catalog_items (item_id INTEGER PRIMARY KEY, sku TEXT NOT NULL UNIQUE CHECK (length(sku) = 7),"
    " name TEXT NOT NULL, brand_id INTEGER NOT NULL REFERENCES catalog_brands (brand_id),"
    " price_cents INTEGER NOT NULL CHECK (price_cents >= 0), stock INTEGER NOT NULL DEFAULT 0 CHECK (stock >= 0))",
    "INSERT INTO catalog_brands (brand_id, name) VALUES (1, 'Acorn Tools'), (2, 'Lumen Office'),"
    " (3, 'Harbor Storage'), (4, 'Pine Kitchen')",
    "INSERT INTO catalog_items (item_id, sku, name, brand_id, price_cents, stock) VALUES"
    " (1, 'ACR-001', 'Claw hammer', 1, 1890, 12), (2, 'ACR-002', 'Hex key set', 1, 990, 3),"
    " (3, 'LUM-001', 'Desk organizer', 2, 1490, 8), (4, 'LUM-002', 'Stapler', 2, 690, 0),"
    " (5, 'HAR-001', 'Storage box 10 L', 3, 1290, 20), (6, 'HAR-002', 'Drawer unit', 3, 4590, 2)",
)
CATALOG_COUNTS = "SELECT (SELECT COUNT(*) FROM catalog_brands) AS brands, (SELECT COUNT(*) FROM catalog_items) AS items"
ITEMS_PER_BRAND = ("SELECT b.name, COUNT(i.item_id) AS items FROM catalog_brands AS b"
                   " LEFT JOIN catalog_items AS i ON i.brand_id = b.brand_id GROUP BY b.brand_id, b.name ORDER BY b.name")
LOW_STOCK = "SELECT sku, stock FROM catalog_items WHERE stock < 5 ORDER BY stock, sku"
STOCK_VALUE = "SELECT SUM(price_cents * stock) AS stock_value_cents FROM catalog_items"
NEGATIVE_PRICE = ("INSERT INTO catalog_items (item_id, sku, name, brand_id, price_cents) VALUES"
                  " (7, 'ACR-003', 'Tape', 1, -100)")
DUPLICATE_SKU = ("INSERT INTO catalog_items (item_id, sku, name, brand_id, price_cents) VALUES"
                 " (7, 'ACR-001', 'Tape', 1, 300)")
UNKNOWN_BRAND = ("INSERT INTO catalog_items (item_id, sku, name, brand_id, price_cents) VALUES"
                 " (7, 'PIN-001', 'Tea towel', 9, 450)")
SHORT_SKU = ("INSERT INTO catalog_items (item_id, sku, name, brand_id, price_cents) VALUES"
             " (7, 'PIN-1', 'Tea towel', 4, 450)")

# 2. Sales and stock reports ----------------------------------------------------
REPORT_VIEWS = (
    "DROP VIEW IF EXISTS report_category_sales",
    "DROP VIEW IF EXISTS report_customer_revenue",
    "DROP VIEW IF EXISTS report_stock_on_hand",
    "CREATE VIEW report_category_sales AS SELECT c.name AS category, SUM(oi.quantity) AS units,"
    " SUM(oi.quantity * oi.unit_price_cents) AS revenue_cents FROM order_items AS oi"
    " JOIN orders AS o ON o.order_id = oi.order_id JOIN products AS p ON p.product_id = oi.product_id"
    " JOIN categories AS c ON c.category_id = p.category_id WHERE o.status <> 'cancelled'"
    " GROUP BY c.category_id, c.name",
    "CREATE VIEW report_customer_revenue AS SELECT cu.customer_id, cu.name,"
    " COUNT(DISTINCT o.order_id) AS orders, COALESCE(SUM(oi.quantity * oi.unit_price_cents), 0) AS revenue_cents"
    " FROM customers AS cu LEFT JOIN orders AS o ON o.customer_id = cu.customer_id AND o.status <> 'cancelled'"
    " LEFT JOIN order_items AS oi ON oi.order_id = o.order_id GROUP BY cu.customer_id, cu.name",
    "CREATE VIEW report_stock_on_hand AS SELECT p.sku, p.name, COALESCE(SUM(m.quantity), 0) AS on_hand"
    " FROM products AS p LEFT JOIN stock_movements AS m ON m.product_id = p.product_id"
    " GROUP BY p.product_id, p.sku, p.name",
)
CATEGORY_REPORT = "SELECT category, units, revenue_cents FROM report_category_sales ORDER BY revenue_cents DESC, category"
CUSTOMER_REPORT = ("SELECT customer_id, name, orders, revenue_cents FROM report_customer_revenue"
                   " ORDER BY revenue_cents DESC, customer_id")
LOW_STOCK_REPORT = "SELECT sku, on_hand FROM report_stock_on_hand WHERE on_hand < 20 ORDER BY on_hand, sku"
RECONCILE = ("SELECT (SELECT SUM(revenue_cents) FROM report_category_sales) AS by_category,"
             " (SELECT SUM(revenue_cents) FROM report_customer_revenue) AS by_customer,"
             " (SELECT SUM(oi.quantity * oi.unit_price_cents) FROM order_items AS oi"
             " JOIN orders AS o ON o.order_id = oi.order_id WHERE o.status <> 'cancelled') AS from_orders")

# 3. Data cleanup and validation ------------------------------------------------
IMPORT = (
    "DROP TABLE IF EXISTS clean_orders",
    "DROP TABLE IF EXISTS clean_customers",
    "DROP TABLE IF EXISTS import_rejects",
    "DROP TABLE IF EXISTS import_orders",
    "DROP TABLE IF EXISTS import_customers",
    "CREATE TABLE import_customers (raw_id INTEGER PRIMARY KEY, name TEXT, email TEXT)",
    "CREATE TABLE import_orders (raw_order_id INTEGER PRIMARY KEY, raw_customer_id INTEGER, total_cents INTEGER)",
    "INSERT INTO import_customers (raw_id, name, email) VALUES (1, 'Iris Sample', ' iris@example.com'),"
    " (2, 'Iris Sample', 'IRIS@example.com'), (3, 'Jonas Demo', 'jonas@example.com'), (4, 'Kai Test', NULL),"
    " (5, 'Lia Mock', 'lia@example.com '), (6, 'Lia Mock', 'lia@example.com')",
    "INSERT INTO import_orders (raw_order_id, raw_customer_id, total_cents) VALUES (1, 1, 1500), (2, 3, 2300),"
    " (3, 9, 700), (4, 5, 1200), (5, 2, 800)",
)
FIND_DUPLICATES = ("SELECT lower(trim(email)) AS normalized_email, COUNT(*) AS copies FROM import_customers"
                   " WHERE email IS NOT NULL GROUP BY lower(trim(email)) HAVING COUNT(*) > 1 ORDER BY normalized_email")
FIND_MISSING = "SELECT raw_id, name FROM import_customers WHERE email IS NULL OR trim(email) = '' ORDER BY raw_id"
FIND_ORPHANS = ("SELECT o.raw_order_id, o.raw_customer_id FROM import_orders AS o WHERE NOT EXISTS"
                " (SELECT 1 FROM import_customers AS c WHERE c.raw_id = o.raw_customer_id) ORDER BY o.raw_order_id")
CLEANUP = (
    "CREATE TABLE import_rejects (source TEXT NOT NULL, raw_id INTEGER NOT NULL, reason TEXT NOT NULL)",
    "UPDATE import_customers SET email = lower(trim(email)) WHERE email IS NOT NULL",
    "UPDATE import_orders SET raw_customer_id = (SELECT MIN(k.raw_id) FROM import_customers AS c"
    " JOIN import_customers AS k ON k.email = c.email WHERE c.raw_id = import_orders.raw_customer_id)"
    " WHERE raw_customer_id IN (SELECT raw_id FROM import_customers WHERE email IS NOT NULL)",
    "DELETE FROM import_customers WHERE raw_id > (SELECT MIN(k.raw_id) FROM import_customers AS k"
    " WHERE k.email = import_customers.email)",
    "INSERT INTO import_rejects (source, raw_id, reason) SELECT 'customer', raw_id, 'missing email'"
    " FROM import_customers WHERE email IS NULL OR email = ''",
    "INSERT INTO import_rejects (source, raw_id, reason) SELECT 'order', o.raw_order_id, 'unknown customer'"
    " FROM import_orders AS o WHERE NOT EXISTS (SELECT 1 FROM import_customers AS c WHERE c.raw_id = o.raw_customer_id)",
    "DELETE FROM import_orders WHERE raw_order_id IN (SELECT raw_id FROM import_rejects WHERE source = 'order')",
    "DELETE FROM import_customers WHERE raw_id IN (SELECT raw_id FROM import_rejects WHERE source = 'customer')",
    "CREATE TABLE clean_customers (customer_id INTEGER PRIMARY KEY, name TEXT NOT NULL,"
    " email TEXT NOT NULL UNIQUE CHECK (email <> '' AND email = lower(trim(email))))",
    "CREATE TABLE clean_orders (order_id INTEGER PRIMARY KEY,"
    " customer_id INTEGER NOT NULL REFERENCES clean_customers (customer_id),"
    " total_cents INTEGER NOT NULL CHECK (total_cents >= 0))",
    "INSERT INTO clean_customers (customer_id, name, email) SELECT raw_id, name, email FROM import_customers",
    "INSERT INTO clean_orders (order_id, customer_id, total_cents) SELECT raw_order_id, raw_customer_id, total_cents"
    " FROM import_orders",
)
CLEAN_CUSTOMERS = "SELECT customer_id, name, email FROM clean_customers ORDER BY customer_id"
CLEAN_ORDERS = "SELECT order_id, customer_id, total_cents FROM clean_orders ORDER BY order_id"
REJECTS = "SELECT source, raw_id, reason FROM import_rejects ORDER BY source, raw_id"
DIRTY_EMAIL = "INSERT INTO clean_customers (customer_id, name, email) VALUES (7, 'Mo Draft', 'Mo@example.com')"
EMPTY_EMAIL = "INSERT INTO clean_customers (customer_id, name, email) VALUES (7, 'Mo Draft', '')"

# 4. Order processing with transactions -----------------------------------------
STOCK_LEVELS = (
    "DROP TABLE IF EXISTS stock_levels",
    "CREATE TABLE stock_levels (product_id INTEGER PRIMARY KEY REFERENCES products (product_id),"
    " on_hand INTEGER NOT NULL CHECK (on_hand >= 0))",
    "INSERT INTO stock_levels (product_id, on_hand) SELECT p.product_id, COALESCE(SUM(m.quantity), 0)"
    " FROM products AS p LEFT JOIN stock_movements AS m ON m.product_id = p.product_id GROUP BY p.product_id",
)
GOOD_ORDER = (
    "BEGIN",
    "INSERT INTO orders (order_id, customer_id, ordered_on, status) VALUES (7, 5, '2026-02-02', 'pending')",
    "INSERT INTO order_items (order_id, product_id, quantity, unit_price_cents)"
    " SELECT 7, product_id, 3, unit_price_cents FROM products WHERE sku = 'OFF-001'",
    "UPDATE stock_levels SET on_hand = on_hand - 3"
    " WHERE product_id = (SELECT product_id FROM products WHERE sku = 'OFF-001') RETURNING product_id, on_hand",
    "INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason)"
    " VALUES (21, 7, 1, '2026-02-02', -3, 'sale')",
    "COMMIT",
)
BAD_ORDER = (
    "BEGIN",
    "INSERT INTO orders (order_id, customer_id, ordered_on, status) VALUES (8, 5, '2026-02-03', 'pending')",
    "INSERT INTO order_items (order_id, product_id, quantity, unit_price_cents)"
    " SELECT 8, product_id, 20, unit_price_cents FROM products WHERE sku = 'CAB-003'",
    "UPDATE stock_levels SET on_hand = on_hand - 20"
    " WHERE product_id = (SELECT product_id FROM products WHERE sku = 'CAB-003') RETURNING product_id, on_hand",
    "ROLLBACK",
)
ORDER_CHECK = ("SELECT o.order_id, o.status, SUM(oi.quantity * oi.unit_price_cents) AS total_cents FROM orders AS o"
               " JOIN order_items AS oi ON oi.order_id = o.order_id WHERE o.order_id IN (7, 8)"
               " GROUP BY o.order_id, o.status ORDER BY o.order_id")
STOCK_CHECK = ("SELECT s.product_id, s.on_hand, (SELECT SUM(m.quantity) FROM stock_movements AS m"
               " WHERE m.product_id = s.product_id) AS from_movements FROM stock_levels AS s"
               " WHERE s.product_id IN (3, 7) ORDER BY s.product_id")
ORDER_ROWS = [("7", "pending", "1350")]
STOCK_ROWS = [("3", "19", "19"), ("7", "92", "92")]
ORDER_SESSION = (
    *[(s, None) for s in STOCK_LEVELS],
    *[(s, [("7", "92")] if s.endswith("RETURNING product_id, on_hand") else None) for s in GOOD_ORDER],
    *[(s, Error("CHECK constraint failed") if s.startswith("UPDATE") else None) for s in BAD_ORDER],
    (ORDER_CHECK, ORDER_ROWS),
    (STOCK_CHECK, STOCK_ROWS),
)
# Objects that depend on dataset tables must go before the dataset is
# reloaded, or schema.sql cannot drop the tables they depend on.
REPORT_CLEANUP = REPORT_VIEWS[:3]
STOCK_CLEANUP = STOCK_LEVELS[:1]
RESETS = (("sales-stock-reports", REPORT_VIEWS, REPORT_CLEANUP),
          ("order-processing-transactions", STOCK_LEVELS, STOCK_CLEANUP))
RESET_CHECK = "SELECT COUNT(*) AS products FROM products"
POSTGRESQL_ORDER_ERRORS = ('violates check constraint "stock_levels_on_hand_check"',)

# 5. Analytics with window functions --------------------------------------------
PRODUCT_RANKING = (
    "WITH product_sales AS (SELECT p.category_id, p.sku, SUM(oi.quantity * oi.unit_price_cents) AS revenue_cents"
    " FROM order_items AS oi JOIN orders AS o ON o.order_id = oi.order_id"
    " JOIN products AS p ON p.product_id = oi.product_id WHERE o.status <> 'cancelled'"
    " GROUP BY p.category_id, p.sku)"
    " SELECT category_id, sku, revenue_cents,"
    " RANK() OVER (PARTITION BY category_id ORDER BY revenue_cents DESC) AS category_rank"
    " FROM product_sales ORDER BY category_id, category_rank, sku"
)
DAILY_REVENUE = (
    "WITH daily AS (SELECT o.ordered_on, SUM(oi.quantity * oi.unit_price_cents) AS revenue_cents"
    " FROM orders AS o JOIN order_items AS oi ON oi.order_id = o.order_id WHERE o.status <> 'cancelled'"
    " GROUP BY o.ordered_on)"
    " SELECT ordered_on, revenue_cents,"
    " SUM(revenue_cents) OVER (ORDER BY ordered_on ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_cents,"
    " revenue_cents - LAG(revenue_cents) OVER (ORDER BY ordered_on) AS change_cents"
    " FROM daily ORDER BY ordered_on"
)
STOCK_BALANCE = (
    "SELECT movement_id, moved_on, quantity,"
    " SUM(quantity) OVER (ORDER BY moved_on, movement_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS balance"
    " FROM stock_movements WHERE product_id = 1 ORDER BY moved_on, movement_id"
)
CUSTOMER_SHARE = (
    "WITH customer_revenue AS (SELECT o.customer_id, SUM(oi.quantity * oi.unit_price_cents) AS revenue_cents"
    " FROM orders AS o JOIN order_items AS oi ON oi.order_id = o.order_id WHERE o.status <> 'cancelled'"
    " GROUP BY o.customer_id)"
    " SELECT customer_id, revenue_cents,"
    " ROUND(100.0 * revenue_cents / SUM(revenue_cents) OVER (), 1) AS share_percent"
    " FROM customer_revenue ORDER BY revenue_cents DESC, customer_id"
)

# 6. Schema migration and refactoring -------------------------------------------
LEGACY = (
    "DROP TABLE IF EXISTS shop_sales",
    "DROP TABLE IF EXISTS shop_products",
    "DROP TABLE IF EXISTS shop_customers",
    "DROP TABLE IF EXISTS legacy_sales_archive",
    "DROP TABLE IF EXISTS legacy_sales",
    "CREATE TABLE legacy_sales (sale_id INTEGER PRIMARY KEY, customer_email TEXT NOT NULL, customer_name TEXT NOT NULL,"
    " sku TEXT NOT NULL, product_name TEXT NOT NULL, quantity INTEGER NOT NULL, unit_price_cents INTEGER NOT NULL)",
    "INSERT INTO legacy_sales (sale_id, customer_email, customer_name, sku, product_name, quantity, unit_price_cents)"
    " VALUES (1, 'mara@example.com', 'Mara Sample', 'KIT-001', 'Tea kettle', 1, 3290),"
    " (2, 'mara@example.com', 'Mara Sample', 'KIT-002', 'Mug set', 2, 1890),"
    " (3, 'noel@example.com', 'Noel Demo', 'KIT-001', 'Tea kettle', 1, 3290),"
    " (4, 'otto@example.com', 'Otto Test', 'KIT-003', 'Bread bin', 1, 2590),"
    " (5, 'noel@example.com', 'Noel Demo', 'KIT-002', 'Mug set', 1, 1890)",
)
PRECHECK_CUSTOMERS = ("SELECT customer_email FROM legacy_sales GROUP BY customer_email"
                      " HAVING COUNT(DISTINCT customer_name) > 1")
PRECHECK_PRODUCTS = "SELECT sku FROM legacy_sales GROUP BY sku HAVING COUNT(DISTINCT product_name) > 1"
MIGRATION_001 = (
    "CREATE TABLE shop_customers (customer_id INTEGER PRIMARY KEY, email TEXT NOT NULL UNIQUE, name TEXT NOT NULL)",
    "CREATE TABLE shop_products (product_id INTEGER PRIMARY KEY, sku TEXT NOT NULL UNIQUE, name TEXT NOT NULL)",
    "CREATE TABLE shop_sales (sale_id INTEGER PRIMARY KEY,"
    " customer_id INTEGER NOT NULL REFERENCES shop_customers (customer_id),"
    " product_id INTEGER NOT NULL REFERENCES shop_products (product_id),"
    " quantity INTEGER NOT NULL CHECK (quantity > 0), unit_price_cents INTEGER NOT NULL CHECK (unit_price_cents >= 0))",
)
MIGRATION_002 = (
    "INSERT INTO shop_customers (customer_id, email, name) SELECT ROW_NUMBER() OVER (ORDER BY customer_email),"
    " customer_email, customer_name FROM (SELECT DISTINCT customer_email, customer_name FROM legacy_sales) AS d",
    "INSERT INTO shop_products (product_id, sku, name) SELECT ROW_NUMBER() OVER (ORDER BY sku), sku, product_name"
    " FROM (SELECT DISTINCT sku, product_name FROM legacy_sales) AS d",
    "INSERT INTO shop_sales (sale_id, customer_id, product_id, quantity, unit_price_cents)"
    " SELECT s.sale_id, c.customer_id, p.product_id, s.quantity, s.unit_price_cents FROM legacy_sales AS s"
    " JOIN shop_customers AS c ON c.email = s.customer_email JOIN shop_products AS p ON p.sku = s.sku",
)
MIGRATION_003 = ("ALTER TABLE legacy_sales RENAME TO legacy_sales_archive",)
ROLLBACK_SCRIPT = (
    "ALTER TABLE legacy_sales_archive RENAME TO legacy_sales",
    "DROP TABLE shop_sales",
    "DROP TABLE shop_products",
    "DROP TABLE shop_customers",
)
MIGRATED = (*LEGACY, *MIGRATION_001, *MIGRATION_002, *MIGRATION_003)
MIGRATED_COUNTS = ("SELECT (SELECT COUNT(*) FROM shop_customers) AS customers,"
                   " (SELECT COUNT(*) FROM shop_products) AS products, (SELECT COUNT(*) FROM shop_sales) AS sales")
REBUILT_DIFF = (
    "SELECT s.sale_id, c.email, c.name, p.sku, p.name, s.quantity, s.unit_price_cents FROM shop_sales AS s"
    " JOIN shop_customers AS c ON c.customer_id = s.customer_id JOIN shop_products AS p ON p.product_id = s.product_id"
    " EXCEPT SELECT sale_id, customer_email, customer_name, sku, product_name, quantity, unit_price_cents"
    " FROM legacy_sales_archive"
)
RENAMED_PRODUCT = "UPDATE shop_products SET name = 'Tea kettle 1.5 L' WHERE sku = 'KIT-001'"
PRODUCT_NAMES = ("SELECT DISTINCT p.name FROM shop_sales AS s JOIN shop_products AS p ON p.product_id = s.product_id"
                 " WHERE p.sku = 'KIT-001'")
LEGACY_COUNT = "SELECT COUNT(*) AS sales FROM legacy_sales"
GONE_TABLE = "SELECT COUNT(*) FROM shop_sales"

# 7. Query performance tuning ---------------------------------------------------
SLOW_RANGE = ("SELECT event_id, amount_cents FROM event_lab WHERE customer_no = 42 AND amount_cents >= 4500"
              " ORDER BY amount_cents, event_id")
SLOW_PREFIX = "SELECT COUNT(*) AS events FROM event_lab WHERE substr(customer_code, 1, 4) = 'C104'"
FAST_PREFIX = "SELECT COUNT(*) AS events FROM event_lab WHERE customer_code >= 'C104' AND customer_code < 'C105'"
SLOW_PAGE = "SELECT event_id, amount_cents FROM event_lab ORDER BY event_id LIMIT 3 OFFSET 19000"
FAST_PAGE = "SELECT event_id, amount_cents FROM event_lab WHERE event_id > 19000 ORDER BY event_id LIMIT 3"
TUNING_INDEXES = (
    "CREATE INDEX idx_event_lab_customer_amount ON event_lab (customer_no, amount_cents)",
    "CREATE INDEX idx_event_lab_code ON event_lab (customer_code)",
    "CREATE UNIQUE INDEX idx_event_lab_id ON event_lab (event_id)",
    "ANALYZE event_lab",
)
TUNED = (*LAB, *TUNING_INDEXES)
RANGE_ROWS = [("4042", "4554"), ("9042", "4554"), ("14042", "4554"), ("19042", "4554")]
PAGE_ROWS = [("19001", "3037"), ("19002", "3074"), ("19003", "3111")]
# 8. Secure data access layer ---------------------------------------------------
ACCESS_MODULE = '''import sqlite3

SORT_COLUMNS = {"sku": "sku", "price": "unit_price_cents"}
INSERT_SALE = (
    "INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason)"
    " VALUES (?, ?, ?, ?, ?, 'sale')"
)


def connect_reader(path):
    return sqlite3.connect("file:" + path + "?mode=ro", uri=True)


def connect_writer(path):
    connection = sqlite3.connect(path)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def find_customer(connection, email):
    return connection.execute(
        "SELECT customer_id, name FROM customers WHERE email = ?", (email,)
    ).fetchone()


def list_products(connection, category_id, sort_key="sku"):
    if sort_key not in SORT_COLUMNS:
        raise ValueError("unsupported sort key: " + repr(sort_key))
    query = (
        "SELECT sku, unit_price_cents FROM products WHERE category_id = ? AND active = 1 ORDER BY "
        + SORT_COLUMNS[sort_key]
    )
    return connection.execute(query, (category_id,)).fetchall()


def record_sale(connection, movement_id, product_id, warehouse_id, moved_on, quantity):
    if quantity <= 0:
        raise ValueError("quantity must be positive")
    with connection:
        connection.execute(INSERT_SALE, (movement_id, product_id, warehouse_id, moved_on, -quantity))
'''
ACCESS_DEMO = '''import sqlite3

import inventory_access as access

reader = access.connect_reader("inventory-practice.db")
print(access.find_customer(reader, "ana@example.com"))
print(access.find_customer(reader, "' OR '1' = '1"))
print(access.list_products(reader, 3, "price"))
for bad_key in ("name", "sku; DROP TABLE products"):
    try:
        access.list_products(reader, 3, bad_key)
    except ValueError as error:
        print("rejected:", error)
try:
    access.record_sale(reader, 21, 1, 1, "2026-02-02", 1)
except sqlite3.OperationalError as error:
    print("reader refused:", error)
reader.close()

writer = access.connect_writer("inventory-practice.db")
access.record_sale(writer, 21, 1, 1, "2026-02-02", 2)
try:
    access.record_sale(writer, 22, 1, 9, "2026-02-02", 1)
except sqlite3.IntegrityError as error:
    print("writer refused:", error)
print(writer.execute("SELECT SUM(quantity) FROM stock_movements WHERE product_id = 1").fetchone()[0])
writer.close()
'''
ACCESS_OUTPUT = """(1, 'Ana Example')
None
[('OFF-001', 450), ('OFF-002', 790), ('OFF-003', 2490)]
rejected: unsupported sort key: 'name'
rejected: unsupported sort key: 'sku; DROP TABLE products'
reader refused: attempt to write a readonly database
writer refused: FOREIGN KEY constraint failed
46
"""
ACCESS_FILES = (("inventory_access.py", ACCESS_MODULE), ("access_demo.py", ACCESS_DEMO))
APP_ROLES = (
    "BEGIN",
    "CREATE ROLE inventory_app_reader NOLOGIN",
    "CREATE ROLE inventory_app_writer NOLOGIN",
    "GRANT SELECT ON products, categories TO inventory_app_reader",
    "GRANT SELECT (customer_id, name, email) ON customers TO inventory_app_reader",
    "GRANT inventory_app_reader TO inventory_app_writer",
    "GRANT INSERT ON stock_movements TO inventory_app_writer",
    "GRANT inventory_app_writer TO CURRENT_USER",
    "SET ROLE inventory_app_reader",
    "SELECT customer_id, name FROM customers WHERE email = 'ana@example.com'",
    "SAVEPOINT reader_checks",
    "INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason)"
    " VALUES (21, 1, 1, '2026-02-02', -2, 'sale')",
    "ROLLBACK TO SAVEPOINT reader_checks",
    "SELECT * FROM orders",
    "ROLLBACK TO SAVEPOINT reader_checks",
    "RESET ROLE",
    "SET ROLE inventory_app_writer",
    "INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason)"
    " VALUES (21, 1, 1, '2026-02-02', -2, 'sale')",
    "SELECT COUNT(*) AS products FROM products",
    "SAVEPOINT writer_checks",
    "DELETE FROM stock_movements WHERE movement_id = 21",
    "ROLLBACK TO SAVEPOINT writer_checks",
    "RESET ROLE",
    "ROLLBACK",
)
APP_ROLE_ROWS = [("1", "Ana Example"), ("12",)]
APP_ROLE_ERRORS = ("permission denied for table stock_movements", "permission denied for table orders",
                   "permission denied for table stock_movements")

CASES = (
    # inventory-catalog-database
    case("catalog-counts", CATALOG_COUNTS, CATALOG, **both([("4", "6")])),
    case("catalog-items-per-brand", ITEMS_PER_BRAND, CATALOG,
         **both([("Acorn Tools", "2"), ("Harbor Storage", "2"), ("Lumen Office", "2"), ("Pine Kitchen", "0")])),
    case("catalog-low-stock", LOW_STOCK, CATALOG, **both([("LUM-002", "0"), ("HAR-002", "2"), ("ACR-002", "3")])),
    case("catalog-stock-value", STOCK_VALUE, CATALOG, **both([("72550",)])),
    case("catalog-negative-price", NEGATIVE_PRICE, CATALOG,
         **errors("CHECK constraint failed", "violates check constraint")),
    case("catalog-duplicate-sku", DUPLICATE_SKU, CATALOG,
         **errors("UNIQUE constraint failed: catalog_items.sku", "duplicate key value violates unique constraint")),
    case("catalog-unknown-brand", UNKNOWN_BRAND, CATALOG,
         **errors("FOREIGN KEY constraint failed", "violates foreign key constraint")),
    case("catalog-short-sku", SHORT_SKU, CATALOG, **errors("CHECK constraint failed", "violates check constraint")),
    # sales-stock-reports
    case("report-category-sales", CATEGORY_REPORT, REPORT_VIEWS,
         **both([("Office Supplies", "10", "9600"), ("Cables", "5", "7750"), ("Hand Tools", "3", "5790"),
                 ("Storage", "9", "5760")])),
    case("report-customer-revenue", CUSTOMER_REPORT, REPORT_VIEWS,
         **both([("2", "Bruno Sample", "2", "13900"), ("1", "Ana Example", "2", "8140"), ("4", "Diego Test", "1", "6860"),
                 ("3", "Carla Demo", "0", "0"), ("5", "Elena Mock", "0", "0")])),
    case("report-low-stock", LOW_STOCK_REPORT, REPORT_VIEWS,
         **both([("TOL-003", "8"), ("STO-001", "11"), ("TOL-001", "14"), ("CAB-003", "19")])),
    case("report-reconciliation", RECONCILE, REPORT_VIEWS, **both([("28900", "28900", "28900")])),
    # data-cleanup-validation
    case("cleanup-find-duplicates", FIND_DUPLICATES, IMPORT,
         **both([("iris@example.com", "2"), ("lia@example.com", "2")])),
    case("cleanup-find-missing", FIND_MISSING, IMPORT, **both([("4", "Kai Test")])),
    case("cleanup-find-orphans", FIND_ORPHANS, IMPORT, **both([("3", "9")])),
    case("cleanup-clean-customers", CLEAN_CUSTOMERS, (*IMPORT, *CLEANUP),
         **both([("1", "Iris Sample", "iris@example.com"), ("3", "Jonas Demo", "jonas@example.com"),
                 ("5", "Lia Mock", "lia@example.com")])),
    case("cleanup-clean-orders", CLEAN_ORDERS, (*IMPORT, *CLEANUP),
         **both([("1", "1", "1500"), ("2", "3", "2300"), ("4", "5", "1200"), ("5", "1", "800")])),
    case("cleanup-rejects", REJECTS, (*IMPORT, *CLEANUP),
         **both([("customer", "4", "missing email"), ("order", "3", "unknown customer")])),
    case("cleanup-constraint-guards", DIRTY_EMAIL, (*IMPORT, *CLEANUP),
         **errors("CHECK constraint failed", "violates check constraint")),
    case("cleanup-empty-email-guard", EMPTY_EMAIL, (*IMPORT, *CLEANUP),
         **errors("CHECK constraint failed", "violates check constraint")),
    # window-analytics
    case("window-product-ranking", PRODUCT_RANKING,
         **both([("1", "CAB-001", "3870", "1"), ("1", "CAB-003", "2190", "2"), ("1", "CAB-002", "1690", "3"),
                 ("2", "TOL-001", "3490", "1"), ("2", "TOL-002", "2300", "2"), ("3", "OFF-003", "4980", "1"),
                 ("3", "OFF-002", "2370", "2"), ("3", "OFF-001", "2250", "3"), ("4", "STO-002", "4140", "1"),
                 ("4", "STO-003", "1620", "2")])),
    case("window-daily-revenue", DAILY_REVENUE,
         **both([("2026-01-05", "4830", "4830", "NULL"), ("2026-01-07", "8470", "13300", "3640"),
                 ("2026-01-12", "3310", "16610", "-5160"), ("2026-01-20", "6860", "23470", "3550"),
                 ("2026-01-28", "5430", "28900", "-1430")])),
    case("window-stock-balance", STOCK_BALANCE, **both([("1", "2026-01-02", "50", "50"), ("12", "2026-01-05", "-2", "48")])),
    case("window-customer-share", CUSTOMER_SHARE, **both([("2", "13900", "48.1"), ("1", "8140", "28.2"), ("4", "6860", "23.7")])),
    # schema-migration-refactoring
    case("migration-precheck-customers", PRECHECK_CUSTOMERS, LEGACY, **both([])),
    case("migration-precheck-products", PRECHECK_PRODUCTS, LEGACY, **both([])),
    case("migration-counts", MIGRATED_COUNTS, MIGRATED, **both([("3", "3", "5")])),
    case("migration-rebuilt-diff", REBUILT_DIFF, MIGRATED, **both([])),
    case("migration-one-rename", PRODUCT_NAMES, (*MIGRATED, RENAMED_PRODUCT), **both([("Tea kettle 1.5 L",)])),
    case("migration-rolled-back", LEGACY_COUNT, (*MIGRATED, *ROLLBACK_SCRIPT), **both([("5",)])),
    case("migration-new-tables-gone", GONE_TABLE, (*MIGRATED, *ROLLBACK_SCRIPT),
         **errors("no such table: shop_sales", 'relation "shop_sales" does not exist')),
    # query-performance-tuning
    case("tuning-range-before", SLOW_RANGE, LAB, **both(RANGE_ROWS)),
    case("tuning-range-after", SLOW_RANGE, TUNED, **both(RANGE_ROWS)),
    case("tuning-prefix-before", SLOW_PREFIX, LAB, **both([("200",)])),
    case("tuning-prefix-after", FAST_PREFIX, TUNED, **both([("200",)])),
    case("tuning-page-before", SLOW_PAGE, LAB, **both(PAGE_ROWS)),
    case("tuning-page-after", FAST_PAGE, TUNED, **both(PAGE_ROWS)),
)

PLANS = (
    plan("tuning-range-scan", SLOW_RANGE, LAB, sqlite=["SCAN event_lab"], postgresql=["Seq Scan on event_lab"]),
    plan("tuning-range-index", SLOW_RANGE, TUNED, sqlite=["SEARCH event_lab USING INDEX idx_event_lab_customer_amount"],
         postgresql=["idx_event_lab_customer_amount"], postgresql_absent=["Seq Scan"]),
    plan("tuning-prefix-function", SLOW_PREFIX, TUNED, sqlite=["SCAN event_lab"],
         sqlite_absent=["SEARCH"], postgresql=["Seq Scan on event_lab"]),
    plan("tuning-prefix-range", FAST_PREFIX, TUNED, sqlite=["SEARCH event_lab USING COVERING INDEX idx_event_lab_code"],
         postgresql=["idx_event_lab_code"], postgresql_absent=["Seq Scan"]),
    plan("tuning-page-keyset", FAST_PAGE, TUNED, sqlite=["SEARCH event_lab USING INDEX idx_event_lab_id (event_id>?)"],
         postgresql=["idx_event_lab_id", "Index Cond: (event_id > 19000)"]),
)


def run_sqlite_resets(prefix):
    for name, solution, cleanup in RESETS:
        connection = sqlite3.connect(":memory:")
        try:
            connection.execute("PRAGMA foreign_keys = ON")
            for script in dataset_sql():
                connection.executescript(script)
            for statement in (*solution, *cleanup):
                connection.execute(statement)
            for script in dataset_sql():
                connection.executescript(script)
            rows = connection.execute(RESET_CHECK).fetchall()
        finally:
            connection.close()
        if rows != [(12,)]:
            raise RuntimeError(f"SQLite reset {name}: unexpected {rows!r}")
        print(f"{prefix} SQLite reset {name}: PASS")


def run_postgres_resets(prefix, executable):
    schema, seed = dataset_sql()
    for name, solution, cleanup in RESETS:
        script = postgres_prelude() + [s + ";" for s in (*solution, *cleanup)] + [schema, seed, RESET_CHECK + ";",
                                                                                 "ROLLBACK;"]
        result = psql(executable, "\n".join(script) + "\n")
        if result.returncode != 0 or result.stderr.strip() or result.stdout.split() != ["12"]:
            raise RuntimeError(f"PostgreSQL reset {name}: unexpected {result.stdout!r} {result.stderr.strip()!r}")
        print(f"{prefix} PostgreSQL reset {name}: PASS")


def run_order_sessions(prefix):
    steps = [("a", statement, expected) for statement, expected in ORDER_SESSION]
    print(f"{prefix} SQLite order-transactions: {sqlite_session('order-transactions', steps)}; PASS")


def order_session_statements():
    mapped = []
    for statement, _ in ORDER_SESSION:
        if statement == "BEGIN":
            statement = "SAVEPOINT order_start"
        elif statement == "COMMIT":
            statement = "RELEASE SAVEPOINT order_start"
        elif statement == "ROLLBACK":
            statement = "ROLLBACK TO SAVEPOINT order_start"
        mapped.append(statement + ";")
    return mapped


def run_postgres_order_sessions(prefix, executable):
    script = postgres_prelude() + ["\\set ON_ERROR_STOP off"] + order_session_statements() + ["ROLLBACK;"]
    result = psql(executable, "\n".join(script) + "\n")
    rows = [tuple(line.split(SEPARATOR)) for line in result.stdout.splitlines() if line]
    expected = [("7", "92"), *ORDER_ROWS, *STOCK_ROWS]
    if (rows != expected or result.stderr.count("ERROR:") != len(POSTGRESQL_ORDER_ERRORS)
            or any(text not in result.stderr for text in POSTGRESQL_ORDER_ERRORS)):
        raise RuntimeError(f"PostgreSQL order-transactions: unexpected {rows!r} {result.stderr.strip()!r}")
    print(f"{prefix} PostgreSQL order-transactions: {len(ORDER_SESSION)} step(s); PASS")


def run_access_layer(prefix):
    environment = dict(os.environ)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
        practice_directory(folder)
        for file_name, content in ACCESS_FILES:
            Path(folder, file_name).write_text(content, encoding="utf-8")
        # -E and -s ignore PYTHON* variables and user site packages, while the
        # script folder stays on the path, so the demo imports the module from
        # its own folder, as a learner would run it.
        result = subprocess.run([sys.executable, "-E", "-s", "access_demo.py"], cwd=folder, env=environment,
                                capture_output=True, text=True, timeout=60)
    output = result.stdout.replace("\r\n", "\n")
    if result.returncode != 0 or output != ACCESS_OUTPUT:
        raise RuntimeError(f"Python access layer: unexpected {output!r} {result.stderr.strip()!r}")
    print(f"{prefix} Python secure-data-access-layer: PASS")


def run(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    print("M11 OS: " + platform.platform())
    print("M11 SQLite: " + sqlite3.sqlite_version)
    print("M11 Python: " + platform.python_version())
    run_sqlite(CASES, "M11")
    m09_smoke.run_sqlite_plans("M11", PLANS)
    run_order_sessions("M11")
    run_sqlite_resets("M11")
    run_access_layer("M11")
    if "--postgres" in argv:
        run_postgres(CASES, "M11")
        m09_smoke.run_postgres_plans("M11", PLANS)
        executable = psql_executable()
        run_postgres_order_sessions("M11", executable)
        run_postgres_resets("M11", executable)
        run_roles_session("M11", executable, "secure-data-access-roles", APP_ROLES, APP_ROLE_ROWS, APP_ROLE_ERRORS)
    print("Only fixed M11 project checks tested; learner solutions are checked by the published validation queries.")


if __name__ == "__main__":
    run()
