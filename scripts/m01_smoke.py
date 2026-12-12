"""Fixed M01 examples on the inventory dataset. Not a compatibility certification.

Every statement here appears verbatim in an M01 lesson. SQLite runs in memory;
with --postgres, PostgreSQL runs through psql in rolled-back transactions in
the session's temporary schema. Lesson Markdown is never executed.
"""
import platform
import sqlite3
import sys

from scripts.sql_cases import Error, run_postgres, run_sqlite

ORPHAN = ("INSERT INTO products (product_id, sku, name, category_id, supplier_id, unit_price_cents)"
          " VALUES (13, 'BAD-001', 'Orphan product', 99, 1, 100)")
PG_TABLE = ("CREATE TEMP TABLE price_check ("
            "id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY, "
            "amount numeric(10, 2) NOT NULL, "
            "in_stock boolean NOT NULL, "
            "checked_at timestamptz NOT NULL)")
PG_INSERT = ("INSERT INTO price_check (amount, in_stock, checked_at)"
             " VALUES (12.9, true, '2026-01-05 10:00:00+00')")

CASES = (
    {"name": "row-by-key",
     "sql": "SELECT product_id, sku, name FROM products WHERE product_id = 4",
     "sqlite": [("4", "TOL-001", "Screwdriver set")],
     "postgresql": [("4", "TOL-001", "Screwdriver set")]},
    {"name": "unique-sku-lookup",
     "sql": "SELECT sku, name FROM products WHERE sku = 'OFF-003'",
     "sqlite": [("OFF-003", "A4 paper ream")],
     "postgresql": [("OFF-003", "A4 paper ream")]},
    {"name": "duplicate-primary-key",
     "sql": "INSERT INTO categories (category_id, name) VALUES (1, 'Duplicates')",
     "sqlite": Error("UNIQUE constraint failed: categories.category_id"),
     "postgresql": Error("duplicate key value violates unique constraint")},
    {"name": "products-in-category",
     "sql": "SELECT sku, category_id FROM products WHERE category_id = 4 ORDER BY sku",
     "sqlite": [("STO-001", "4"), ("STO-002", "4"), ("STO-003", "4")],
     "postgresql": [("STO-001", "4"), ("STO-002", "4"), ("STO-003", "4")]},
    {"name": "parent-category",
     "sql": "SELECT name FROM categories WHERE category_id = 4",
     "sqlite": [("Storage",)], "postgresql": [("Storage",)]},
    {"name": "orphan-foreign-key", "sql": ORPHAN,
     "sqlite": Error("FOREIGN KEY constraint failed"),
     "postgresql": Error("violates foreign key constraint")},
    {"name": "integer-cents-range",
     "sql": "SELECT sku, unit_price_cents FROM products"
            " WHERE unit_price_cents BETWEEN 1000 AND 1500 ORDER BY unit_price_cents",
     "sqlite": [("TOL-002", "1150"), ("CAB-001", "1290")],
     "postgresql": [("TOL-002", "1150"), ("CAB-001", "1290")]},
    {"name": "decimal-literal-sum",
     "sql": "SELECT 0.1 + 0.2 = 0.3 AS exact",
     "sqlite": [("0",)], "postgresql": [("t",)]},
    {"name": "date-filter",
     "sql": "SELECT order_id, ordered_on FROM orders WHERE ordered_on >= '2026-01-20' ORDER BY ordered_on",
     "sqlite": [("5", "2026-01-20"), ("6", "2026-01-28")],
     "postgresql": [("5", "2026-01-20"), ("6", "2026-01-28")]},
    {"name": "sqlite-affinity",
     "setup": ("CREATE TEMP TABLE loose_values (value INTEGER)",
               "INSERT INTO loose_values (value) VALUES ('12'), ('twelve')"),
     "sql": "SELECT value, typeof(value) FROM loose_values ORDER BY rowid",
     "sqlite": [("12", "integer"), ("twelve", "text")], "postgresql": None},
    {"name": "sqlite-strict",
     "setup": ("CREATE TEMP TABLE strict_values (value INTEGER) STRICT",),
     "sql": "INSERT INTO strict_values (value) VALUES ('twelve')",
     "sqlite": Error("cannot store TEXT value in INTEGER column"), "postgresql": None},
    {"name": "postgresql-types", "setup": (PG_TABLE, PG_INSERT),
     "sql": "SELECT id, amount, in_stock, checked_at AT TIME ZONE 'UTC' FROM price_check",
     "sqlite": None, "postgresql": [("1", "12.90", "t", "2026-01-05 10:00:00")]},
    {"name": "postgresql-rejects-text",
     "setup": ("CREATE TEMP TABLE typed_values (value integer)",),
     "sql": "INSERT INTO typed_values (value) VALUES ('twelve')",
     "sqlite": None, "postgresql": Error("invalid input syntax for type integer")},
    {"name": "null-comparison",
     "sql": "SELECT NULL = NULL AS equals_null, NULL IS NULL AS is_null",
     "sqlite": [("NULL", "1")], "postgresql": [("NULL", "t")]},
    {"name": "null-in-where",
     "sql": "SELECT COUNT(*) AS matches FROM products WHERE NULL = NULL",
     "sqlite": [("0",)], "postgresql": [("0",)]},
    {"name": "coalesce",
     "sql": "SELECT COALESCE(NULL, 'unknown') AS label",
     "sqlite": [("unknown",)], "postgresql": [("unknown",)]},
    {"name": "unquoted-identifiers",
     "sql": "SELECT SKU FROM PRODUCTS WHERE PRODUCT_ID = 1",
     "sqlite": [("CAB-001",)], "postgresql": [("CAB-001",)]},
    {"name": "quoted-uppercase-identifier",
     "sql": 'SELECT "SKU" FROM products WHERE product_id = 1',
     "sqlite": [("CAB-001",)], "postgresql": Error('column "SKU" does not exist')},
    {"name": "quoted-alias",
     "sql": 'SELECT sku AS "Product Code" FROM products WHERE product_id = 1',
     "sqlite": [("CAB-001",)], "postgresql": [("CAB-001",)]},
)


def run(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    print("M01 OS: " + platform.platform())
    print("M01 SQLite: " + sqlite3.sqlite_version)
    run_sqlite(CASES, "M01")
    if "--postgres" in argv:
        run_postgres(CASES, "M01")
    print("Only fixed M01 statements tested; client display formatting remains unverified.")


if __name__ == "__main__":
    run()
