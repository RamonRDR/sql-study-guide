"""Fixed M02 examples on the inventory dataset. Not a compatibility certification.

Every statement here appears verbatim in an M02 lesson. SQLite runs in memory;
with --postgres, PostgreSQL runs through psql in rolled-back transactions in
the session's temporary schema. Lesson Markdown is never executed.
"""
import platform
import sqlite3
import sys

from scripts.sql_cases import run_postgres, run_sqlite

# A small temporary table with NULLs; the dataset itself declares NOT NULL.
CONTACTS = (
    "CREATE TEMP TABLE supplier_contacts (supplier_id INTEGER PRIMARY KEY, phone TEXT, notes TEXT)",
    "INSERT INTO supplier_contacts (supplier_id, phone, notes)"
    " VALUES (1, '555-0101', NULL), (2, NULL, 'Email only'), (3, NULL, NULL)",
)
PRICE_BAND = ("SELECT sku, CASE WHEN unit_price_cents >= 2000 THEN 'premium'"
              " WHEN unit_price_cents >= 1000 THEN 'standard' ELSE 'budget' END AS price_band"
              " FROM products WHERE category_id = 1 OR category_id = 3 ORDER BY sku")


def both(rows):
    return {"sqlite": rows, "postgresql": rows}


def case(name, sql, setup=(), **expected):
    return {"name": name, "sql": sql, "setup": setup, **expected}


