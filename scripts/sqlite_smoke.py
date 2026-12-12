"""Fixed, isolated SQLite bootstrap smoke test. Not a compatibility certification.

Runs a fixed statement set in an in-memory database through the Python
standard library. No learner content is executed and nothing touches disk.
"""
import platform
import sqlite3
import sys

MINIMUM = (3, 35, 0)
STATEMENTS = (
    "CREATE TABLE product (id INTEGER PRIMARY KEY, sku TEXT NOT NULL UNIQUE,"
    " stock INTEGER NOT NULL CHECK (stock >= 0))",
    "INSERT INTO product (sku, stock) VALUES ('A-1', 5), ('B-2', 3)",
    "INSERT INTO product (sku, stock) VALUES ('A-1', 2)"
    " ON CONFLICT (sku) DO UPDATE SET stock = stock + excluded.stock",
)
QUERY = ("WITH ranked AS (SELECT sku, stock, RANK() OVER (ORDER BY stock DESC) AS position"
         " FROM product) SELECT sku, stock, position FROM ranked ORDER BY sku")
RETURNING = "UPDATE product SET stock = stock - 1 WHERE sku = 'B-2' RETURNING stock"
EXPECTED = [("A-1", 7, 1), ("B-2", 3, 2)]


def parse_version(text):
    parts = text.split(".")
    if len(parts) < 2 or not all(part.isdigit() for part in parts):
        raise RuntimeError("invalid SQLite version evidence: " + repr(text))
    numbers = [int(part) for part in parts[:3]]
    return tuple(numbers + [0] * (3 - len(numbers)))


def check(connection):
    """Run the fixed statements; return the verified result rows."""
    with connection:
        for statement in STATEMENTS:
            connection.execute(statement)
    rows = connection.execute(QUERY).fetchall()
    if rows != EXPECTED:
        raise RuntimeError("unexpected SQLite result: " + repr(rows))
    returned = connection.execute(RETURNING).fetchall()
    connection.rollback()
    if returned != [(2,)]:
        raise RuntimeError("unexpected RETURNING result: " + repr(returned))
    # The constraint must reject invalid stock without changing data.
    try:
        with connection:
            connection.execute("UPDATE product SET stock = -1 WHERE sku = 'A-1'")
    except sqlite3.IntegrityError:
        pass
    else:
        raise RuntimeError("CHECK constraint did not reject negative stock")
    if connection.execute(QUERY).fetchall() != EXPECTED:
        raise RuntimeError("rejected update changed data")
    return rows


def run(version_text=None):
    version_text = sqlite3.sqlite_version if version_text is None else version_text
    version = parse_version(version_text)
    print("OS: " + platform.platform())
    print("Python: " + sys.version.split()[0])
    print("SQLite: version=" + version_text)
    if version < MINIMUM:
        raise RuntimeError("SQLite " + version_text + " is older than the 3.35.0 minimum")
    connection = sqlite3.connect(":memory:")
    try:
        rows = check(connection)
    finally:
        connection.close()
    print("SQLite: fixed statements passed (" + str(len(rows)) + " rows verified)")
    print("Smoke scope only; no full engine or learner environment compatibility claim.")


if __name__ == "__main__":
    run()
