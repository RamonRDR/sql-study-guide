"""Fixed M08 examples on the inventory dataset. Not a compatibility certification.

Every statement here appears verbatim in an M08 lesson. Every model a lesson
builds is a set of temporary tables, dropped first so the setup can be rerun;
the dataset itself is only read. SQLite runs in memory; with --postgres,
PostgreSQL runs through psql in rolled-back transactions in the session's
temporary schema. Lesson Markdown is never executed.
"""
import platform
import sqlite3
import sys

from scripts.sql_cases import Error, run_postgres, run_sqlite

PURCHASES = (
    "DROP TABLE IF EXISTS purchase_lines",
    "DROP TABLE IF EXISTS purchase_orders",
    "CREATE TEMP TABLE purchase_orders (purchase_id INTEGER PRIMARY KEY, supplier_id INTEGER NOT NULL,"
    " ordered_on DATE NOT NULL, status TEXT NOT NULL DEFAULT 'open' CHECK (status IN ('open', 'received')))",
    "CREATE TEMP TABLE purchase_lines (purchase_id INTEGER NOT NULL REFERENCES purchase_orders (purchase_id),"
    " line_no INTEGER NOT NULL, product_id INTEGER NOT NULL, quantity INTEGER NOT NULL CHECK (quantity > 0),"
    " PRIMARY KEY (purchase_id, line_no))",
    "INSERT INTO purchase_orders (purchase_id, supplier_id, ordered_on) VALUES (1, 2, '2026-02-03')",
    "INSERT INTO purchase_lines (purchase_id, line_no, product_id, quantity) VALUES (1, 1, 1, 30), (1, 2, 12, 50)",
)
ACCOUNTS = (
    "DROP TABLE IF EXISTS account_settings",
    "DROP TABLE IF EXISTS accounts",
    "CREATE TEMP TABLE accounts (account_id INTEGER PRIMARY KEY, login TEXT NOT NULL UNIQUE)",
    "CREATE TEMP TABLE account_settings (account_id INTEGER PRIMARY KEY REFERENCES accounts (account_id),"
    " language TEXT NOT NULL)",
    "INSERT INTO accounts (account_id, login) VALUES (1, 'ana'), (2, 'bruno')",
    "INSERT INTO account_settings (account_id, language) VALUES (1, 'pt-BR')",
)
TAGS = (
    "DROP TABLE IF EXISTS product_tags",
    "DROP TABLE IF EXISTS tags",
    "CREATE TEMP TABLE tags (tag_id INTEGER PRIMARY KEY, label TEXT NOT NULL UNIQUE)",
    "CREATE TEMP TABLE product_tags (product_id INTEGER NOT NULL, tag_id INTEGER NOT NULL REFERENCES tags (tag_id),"
    " PRIMARY KEY (product_id, tag_id))",
    "INSERT INTO tags (tag_id, label) VALUES (1, 'fragile'), (2, 'bulky'), (3, 'bestseller')",
    "INSERT INTO product_tags (product_id, tag_id) VALUES (1, 3), (3, 1), (9, 2), (10, 2), (10, 3)",
)
LEGACY = (
    "DROP TABLE IF EXISTS legacy_orders",
    "CREATE TEMP TABLE legacy_orders (order_ref TEXT PRIMARY KEY, customer TEXT NOT NULL, skus TEXT NOT NULL)",
    "INSERT INTO legacy_orders (order_ref, customer, skus) VALUES ('A-1', 'Ana Example', 'CAB-001,OFF-002'),"
    " ('A-2', 'Bruno Sample', 'CAB-0015,STO-001'), ('A-3', 'Carla Demo', 'TOL-001')",
)
LEGACY_LINES = (
    "DROP TABLE IF EXISTS legacy_order_lines",
    "CREATE TEMP TABLE legacy_order_lines (order_ref TEXT NOT NULL, sku TEXT NOT NULL, PRIMARY KEY (order_ref, sku))",
    "INSERT INTO legacy_order_lines (order_ref, sku) VALUES ('A-1', 'CAB-001'), ('A-1', 'OFF-002'),"
    " ('A-2', 'CAB-0015'), ('A-2', 'STO-001'), ('A-3', 'TOL-001')",
)
FLAT = (
    "DROP TABLE IF EXISTS order_lines_flat",
    "CREATE TEMP TABLE order_lines_flat AS SELECT oi.order_id, oi.product_id, oi.quantity, p.name AS product_name,"
    " o.customer_id, c.email AS customer_email FROM order_items AS oi"
    " JOIN products AS p ON p.product_id = oi.product_id JOIN orders AS o ON o.order_id = oi.order_id"
    " JOIN customers AS c ON c.customer_id = o.customer_id",
)
FLAT_ANOMALY = ("UPDATE order_lines_flat SET product_name = 'USB-C cable (1 m)'"
                " WHERE order_id = 1 AND product_id = 1")
