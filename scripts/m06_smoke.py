"""Fixed M06 examples on the inventory dataset. Not a compatibility certification.

Every statement here appears verbatim in an M06 lesson. Every object a lesson
creates is a temporary table or view, dropped first so the setup can be rerun.
SQLite runs in memory with foreign keys enabled; with --postgres, PostgreSQL
runs through psql in rolled-back transactions in the session's temporary
schema. Lesson Markdown is never executed.
"""
import platform
import sqlite3
import sys

from scripts.sql_cases import Error, run_postgres, run_sqlite

STRICT_TABLES = sqlite3.sqlite_version_info >= (3, 37, 0)

DRAFTS = (
    "DROP TABLE IF EXISTS draft_products",
    "CREATE TEMP TABLE draft_products (draft_id INTEGER PRIMARY KEY, sku TEXT NOT NULL, name TEXT NOT NULL,"
    " unit_price_cents INTEGER NOT NULL, status TEXT NOT NULL DEFAULT 'draft')",
)
FIRST_DRAFT = "INSERT INTO draft_products (draft_id, sku, name, unit_price_cents) VALUES (1, 'NEW-001', 'Desk Lamp', 2590)"
LOOSE_INSERT = ("INSERT INTO draft_products (draft_id, sku, name, unit_price_cents)"
                " VALUES (2, 'NEW-002', 'Shelf Label', 'cheap')")
NOTES = (
    "DROP TABLE IF EXISTS draft_notes",
    "CREATE TEMP TABLE draft_notes (note_id INTEGER PRIMARY KEY, note TEXT DEFAULT 'none')",
    "INSERT INTO draft_notes (note_id) VALUES (1)",
    "INSERT INTO draft_notes (note_id, note) VALUES (2, NULL)",
)
SKUS = (
    "DROP TABLE IF EXISTS draft_skus",
    "CREATE TEMP TABLE draft_skus (draft_id INTEGER PRIMARY KEY, sku TEXT NOT NULL UNIQUE, barcode TEXT UNIQUE,"
    " quantity INTEGER CONSTRAINT positive_quantity CHECK (quantity > 0))",
)
WINDOWS = (
    "DROP TABLE IF EXISTS price_windows",
    "CREATE TEMP TABLE price_windows (window_id INTEGER PRIMARY KEY, starts_on DATE NOT NULL, ends_on DATE NOT NULL,"
    " CONSTRAINT ordered_dates CHECK (starts_on <= ends_on))",
)
DRAFT_ORDERS = (
    "DROP TABLE IF EXISTS draft_payments",
    "DROP TABLE IF EXISTS draft_lines",
    "DROP TABLE IF EXISTS draft_orders",
    "CREATE TEMP TABLE draft_orders (draft_order_id INTEGER PRIMARY KEY, customer_name TEXT NOT NULL)",
    "CREATE TEMP TABLE draft_lines (draft_order_id INTEGER NOT NULL REFERENCES draft_orders (draft_order_id)"
    " ON DELETE CASCADE, line_no INTEGER NOT NULL, sku TEXT NOT NULL, PRIMARY KEY (draft_order_id, line_no))",
    "INSERT INTO draft_orders (draft_order_id, customer_name) VALUES (1, 'Ana Example'), (2, 'Bruno Sample')",
    "INSERT INTO draft_lines (draft_order_id, line_no, sku) VALUES (1, 1, 'CAB-001'), (1, 2, 'OFF-002'),"
    " (2, 1, 'STO-001')",
)
PAYMENTS = (
    "CREATE TEMP TABLE draft_payments (payment_id INTEGER PRIMARY KEY, draft_order_id INTEGER NOT NULL"
    " REFERENCES draft_orders (draft_order_id), amount_cents INTEGER NOT NULL)",
    "INSERT INTO draft_payments (payment_id, draft_order_id, amount_cents) VALUES (1, 2, 5000)",
)
REBUILD = (
    "DROP TABLE IF EXISTS draft_products_new",
    "CREATE TEMP TABLE draft_products_new (draft_id INTEGER PRIMARY KEY, sku TEXT NOT NULL, name TEXT NOT NULL,"
    " unit_price_cents INTEGER NOT NULL CHECK (unit_price_cents > 0), status TEXT NOT NULL DEFAULT 'draft')",
    "INSERT INTO draft_products_new (draft_id, sku, name, unit_price_cents, status)"
    " SELECT draft_id, sku, name, unit_price_cents, status FROM draft_products",
    "DROP TABLE draft_products",
    "ALTER TABLE draft_products_new RENAME TO draft_products",
)
PRICE_VIEW = (
    "DROP VIEW IF EXISTS draft_prices",
    *DRAFTS,
    FIRST_DRAFT,
    "CREATE TEMP VIEW draft_prices AS SELECT sku, unit_price_cents FROM draft_products",
)
ORDER_VIEW = (
    "DROP VIEW IF EXISTS order_totals",
    "CREATE TEMP VIEW order_totals AS SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents"
    " FROM order_items GROUP BY order_id",
)
STORAGE_VIEW = (
    "DROP VIEW IF EXISTS storage_products",
    "CREATE TEMP VIEW storage_products AS SELECT product_id, sku, unit_price_cents FROM products"
    " WHERE category_id = 4",
)
LINES = (
    "DROP TABLE IF EXISTS draft_order_lines",
    "CREATE TEMP TABLE draft_order_lines (line_id INTEGER PRIMARY KEY, quantity INTEGER NOT NULL,"
    " unit_price_cents INTEGER NOT NULL,"
    " line_total_cents INTEGER GENERATED ALWAYS AS (quantity * unit_price_cents) STORED)",
    "INSERT INTO draft_order_lines (line_id, quantity, unit_price_cents) VALUES (1, 3, 450), (2, 2, 1290)",
)
LABELS = (
    "DROP TABLE IF EXISTS draft_labels",
    "CREATE TEMP TABLE draft_labels (sku TEXT NOT NULL, label TEXT GENERATED ALWAYS AS (lower(sku)) VIRTUAL)",
    "INSERT INTO draft_labels (sku) VALUES ('NEW-001')",
)
MIGRATION_1 = (
    "DROP TABLE IF EXISTS schema_migrations",
    "DROP TABLE IF EXISTS supplier_notes",
    "CREATE TEMP TABLE schema_migrations (version INTEGER PRIMARY KEY, description TEXT NOT NULL)",
    "CREATE TEMP TABLE supplier_notes (note_id INTEGER PRIMARY KEY, supplier_id INTEGER NOT NULL, note TEXT NOT NULL)",
    "INSERT INTO schema_migrations (version, description) VALUES (1, 'create supplier_notes')",
)
MIGRATION_2_RECORD = "INSERT INTO schema_migrations (version, description) VALUES (2, 'add supplier_notes.reviewed')"
MIGRATION_2_UP = (
    "ALTER TABLE supplier_notes ADD COLUMN reviewed INTEGER NOT NULL DEFAULT 0",
    MIGRATION_2_RECORD,
)
MIGRATION_2_DOWN = (
    "ALTER TABLE supplier_notes DROP COLUMN reviewed",
    "DELETE FROM schema_migrations WHERE version = 2",
)
SQLITE_COLUMNS = "SELECT name FROM pragma_table_info('supplier_notes', 'temp') ORDER BY cid"
POSTGRESQL_COLUMNS = ("SELECT column_name FROM information_schema.columns WHERE table_name = 'supplier_notes'"
                      " ORDER BY ordinal_position")
