"""Fixed M07 examples on the inventory dataset. Not a compatibility certification.

Every statement here appears verbatim in an M07 lesson. Single-statement cases
run through the shared case runner: SQLite in memory, PostgreSQL through psql
in rolled-back transactions in the session's temporary schema. Transaction
control is checked separately: SQLite sessions use one or two connections to a
throwaway file in a temporary directory, and PostgreSQL session scripts run in
one psql session whose work is rolled back. Lesson Markdown is never executed.
"""
import platform
import shutil
import sqlite3
import sys
import tempfile
from pathlib import Path

from scripts import postgres_smoke
from scripts.m00_smoke import dataset_sql
from scripts.sql_cases import Error, NULL, SEPARATOR, postgres_prelude, psql, run_postgres, run_sqlite, text_rows

LIGHTING = "INSERT INTO categories (category_id, name) VALUES (5, 'Lighting')"
NEW_PRODUCT = ("INSERT INTO products (product_id, sku, name, category_id, supplier_id, unit_price_cents)"
               " VALUES (13, 'LGT-001', 'Desk lamp', 5, 1, 2590)")
OFFICE_PRICES = "SELECT sku, unit_price_cents FROM products WHERE category_id = 3 ORDER BY sku"
OFFICE_RAISE = "UPDATE products SET unit_price_cents = unit_price_cents + 50 WHERE category_id = 3"
STAGING = (
    "DROP TABLE IF EXISTS import_staging",
    "CREATE TEMP TABLE import_staging (line TEXT NOT NULL)",
    "INSERT INTO import_staging (line) VALUES ('a'), ('b'), ('c')",
)
STOCK_LEVELS = (
    "DROP TABLE IF EXISTS stock_levels",
    "CREATE TEMP TABLE stock_levels (product_id INTEGER PRIMARY KEY, on_hand INTEGER NOT NULL)",
    "INSERT INTO stock_levels (product_id, on_hand) VALUES (1, 40), (2, 15)",
)
ALL_LEVELS = "SELECT product_id, on_hand FROM stock_levels ORDER BY product_id"
ADD_STOCK = " ON CONFLICT (product_id) DO UPDATE SET on_hand = stock_levels.on_hand + excluded.on_hand"
MOVE_OUT = ("INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason)"
            " VALUES (21, 1, 1, '2026-02-01', -5, 'adjustment')")
MOVE_IN = ("INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason)"
           " VALUES (22, 1, 2, '2026-02-01', 5, 'adjustment')")
BAD_MOVE_IN = ("INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason)"
               " VALUES (22, 1, 9, '2026-02-01', 5, 'adjustment')")
STOCK_BY_WAREHOUSE = ("SELECT warehouse_id, SUM(quantity) AS on_hand FROM stock_movements WHERE product_id = 1"
                      " GROUP BY warehouse_id ORDER BY warehouse_id")
CABLE_PRICE = "SELECT unit_price_cents FROM products WHERE sku = 'CAB-001'"
CABLE_RAISE = "UPDATE products SET unit_price_cents = 1390 WHERE sku = 'CAB-001'"
BEFORE_TRANSFER = [("1", "48")]
MOVED_OUT_ONLY = [("1", "43")]
AFTER_TRANSFER = [("1", "43"), ("2", "5")]
COUNTS = "SELECT (SELECT COUNT(*) FROM categories) AS categories, (SELECT COUNT(*) FROM products) AS products"


def both(rows):
    return {"sqlite": rows, "postgresql": rows}


def errors(sqlite, postgresql):
    return {"sqlite": Error(sqlite), "postgresql": Error(postgresql)}


def case(name, sql, setup=(), **expected):
    return {"name": name, "sql": sql, "setup": setup, **expected}