NAME_CHECK = ("SELECT product_id, COUNT(DISTINCT product_name) AS names FROM order_lines_flat"
              " GROUP BY product_id HAVING COUNT(DISTINCT product_name) > 1")
DECOMPOSED = (
    "DROP TABLE IF EXISTS line_details",
    "DROP TABLE IF EXISTS line_products",
    "CREATE TEMP TABLE line_products (product_id INTEGER PRIMARY KEY, product_name TEXT NOT NULL)",
    "INSERT INTO line_products (product_id, product_name) SELECT DISTINCT product_id, product_name FROM order_lines_flat",
    "CREATE TEMP TABLE line_details (order_id INTEGER NOT NULL,"
    " product_id INTEGER NOT NULL REFERENCES line_products (product_id), quantity INTEGER NOT NULL,"
    " customer_id INTEGER NOT NULL, customer_email TEXT NOT NULL, PRIMARY KEY (order_id, product_id))",
    "INSERT INTO line_details (order_id, product_id, quantity, customer_id, customer_email)"
    " SELECT order_id, product_id, quantity, customer_id, customer_email FROM order_lines_flat",
)
REBUILT = ("SELECT d.order_id, d.product_id, d.quantity, p.product_name, d.customer_id, d.customer_email"
           " FROM line_details AS d JOIN line_products AS p ON p.product_id = d.product_id")
REBUILT_COUNT = "SELECT COUNT(*) AS rebuilt_rows FROM (" + REBUILT + ") AS rebuilt"
REBUILT_DIFF = (REBUILT + " EXCEPT SELECT order_id, product_id, quantity, product_name, customer_id, customer_email"
                " FROM order_lines_flat")
SPLIT_RENAME = "UPDATE line_products SET product_name = 'USB-C cable (1 m)' WHERE product_id = 1"
SPLIT_NAME_CHECK = ("SELECT d.product_id, COUNT(DISTINCT p.product_name) AS names FROM line_details AS d"
                    " JOIN line_products AS p ON p.product_id = d.product_id"
                    " GROUP BY d.product_id HAVING COUNT(DISTINCT p.product_name) > 1")
SHIFTS = (
    "DROP TABLE IF EXISTS shift_plan",
    "CREATE TEMP TABLE shift_plan (warehouse_code TEXT NOT NULL, shift TEXT NOT NULL, supervisor TEXT NOT NULL,"
    " PRIMARY KEY (warehouse_code, shift))",
    "INSERT INTO shift_plan (warehouse_code, shift, supervisor) VALUES ('WH-N', 'morning', 'Rita'),"
    " ('WH-N', 'evening', 'Rita'), ('WH-S', 'morning', 'Omar')",
)
SUPERVISOR_CHECK = ("SELECT supervisor, COUNT(DISTINCT warehouse_code) AS warehouses FROM shift_plan"
                    " GROUP BY supervisor HAVING COUNT(DISTINCT warehouse_code) > 1")
