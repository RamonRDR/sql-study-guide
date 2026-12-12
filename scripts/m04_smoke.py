"""Fixed M04 examples on the inventory dataset. Not a compatibility certification.

Every statement here appears verbatim in an M04 lesson. SQLite runs in memory;
with --postgres, PostgreSQL runs through psql in rolled-back transactions in
the session's temporary schema. Lesson Markdown is never executed.
"""
import platform
import sqlite3
import sys

from scripts.sql_cases import Error, run_postgres, run_sqlite

# RIGHT and FULL OUTER JOIN need SQLite 3.39.0 or newer; the guide's floor is 3.35.
OUTER_JOINS = sqlite3.sqlite_version_info >= (3, 39, 0)
OUTER_JOIN_ERROR = Error("RIGHT and FULL OUTER JOINs are not currently supported")

# Small temporary tables; the dataset has no hierarchy and no second count.
LOCATIONS = (
    "DROP TABLE IF EXISTS locations",
    "CREATE TEMP TABLE locations (location_id INTEGER PRIMARY KEY, name TEXT NOT NULL,"
    " parent_id INTEGER REFERENCES locations (location_id))",
    "INSERT INTO locations (location_id, name, parent_id) VALUES (1, 'Main site', NULL),"
    " (2, 'North Hub', 1), (3, 'South Hub', 1), (4, 'Aisle N1', 2), (5, 'Aisle N2', 2), (6, 'Aisle S1', 3)",
)
COUNTS = (
    "DROP TABLE IF EXISTS shelf_count",
    "DROP TABLE IF EXISTS system_count",
    "CREATE TEMP TABLE shelf_count (sku TEXT PRIMARY KEY, counted INTEGER NOT NULL)",
    "CREATE TEMP TABLE system_count (sku TEXT PRIMARY KEY, expected INTEGER NOT NULL)",
    "INSERT INTO shelf_count (sku, counted) VALUES ('CAB-001', 48), ('CAB-002', 30), ('OFF-009', 5)",
    "INSERT INTO system_count (sku, expected) VALUES ('CAB-001', 48), ('CAB-002', 29), ('TOL-001', 14)",
)
CUSTOMER_ORDERS = [("1", "Ana Example", "1"), ("1", "Ana Example", "3"), ("2", "Bruno Sample", "2"),
                   ("2", "Bruno Sample", "6"), ("3", "Carla Demo", "4"), ("4", "Diego Test", "5"),
                   ("5", "Elena Mock", "NULL")]
NOT_SOLD = [("CAB-002",), ("STO-001",), ("STO-002",), ("STO-003",), ("TOL-003",)]
RECONCILED = [("CAB-001", "48", "48"), ("CAB-002", "30", "29"), ("OFF-009", "5", "NULL"),
              ("TOL-001", "NULL", "14")]
SHIPPED = "SELECT customer_id FROM orders WHERE status = 'shipped'"
PENDING = "SELECT customer_id FROM orders WHERE status = 'pending'"


def both(rows):
    return {"sqlite": rows, "postgresql": rows}


def outer(rows):
    return {"sqlite": rows if OUTER_JOINS else OUTER_JOIN_ERROR, "postgresql": rows}


def case(name, sql, setup=(), **expected):
    return {"name": name, "sql": sql, "setup": setup, **expected}


