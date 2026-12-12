"""Fixed M00 examples and inventory dataset smoke test. Not a compatibility certification.

Loads dataset/inventory/schema.sql and seed.sql twice (recreation must be
idempotent) and runs the fixed SQL examples published in M00, comparing exact
results. SQLite runs in memory through the Python standard library. With
--postgres, the same statements run through psql inside one transaction in the
session's temporary schema and are rolled back. Lesson Markdown is never
executed; only the statements below are.
"""
import platform
import shutil
import sqlite3
import subprocess
import sys
from pathlib import Path

from scripts import postgres_smoke

ROOT = Path(__file__).resolve().parent.parent
DATASET = ROOT / "dataset" / "inventory"
TABLES = ("categories", "suppliers", "warehouses", "products",
          "customers", "orders", "order_items", "stock_movements")
COUNTS_SQL = ("SELECT table_name, row_count FROM ("
              + " UNION ALL ".join(f"SELECT '{t}' AS table_name, COUNT(*) AS row_count FROM {t}"
                                   for t in TABLES)
              + ") AS counts ORDER BY table_name")
# (name, statement, expected rows). Values are compared as text.
CASES = (
    ("greeting", "SELECT 'hello, SQL' AS greeting", [("hello, SQL",)]),
    ("arithmetic", "SELECT 1 + 1 AS two", [("2",)]),
    ("table-counts", COUNTS_SQL, [
        ("categories", "4"), ("customers", "5"), ("order_items", "12"), ("orders", "6"),
        ("products", "12"), ("stock_movements", "20"), ("suppliers", "3"), ("warehouses", "2")]),
    ("first-products",
     "SELECT sku, name, unit_price_cents FROM products ORDER BY sku LIMIT 3", [
         ("CAB-001", "USB-C cable 1 m", "1290"), ("CAB-002", "USB-C cable 2 m", "1690"),
         ("CAB-003", "HDMI cable 2 m", "2190")]),
    ("active-products", "SELECT COUNT(*) AS active_products FROM products WHERE active = 1",
     [("11",)]),
    ("category-names", "SELECT name FROM categories ORDER BY name", [
        ("Cables",), ("Hand Tools",), ("Office Supplies",), ("Storage",)]),
)


def dataset_sql():
    return tuple((DATASET / name).read_text(encoding="utf-8") for name in ("schema.sql", "seed.sql"))


def as_text(rows):
    return [tuple(str(value) for value in row) for row in rows]


def run_sqlite():
    connection = sqlite3.connect(":memory:")
    try:
        connection.execute("PRAGMA foreign_keys = ON")
        for _ in range(2):
            for script in dataset_sql():
                connection.executescript(script)
        if connection.execute("PRAGMA foreign_key_check").fetchall():
            raise RuntimeError("SQLite dataset foreign key violation")
        for name, statement, expected in CASES:
            rows = as_text(connection.execute(statement).fetchall())
            if rows != expected:
                raise RuntimeError(f"SQLite {name}: unexpected result {rows!r}")
            print(f"M00 SQLite {name}: {len(rows)} row(s); PASS")
    finally:
        connection.close()


def postgres_script():
    schema, seed = dataset_sql()
    parts = ["\\set ON_ERROR_STOP on", "SET client_min_messages TO warning;", "BEGIN;",
             "SET LOCAL search_path TO pg_temp;", schema, seed, schema, seed]
    for name, statement, _ in CASES:
        parts.append(f"SELECT 'case:{name}';")
        parts.append(statement + ";")
    parts.append("ROLLBACK;")
    return "\n".join(parts) + "\n"


def parse_postgres(output):
    results = {}
    current = None
    for line in output.splitlines():
        if line.startswith("case:"):
            current = line[5:]
            results[current] = []
        elif line.strip():
            if current is None:
                raise RuntimeError("unexpected psql output before first case: " + line)
            results[current].append(tuple(line.split("|")))
    return results


def run_postgres():
    located = shutil.which("psql")
    if located is None:
        raise RuntimeError("required client missing: psql")
    executable = str(Path(located).absolute())
    result = subprocess.run(postgres_smoke.command(executable), input=postgres_script(),
                            capture_output=True, text=True, timeout=60, check=True)
    if result.stderr.strip():
        raise RuntimeError("unexpected psql stderr: " + result.stderr.strip())
    results = parse_postgres(result.stdout)
    for name, _, expected in CASES:
        if results.get(name) != expected:
            raise RuntimeError(f"PostgreSQL {name}: unexpected result {results.get(name)!r}")
        print(f"M00 PostgreSQL {name}: {len(expected)} row(s); PASS")


def run(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    print("M00 OS: " + platform.platform())
    print("M00 SQLite: " + sqlite3.sqlite_version)
    run_sqlite()
    if "--postgres" in argv:
        run_postgres()
    print("Only fixed M00 statements tested; sqlite3 shell dot-commands, psql meta-commands"
          " and graphical clients remain unverified.")


if __name__ == "__main__":
    run()