SUPERVISORS = (
    "DROP TABLE IF EXISTS shift_assignments",
    "DROP TABLE IF EXISTS supervisors",
    "CREATE TEMP TABLE supervisors (supervisor TEXT PRIMARY KEY, warehouse_code TEXT NOT NULL)",
    "INSERT INTO supervisors (supervisor, warehouse_code) SELECT DISTINCT supervisor, warehouse_code FROM shift_plan",
    "CREATE TEMP TABLE shift_assignments (shift TEXT NOT NULL,"
    " supervisor TEXT NOT NULL REFERENCES supervisors (supervisor), PRIMARY KEY (shift, supervisor))",
    "INSERT INTO shift_assignments (shift, supervisor) SELECT DISTINCT shift, supervisor FROM shift_plan",
    "DROP TABLE shift_plan",
)
SHIFT_JOIN = ("SELECT s.warehouse_code, a.shift, a.supervisor FROM shift_assignments AS a"
              " JOIN supervisors AS s ON s.supervisor = a.supervisor ORDER BY s.warehouse_code, a.shift")
LOST_DEPENDENCY = (
    "INSERT INTO supervisors (supervisor, warehouse_code) VALUES ('Lena', 'WH-N')",
    "INSERT INTO shift_assignments (shift, supervisor) VALUES ('morning', 'Lena')",
)
SLOT_CHECK = ("SELECT s.warehouse_code, a.shift, COUNT(*) AS supervisors FROM shift_assignments AS a"
              " JOIN supervisors AS s ON s.supervisor = a.supervisor"
              " GROUP BY s.warehouse_code, a.shift HAVING COUNT(*) > 1")
SUMMARY = (
    "DROP TABLE IF EXISTS line_copy",
    "DROP TABLE IF EXISTS order_summaries",
    "CREATE TEMP TABLE line_copy AS SELECT order_id, product_id, quantity, unit_price_cents FROM order_items",
    "CREATE TEMP TABLE order_summaries AS SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents"
    " FROM line_copy GROUP BY order_id",
)
LINE_CHANGE = "UPDATE line_copy SET quantity = quantity + 1 WHERE order_id = 2 AND product_id = 4"
DRIFT_CHECK = ("SELECT k.order_id, s.total_cents AS stored_cents, t.total_cents AS computed_cents"
               " FROM (SELECT order_id FROM order_summaries UNION SELECT order_id FROM line_copy) AS k"
               " LEFT JOIN order_summaries AS s ON s.order_id = k.order_id"
               " LEFT JOIN (SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents"
               " FROM line_copy GROUP BY order_id) AS t ON t.order_id = k.order_id"
               " WHERE s.total_cents IS NULL OR t.total_cents IS NULL OR s.total_cents <> t.total_cents"
               " ORDER BY k.order_id")
MISSING_GROUPS = (
    "DELETE FROM line_copy WHERE order_id = 2",
    "INSERT INTO line_copy (order_id, product_id, quantity, unit_price_cents) VALUES (7, 1, 1, 1290)",
)
REVIEW = (
    "DROP TABLE IF EXISTS draft_shipments",
    "CREATE TEMP TABLE draft_shipments (shipment_id INTEGER PRIMARY KEY, OrderRef TEXT, shipped TEXT, status TEXT)",
)


def both(rows):
    return {"sqlite": rows, "postgresql": rows}


def errors(sqlite, postgresql):
    return {"sqlite": Error(sqlite), "postgresql": Error(postgresql)}


def case(name, sql, setup=(), **expected):
    return {"name": name, "sql": sql, "setup": setup, **expected}