CASES = (
    # insert
    case("insert-one", "SELECT category_id, name FROM categories WHERE category_id = 5", (LIGHTING,),
         **both([("5", "Lighting")])),
    case("insert-many", "SELECT COUNT(*) AS customers FROM customers",
         ("INSERT INTO customers (customer_id, name, email) VALUES (6, 'Felipe Trial', 'felipe@example.com'),"
          " (7, 'Gina Draft', 'gina@example.com')",), **both([("7",)])),
    case("insert-select", "SELECT sku, supplier_id, active FROM products WHERE product_id = 13",
         (LIGHTING, "INSERT INTO products (product_id, sku, name, category_id, supplier_id, unit_price_cents)"
          " SELECT 13, 'LGT-001', 'Desk lamp', 5, supplier_id, 2590 FROM suppliers WHERE name = 'Atlas Parts Co.'"),
         **both([("LGT-001", "1", "1")])),
    case("insert-without-columns", "INSERT INTO categories VALUES ('Lighting')",
         **errors("table categories has 2 columns but 1 values were supplied",
                  'invalid input syntax for type integer: "Lighting"')),
    case("insert-duplicate", "INSERT INTO categories (category_id, name) VALUES (5, 'Cables')",
         **errors("UNIQUE constraint failed: categories.name", "duplicate key value violates unique constraint")),
    case("insert-missing-parent", NEW_PRODUCT,
         **errors("FOREIGN KEY constraint failed", "violates foreign key constraint")),
    # update
    case("update-preview", OFFICE_PRICES, **both([("OFF-001", "450"), ("OFF-002", "790"), ("OFF-003", "2490")])),
    case("update-where", OFFICE_PRICES, (OFFICE_RAISE,),
         **both([("OFF-001", "500"), ("OFF-002", "840"), ("OFF-003", "2540")])),
    case("sqlite-changes", "SELECT changes() AS changed_rows", (OFFICE_RAISE,), sqlite=[("3",)], postgresql=None),
    case("update-without-where", "SELECT COUNT(*) AS active_products FROM products WHERE active = 1",
         ("UPDATE products SET active = 0",), **both([("0",)])),
    case("update-with-subquery", "SELECT order_id, status FROM orders WHERE status = 'pending' ORDER BY order_id",
         ("UPDATE orders SET status = 'shipped' WHERE status = 'pending'"
          " AND customer_id IN (SELECT customer_id FROM customers WHERE name = 'Ana Example')",),
         **both([("6", "pending")])),
    case("update-check", "UPDATE orders SET status = 'lost' WHERE order_id = 3",
         **errors("CHECK constraint failed", "violates check constraint")),
    # delete
    case("delete-where", "SELECT reason, COUNT(*) AS movements FROM stock_movements GROUP BY reason ORDER BY reason",
         ("DELETE FROM stock_movements WHERE reason = 'adjustment'",), **both([("receipt", "12"), ("sale", "7")])),
    case("delete-referenced", "DELETE FROM customers WHERE customer_id = 1",
         **errors("FOREIGN KEY constraint failed", "violates foreign key constraint")),
    case("delete-children-first", "SELECT COUNT(*) AS orders FROM orders",
         ("DELETE FROM order_items WHERE order_id = 4", "DELETE FROM orders WHERE order_id = 4"), **both([("5",)])),
    case("delete-all-rows", "SELECT COUNT(*) AS staged FROM import_staging", (*STAGING, "DELETE FROM import_staging"),
         **both([("0",)])),
    case("truncate", "TRUNCATE import_staging", STAGING,
         sqlite=Error('near "TRUNCATE": syntax error'), postgresql=[]),
    case("postgresql-truncate-referenced", "TRUNCATE customers",
         sqlite=None, postgresql=Error("cannot truncate a table referenced in a foreign key constraint")),
    # upsert
    case("upsert-new-key", ALL_LEVELS,
         (*STOCK_LEVELS, "INSERT INTO stock_levels (product_id, on_hand) VALUES (3, 10)" + ADD_STOCK),
         **both([("1", "40"), ("2", "15"), ("3", "10")])),
    case("upsert-existing-key", ALL_LEVELS,
         (*STOCK_LEVELS, "INSERT INTO stock_levels (product_id, on_hand) VALUES (1, 10)" + ADD_STOCK),
         **both([("1", "50"), ("2", "15")])),
    case("upsert-do-nothing", ALL_LEVELS,
         (*STOCK_LEVELS, "INSERT INTO stock_levels (product_id, on_hand) VALUES (2, 99)"
          " ON CONFLICT (product_id) DO NOTHING"),
         **both([("1", "40"), ("2", "15")])),
    case("upsert-with-where", ALL_LEVELS,
         (*STOCK_LEVELS, "INSERT INTO stock_levels (product_id, on_hand) VALUES (1, 30), (2, 25)"
          " ON CONFLICT (product_id) DO UPDATE SET on_hand = excluded.on_hand"
          " WHERE excluded.on_hand > stock_levels.on_hand"),
         **both([("1", "40"), ("2", "25")])),
    case("insert-conflict", "INSERT INTO stock_levels (product_id, on_hand) VALUES (1, 5)", STOCK_LEVELS,
         **errors("UNIQUE constraint failed: stock_levels.product_id",
                  "duplicate key value violates unique constraint")),
    case("upsert-same-key-twice", "INSERT INTO stock_levels (product_id, on_hand) VALUES (1, 5), (1, 5)" + ADD_STOCK,
         STOCK_LEVELS, sqlite=[], postgresql=Error("cannot affect row a second time")),
    case("sqlite-upsert-same-key-result", ALL_LEVELS,
         (*STOCK_LEVELS, "INSERT INTO stock_levels (product_id, on_hand) VALUES (1, 5), (1, 5)" + ADD_STOCK),
         sqlite=[("1", "50"), ("2", "15")], postgresql=None),
    # returning
    case("insert-returning",
         "INSERT INTO products (product_id, sku, name, category_id, supplier_id, unit_price_cents)"
         " VALUES (13, 'CAB-004', 'USB-C cable 3 m', 1, 2, 1990) RETURNING product_id, sku, active",
         **both([("13", "CAB-004", "1")])),
    case("update-returning",
         "UPDATE products SET unit_price_cents = unit_price_cents + 50 WHERE sku = 'OFF-001'"
         " RETURNING sku, unit_price_cents",
         **both([("OFF-001", "500")])),
    case("delete-returning",
         "DELETE FROM stock_movements WHERE movement_id = 20 RETURNING movement_id, product_id, quantity",
         **both([("20", "6", "8")])),
    case("upsert-returning",
         "INSERT INTO stock_levels (product_id, on_hand) VALUES (1, 10)" + ADD_STOCK + " RETURNING product_id, on_hand",
         STOCK_LEVELS, **both([("1", "50")])),
    case("returning-in-cte",
         "WITH removed AS (DELETE FROM stock_movements WHERE reason = 'adjustment' RETURNING product_id)"
         " SELECT COUNT(*) AS removed_rows FROM removed",
         sqlite=Error("syntax error"), postgresql=[("1",)]),
    # transactions
    case("transfer-inside-transaction", STOCK_BY_WAREHOUSE, (MOVE_OUT, MOVE_IN), **both(AFTER_TRANSFER)),
    case("stock-before-transfer", STOCK_BY_WAREHOUSE, **both(BEFORE_TRANSFER)),
    case("transfer-bad-warehouse", BAD_MOVE_IN, (MOVE_OUT,),
         **errors("FOREIGN KEY constraint failed", "violates foreign key constraint")),
    # savepoints
    case("rollback-to-savepoint", COUNTS,
         (LIGHTING, "SAVEPOINT before_products", NEW_PRODUCT, "ROLLBACK TO SAVEPOINT before_products"),
         **both([("5", "12")])),
    case("release-savepoint", COUNTS,
         (LIGHTING, "SAVEPOINT before_products", NEW_PRODUCT, "RELEASE SAVEPOINT before_products"),
         **both([("5", "13")])),
    case("missing-savepoint", "ROLLBACK TO SAVEPOINT never_created",
         **errors("no such savepoint: never_created", 'savepoint "never_created" does not exist')),
    # isolation-levels
    case("postgresql-default-isolation", "SELECT current_setting('transaction_isolation') AS isolation",
         sqlite=None, postgresql=[("read committed",)]),
    case("sqlite-read-uncommitted", "PRAGMA read_uncommitted", sqlite=[("0",)], postgresql=None),
    # locking-concurrency
    case("postgresql-for-update", "SELECT sku, unit_price_cents FROM products WHERE sku = 'CAB-001' FOR UPDATE",
         sqlite=Error("syntax error"), postgresql=[("CAB-001", "1290")]),
    case("postgresql-skip-locked",
         "SELECT order_id FROM orders WHERE status = 'pending' ORDER BY order_id LIMIT 1 FOR UPDATE SKIP LOCKED",
         sqlite=None, postgresql=[("3",)]),
    case("postgresql-nowait", "SELECT order_id FROM orders WHERE order_id = 6 FOR UPDATE NOWAIT",
         sqlite=None, postgresql=[("6",)]),
)

