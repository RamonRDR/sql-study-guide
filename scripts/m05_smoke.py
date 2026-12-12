"""Fixed M05 examples on the inventory dataset. Not a compatibility certification.

Every statement here appears verbatim in an M05 lesson. SQLite runs in memory;
with --postgres, PostgreSQL runs through psql in rolled-back transactions in
the session's temporary schema. Lesson Markdown is never executed.
"""
import platform
import sqlite3
import sys

from scripts.m04_smoke import LOCATIONS
from scripts.sql_cases import Error, run_postgres, run_sqlite

# A nullable list for the NOT IN trap; the dataset itself declares NOT NULL.
REVIEW_LIST = (
    "DROP TABLE IF EXISTS review_list",
    "CREATE TEMP TABLE review_list (customer_id INTEGER)",
    "INSERT INTO review_list (customer_id) VALUES (3), (NULL)",
)
TOTALS = ("(SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents"
          " FROM order_items GROUP BY order_id) AS t")
TOTALS_CTE = ("WITH order_totals AS (SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents"
              " FROM order_items GROUP BY order_id) ")
ABOVE_AVERAGE = [("CAB-002",), ("CAB-003",), ("OFF-003",), ("STO-001",), ("TOL-001",)]
BULK_PRODUCTS = [("OFF-001",), ("OFF-002",), ("STO-001",), ("STO-002",), ("STO-003",)]
NOT_REVIEWED = [("Ana Example",), ("Bruno Sample",), ("Diego Test",), ("Elena Mock",)]
TOP_BY_CATEGORY = [("1", "CAB-003", "2190"), ("2", "TOL-001", "3490"), ("3", "OFF-003", "2490"),
                   ("4", "STO-001", "1990")]
DAY_GAPS = ["NULL", "2", "5", "3", "5", "8"]


def both(rows):
    return {"sqlite": rows, "postgresql": rows}


def case(name, sql, setup=(), **expected):
    return {"name": name, "sql": sql, "setup": setup, **expected}


