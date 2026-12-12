"""Fixed M03 examples on the inventory dataset. Not a compatibility certification.

Every statement here appears verbatim in an M03 lesson. SQLite runs in memory;
with --postgres, PostgreSQL runs through psql in rolled-back transactions in
the session's temporary schema. Lesson Markdown is never executed.
"""
import platform
import sqlite3
import sys

from scripts.sql_cases import Error, run_postgres, run_sqlite

# Small temporary tables with NULLs; the dataset itself declares NOT NULL. The DROP
# keeps the lesson setup rerunnable, for example after the M02 NULL filters lesson.
COUNTS = (
    "DROP TABLE IF EXISTS stock_counts",
    "CREATE TEMP TABLE stock_counts (product_id INTEGER PRIMARY KEY, counted INTEGER)",
    "INSERT INTO stock_counts (product_id, counted) VALUES (1, 10), (2, NULL), (3, 4)",
)
CONTACTS = (
    "DROP TABLE IF EXISTS supplier_contacts",
    "CREATE TEMP TABLE supplier_contacts (supplier_id INTEGER PRIMARY KEY, phone TEXT, notes TEXT)",
    "INSERT INTO supplier_contacts (supplier_id, phone, notes)"
    " VALUES (1, '555-0101', NULL), (2, NULL, 'Email only'), (3, NULL, NULL)",
)
STATUS_FILTER = ("SELECT COUNT(*) FILTER (WHERE status = 'shipped') AS shipped,"
                 " COUNT(*) FILTER (WHERE status = 'pending') AS pending,"
                 " COUNT(*) FILTER (WHERE status = 'cancelled') AS cancelled FROM orders")
STATUS_CASE = ("SELECT COUNT(CASE WHEN status = 'shipped' THEN 1 END) AS shipped,"
               " COUNT(CASE WHEN status = 'pending' THEN 1 END) AS pending,"
               " COUNT(CASE WHEN status = 'cancelled' THEN 1 END) AS cancelled FROM orders")
LOW_STOCK = [("3", "19"), ("4", "14"), ("6", "8"), ("10", "11")]
EVERY_CATEGORY_THREE = [("1", "3"), ("2", "3"), ("3", "3"), ("4", "3")]
TOP_PRICES = [("1", "2190"), ("2", "3490"), ("3", "2490"), ("4", "1990")]


def both(rows):
    return {"sqlite": rows, "postgresql": rows}


def case(name, sql, setup=(), **expected):
    return {"name": name, "sql": sql, "setup": setup, **expected}