# Session checks: (connection, statement, expectation). Expectation None means
# the statement must succeed; a list means its rows; Error means a failure.
SQLITE_SESSIONS = (
    ("sqlite-rollback-undoes-transfer", (
        ("a", "BEGIN", None), ("a", MOVE_OUT, None), ("a", MOVE_IN, None), ("a", STOCK_BY_WAREHOUSE, AFTER_TRANSFER),
        ("a", "ROLLBACK", None),
        ("a", STOCK_BY_WAREHOUSE, BEFORE_TRANSFER))),
    ("sqlite-error-keeps-transaction-open", (
        ("a", "BEGIN", None), ("a", MOVE_OUT, None), ("a", BAD_MOVE_IN, Error("FOREIGN KEY constraint failed")),
        ("a", STOCK_BY_WAREHOUSE, MOVED_OUT_ONLY), ("a", "ROLLBACK", None))),
    ("sqlite-savepoint-recovery", (
        ("a", "BEGIN", None), ("a", MOVE_OUT, None), ("a", "SAVEPOINT before_move_in", None),
        ("a", BAD_MOVE_IN, Error("FOREIGN KEY constraint failed")),
        ("a", "ROLLBACK TO SAVEPOINT before_move_in", None), ("a", MOVE_IN, None),
        ("a", STOCK_BY_WAREHOUSE, AFTER_TRANSFER), ("a", "ROLLBACK", None))),
    ("sqlite-one-writer", (
        ("a", "BEGIN IMMEDIATE", None), ("b", "BEGIN IMMEDIATE", Error("database is locked")),
        ("b", CABLE_PRICE, [("1290",)]), ("a", "ROLLBACK", None))),
    ("sqlite-wal-snapshot", (
        ("a", "PRAGMA journal_mode = WAL", [("wal",)]), ("a", "BEGIN", None), ("a", CABLE_RAISE, None),
        ("b", CABLE_PRICE, [("1290",)]), ("a", "COMMIT", None), ("b", CABLE_PRICE, [("1390",)]))),
)