CASES = (
    # scalar-subqueries
    case("scalar-in-where",
         "SELECT sku FROM products WHERE unit_price_cents > (SELECT AVG(unit_price_cents) FROM products)"
         " ORDER BY sku",
         **both(ABOVE_AVERAGE)),
    case("scalar-in-select",
         "SELECT sku, unit_price_cents - (SELECT MIN(unit_price_cents) FROM products) AS above_cheapest_cents"
         " FROM products WHERE category_id = 2 ORDER BY sku",
         **both([("TOL-001", "3040"), ("TOL-002", "700"), ("TOL-003", "440")])),
    case("scalar-empty", "SELECT (SELECT sku FROM products WHERE product_id = 99) AS missing_sku",
         **both([("NULL",)])),
    case("scalar-many-rows",
         "SELECT sku FROM products WHERE supplier_id = (SELECT supplier_id FROM suppliers"
         " WHERE country_code <> 'BR' ORDER BY supplier_id) ORDER BY sku",
         sqlite=[("CAB-001",), ("CAB-002",), ("OFF-001",), ("STO-003",)],
         postgresql=Error("more than one row returned by a subquery used as an expression")),
    # in-exists-subqueries
    case("in-subquery",
         "SELECT sku FROM products WHERE product_id IN (SELECT product_id FROM order_items WHERE quantity >= 3)"
         " ORDER BY sku",
         **both(BULK_PRODUCTS)),
    case("exists-subquery",
         "SELECT p.sku FROM products AS p WHERE EXISTS (SELECT 1 FROM order_items AS oi"
         " WHERE oi.product_id = p.product_id AND oi.quantity >= 3) ORDER BY p.sku",
         **both(BULK_PRODUCTS)),
    case("not-in-null",
         "SELECT name FROM customers WHERE customer_id NOT IN (SELECT customer_id FROM review_list)",
         REVIEW_LIST, **both([])),
    case("not-exists-null",
         "SELECT c.name FROM customers AS c WHERE NOT EXISTS (SELECT 1 FROM review_list AS r"
         " WHERE r.customer_id = c.customer_id) ORDER BY c.name",
         REVIEW_LIST, **both(NOT_REVIEWED)),
    case("not-in-filtered",
         "SELECT name FROM customers WHERE customer_id NOT IN (SELECT customer_id FROM review_list"
         " WHERE customer_id IS NOT NULL) ORDER BY name",
         REVIEW_LIST, **both(NOT_REVIEWED)),
    # correlated-subqueries
    case("correlated-select",
         "SELECT o.order_id, (SELECT c.name FROM customers AS c WHERE c.customer_id = o.customer_id) AS customer"
         " FROM orders AS o WHERE o.status = 'pending' ORDER BY o.order_id",
         **both([("3", "Ana Example"), ("6", "Bruno Sample")])),
    case("correlated-category-average",
         "SELECT p.sku, p.unit_price_cents FROM products AS p WHERE p.unit_price_cents >"
         " (SELECT AVG(x.unit_price_cents) FROM products AS x WHERE x.category_id = p.category_id)"
         " ORDER BY p.sku",
         **both([("CAB-003", "2190"), ("OFF-003", "2490"), ("STO-001", "1990"), ("TOL-001", "3490")])),
    case("correlated-latest",
         "SELECT o.customer_id, o.order_id, o.ordered_on FROM orders AS o WHERE o.ordered_on ="
         " (SELECT MAX(x.ordered_on) FROM orders AS x WHERE x.customer_id = o.customer_id)"
         " ORDER BY o.customer_id",
         **both([("1", "3", "2026-01-12"), ("2", "6", "2026-01-28"), ("3", "4", "2026-01-15"),
                 ("4", "5", "2026-01-20")])),
    case("correlated-count",
         "SELECT c.name, (SELECT COUNT(*) FROM orders AS o WHERE o.customer_id = c.customer_id) AS orders"
         " FROM customers AS c ORDER BY c.customer_id",
         **both([("Ana Example", "2"), ("Bruno Sample", "2"), ("Carla Demo", "1"), ("Diego Test", "1"),
                 ("Elena Mock", "0")])),
    # derived-tables
    case("derived-filter",
         "SELECT t.order_id, t.total_cents FROM " + TOTALS + " WHERE t.total_cents > 6000 ORDER BY t.order_id",
         **both([("2", "8470"), ("4", "7960"), ("5", "6860")])),
    case("derived-average", "SELECT AVG(t.total_cents) AS avg_order_cents FROM " + TOTALS,
         sqlite=[("6143.333333333333",)], postgresql=[("6143.3333333333333333",)]),
    case("derived-join",
         "SELECT c.name, t.orders FROM customers AS c JOIN (SELECT customer_id, COUNT(*) AS orders"
         " FROM orders GROUP BY customer_id) AS t ON t.customer_id = c.customer_id WHERE t.orders > 1"
         " ORDER BY c.name",
         **both([("Ana Example", "2"), ("Bruno Sample", "2")])),
    # common-table-expressions
    case("cte-basic",
         TOTALS_CTE + "SELECT o.customer_id, SUM(t.total_cents) AS spent_cents FROM orders AS o"
         " JOIN order_totals AS t ON t.order_id = o.order_id WHERE o.status <> 'cancelled'"
         " GROUP BY o.customer_id ORDER BY spent_cents DESC",
         **both([("2", "13900"), ("1", "8140"), ("4", "6860")])),
    case("cte-two-steps",
         "WITH stock AS (SELECT product_id, SUM(quantity) AS on_hand FROM stock_movements GROUP BY product_id),"
         " ordered AS (SELECT product_id, SUM(quantity) AS units FROM order_items GROUP BY product_id)"
         " SELECT p.sku, s.on_hand, COALESCE(d.units, 0) AS units_ordered FROM products AS p"
         " JOIN stock AS s ON s.product_id = p.product_id LEFT JOIN ordered AS d ON d.product_id = p.product_id"
         " WHERE s.on_hand < 20 ORDER BY p.sku",
         **both([("CAB-003", "19", "1"), ("STO-001", "11", "4"), ("TOL-001", "14", "1"), ("TOL-003", "8", "0")])),
    case("cte-reused",
         TOTALS_CTE + "SELECT order_id, total_cents FROM order_totals"
         " WHERE total_cents = (SELECT MAX(total_cents) FROM order_totals)",
         **both([("2", "8470")])),
    # recursive-ctes
    case("recursive-numbers",
         "WITH RECURSIVE numbers (n) AS (SELECT 1 UNION ALL SELECT n + 1 FROM numbers WHERE n < 5)"
         " SELECT n FROM numbers",
         **both([("1",), ("2",), ("3",), ("4",), ("5",)])),
    case("recursive-tree",
         "WITH RECURSIVE tree (location_id, name, depth) AS (SELECT location_id, name, 0 FROM locations"
         " WHERE parent_id IS NULL UNION ALL SELECT l.location_id, l.name, t.depth + 1 FROM locations AS l"
         " JOIN tree AS t ON l.parent_id = t.location_id) SELECT name, depth FROM tree ORDER BY depth, name",
         LOCATIONS,
         **both([("Main site", "0"), ("North Hub", "1"), ("South Hub", "1"), ("Aisle N1", "2"),
                 ("Aisle N2", "2"), ("Aisle S1", "2")])),
    case("recursive-path",
         "WITH RECURSIVE path (location_id, parent_id, trail) AS (SELECT location_id, parent_id, name"
         " FROM locations WHERE location_id = 5 UNION ALL SELECT l.location_id, l.parent_id,"
         " l.name || ' > ' || p.trail FROM locations AS l JOIN path AS p ON l.location_id = p.parent_id)"
         " SELECT trail FROM path WHERE parent_id IS NULL",
         LOCATIONS, **both([("Main site > North Hub > Aisle N2",)])),
    # window-basics
    case("window-partition",
         "SELECT order_id, product_id, quantity, SUM(quantity) OVER (PARTITION BY order_id) AS order_units"
         " FROM order_items WHERE order_id IN (1, 5) ORDER BY order_id, product_id",
         **both([("1", "1", "2", "7"), ("1", "7", "5", "7"), ("5", "3", "1", "6"), ("5", "5", "2", "6"),
                 ("5", "8", "3", "6")])),
    case("window-share",
         "SELECT sku, unit_price_cents, MAX(unit_price_cents) OVER (PARTITION BY category_id) AS category_max,"
         " unit_price_cents * 100 / MAX(unit_price_cents) OVER (PARTITION BY category_id) AS pct_of_max"
         " FROM products WHERE category_id IN (1, 2) ORDER BY sku",
         **both([("CAB-001", "1290", "2190", "58"), ("CAB-002", "1690", "2190", "77"),
                 ("CAB-003", "2190", "2190", "100"), ("TOL-001", "3490", "3490", "100"),
                 ("TOL-002", "1150", "3490", "32"), ("TOL-003", "890", "3490", "25")])),
    case("window-after-where",
         "SELECT sku, unit_price_cents, SUM(unit_price_cents) OVER () AS listed_total FROM products"
         " WHERE category_id = 4 ORDER BY sku",
         **both([("STO-001", "1990", "3220"), ("STO-002", "690", "3220"), ("STO-003", "540", "3220")])),
    case("window-in-where",
         "SELECT sku FROM products WHERE SUM(unit_price_cents) OVER () > 0",
         sqlite=Error("misuse of window function SUM()"),
         postgresql=Error("window functions are not allowed in WHERE")),
    # ranking-functions
    case("row-number",
         "SELECT category_id, sku, unit_price_cents, ROW_NUMBER() OVER (PARTITION BY category_id"
         " ORDER BY unit_price_cents DESC) AS price_rank FROM products WHERE category_id IN (2, 3)"
         " ORDER BY category_id, price_rank",
         **both([("2", "TOL-001", "3490", "1"), ("2", "TOL-002", "1150", "2"), ("2", "TOL-003", "890", "3"),
                 ("3", "OFF-003", "2490", "1"), ("3", "OFF-002", "790", "2"), ("3", "OFF-001", "450", "3")])),
    case("rank-dense-rank",
         "SELECT order_id, product_id, quantity, RANK() OVER (ORDER BY quantity DESC) AS rnk,"
         " DENSE_RANK() OVER (ORDER BY quantity DESC) AS dense_rnk FROM order_items"
         " ORDER BY quantity DESC, order_id, product_id",
         **both([("6", "11", "6", "1", "1"), ("1", "7", "5", "2", "2"), ("4", "10", "4", "3", "3"),
                 ("3", "12", "3", "4", "4"), ("5", "8", "3", "4", "4"), ("1", "1", "2", "6", "5"),
                 ("2", "9", "2", "6", "5"), ("5", "5", "2", "6", "5"), ("2", "4", "1", "9", "6"),
                 ("3", "2", "1", "9", "6"), ("5", "3", "1", "9", "6"), ("6", "1", "1", "9", "6")])),
    case("top-per-group",
         "SELECT category_id, sku, unit_price_cents FROM (SELECT category_id, sku, unit_price_cents,"
         " ROW_NUMBER() OVER (PARTITION BY category_id ORDER BY unit_price_cents DESC, sku) AS rn"
         " FROM products) AS ranked WHERE rn = 1 ORDER BY category_id",
         **both(TOP_BY_CATEGORY)),
    # running-totals
    case("running-total",
         "SELECT order_id, total_cents, SUM(total_cents) OVER (ORDER BY order_id) AS running_cents FROM "
         + TOTALS + " ORDER BY order_id",
         **both([("1", "4830", "4830"), ("2", "8470", "13300"), ("3", "3310", "16610"),
                 ("4", "7960", "24570"), ("5", "6860", "31430"), ("6", "5430", "36860")])),
    case("running-per-partition",
         "SELECT product_id, movement_id, quantity, SUM(quantity) OVER (PARTITION BY product_id"
         " ORDER BY moved_on, movement_id) AS on_hand FROM stock_movements WHERE product_id IN (1, 4)"
         " ORDER BY product_id, movement_id",
         **both([("1", "1", "50", "50"), ("1", "12", "-2", "48"), ("4", "4", "15", "15"), ("4", "14", "-1", "14")])),
    case("range-versus-rows",
         "SELECT movement_id, moved_on, quantity, SUM(quantity) OVER (ORDER BY moved_on) AS range_total,"
         " SUM(quantity) OVER (ORDER BY moved_on, movement_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)"
         " AS rows_total FROM stock_movements WHERE warehouse_id = 1 AND moved_on <= '2026-01-03'"
         " ORDER BY movement_id",
         **both([("1", "2026-01-02", "50", "80", "50"), ("2", "2026-01-02", "30", "80", "80"),
                 ("4", "2026-01-03", "15", "195", "95"), ("6", "2026-01-03", "100", "195", "195")])),
    case("moving-sum",
         "SELECT order_id, total_cents, SUM(total_cents) OVER (ORDER BY order_id ROWS BETWEEN 1 PRECEDING"
         " AND CURRENT ROW) AS last_two_cents FROM " + TOTALS + " ORDER BY order_id",
         **both([("1", "4830", "4830"), ("2", "8470", "13300"), ("3", "3310", "11780"),
                 ("4", "7960", "11270"), ("5", "6860", "14820"), ("6", "5430", "12290")])),
    # lag-lead
    case("lag",
         "SELECT order_id, ordered_on, LAG(ordered_on) OVER (ORDER BY ordered_on, order_id) AS previous_order"
         " FROM orders ORDER BY order_id",
         **both([("1", "2026-01-05", "NULL"), ("2", "2026-01-07", "2026-01-05"), ("3", "2026-01-12", "2026-01-07"),
                 ("4", "2026-01-15", "2026-01-12"), ("5", "2026-01-20", "2026-01-15"),
                 ("6", "2026-01-28", "2026-01-20")])),
    case("lead-per-customer",
         "SELECT customer_id, order_id, LEAD(order_id) OVER (PARTITION BY customer_id ORDER BY ordered_on)"
         " AS next_order FROM orders ORDER BY customer_id, order_id",
         **both([("1", "1", "3"), ("1", "3", "NULL"), ("2", "2", "6"), ("2", "6", "NULL"), ("3", "4", "NULL"),
                 ("4", "5", "NULL")])),
    case("lag-default",
         "SELECT order_id, total_cents, total_cents - LAG(total_cents, 1, 0) OVER (ORDER BY order_id)"
         " AS change_cents FROM " + TOTALS + " ORDER BY order_id",
         **both([("1", "4830", "4830"), ("2", "8470", "3640"), ("3", "3310", "-5160"), ("4", "7960", "4650"),
                 ("5", "6860", "-1100"), ("6", "5430", "-1430")])),
    case("sqlite-days-between-orders",
         "SELECT order_id, julianday(ordered_on) - julianday(LAG(ordered_on) OVER (ORDER BY ordered_on, order_id))"
         " AS days_since_previous FROM orders ORDER BY order_id",
         sqlite=[(str(i), d if d == "NULL" else d + ".0") for i, d in enumerate(DAY_GAPS, 1)], postgresql=None),
    case("postgresql-days-between-orders",
         "SELECT order_id, ordered_on - LAG(ordered_on) OVER (ORDER BY ordered_on, order_id)"
         " AS days_since_previous FROM orders ORDER BY order_id",
         sqlite=None, postgresql=[(str(i), d) for i, d in enumerate(DAY_GAPS, 1)]),
)


def run(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    print("M05 OS: " + platform.platform())
    print("M05 SQLite: " + sqlite3.sqlite_version)
    run_sqlite(CASES, "M05")
    if "--postgres" in argv:
        run_postgres(CASES, "M05")
    print("Only fixed M05 statements tested; client display formatting remains unverified.")


if __name__ == "__main__":
    run()