CASES = (
    # select-columns
    case("expression-alias",
         "SELECT order_id, product_id, quantity * unit_price_cents AS line_total_cents"
         " FROM order_items WHERE order_id = 1 ORDER BY product_id",
         **both([("1", "1", "2580"), ("1", "7", "2250")])),
    case("column-aliases",
         "SELECT sku AS code, name AS product_name FROM products WHERE product_id = 3",
         **both([("CAB-003", "HDMI cable 2 m")])),
    # where-filters
    case("and-filter",
         "SELECT sku FROM products WHERE unit_price_cents > 2000 AND active = 1 ORDER BY sku",
         **both([("CAB-003",), ("OFF-003",), ("TOL-001",)])),
    case("or-filter",
         "SELECT sku FROM products WHERE category_id = 2 OR supplier_id = 2 ORDER BY sku",
         **both([("CAB-001",), ("CAB-002",), ("OFF-001",), ("STO-003",),
                 ("TOL-001",), ("TOL-002",), ("TOL-003",)])),
    case("not-filter", "SELECT sku FROM products WHERE NOT (active = 1)", **both([("TOL-003",)])),
    case("precedence-default",
         "SELECT COUNT(*) AS matches FROM products WHERE category_id = 1 OR category_id = 2 AND active = 0",
         **both([("4",)])),
    case("precedence-parentheses",
         "SELECT COUNT(*) AS matches FROM products WHERE (category_id = 1 OR category_id = 2) AND active = 0",
         **both([("1",)])),
    # null-filters
    case("is-null", "SELECT supplier_id FROM supplier_contacts WHERE phone IS NULL ORDER BY supplier_id",
         CONTACTS, **both([("2",), ("3",)])),
    case("equals-null", "SELECT supplier_id FROM supplier_contacts WHERE phone = NULL",
         CONTACTS, **both([])),
    case("is-not-null", "SELECT supplier_id FROM supplier_contacts WHERE phone IS NOT NULL",
         CONTACTS, **both([("1",)])),
    case("not-equal-skips-null",
         "SELECT supplier_id FROM supplier_contacts WHERE notes <> 'Email only' ORDER BY supplier_id",
         CONTACTS, **both([])),
    case("coalesce-chain",
         "SELECT supplier_id, COALESCE(phone, notes, 'no contact') AS contact"
         " FROM supplier_contacts ORDER BY supplier_id",
         CONTACTS, **both([("1", "555-0101"), ("2", "Email only"), ("3", "no contact")])),
    # in-between-like
    case("in-list",
         "SELECT sku FROM products WHERE category_id IN (1, 4) AND unit_price_cents < 1000 ORDER BY sku",
         **both([("STO-002",), ("STO-003",)])),
    case("between-dates",
         "SELECT order_id FROM orders WHERE ordered_on BETWEEN '2026-01-07' AND '2026-01-15' ORDER BY order_id",
         **both([("2",), ("3",), ("4",)])),
    case("like-prefix", "SELECT sku FROM products WHERE name LIKE 'USB%' ORDER BY sku",
         **both([("CAB-001",), ("CAB-002",)])),
    case("like-lowercase", "SELECT sku FROM products WHERE name LIKE 'usb%' ORDER BY sku",
         sqlite=[("CAB-001",), ("CAB-002",)], postgresql=[]),
    case("ilike", "SELECT sku FROM products WHERE name ILIKE 'usb%' ORDER BY sku",
         sqlite=None, postgresql=[("CAB-001",), ("CAB-002",)]),
    case("lower-like", "SELECT sku FROM products WHERE lower(name) LIKE 'usb%' ORDER BY sku",
         **both([("CAB-001",), ("CAB-002",)])),
    # order-by
    case("order-desc-tiebreak",
         "SELECT sku, unit_price_cents FROM products ORDER BY unit_price_cents DESC, sku LIMIT 3",
         **both([("TOL-001", "3490"), ("OFF-003", "2490"), ("CAB-003", "2190")])),
    case("order-two-columns",
         "SELECT category_id, sku FROM products WHERE active = 1"
         " ORDER BY category_id, unit_price_cents DESC LIMIT 4",
         **both([("1", "CAB-003"), ("1", "CAB-002"), ("1", "CAB-001"), ("2", "TOL-001")])),
    case("order-nulls-default",
         "SELECT supplier_id, phone FROM supplier_contacts ORDER BY phone, supplier_id", CONTACTS,
         sqlite=[("2", "NULL"), ("3", "NULL"), ("1", "555-0101")],
         postgresql=[("1", "555-0101"), ("2", "NULL"), ("3", "NULL")]),
    case("order-nulls-last",
         "SELECT supplier_id, phone FROM supplier_contacts ORDER BY phone NULLS LAST, supplier_id",
         CONTACTS, **both([("1", "555-0101"), ("2", "NULL"), ("3", "NULL")])),
    # limit-offset
    case("page-two", "SELECT sku FROM products ORDER BY sku LIMIT 4 OFFSET 4",
         **both([("OFF-002",), ("OFF-003",), ("STO-001",), ("STO-002",)])),
    case("page-three", "SELECT sku FROM products ORDER BY sku LIMIT 4 OFFSET 8",
         **both([("STO-003",), ("TOL-001",), ("TOL-002",), ("TOL-003",)])),
    case("keyset-page", "SELECT sku FROM products WHERE sku > 'OFF-003' ORDER BY sku LIMIT 3",
         **both([("STO-001",), ("STO-002",), ("STO-003",)])),
    case("tiebreak-pagination",
         "SELECT order_id, product_id, quantity FROM order_items"
         " ORDER BY quantity DESC, order_id, product_id LIMIT 3",
         **both([("6", "11", "6"), ("1", "7", "5"), ("4", "10", "4")])),
    # distinct
    case("distinct-one", "SELECT DISTINCT customer_id FROM orders ORDER BY customer_id",
         **both([("1",), ("2",), ("3",), ("4",)])),
    case("distinct-status", "SELECT DISTINCT status FROM orders ORDER BY status",
         **both([("cancelled",), ("pending",), ("shipped",)])),
    case("distinct-pair",
         "SELECT DISTINCT customer_id, status FROM orders ORDER BY customer_id, status",
         **both([("1", "pending"), ("1", "shipped"), ("2", "pending"), ("2", "shipped"),
                 ("3", "cancelled"), ("4", "shipped")])),
    case("count-distinct", "SELECT COUNT(DISTINCT customer_id) AS customers FROM orders",
         **both([("4",)])),
    # case-expressions
    case("searched-case", PRICE_BAND,
         **both([("CAB-001", "standard"), ("CAB-002", "standard"), ("CAB-003", "premium"),
                 ("OFF-001", "budget"), ("OFF-002", "budget"), ("OFF-003", "premium")])),
    case("simple-case",
         "SELECT order_id, CASE status WHEN 'shipped' THEN 'done' WHEN 'pending' THEN 'open'"
         " ELSE 'closed' END AS stage FROM orders ORDER BY order_id",
         **both([("1", "done"), ("2", "done"), ("3", "open"), ("4", "closed"),
                 ("5", "done"), ("6", "open")])),
    case("case-without-else",
         "SELECT sku, CASE WHEN active = 0 THEN 'inactive' END AS flag"
         " FROM products WHERE category_id = 2 ORDER BY sku",
         **both([("TOL-001", "NULL"), ("TOL-002", "NULL"), ("TOL-003", "inactive")])),
    # text-functions
    case("concatenation", "SELECT sku || ' - ' || name AS label FROM products WHERE product_id = 4",
         **both([("TOL-001 - Screwdriver set",)])),
    case("case-and-length",
         "SELECT upper(name) AS upper_name, lower(sku) AS lower_sku, length(name) AS name_length"
         " FROM products WHERE product_id = 5",
         **both([("TAPE MEASURE 5 M", "tol-002", "16")])),
    case("trim", "SELECT '[' || trim('  boxed  ') || ']' AS trimmed", **both([("[boxed]",)])),
    case("substring", "SELECT substr(sku, 1, 3) AS prefix FROM products WHERE product_id = 10",
         **both([("STO",)])),
    case("replace", "SELECT replace(sku, '-', '') AS compact_sku FROM products WHERE product_id = 1",
         **both([("CAB001",)])),
    case("concat-null", "SELECT 'A' || NULL || 'B' AS joined", **both([("NULL",)])),
    # date-time-functions
    case("half-open-range",
         "SELECT order_id FROM orders WHERE ordered_on >= '2026-01-10' AND ordered_on < '2026-01-20'"
         " ORDER BY order_id",
         **both([("3",), ("4",)])),
    case("sqlite-add-days", "SELECT date('2026-01-28', '+7 days') AS due_on",
         sqlite=[("2026-02-04",)], postgresql=None),
    case("postgresql-add-days", "SELECT DATE '2026-01-28' + 7 AS due_on",
         sqlite=None, postgresql=[("2026-02-04",)]),
    case("sqlite-format-month",
         "SELECT order_id, strftime('%Y-%m', ordered_on) AS order_month FROM orders WHERE order_id = 1",
         sqlite=[("1", "2026-01")], postgresql=None),
    case("postgresql-format-month",
         "SELECT order_id, to_char(ordered_on, 'YYYY-MM') AS order_month FROM orders WHERE order_id = 1",
         sqlite=None, postgresql=[("1", "2026-01")]),
    case("sqlite-days-between", "SELECT julianday('2026-01-28') - julianday('2026-01-05') AS days",
         sqlite=[("23.0",)], postgresql=None),
    case("postgresql-days-between", "SELECT DATE '2026-01-28' - DATE '2026-01-05' AS days",
         sqlite=None, postgresql=[("23",)]),
)


def run(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    print("M02 OS: " + platform.platform())
    print("M02 SQLite: " + sqlite3.sqlite_version)
    run_sqlite(CASES, "M02")
    if "--postgres" in argv:
        run_postgres(CASES, "M02")
    print("Only fixed M02 statements tested; client display formatting remains unverified.")


if __name__ == "__main__":
    run()