NOTE_COLUMNS = [("note_id",), ("supplier_id",), ("note",)]
DRAFT_ORDER_LINES = [("1", "1", "CAB-001"), ("1", "2", "OFF-002"), ("2", "1", "STO-001")]


def both(rows):
    return {"sqlite": rows, "postgresql": rows}


def errors(sqlite, postgresql):
    return {"sqlite": Error(sqlite), "postgresql": Error(postgresql)}


def case(name, sql, setup=(), **expected):
    return {"name": name, "sql": sql, "setup": setup, **expected}


CASES = (
    # create-table
    case("create-and-insert", "SELECT draft_id, sku, name, unit_price_cents, status FROM draft_products",
         (*DRAFTS, FIRST_DRAFT), **both([("1", "NEW-001", "Desk Lamp", "2590", "draft")])),
    case("create-table-as",
         "SELECT sku, unit_price_cents FROM storage_snapshot ORDER BY sku",
         ("DROP TABLE IF EXISTS storage_snapshot",
          "CREATE TEMP TABLE storage_snapshot AS SELECT sku, unit_price_cents FROM products WHERE category_id = 4"),
         **both([("STO-001", "1990"), ("STO-002", "690"), ("STO-003", "540")])),
    case("loose-type-insert", LOOSE_INSERT, DRAFTS,
         sqlite=[], postgresql=Error("invalid input syntax for type integer")),
    case("sqlite-typeof", "SELECT unit_price_cents, typeof(unit_price_cents) FROM draft_products",
         (*DRAFTS, LOOSE_INSERT), sqlite=[("cheap", "text")], postgresql=None),
    case("sqlite-strict-table", "INSERT INTO strict_drafts (draft_id, unit_price_cents) VALUES (1, 'cheap')",
         ("DROP TABLE IF EXISTS strict_drafts",
          "CREATE TEMP TABLE strict_drafts (draft_id INTEGER PRIMARY KEY, unit_price_cents INTEGER NOT NULL) STRICT"),
         sqlite=Error("cannot store TEXT value in INTEGER column") if STRICT_TABLES else None, postgresql=None),
    case("sqlite-integer-primary-key", "SELECT draft_id, sku FROM draft_products",
         (*DRAFTS, "INSERT INTO draft_products (sku, name, unit_price_cents) VALUES ('NEW-003', 'Cable Clip', 120)"),
         sqlite=[("1", "NEW-003")], postgresql=None),
    case("postgresql-identity", "SELECT tag_id, label FROM draft_tags ORDER BY tag_id",
         ("DROP TABLE IF EXISTS draft_tags",
          "CREATE TEMP TABLE draft_tags (tag_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY, label TEXT NOT NULL)",
          "INSERT INTO draft_tags (label) VALUES ('seasonal'), ('fragile')"),
         sqlite=None, postgresql=[("1", "seasonal"), ("2", "fragile")]),
    # not-null-default
    case("not-null-violation",
         "INSERT INTO draft_products (draft_id, sku, unit_price_cents) VALUES (4, 'NEW-004', 990)", DRAFTS,
         **errors("NOT NULL constraint failed: draft_products.name", 'null value in column "name"')),
    case("explicit-null-not-default",
         "INSERT INTO draft_products (draft_id, sku, name, unit_price_cents, status)"
         " VALUES (5, 'NEW-005', 'Tape Dispenser', 1490, NULL)", DRAFTS,
         **errors("NOT NULL constraint failed: draft_products.status", 'null value in column "status"')),
    case("default-keyword",
         "INSERT INTO draft_products (draft_id, sku, name, unit_price_cents, status)"
         " VALUES (5, 'NEW-005', 'Tape Dispenser', 1490, DEFAULT)", DRAFTS,
         sqlite=Error('near "DEFAULT": syntax error'), postgresql=[]),
    case("nullable-default", "SELECT note_id, note FROM draft_notes ORDER BY note_id", NOTES,
         **both([("1", "none"), ("2", "NULL")])),
    # unique-and-check
    case("unique-violation", "INSERT INTO draft_skus (draft_id, sku, quantity) VALUES (2, 'NEW-001', 3)",
         (*SKUS, "INSERT INTO draft_skus (draft_id, sku, quantity) VALUES (1, 'NEW-001', 5)"),
         **errors("UNIQUE constraint failed: draft_skus.sku", "duplicate key value violates unique constraint")),
    case("unique-allows-nulls", "SELECT COUNT(*) AS without_barcode FROM draft_skus WHERE barcode IS NULL",
         (*SKUS, "INSERT INTO draft_skus (draft_id, sku, barcode) VALUES (1, 'NEW-001', NULL), (2, 'NEW-002', NULL)"),
         **both([("2",)])),
    case("postgresql-nulls-not-distinct", "INSERT INTO draft_barcodes (barcode) VALUES (NULL)",
         ("DROP TABLE IF EXISTS draft_barcodes",
          "CREATE TEMP TABLE draft_barcodes (barcode TEXT UNIQUE NULLS NOT DISTINCT)",
          "INSERT INTO draft_barcodes (barcode) VALUES (NULL)"),
         sqlite=None, postgresql=Error("duplicate key value violates unique constraint")),
    case("check-violation", "INSERT INTO draft_skus (draft_id, sku, quantity) VALUES (1, 'NEW-001', 0)", SKUS,
         **errors("CHECK constraint failed: positive_quantity", 'violates check constraint "positive_quantity"')),
    case("check-passes-null", "SELECT draft_id, quantity FROM draft_skus",
         (*SKUS, "INSERT INTO draft_skus (draft_id, sku, quantity) VALUES (1, 'NEW-001', NULL)"),
         **both([("1", "NULL")])),
    case("table-check", "INSERT INTO price_windows (window_id, starts_on, ends_on) VALUES (1, '2026-02-10', '2026-02-01')",
         WINDOWS, **errors("CHECK constraint failed: ordered_dates", 'violates check constraint "ordered_dates"')),
    # key-constraints
    case("sqlite-foreign-keys-pragma", "PRAGMA foreign_keys", sqlite=[("1",)], postgresql=None),
    case("composite-key-duplicate",
         "INSERT INTO draft_lines (draft_order_id, line_no, sku) VALUES (1, 2, 'TOL-001')", DRAFT_ORDERS,
         **errors("UNIQUE constraint failed: draft_lines.draft_order_id, draft_lines.line_no",
                  "duplicate key value violates unique constraint")),
    case("foreign-key-missing-parent",
         "INSERT INTO draft_lines (draft_order_id, line_no, sku) VALUES (3, 1, 'CAB-002')", DRAFT_ORDERS,
         **errors("FOREIGN KEY constraint failed", "violates foreign key constraint")),
    case("on-delete-cascade",
         "SELECT draft_order_id, line_no, sku FROM draft_lines ORDER BY draft_order_id, line_no",
         (*DRAFT_ORDERS, "DELETE FROM draft_orders WHERE draft_order_id = 1"),
         **both([("2", "1", "STO-001")])),
    case("on-delete-no-action", "DELETE FROM draft_orders WHERE draft_order_id = 2", (*DRAFT_ORDERS, *PAYMENTS),
         **errors("FOREIGN KEY constraint failed", "violates foreign key constraint")),
    # alter-table
    case("add-column", "SELECT sku, weight_grams FROM draft_products",
         (*DRAFTS, FIRST_DRAFT, "ALTER TABLE draft_products ADD COLUMN weight_grams INTEGER"),
         **both([("NEW-001", "NULL")])),
    case("add-not-null-column", "ALTER TABLE draft_products ADD COLUMN color TEXT NOT NULL", (*DRAFTS, FIRST_DRAFT),
         **errors("Cannot add a NOT NULL column with default value NULL",
                  'column "color" of relation "draft_products" contains null values')),
    case("add-column-with-default", "SELECT sku, color FROM draft_products",
         (*DRAFTS, FIRST_DRAFT, "ALTER TABLE draft_products ADD COLUMN color TEXT NOT NULL DEFAULT 'unspecified'"),
         **both([("NEW-001", "unspecified")])),
    case("rename-column", "SELECT sku, product_name FROM draft_products",
         (*DRAFTS, FIRST_DRAFT, "ALTER TABLE draft_products RENAME COLUMN name TO product_name"),
         **both([("NEW-001", "Desk Lamp")])),
    case("drop-column", "SELECT * FROM draft_products",
         (*DRAFTS, FIRST_DRAFT, "ALTER TABLE draft_products DROP COLUMN status"),
         **both([("1", "NEW-001", "Desk Lamp", "2590")])),
    case("alter-column-type", "ALTER TABLE draft_products ALTER COLUMN unit_price_cents TYPE BIGINT", DRAFTS,
         sqlite=Error("syntax error"), postgresql=[]),
    case("postgresql-add-constraint",
         "ALTER TABLE draft_products ADD CONSTRAINT positive_price CHECK (unit_price_cents > 0)",
         DRAFTS, sqlite=None, postgresql=[]),
    case("rebuild-table", "SELECT draft_id, sku, status FROM draft_products", (*DRAFTS, FIRST_DRAFT, *REBUILD),
         **both([("1", "NEW-001", "draft")])),
    # dropping-safely
    case("drop-if-exists", "DROP TABLE IF EXISTS ghost_table", **both([])),
    case("drop-missing", "DROP TABLE ghost_table",
         **errors("no such table: ghost_table", 'table "ghost_table" does not exist')),
    case("drop-with-dependent-view", "DROP TABLE draft_products", PRICE_VIEW,
         sqlite=[], postgresql=Error("because other objects depend on it")),
    case("sqlite-broken-view", "SELECT sku FROM draft_prices", (*PRICE_VIEW, "DROP TABLE draft_products"),
         sqlite=Error("no such table"), postgresql=None),
    case("sqlite-drop-broken-view", "DROP VIEW IF EXISTS draft_prices",
         (*PRICE_VIEW, "DROP TABLE draft_products"), sqlite=[], postgresql=None),
    case("postgresql-drop-cascade", "SELECT COUNT(*) AS remaining_views FROM pg_views WHERE viewname = 'draft_prices'",
         (*PRICE_VIEW, "DROP TABLE draft_products CASCADE"), sqlite=None, postgresql=[("0",)]),
    case("drop-referenced-parent", "DROP TABLE draft_orders", (*DRAFT_ORDERS, *PAYMENTS),
         **errors("FOREIGN KEY constraint failed", "because other objects depend on it")),
    # views
    case("view-select", "SELECT order_id, total_cents FROM order_totals WHERE total_cents > 6000 ORDER BY order_id",
         ORDER_VIEW, **both([("2", "8470"), ("4", "7960"), ("5", "6860")])),
    case("view-join",
         "SELECT o.status, SUM(t.total_cents) AS revenue_cents FROM orders AS o"
         " JOIN order_totals AS t ON t.order_id = o.order_id GROUP BY o.status ORDER BY o.status",
         ORDER_VIEW, **both([("cancelled", "7960"), ("pending", "8740"), ("shipped", "20160")])),
    case("view-reflects-data", "SELECT COUNT(*) AS orders_with_items FROM order_totals",
         (*ORDER_VIEW, "DELETE FROM order_items WHERE order_id = 6"), **both([("5",)])),
    case("aggregate-view-insert", "INSERT INTO order_totals (order_id, total_cents) VALUES (7, 100)", ORDER_VIEW,
         **errors("cannot modify order_totals because it is a view", 'cannot insert into view "order_totals"')),
    case("simple-view-update",
         "UPDATE storage_products SET unit_price_cents = unit_price_cents + 10 WHERE sku = 'STO-001'", STORAGE_VIEW,
         sqlite=Error("cannot modify storage_products because it is a view"), postgresql=[]),
    # generated-columns
    case("generated-select", "SELECT line_id, quantity, unit_price_cents, line_total_cents FROM draft_order_lines"
         " ORDER BY line_id", LINES, **both([("1", "3", "450", "1350"), ("2", "2", "1290", "2580")])),
    case("generated-after-update", "SELECT line_total_cents FROM draft_order_lines WHERE line_id = 1",
         (*LINES, "UPDATE draft_order_lines SET quantity = 5 WHERE line_id = 1"), **both([("2250",)])),
    case("generated-insert",
         "INSERT INTO draft_order_lines (line_id, quantity, unit_price_cents, line_total_cents) VALUES (3, 1, 100, 999)",
         LINES, **errors("cannot INSERT into generated column",
                         'cannot insert a non-DEFAULT value into column "line_total_cents"')),
    case("sqlite-virtual-column", "SELECT sku, label FROM draft_labels", LABELS,
         sqlite=[("NEW-001", "new-001")], postgresql=None),
    case("add-stored-column",
         "ALTER TABLE draft_order_lines ADD COLUMN doubled_cents INTEGER GENERATED ALWAYS AS (quantity * unit_price_cents * 2) STORED",
         LINES, sqlite=Error("cannot add a STORED column"), postgresql=[]),
    # schema-migrations
    case("migrations-applied", "SELECT version, description FROM schema_migrations ORDER BY version",
         (*MIGRATION_1, *MIGRATION_2_UP),
         **both([("1", "create supplier_notes"), ("2", "add supplier_notes.reviewed")])),
    case("current-version", "SELECT MAX(version) AS current_version FROM schema_migrations",
         (*MIGRATION_1, *MIGRATION_2_UP), **both([("2",)])),
    case("sqlite-columns-after-up", SQLITE_COLUMNS, (*MIGRATION_1, *MIGRATION_2_UP),
         sqlite=[*NOTE_COLUMNS, ("reviewed",)], postgresql=None),
    case("postgresql-columns-after-up", POSTGRESQL_COLUMNS, (*MIGRATION_1, *MIGRATION_2_UP),
         sqlite=None, postgresql=[*NOTE_COLUMNS, ("reviewed",)]),
    case("migration-reapplied", MIGRATION_2_RECORD, (*MIGRATION_1, *MIGRATION_2_UP),
         **errors("UNIQUE constraint failed: schema_migrations.version",
                  "duplicate key value violates unique constraint")),
    case("migrations-reverted", "SELECT version, description FROM schema_migrations ORDER BY version",
         (*MIGRATION_1, *MIGRATION_2_UP, *MIGRATION_2_DOWN), **both([("1", "create supplier_notes")])),
    case("sqlite-columns-after-down", SQLITE_COLUMNS, (*MIGRATION_1, *MIGRATION_2_UP, *MIGRATION_2_DOWN),
         sqlite=NOTE_COLUMNS, postgresql=None),
    case("postgresql-columns-after-down", POSTGRESQL_COLUMNS, (*MIGRATION_1, *MIGRATION_2_UP, *MIGRATION_2_DOWN),
         sqlite=None, postgresql=NOTE_COLUMNS),
)


def run(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    print("M06 OS: " + platform.platform())
    print("M06 SQLite: " + sqlite3.sqlite_version)
    run_sqlite(CASES, "M06")
    if "--postgres" in argv:
        run_postgres(CASES, "M06")
    print("Only fixed M06 statements tested; client display formatting remains unverified.")


if __name__ == "__main__":
    run()