# PostgreSQL session scripts run after the dataset prelude with ON_ERROR_STOP
# off. SAVEPOINT session_start stands in for the lesson's BEGIN, because the
# prelude already opened the transaction that holds the temporary dataset.
POSTGRESQL_SESSIONS = (
    ("postgresql-error-aborts-transaction",
     ("SAVEPOINT session_start", MOVE_OUT, BAD_MOVE_IN, STOCK_BY_WAREHOUSE, "ROLLBACK TO SAVEPOINT session_start",
      STOCK_BY_WAREHOUSE),
     BEFORE_TRANSFER, ("violates foreign key constraint", "current transaction is aborted")),
    ("postgresql-savepoint-recovery",
     ("SAVEPOINT session_start", MOVE_OUT, "SAVEPOINT before_move_in", BAD_MOVE_IN,
      "ROLLBACK TO SAVEPOINT before_move_in", MOVE_IN, STOCK_BY_WAREHOUSE),
     AFTER_TRANSFER, ("violates foreign key constraint",)),
)
# Bare session scripts run without the dataset prelude, exactly as a lesson
# publishes them, for statements whose behaviour depends on an open transaction.
POSTGRESQL_BARE_SESSIONS = (
    ("postgresql-missing-savepoint-in-transaction",
     ("BEGIN", "ROLLBACK TO SAVEPOINT never_created", "ROLLBACK"),
     [], ('savepoint "never_created" does not exist',)),
)
POSTGRESQL_ISOLATION = (
    ("BEGIN ISOLATION LEVEL REPEATABLE READ", "repeatable read"),
    ("BEGIN ISOLATION LEVEL SERIALIZABLE", "serializable"),
)
ISOLATION_QUERY = "SELECT current_setting('transaction_isolation') AS isolation"