CASES = (
    # aggregate-functions
    case("aggregates-with-null",
         "SELECT COUNT(*) AS row_count, COUNT(counted) AS counted_rows, SUM(counted) AS total,"
         " AVG(counted) AS average, MIN(counted) AS lowest, MAX(counted) AS highest FROM stock_counts",
         COUNTS,
         sqlite=[("3", "2", "14", "7.0", "4", "10")],
         postgresql=[("3", "2", "14", "7.0000000000000000", "4", "10")]),
    case("catalog-aggregates",
         "SELECT COUNT(*) AS products, MIN(unit_price_cents) AS cheapest, MAX(unit_price_cents) AS dearest,"
         " SUM(unit_price_cents) AS price_sum FROM products",
         **both([("12", "450", "3490", "17650")])),
    case("avg-type",
         "SELECT AVG(unit_price_cents) AS avg_price FROM products WHERE category_id = 1",
         sqlite=[("1723.3333333333333",)], postgresql=[("1723.3333333333333333",)]),
    case("avg-rounded",
         "SELECT ROUND(AVG(unit_price_cents)) AS avg_price FROM products WHERE category_id = 1",
         sqlite=[("1723.0",)], postgresql=[("1723",)]),
    case("empty-input",
         "SELECT SUM(quantity) AS units, COUNT(*) AS lines FROM order_items WHERE product_id = 99",
         **both([("NULL", "0")])),
    case("empty-input-coalesce",
         "SELECT COALESCE(SUM(quantity), 0) AS units FROM order_items WHERE product_id = 99",
         **both([("0",)])),
    # group-by
    case("group-by-category",
         "SELECT category_id, COUNT(*) AS products, MIN(unit_price_cents) AS cheapest FROM products"
         " GROUP BY category_id ORDER BY category_id",
         **both([("1", "3", "1290"), ("2", "3", "890"), ("3", "3", "450"), ("4", "3", "540")])),
    case("order-totals",
         "SELECT order_id, SUM(quantity * unit_price_cents) AS order_total_cents FROM order_items"
         " GROUP BY order_id ORDER BY order_id",
         **both([("1", "4830"), ("2", "8470"), ("3", "3310"), ("4", "7960"), ("5", "6860"), ("6", "5430")])),
    case("group-by-two-keys",
         "SELECT warehouse_id, reason, SUM(quantity) AS units FROM stock_movements"
         " GROUP BY warehouse_id, reason ORDER BY warehouse_id, reason",
         **both([("1", "receipt", "280"), ("1", "sale", "-10"), ("2", "adjustment", "-1"),
                 ("2", "receipt", "155"), ("2", "sale", "-6")])),
    case("orders-per-status",
         "SELECT status, COUNT(*) AS orders FROM orders GROUP BY status ORDER BY status",
         **both([("cancelled", "1"), ("pending", "2"), ("shipped", "3")])),
    # having
    case("having-low-stock",
         "SELECT product_id, SUM(quantity) AS on_hand FROM stock_movements GROUP BY product_id"
         " HAVING SUM(quantity) < 20 ORDER BY product_id",
         **both(LOW_STOCK)),
    case("where-and-having",
         "SELECT customer_id, COUNT(*) AS orders FROM orders WHERE status <> 'cancelled'"
         " GROUP BY customer_id HAVING COUNT(*) >= 2 ORDER BY customer_id",
         **both([("1", "2"), ("2", "2")])),
    case("having-other-aggregate",
         "SELECT supplier_id, COUNT(*) AS products FROM products WHERE active = 1 GROUP BY supplier_id"
         " HAVING MAX(unit_price_cents) > 2000 ORDER BY supplier_id",
         **both([("1", "4"), ("3", "3")])),
    case("aggregate-in-where",
         "SELECT category_id, COUNT(*) AS products FROM products WHERE COUNT(*) > 2 GROUP BY category_id",
         sqlite=Error("misuse of aggregate: COUNT()"),
         postgresql=Error("aggregate functions are not allowed in WHERE")),
    # count-variants
    case("count-distinct-movements",
         "SELECT COUNT(*) AS movements, COUNT(DISTINCT product_id) AS products_moved,"
         " COUNT(DISTINCT warehouse_id) AS warehouses FROM stock_movements",
         **both([("20", "12", "2")])),
    case("count-buyers", "SELECT COUNT(DISTINCT customer_id) AS buyers FROM orders", **both([("4",)])),
    case("count-order-lines",
         "SELECT COUNT(*) AS lines, COUNT(DISTINCT product_id) AS products,"
         " COUNT(DISTINCT order_id) AS orders FROM order_items",
         **both([("12", "11", "6")])),
    case("count-with-null",
         "SELECT COUNT(*) AS contacts, COUNT(phone) AS with_phone, COUNT(DISTINCT notes) AS distinct_notes"
         " FROM supplier_contacts",
         CONTACTS, **both([("3", "1", "1")])),
    # conditional-aggregation
    case("filter-clause", STATUS_FILTER, **both([("3", "2", "1")])),
    case("count-case", STATUS_CASE, **both([("3", "2", "1")])),
    case("sum-case-units",
         "SELECT warehouse_id, SUM(CASE WHEN quantity > 0 THEN quantity ELSE 0 END) AS units_in,"
         " SUM(CASE WHEN quantity < 0 THEN -quantity ELSE 0 END) AS units_out FROM stock_movements"
         " GROUP BY warehouse_id ORDER BY warehouse_id",
         **both([("1", "280", "10"), ("2", "155", "7")])),
    case("sum-case-flags",
         "SELECT order_id, SUM(CASE WHEN quantity >= 3 THEN 1 ELSE 0 END) AS bulk_lines, COUNT(*) AS lines"
         " FROM order_items GROUP BY order_id ORDER BY order_id",
         **both([("1", "1", "2"), ("2", "0", "2"), ("3", "1", "2"), ("4", "1", "1"),
                 ("5", "1", "3"), ("6", "1", "2")])),
    # grouping-pitfalls
    case("bare-column",
         "SELECT category_id, sku, MAX(unit_price_cents) AS top_price FROM products"
         " GROUP BY category_id ORDER BY category_id",
         sqlite=[("1", "CAB-003", "2190"), ("2", "TOL-001", "3490"), ("3", "OFF-003", "2490"),
                 ("4", "STO-001", "1990")],
         postgresql=Error('column "products.sku" must appear in the GROUP BY clause'
                          " or be used in an aggregate function")),
    case("bare-column-portable",
         "SELECT category_id, MAX(unit_price_cents) AS top_price FROM products"
         " GROUP BY category_id ORDER BY category_id",
         **both(TOP_PRICES)),
    case("having-alias",
         "SELECT category_id, COUNT(*) AS product_count FROM products GROUP BY category_id"
         " HAVING product_count > 2 ORDER BY category_id",
         sqlite=EVERY_CATEGORY_THREE, postgresql=Error('column "product_count" does not exist')),
    case("having-repeat-aggregate",
         "SELECT category_id, COUNT(*) AS products FROM products GROUP BY category_id"
         " HAVING COUNT(*) > 2 ORDER BY category_id",
         **both(EVERY_CATEGORY_THREE)),
    case("integer-division",
         "SELECT SUM(quantity) / COUNT(*) AS avg_units FROM order_items", **both([("2",)])),
    case("avg-keeps-fraction", "SELECT AVG(quantity) AS avg_units FROM order_items",
         sqlite=[("2.5833333333333335",)], postgresql=[("2.5833333333333333",)]),
    # summary-reports
    case("warehouse-report",
         "SELECT warehouse_id, COUNT(*) FILTER (WHERE reason = 'receipt') AS receipts,"
         " COUNT(*) FILTER (WHERE reason = 'sale') AS sales,"
         " COUNT(*) FILTER (WHERE reason = 'adjustment') AS adjustments, SUM(quantity) AS net_units"
         " FROM stock_movements GROUP BY warehouse_id ORDER BY warehouse_id",
         **both([("1", "6", "4", "0", "270"), ("2", "6", "3", "1", "148")])),
    case("low-stock-report",
         "SELECT product_id, SUM(quantity) AS on_hand, COUNT(*) AS movements FROM stock_movements"
         " GROUP BY product_id HAVING SUM(quantity) < 20 ORDER BY on_hand, product_id",
         **both([("6", "8", "1"), ("10", "11", "2"), ("4", "14", "2"), ("3", "19", "2")])),
    case("customer-activity",
         "SELECT customer_id, COUNT(*) AS orders, MIN(ordered_on) AS first_order, MAX(ordered_on) AS last_order"
         " FROM orders WHERE status <> 'cancelled' GROUP BY customer_id ORDER BY orders DESC, customer_id",
         **both([("1", "2", "2026-01-05", "2026-01-12"), ("2", "2", "2026-01-07", "2026-01-28"),
                 ("4", "1", "2026-01-20", "2026-01-20")])),
    case("large-orders",
         "SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents, SUM(quantity) AS units"
         " FROM order_items GROUP BY order_id HAVING SUM(quantity * unit_price_cents) >= 5000"
         " ORDER BY total_cents DESC",
         **both([("2", "8470", "3"), ("4", "7960", "4"), ("5", "6860", "6"), ("6", "5430", "7")])),
)


def run(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    print("M03 OS: " + platform.platform())
    print("M03 SQLite: " + sqlite3.sqlite_version)
    run_sqlite(CASES, "M03")
    if "--postgres" in argv:
        run_postgres(CASES, "M03")
    print("Only fixed M03 statements tested; client display formatting remains unverified.")


if __name__ == "__main__":
    run()