CASES = (
    # requirements-to-entities
    case("orders-without-customer", "SELECT COUNT(*) AS orders_without_customer FROM orders WHERE customer_id IS NULL",
         **both([("0",)])),
    case("customers-with-several-orders",
         "SELECT customer_id, COUNT(*) AS orders FROM orders GROUP BY customer_id HAVING COUNT(*) > 1"
         " ORDER BY customer_id", **both([("1", "2"), ("2", "2")])),
    case("purchase-model", "SELECT po.purchase_id, po.status, pl.line_no, pl.product_id, pl.quantity"
         " FROM purchase_orders AS po JOIN purchase_lines AS pl ON pl.purchase_id = po.purchase_id"
         " ORDER BY pl.line_no", PURCHASES, **both([("1", "open", "1", "1", "30"), ("1", "open", "2", "12", "50")])),
    case("purchase-line-without-order",
         "INSERT INTO purchase_lines (purchase_id, line_no, product_id, quantity) VALUES (2, 1, 5, 10)", PURCHASES,
         **errors("FOREIGN KEY constraint failed", "violates foreign key constraint")),
    # er-diagrams
    case("optional-participation",
         "SELECT c.name FROM customers AS c WHERE NOT EXISTS (SELECT 1 FROM orders AS o"
         " WHERE o.customer_id = c.customer_id)", **both([("Elena Mock",)])),
    case("products-per-category",
         "SELECT MIN(products) AS fewest, MAX(products) AS most FROM (SELECT category_id, COUNT(*) AS products"
         " FROM products GROUP BY category_id) AS per_category", **both([("3", "3")])),
    case("one-to-one", "SELECT a.login, s.language FROM accounts AS a LEFT JOIN account_settings AS s"
         " ON s.account_id = a.account_id ORDER BY a.account_id", ACCOUNTS,
         **both([("ana", "pt-BR"), ("bruno", "NULL")])),
    case("one-to-one-second-row", "INSERT INTO account_settings (account_id, language) VALUES (1, 'es')", ACCOUNTS,
         **errors("UNIQUE constraint failed: account_settings.account_id",
                  "duplicate key value violates unique constraint")),
    # many-to-many
    case("order-items-junction",
         "SELECT o.order_id, p.sku FROM orders AS o JOIN order_items AS oi ON oi.order_id = o.order_id"
         " JOIN products AS p ON p.product_id = oi.product_id WHERE p.sku = 'CAB-001' ORDER BY o.order_id",
         **both([("1", "CAB-001"), ("6", "CAB-001")])),
    case("tagged-products",
         "SELECT p.sku FROM products AS p JOIN product_tags AS pt ON pt.product_id = p.product_id"
         " JOIN tags AS t ON t.tag_id = pt.tag_id WHERE t.label = 'bulky' ORDER BY p.sku", TAGS,
         **both([("OFF-003",), ("STO-001",)])),
    case("tags-per-product",
         "SELECT pt.product_id, COUNT(*) AS tag_count FROM product_tags AS pt GROUP BY pt.product_id"
         " ORDER BY pt.product_id", TAGS, **both([("1", "1"), ("3", "1"), ("9", "1"), ("10", "2")])),
    case("duplicate-pair", "INSERT INTO product_tags (product_id, tag_id) VALUES (10, 3)", TAGS,
         **errors("UNIQUE constraint failed: product_tags.product_id, product_tags.tag_id",
                  "duplicate key value violates unique constraint")),
    # first-normal-form
    case("list-column-like", "SELECT order_ref FROM legacy_orders WHERE skus LIKE '%CAB-001%' ORDER BY order_ref",
         LEGACY, **both([("A-1",), ("A-2",)])),
    case("atomic-lines-filter", "SELECT order_ref FROM legacy_order_lines WHERE sku = 'CAB-001' ORDER BY order_ref",
         LEGACY_LINES, **both([("A-1",)])),
    case("atomic-lines-count",
         "SELECT order_ref, COUNT(*) AS lines FROM legacy_order_lines GROUP BY order_ref ORDER BY order_ref",
         LEGACY_LINES, **both([("A-1", "2"), ("A-2", "2"), ("A-3", "1")])),
    # second-third-normal-forms
    case("flat-rows", "SELECT COUNT(*) AS line_rows, COUNT(DISTINCT product_id) AS products FROM order_lines_flat",
         FLAT, **both([("12", "11")])),
    case("partial-dependency-holds", NAME_CHECK, FLAT, **both([])),
    case("update-anomaly", NAME_CHECK, (*FLAT, FLAT_ANOMALY), **both([("1", "2")])),
    case("transitive-dependency",
         "SELECT customer_id, COUNT(DISTINCT customer_email) AS emails FROM order_lines_flat"
         " GROUP BY customer_id HAVING COUNT(DISTINCT customer_email) > 1", FLAT, **both([])),
    case("lossless-join", REBUILT_COUNT, (*FLAT, *DECOMPOSED), **both([("12",)])),
    case("lossless-join-exact", REBUILT_DIFF, (*FLAT, *DECOMPOSED), **both([])),
    case("decomposed-second-name", "INSERT INTO line_products (product_id, product_name) VALUES (1, 'USB-C cable (1 m)')",
         (*FLAT, *DECOMPOSED),
         **errors("UNIQUE constraint failed: line_products.product_id", "duplicate key value violates unique constraint")),
    case("decomposed-rename", SPLIT_NAME_CHECK, (*FLAT, *DECOMPOSED, SPLIT_RENAME), **both([])),
    # bcnf-and-limits
    case("bcnf-dependency-holds", SUPERVISOR_CHECK, SHIFTS, **both([])),
    case("bcnf-violation-accepted", SUPERVISOR_CHECK,
         (*SHIFTS, "INSERT INTO shift_plan (warehouse_code, shift, supervisor) VALUES ('WH-S', 'evening', 'Rita')"),
         **both([("Rita", "2")])),
    case("bcnf-decomposed", "INSERT INTO supervisors (supervisor, warehouse_code) VALUES ('Rita', 'WH-S')",
         (*SHIFTS, *SUPERVISORS),
         **errors("UNIQUE constraint failed: supervisors.supervisor", "duplicate key value violates unique constraint")),
    case("bcnf-lossless-join", SHIFT_JOIN, (*SHIFTS, *SUPERVISORS),
         **both([("WH-N", "evening", "Rita"), ("WH-N", "morning", "Rita"), ("WH-S", "morning", "Omar")])),
    case("bcnf-lost-dependency", SLOT_CHECK, (*SHIFTS, *SUPERVISORS, *LOST_DEPENDENCY),
         **both([("WH-N", "morning", "2")])),
    # denormalization
    case("summary-matches", DRIFT_CHECK, SUMMARY, **both([])),
    case("summary-drift", DRIFT_CHECK, (*SUMMARY, LINE_CHANGE), **both([("2", "8470", "11960")])),
    case("summary-missing-groups", DRIFT_CHECK, (*SUMMARY, *MISSING_GROUPS),
         **both([("2", "8470", "NULL"), ("7", "NULL", "1290")])),
    # model-review
    case("sqlite-nullable-columns",
         "SELECT name FROM pragma_table_info('draft_shipments', 'temp') WHERE \"notnull\" = 0 AND pk = 0 ORDER BY cid",
         REVIEW, sqlite=[("OrderRef",), ("shipped",), ("status",)], postgresql=None),
    case("postgresql-nullable-columns",
         "SELECT column_name FROM information_schema.columns WHERE table_name = 'draft_shipments'"
         " AND is_nullable = 'YES' ORDER BY ordinal_position",
         REVIEW, sqlite=None, postgresql=[("orderref",), ("shipped",), ("status",)]),
    case("review-accepts-anything",
         "SELECT shipment_id, OrderRef, shipped, status FROM draft_shipments ORDER BY shipment_id",
         (*REVIEW, "INSERT INTO draft_shipments (shipment_id, OrderRef, shipped, status)"
          " VALUES (1, NULL, 'yesterday', 'sent?')"),
         **both([("1", "NULL", "yesterday", "sent?")])),
)


def run(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    print("M08 OS: " + platform.platform())
    print("M08 SQLite: " + sqlite3.sqlite_version)
    run_sqlite(CASES, "M08")
    if "--postgres" in argv:
        run_postgres(CASES, "M08")
    print("Only fixed M08 statements tested; client display formatting remains unverified.")


if __name__ == "__main__":
    run()