CASES = (
    # why-joins
    case("order-lines-keys",
         "SELECT order_id, product_id, quantity FROM order_items WHERE order_id = 2 ORDER BY product_id",
         **both([("2", "4", "1"), ("2", "9", "2")])),
    case("products-by-key",
         "SELECT product_id, sku, name FROM products WHERE product_id IN (4, 9) ORDER BY product_id",
         **both([("4", "TOL-001", "Screwdriver set"), ("9", "OFF-003", "A4 paper ream")])),
    case("first-join",
         "SELECT oi.order_id, p.sku, p.name, oi.quantity FROM order_items AS oi"
         " JOIN products AS p ON p.product_id = oi.product_id WHERE oi.order_id = 2 ORDER BY p.sku",
         **both([("2", "OFF-003", "A4 paper ream", "2"), ("2", "TOL-001", "Screwdriver set", "1")])),
    # inner-join
    case("inner-join-customers",
         "SELECT o.order_id, c.name AS customer, o.status FROM orders AS o"
         " INNER JOIN customers AS c ON c.customer_id = o.customer_id ORDER BY o.order_id",
         **both([("1", "Ana Example", "shipped"), ("2", "Bruno Sample", "shipped"),
                 ("3", "Ana Example", "pending"), ("4", "Carla Demo", "cancelled"),
                 ("5", "Diego Test", "shipped"), ("6", "Bruno Sample", "pending")])),
    case("inner-join-category",
         "SELECT p.sku, c.name AS category FROM products AS p JOIN categories AS c"
         " ON c.category_id = p.category_id WHERE p.supplier_id = 2 ORDER BY p.sku",
         **both([("CAB-001", "Cables"), ("CAB-002", "Cables"), ("OFF-001", "Office Supplies"),
                 ("STO-003", "Storage")])),
    case("four-table-join",
         "SELECT o.order_id, c.name AS customer, p.sku, oi.quantity FROM orders AS o"
         " JOIN customers AS c ON c.customer_id = o.customer_id"
         " JOIN order_items AS oi ON oi.order_id = o.order_id"
         " JOIN products AS p ON p.product_id = oi.product_id WHERE o.order_id = 5 ORDER BY p.sku",
         **both([("5", "Diego Test", "CAB-003", "1"), ("5", "Diego Test", "OFF-002", "3"),
                 ("5", "Diego Test", "TOL-002", "2")])),
    case("inner-join-drops-unmatched",
         "SELECT COUNT(DISTINCT c.customer_id) AS customers_with_orders FROM customers AS c"
         " JOIN orders AS o ON o.customer_id = c.customer_id",
         **both([("4",)])),
    case("ambiguous-column",
         "SELECT name FROM products JOIN categories ON categories.category_id = products.category_id",
         sqlite=Error("ambiguous column name: name"),
         postgresql=Error('column reference "name" is ambiguous')),
    # left-join
    case("left-join-customers",
         "SELECT c.customer_id, c.name, o.order_id FROM customers AS c"
         " LEFT JOIN orders AS o ON o.customer_id = c.customer_id ORDER BY c.customer_id, o.order_id",
         **both(CUSTOMER_ORDERS)),
    case("left-join-unmatched",
         "SELECT p.sku, oi.order_id FROM products AS p LEFT JOIN order_items AS oi"
         " ON oi.product_id = p.product_id WHERE oi.order_id IS NULL",
         **both([("TOL-003", "NULL")])),
    case("left-join-on-condition",
         "SELECT c.customer_id, o.order_id FROM customers AS c LEFT JOIN orders AS o"
         " ON o.customer_id = c.customer_id AND o.status = 'pending' ORDER BY c.customer_id",
         **both([("1", "3"), ("2", "6"), ("3", "NULL"), ("4", "NULL"), ("5", "NULL")])),
    case("left-join-where-condition",
         "SELECT c.customer_id, o.order_id FROM customers AS c LEFT JOIN orders AS o"
         " ON o.customer_id = c.customer_id WHERE o.status = 'pending' ORDER BY c.customer_id",
         **both([("1", "3"), ("2", "6")])),
    # right-full-join
    case("right-join",
         "SELECT c.customer_id, c.name, o.order_id FROM orders AS o"
         " RIGHT JOIN customers AS c ON c.customer_id = o.customer_id ORDER BY c.customer_id, o.order_id",
         **outer(CUSTOMER_ORDERS)),
    case("full-join",
         "SELECT COALESCE(s.sku, y.sku) AS item, s.counted, y.expected FROM shelf_count AS s"
         " FULL OUTER JOIN system_count AS y ON y.sku = s.sku ORDER BY item",
         COUNTS, **outer(RECONCILED)),
    case("full-join-mismatches",
         "SELECT COALESCE(s.sku, y.sku) AS item, s.counted, y.expected FROM shelf_count AS s"
         " FULL OUTER JOIN system_count AS y ON y.sku = s.sku"
         " WHERE s.sku IS NULL OR y.sku IS NULL OR s.counted <> y.expected ORDER BY item",
         COUNTS, **outer(RECONCILED[1:])),
    # self-join
    case("self-join-parent",
         "SELECT child.name AS location, parent.name AS parent FROM locations AS child"
         " JOIN locations AS parent ON parent.location_id = child.parent_id ORDER BY child.location_id",
         LOCATIONS,
         **both([("North Hub", "Main site"), ("South Hub", "Main site"), ("Aisle N1", "North Hub"),
                 ("Aisle N2", "North Hub"), ("Aisle S1", "South Hub")])),
    case("self-join-root",
         "SELECT child.name AS location, parent.name AS parent FROM locations AS child"
         " LEFT JOIN locations AS parent ON parent.location_id = child.parent_id WHERE child.parent_id IS NULL",
         LOCATIONS, **both([("Main site", "NULL")])),
    case("self-join-two-levels",
         "SELECT a.name AS aisle, h.name AS hub, s.name AS site FROM locations AS a"
         " JOIN locations AS h ON h.location_id = a.parent_id"
         " JOIN locations AS s ON s.location_id = h.parent_id ORDER BY a.location_id",
         LOCATIONS,
         **both([("Aisle N1", "North Hub", "Main site"), ("Aisle N2", "North Hub", "Main site"),
                 ("Aisle S1", "South Hub", "Main site")])),
    case("self-join-compare",
         "SELECT a.sku AS cheaper, b.sku AS pricier FROM products AS a JOIN products AS b"
         " ON b.category_id = a.category_id AND a.unit_price_cents < b.unit_price_cents"
         " WHERE a.category_id = 1 ORDER BY a.sku, b.sku",
         **both([("CAB-001", "CAB-002"), ("CAB-001", "CAB-003"), ("CAB-002", "CAB-003")])),
    # cross-join
    case("cross-join-count", "SELECT COUNT(*) AS combinations FROM products CROSS JOIN warehouses",
         **both([("24",)])),
    case("cross-join-grid",
         "SELECT w.code, c.name AS category FROM warehouses AS w CROSS JOIN categories AS c"
         " ORDER BY w.code, c.name",
         **both([(w, c) for w in ("WH-N", "WH-S")
                 for c in ("Cables", "Hand Tools", "Office Supplies", "Storage")])),
    case("accidental-cartesian", "SELECT COUNT(*) AS rows_returned FROM orders, order_items",
         **both([("72",)])),
    case("cartesian-fixed",
         "SELECT COUNT(*) AS rows_returned FROM orders AS o JOIN order_items AS oi ON oi.order_id = o.order_id",
         **both([("12",)])),
    # semi-anti-joins
    case("exists-semi-join",
         "SELECT c.name FROM customers AS c WHERE EXISTS (SELECT 1 FROM orders AS o"
         " WHERE o.customer_id = c.customer_id AND o.status = 'shipped') ORDER BY c.name",
         **both([("Ana Example",), ("Bruno Sample",), ("Diego Test",)])),
    case("join-duplicates",
         "SELECT c.name FROM customers AS c JOIN orders AS o ON o.customer_id = c.customer_id ORDER BY c.name",
         **both([("Ana Example",), ("Ana Example",), ("Bruno Sample",), ("Bruno Sample",),
                 ("Carla Demo",), ("Diego Test",)])),
    case("not-exists-anti-join",
         "SELECT c.name FROM customers AS c WHERE NOT EXISTS (SELECT 1 FROM orders AS o"
         " WHERE o.customer_id = c.customer_id)",
         **both([("Elena Mock",)])),
    case("left-join-anti-join",
         "SELECT p.sku FROM products AS p LEFT JOIN stock_movements AS m"
         " ON m.product_id = p.product_id AND m.reason = 'sale' WHERE m.movement_id IS NULL ORDER BY p.sku",
         **both(NOT_SOLD)),
    case("not-exists-not-sold",
         "SELECT p.sku FROM products AS p WHERE NOT EXISTS (SELECT 1 FROM stock_movements AS m"
         " WHERE m.product_id = p.product_id AND m.reason = 'sale') ORDER BY p.sku",
         **both(NOT_SOLD)),
    # set-operations
    case("union", SHIPPED + " UNION " + PENDING + " ORDER BY customer_id",
         **both([("1",), ("2",), ("4",)])),
    case("union-all", SHIPPED + " UNION ALL " + PENDING + " ORDER BY customer_id",
         **both([("1",), ("1",), ("2",), ("2",), ("4",)])),
    case("intersect", SHIPPED + " INTERSECT " + PENDING + " ORDER BY customer_id",
         **both([("1",), ("2",)])),
    case("except", SHIPPED + " EXCEPT " + PENDING + " ORDER BY customer_id", **both([("4",)])),
    case("intersect-all", SHIPPED + " INTERSECT ALL " + PENDING + " ORDER BY customer_id",
         sqlite=Error('near "ALL": syntax error'), postgresql=[("1",), ("2",)]),
    case("union-columns",
         "SELECT sku AS code FROM products WHERE category_id = 4 UNION ALL SELECT code FROM warehouses"
         " ORDER BY code",
         **both([("STO-001",), ("STO-002",), ("STO-003",), ("WH-N",), ("WH-S",)])),
    # joins-with-aggregation
    case("left-join-count",
         "SELECT c.customer_id, COUNT(o.order_id) AS orders, COUNT(*) AS joined_rows FROM customers AS c"
         " LEFT JOIN orders AS o ON o.customer_id = c.customer_id GROUP BY c.customer_id ORDER BY c.customer_id",
         **both([("1", "2", "2"), ("2", "2", "2"), ("3", "1", "1"), ("4", "1", "1"), ("5", "0", "1")])),
    case("revenue-by-category",
         "SELECT c.name AS category, SUM(oi.quantity * oi.unit_price_cents) AS revenue_cents"
         " FROM order_items AS oi JOIN orders AS o ON o.order_id = oi.order_id"
         " JOIN products AS p ON p.product_id = oi.product_id"
         " JOIN categories AS c ON c.category_id = p.category_id WHERE o.status <> 'cancelled'"
         " GROUP BY c.name ORDER BY revenue_cents DESC",
         **both([("Office Supplies", "9600"), ("Cables", "7750"), ("Hand Tools", "5790"),
                 ("Storage", "5760")])),
    case("double-counting",
         "SELECT p.sku, SUM(oi.quantity) AS units_ordered, COUNT(*) AS joined_rows FROM products AS p"
         " JOIN order_items AS oi ON oi.product_id = p.product_id"
         " JOIN stock_movements AS m ON m.product_id = p.product_id WHERE p.product_id = 1 GROUP BY p.sku",
         **both([("CAB-001", "6", "4")])),
    case("aggregate-before-join",
         "SELECT p.sku, s.units_ordered FROM products AS p JOIN (SELECT product_id, SUM(quantity) AS units_ordered"
         " FROM order_items GROUP BY product_id) AS s ON s.product_id = p.product_id WHERE p.product_id = 1",
         **both([("CAB-001", "3")])),
    case("customer-spend",
         "SELECT o.customer_id, COUNT(DISTINCT o.order_id) AS orders,"
         " SUM(oi.quantity * oi.unit_price_cents) AS spent_cents FROM orders AS o"
         " JOIN order_items AS oi ON oi.order_id = o.order_id WHERE o.status <> 'cancelled'"
         " GROUP BY o.customer_id ORDER BY o.customer_id",
         **both([("1", "2", "8140"), ("2", "2", "13900"), ("4", "1", "6860")])),
)


def run(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    print("M04 OS: " + platform.platform())
    print("M04 SQLite: " + sqlite3.sqlite_version)
    if not OUTER_JOINS:
        print("M04 SQLite below 3.39.0: RIGHT and FULL OUTER JOIN cases expect the documented error.")
    run_sqlite(CASES, "M04")
    if "--postgres" in argv:
        run_postgres(CASES, "M04")
    print("Only fixed M04 statements tested; client display formatting remains unverified.")


if __name__ == "__main__":
    run()