def sqlite_session(name, steps):
    with tempfile.TemporaryDirectory() as folder:
        path = str(Path(folder) / "practice.db")
        setup = sqlite3.connect(path)
        for script in dataset_sql():
            setup.executescript(script)
        setup.close()
        connections = {}
        try:
            for label, statement, expected in steps:
                if label not in connections:
                    connections[label] = sqlite3.connect(path, isolation_level=None, timeout=0)
                    connections[label].execute("PRAGMA foreign_keys = ON")
                try:
                    rows = text_rows(connections[label].execute(statement).fetchall())
                except sqlite3.Error as exc:
                    if isinstance(expected, Error) and expected.text in str(exc):
                        continue
                    raise RuntimeError(f"SQLite {name}: unexpected error {exc} at {statement!r}") from exc
                if isinstance(expected, Error) or (expected is not None and rows != expected):
                    raise RuntimeError(f"SQLite {name}: unexpected result {rows!r} at {statement!r}")
        finally:
            for connection in connections.values():
                connection.close()
    return f"{len(steps)} step(s)"


def run_sqlite_sessions(prefix):
    for name, steps in SQLITE_SESSIONS:
        print(f"{prefix} SQLite {name}: {sqlite_session(name, steps)}; PASS")


def session_rows(output):
    return [tuple(line.split(SEPARATOR)) for line in output.splitlines() if line]


def run_postgres_sessions(prefix):
    located = shutil.which("psql")
    if located is None:
        raise RuntimeError("required client missing: psql")
    executable = str(Path(located).absolute())
    sessions = [(name, statements, rows, errors, True) for name, statements, rows, errors in POSTGRESQL_SESSIONS]
    sessions += [(name, statements, rows, errors, False) for name, statements, rows, errors in POSTGRESQL_BARE_SESSIONS]
    for name, statements, expected_rows, expected_errors, with_dataset in sessions:
        if with_dataset:
            script = postgres_prelude() + ["\\set ON_ERROR_STOP off"] + [s + ";" for s in statements] + ["ROLLBACK;"]
        else:
            script = ["\\set ON_ERROR_STOP off"] + [s + ";" for s in statements]
        result = psql(executable, "\n".join(script) + "\n")
        rows = session_rows(result.stdout)
        position = 0
        for text in expected_errors:
            found = result.stderr.find(text, position)
            if found < 0:
                raise RuntimeError(f"PostgreSQL {name}: missing error {text!r}: {result.stderr.strip()!r}")
            position = found
        if rows != expected_rows or result.stderr.count("ERROR:") != len(expected_errors):
            raise RuntimeError(f"PostgreSQL {name}: unexpected session {rows!r} {result.stderr.strip()!r}")
        print(f"{prefix} PostgreSQL {name}: {len(statements)} step(s); PASS")
    for begin, level in POSTGRESQL_ISOLATION:
        script = ["\\set ON_ERROR_STOP on", begin + ";", ISOLATION_QUERY + ";", "ROLLBACK;"]
        result = psql(executable, "\n".join(script) + "\n")
        if result.returncode != 0 or result.stderr.strip() or session_rows(result.stdout) != [(level,)]:
            raise RuntimeError(f"PostgreSQL {begin}: unexpected {result.stdout!r} {result.stderr.strip()!r}")
        print(f"{prefix} PostgreSQL isolation {level}: PASS")


def run(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    print("M07 OS: " + platform.platform())
    print("M07 SQLite: " + sqlite3.sqlite_version)
    run_sqlite(CASES, "M07")
    run_sqlite_sessions("M07")
    if "--postgres" in argv:
        run_postgres(CASES, "M07")
        run_postgres_sessions("M07")
    print("Only fixed M07 statements tested; concurrent PostgreSQL sessions and client display remain unverified.")


if __name__ == "__main__":
    run()
