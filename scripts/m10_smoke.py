"""Fixed M10 examples on the inventory dataset. Not a compatibility certification.

Every statement, script and Python snippet here appears verbatim in an M10
lesson. Single-statement cases run through the shared case runner. Python
snippets run with the current interpreter in isolated mode, in a temporary
directory that holds a fresh inventory-practice.db, and their output is
compared exactly. SQLite file steps (VACUUM INTO) run on throwaway files in a
temporary directory. psql scripts run in one psql session each; scripts that
use the dataset run on the temporary dataset inside a rolled-back transaction,
from a temporary working directory. The roles session creates a role inside a
rolled-back transaction, so it needs a role that may create roles; elsewhere
it is reported as SKIP, unless SQL_GUIDE_REQUIRE_PG_ROLES=1 makes it required.
pg_dump and pg_restore are documented, not executed. Lesson Markdown is never
executed.
"""
import os
import platform
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path

from scripts import postgres_smoke
from scripts.m00_smoke import dataset_sql
from scripts.sql_cases import Error, SEPARATOR, postgres_prelude, psql, run_postgres, run_sqlite, text_rows

REQUIRE_ROLES_VARIABLE = "SQL_GUIDE_REQUIRE_PG_ROLES"
PRACTICE_FILE = "inventory-practice.db"
SECRET_VARIABLE = "INVENTORY_DB_PATH"

LOOKUP = "SELECT customer_id, name FROM customers WHERE email = 'ana@example.com'"
INJECTED = "SELECT customer_id, name FROM customers WHERE email = '' OR '1' = '1'"
ESCAPED = "SELECT customer_id, name FROM customers WHERE email = ''' OR ''1'' = ''1'"
PREPARE = ("DEALLOCATE ALL",
           "PREPARE customer_by_email (text) AS SELECT customer_id, name FROM customers WHERE email = $1")
SQLITE_MASK = ("SELECT customer_id, substr(email, 1, 1) || '***' || substr(email, instr(email, '@')) AS masked_email"
               " FROM customers ORDER BY customer_id")
POSTGRESQL_MASK = ("SELECT customer_id, substr(email, 1, 1) || '***' || substr(email, strpos(email, '@')) AS masked_email"
                   " FROM customers ORDER BY customer_id")
DEV_CUSTOMERS = (
    "DROP TABLE IF EXISTS dev_customers",
    "CREATE TEMP TABLE dev_customers AS SELECT customer_id, 'Customer ' || customer_id AS name,"
    " 'customer' || customer_id || '@example.test' AS email FROM customers",
)
LEAK_CHECK = ("SELECT COUNT(*) AS leaked FROM dev_customers AS d JOIN customers AS c"
              " ON c.email = d.email OR c.name = d.name")
ANA = [("1", "Ana Example")]
ALL_CUSTOMERS = [("1", "Ana Example"), ("2", "Bruno Sample"), ("3", "Carla Demo"), ("4", "Diego Test"),
                 ("5", "Elena Mock")]
MASKED = [("1", "a***@example.com"), ("2", "b***@example.com"), ("3", "c***@example.com"),
          ("4", "d***@example.com"), ("5", "e***@example.com")]


def both(rows):
    return {"sqlite": rows, "postgresql": rows}


def case(name, sql, setup=(), **expected):
    return {"name": name, "sql": sql, "setup": setup, **expected}


CASES = (
    # sql-injection
    case("intended-lookup", LOOKUP, **both(ANA)),
    case("injected-lookup", INJECTED, **both(ALL_CUSTOMERS)),
    case("escaped-payload", ESCAPED, **both([])),
    # parameterized-queries
    case("postgresql-prepared-lookup", "EXECUTE customer_by_email ('ana@example.com')", PREPARE,
         sqlite=None, postgresql=ANA),
    case("postgresql-prepared-payload", "EXECUTE customer_by_email (''' OR ''1'' = ''1')", PREPARE,
         sqlite=None, postgresql=[]),
    case("postgresql-prepared-wrong-count", "EXECUTE customer_by_email ('ana@example.com', 2)", PREPARE,
         sqlite=None, postgresql=Error("wrong number of parameters for prepared statement")),
    # connection-secrets
    case("postgresql-password-encryption", "SHOW password_encryption", sqlite=None,
         postgresql=[("scram-sha-256",)]),
    # backup-restore
    case("integrity-check", "PRAGMA integrity_check", sqlite=[("ok",)], postgresql=None),
    case("table-counts", "SELECT (SELECT COUNT(*) FROM products) AS products,"
         " (SELECT COUNT(*) FROM customers) AS customers, (SELECT COUNT(*) FROM orders) AS orders",
         **both([("12", "5", "6")])),
    # data-privacy
    case("sqlite-masked-emails", SQLITE_MASK, sqlite=MASKED, postgresql=None),
    case("postgresql-masked-emails", POSTGRESQL_MASK, sqlite=None, postgresql=MASKED),
    case("pseudonymized-copy", "SELECT customer_id, name, email FROM dev_customers ORDER BY customer_id",
         DEV_CUSTOMERS, **both([(str(i), f"Customer {i}", f"customer{i}@example.test") for i in range(1, 6)])),
    case("pseudonymized-leak-check", LEAK_CHECK, DEV_CUSTOMERS, **both([("0",)])),
)

# Python snippets: (name, code, expected standard output). Each runs in a fresh
# temporary directory that holds inventory-practice.db with the dataset.
INJECTABLE_PYTHON = '''import sqlite3

email = "' OR '1' = '1"
query = "SELECT customer_id, name FROM customers WHERE email = '" + email + "'"
connection = sqlite3.connect("inventory-practice.db")
rows = connection.execute(query).fetchall()
print(query)
print(len(rows), "rows")
connection.close()
'''
PLACEHOLDER_PYTHON = '''import sqlite3

connection = sqlite3.connect("inventory-practice.db")
query = "SELECT customer_id, name FROM customers WHERE email = ?"
for email in ("ana@example.com", "' OR '1' = '1"):
    rows = connection.execute(query, (email,)).fetchall()
    print(repr(email), rows)
connection.close()
'''
NAMED_PYTHON = '''import sqlite3

connection = sqlite3.connect("inventory-practice.db")
rows = connection.execute(
    "SELECT sku, unit_price_cents FROM products"
    " WHERE category_id = :category AND unit_price_cents <= :max_price ORDER BY sku",
    {"category": 3, "max_price": 800},
).fetchall()
print(rows)
connection.close()
'''
ALLOWLIST_PYTHON = '''import sqlite3

SORT_COLUMNS = {"price": "unit_price_cents", "sku": "sku"}


def office_products(sort_key):
    column = SORT_COLUMNS[sort_key]
    query = "SELECT sku FROM products WHERE category_id = ? ORDER BY " + column
    return [sku for (sku,) in connection.execute(query, (3,))]


connection = sqlite3.connect("inventory-practice.db")
print(office_products("price"))
try:
    office_products("name; DROP TABLE products")
except KeyError as error:
    print("rejected:", error)
connection.close()
'''
QUERY_PYTHON = '''import sqlite3

connection = sqlite3.connect("inventory-practice.db")
connection.row_factory = sqlite3.Row
cursor = connection.execute(
    "SELECT sku, unit_price_cents FROM products WHERE category_id = ? ORDER BY sku",
    (3,),
)
for row in cursor:
    print(row["sku"], row["unit_price_cents"])
connection.close()
'''
FETCH_PYTHON = '''import sqlite3

connection = sqlite3.connect("inventory-practice.db")
cursor = connection.execute("SELECT sku FROM products WHERE active = ? ORDER BY sku", (1,))
print(cursor.fetchone())
print(cursor.fetchmany(2))
print(len(cursor.fetchall()), "more")
connection.close()
'''
TRANSACTION_PYTHON = '''import sqlite3

INSERT_MOVEMENT = (
    "INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason)"
    " VALUES (?, ?, ?, ?, ?, ?)"
)
connection = sqlite3.connect("inventory-practice.db")
connection.execute("PRAGMA foreign_keys = ON")
transfer = [
    (21, 1, 1, "2026-02-01", -5, "adjustment"),
    (22, 1, 9, "2026-02-01", 5, "adjustment"),
]
try:
    with connection:
        connection.executemany(INSERT_MOVEMENT, transfer)
except sqlite3.IntegrityError as error:
    print("rolled back:", error)
count = connection.execute("SELECT COUNT(*) FROM stock_movements").fetchone()[0]
print(count, "movements")
connection.close()
'''
COMMIT_PYTHON = '''import sqlite3

INSERT_MOVEMENT = (
    "INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason)"
    " VALUES (?, ?, ?, ?, ?, ?)"
)
connection = sqlite3.connect("inventory-practice.db")
connection.execute("PRAGMA foreign_keys = ON")
transfer = [
    (21, 1, 1, "2026-02-01", -5, "adjustment"),
    (22, 1, 2, "2026-02-01", 5, "adjustment"),
]
with connection:
    connection.executemany(INSERT_MOVEMENT, transfer)
count = connection.execute("SELECT COUNT(*) FROM stock_movements").fetchone()[0]
print(count, "movements")
connection.close()
'''
READ_ONLY_PYTHON = '''import sqlite3

connection = sqlite3.connect("file:inventory-practice.db?mode=ro", uri=True)
print(connection.execute("SELECT COUNT(*) FROM products").fetchone()[0])
try:
    connection.execute("UPDATE products SET unit_price_cents = 0 WHERE sku = 'CAB-001'")
except sqlite3.OperationalError as error:
    print("refused:", error)
connection.close()
'''
SETTINGS_PYTHON = '''import os
import sqlite3

database_path = os.environ.get("INVENTORY_DB_PATH", "inventory-practice.db")
connection = sqlite3.connect(database_path)
count = connection.execute("SELECT COUNT(*) FROM products").fetchone()[0]
print(database_path, count)
connection.close()
'''
REQUIRED_SETTING_PYTHON = '''import os

try:
    password = os.environ["INVENTORY_DB_PASSWORD"]
except KeyError:
    raise SystemExit("INVENTORY_DB_PASSWORD is not set")
'''
BACKUP_PYTHON = '''import sqlite3

source = sqlite3.connect("inventory-practice.db")
target = sqlite3.connect("inventory-backup.db")
source.backup(target)
for table in ("products", "customers", "orders"):
    query = "SELECT COUNT(*) FROM " + table
    print(table, source.execute(query).fetchone()[0], target.execute(query).fetchone()[0])
print(target.execute("PRAGMA integrity_check").fetchone()[0])
source.close()
target.close()
'''
RESTORE_PYTHON = '''import sqlite3

backup = sqlite3.connect("inventory-backup.db")
restored = sqlite3.connect("inventory-restored.db")
backup.backup(restored)
print(restored.execute("SELECT COUNT(*) FROM stock_movements").fetchone()[0])
print(restored.execute("PRAGMA integrity_check").fetchone()[0])
backup.close()
restored.close()
'''

PYTHON_SNIPPETS = (
    ("injectable-string", (INJECTABLE_PYTHON,),
     "SELECT customer_id, name FROM customers WHERE email = '' OR '1' = '1'\n5 rows\n", 0),
    ("placeholder", (PLACEHOLDER_PYTHON,),
     "'ana@example.com' [(1, 'Ana Example')]\n\"' OR '1' = '1\" []\n", 0),
    ("named-placeholders", (NAMED_PYTHON,), "[('OFF-001', 450), ('OFF-002', 790)]\n", 0),
    ("identifier-allowlist", (ALLOWLIST_PYTHON,),
     "['OFF-001', 'OFF-002', 'OFF-003']\nrejected: 'name; DROP TABLE products'\n", 0),
    ("query-rows", (QUERY_PYTHON,), "OFF-001 450\nOFF-002 790\nOFF-003 2490\n", 0),
    ("fetch-methods", (FETCH_PYTHON,), "('CAB-001',)\n[('CAB-002',), ('CAB-003',)]\n8 more\n", 0),
    ("transaction-rollback", (TRANSACTION_PYTHON,), "rolled back: FOREIGN KEY constraint failed\n20 movements\n", 0),
    ("transaction-commit", (COMMIT_PYTHON,), "22 movements\n", 0),
    ("read-only-connection", (READ_ONLY_PYTHON,), "12\nrefused: attempt to write a readonly database\n", 0),
    ("settings-from-environment", (SETTINGS_PYTHON,), "inventory-practice.db 12\n", 0),
    ("required-setting", (REQUIRED_SETTING_PYTHON,), "", 1),
    ("backup-and-restore", (BACKUP_PYTHON, RESTORE_PYTHON),
     "products 12 12\ncustomers 5 5\norders 6 6\nok\n20\nok\n", 0),
)
REQUIRED_SETTING_MESSAGE = "INVENTORY_DB_PASSWORD is not set"

# SQLite file steps: (file, statement, expected rows), run in one temporary
# directory that starts with inventory-practice.db.
VACUUM_INTO = "VACUUM INTO 'inventory-backup.db'"
SQLITE_FILE_STEPS = (
    (PRACTICE_FILE, VACUUM_INTO, []),
    ("inventory-backup.db", "PRAGMA integrity_check", [("ok",)]),
    ("inventory-backup.db", "SELECT COUNT(*) AS products FROM products", [("12",)]),
    (PRACTICE_FILE, VACUUM_INTO, Error("output file already exists")),
)

# psql scripts: (name, script, extra psql arguments, expected output lines,
# expected error fragments, expected exit code, uses the dataset).
CATEGORY_SCRIPT = """\\set ON_ERROR_STOP on
\\set category_id 3
SELECT sku, unit_price_cents FROM products WHERE category_id = :category_id ORDER BY sku;"""
LOOKUP_SCRIPT = """\\set ON_ERROR_STOP on
SELECT customer_id, name FROM customers WHERE email = :'email';"""
GSET_SCRIPT = """SELECT COUNT(*) AS active_products FROM products WHERE active = 1 \\gset
\\echo active products: :active_products"""
STOP_SCRIPT = """\\set ON_ERROR_STOP on
SELECT 'first';
SELECT 1 / 0;
SELECT 'still running';"""
CONTINUE_SCRIPT = """\\set ON_ERROR_STOP off
SELECT 'first';
SELECT 1 / 0;
SELECT 'still running';"""
EXPORT_SCRIPT = ("\\copy (SELECT sku, unit_price_cents FROM products WHERE category_id = 3 ORDER BY sku)"
                 " TO 'office-prices.csv' WITH (FORMAT csv, HEADER)")
EXPORT_FILE = ("office-prices.csv", "sku,unit_price_cents\nOFF-001,450\nOFF-002,790\nOFF-003,2490\n")
PAYLOAD = "' OR '1' = '1"

PSQL_SCRIPTS = (
    ("psql-variable", CATEGORY_SCRIPT, (), ["OFF-001|450", "OFF-002|790", "OFF-003|2490"], (), 0, True),
    ("psql-quoted-variable", LOOKUP_SCRIPT, ("-v", "email=ana@example.com"), ["1|Ana Example"], (), 0, True),
    ("psql-quoted-payload", LOOKUP_SCRIPT, ("-v", "email=" + PAYLOAD), [], (), 0, True),
    ("psql-gset", GSET_SCRIPT, (), ["active products: 11"], (), 0, True),
    ("psql-stop-on-error", STOP_SCRIPT, (), ["first"], ("division by zero",), 3, False),
    ("psql-continue-on-error", CONTINUE_SCRIPT, (), ["first", "still running"], ("division by zero",), 0, False),
    ("psql-copy-export", EXPORT_SCRIPT, (), [], (), 0, True),
)

# Roles session, as published: BEGIN and the final ROLLBACK become a
# savepoint, because the dataset prelude already opened the transaction.
ROLE_STATEMENTS = (
    "BEGIN",
    "CREATE ROLE inventory_reader NOLOGIN",
    "GRANT SELECT ON products TO inventory_reader",
    "GRANT SELECT (customer_id, name) ON customers TO inventory_reader",
    "GRANT inventory_reader TO CURRENT_USER",
    "SET ROLE inventory_reader",
    "SELECT current_user",
    "SELECT COUNT(*) AS products FROM products",
    "SELECT customer_id, name FROM customers WHERE customer_id = 1",
    "SAVEPOINT before_denied",
    "SELECT email FROM customers WHERE customer_id = 1",
    "ROLLBACK TO SAVEPOINT before_denied",
    "UPDATE products SET unit_price_cents = 0 WHERE sku = 'CAB-001'",
    "ROLLBACK TO SAVEPOINT before_denied",
    "RESET ROLE",
    "REVOKE SELECT ON products FROM inventory_reader",
    "SET ROLE inventory_reader",
    "SELECT COUNT(*) AS products FROM products",
    "ROLLBACK TO SAVEPOINT before_denied",
    "RESET ROLE",
    "ROLLBACK",
)
ROLE_ROWS = [("inventory_reader",), ("12",), ("1", "Ana Example")]
ROLE_ERRORS = ("permission denied for table customers", "permission denied for table products",
               "permission denied for table products")
ROLE_PRIVILEGE_QUERY = "SELECT rolsuper OR rolcreaterole FROM pg_roles WHERE rolname = current_user"


def practice_directory(folder):
    connection = sqlite3.connect(str(Path(folder) / PRACTICE_FILE))
    try:
        for script in dataset_sql():
            connection.executescript(script)
    finally:
        connection.close()


def run_snippet(name, codes, expected, returncode):
    environment = {key: value for key, value in os.environ.items()
                   if key not in (SECRET_VARIABLE, "INVENTORY_DB_PASSWORD")}
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
        practice_directory(folder)
        output, errors, status = "", "", 0
        for code in codes:
            result = subprocess.run([sys.executable, "-I", "-c", code], cwd=folder, env=environment,
                                    capture_output=True, text=True, timeout=60)
            output += result.stdout.replace("\r\n", "\n")
            errors += result.stderr
            status = result.returncode
            if status != 0:
                break
    if output != expected or status != returncode:
        raise RuntimeError(f"Python {name}: unexpected output {output!r} {errors.strip()!r} (exit {status})")
    if returncode and REQUIRED_SETTING_MESSAGE not in errors:
        raise RuntimeError(f"Python {name}: missing message {errors.strip()!r}")
    return f"{len(codes)} snippet(s)"


def run_python_snippets(prefix):
    for name, codes, expected, returncode in PYTHON_SNIPPETS:
        print(f"{prefix} Python {name}: {run_snippet(name, codes, expected, returncode)}; PASS")


def run_sqlite_file_steps(prefix):
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
        practice_directory(folder)
        for file_name, statement, expected in SQLITE_FILE_STEPS:
            connection = sqlite3.connect(str(Path(folder) / file_name))
            try:
                # VACUUM INTO resolves a relative name against the process
                # directory, so the step runs from the temporary directory.
                previous = os.getcwd()
                os.chdir(folder)
                try:
                    rows = text_rows(connection.execute(statement).fetchall())
                finally:
                    os.chdir(previous)
            except sqlite3.Error as exc:
                if isinstance(expected, Error) and expected.text in str(exc):
                    continue
                raise RuntimeError(f"SQLite file step {statement!r}: unexpected error {exc}") from exc
            finally:
                connection.close()
            if rows != expected:
                raise RuntimeError(f"SQLite file step {statement!r}: unexpected result {rows!r}")
    print(f"{prefix} SQLite backup-file steps: {len(SQLITE_FILE_STEPS)} step(s); PASS")


def psql_executable():
    located = shutil.which("psql")
    if located is None:
        raise RuntimeError("required client missing: psql")
    return str(Path(located).absolute())


def output_lines(stdout):
    return [line.replace(SEPARATOR, "|") for line in stdout.splitlines() if line]


def run_psql_scripts(prefix, executable):
    for name, script, arguments, expected, errors, returncode, with_dataset in PSQL_SCRIPTS:
        parts = postgres_prelude() + [script, "ROLLBACK;"] if with_dataset else [script]
        command = postgres_smoke.command(executable)
        command = command[:-2] + list(arguments) + command[-2:]
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
            result = subprocess.run(command, input="\n".join(parts) + "\n", cwd=folder,
                                    capture_output=True, text=True, timeout=60)
            exported = None
            if script == EXPORT_SCRIPT:
                path = Path(folder) / EXPORT_FILE[0]
                exported = path.read_text(encoding="utf-8") if path.exists() else None
        lines = output_lines(result.stdout)
        if lines != expected or result.returncode != returncode or result.stderr.count("ERROR:") != len(errors):
            raise RuntimeError(f"PostgreSQL {name}: unexpected {lines!r} exit {result.returncode} "
                               f"{result.stderr.strip()!r}")
        for text in errors:
            if text not in result.stderr:
                raise RuntimeError(f"PostgreSQL {name}: missing error {text!r}")
        if script == EXPORT_SCRIPT and exported != EXPORT_FILE[1]:
            raise RuntimeError(f"PostgreSQL {name}: unexpected export {exported!r}")
        print(f"{prefix} PostgreSQL {name}: PASS")


def roles_required(environ=None):
    return (os.environ if environ is None else environ).get(REQUIRE_ROLES_VARIABLE, "") == "1"


def can_create_roles(executable):
    result = psql(executable, ROLE_PRIVILEGE_QUERY + ";\n")
    if result.returncode != 0:
        raise RuntimeError("role privilege check failed: " + result.stderr.strip())
    return result.stdout.strip() == "t"


def session_statements(statements):
    mapped = []
    for statement in statements:
        if statement == "BEGIN":
            statement = "SAVEPOINT session_start"
        elif statement == "ROLLBACK":
            statement = "ROLLBACK TO SAVEPOINT session_start"
        mapped.append(statement + ";")
    return mapped


def run_roles_session(prefix, executable, name="roles-privileges", statements=ROLE_STATEMENTS,
                      expected_rows=ROLE_ROWS, expected_errors=ROLE_ERRORS):
    if not can_create_roles(executable):
        if roles_required():
            raise RuntimeError(f"PostgreSQL {name} required, but the current role cannot create roles")
        print(f"{prefix} PostgreSQL {name}: SKIP (the current role cannot create roles)")
        return
    script = postgres_prelude() + ["\\set ON_ERROR_STOP off"] + session_statements(statements) + ["ROLLBACK;"]
    result = psql(executable, "\n".join(script) + "\n")
    rows = [tuple(line.split(SEPARATOR)) for line in result.stdout.splitlines() if line]
    position = 0
    for text in expected_errors:
        found = result.stderr.find(text, position)
        if found < 0:
            raise RuntimeError(f"PostgreSQL {name}: missing error {text!r}: {result.stderr.strip()!r}")
        position = found + len(text)
    if rows != expected_rows or result.stderr.count("ERROR:") != len(expected_errors):
        raise RuntimeError(f"PostgreSQL {name}: unexpected {rows!r} {result.stderr.strip()!r}")
    print(f"{prefix} PostgreSQL {name}: {len(statements)} step(s); PASS")


def run(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    print("M10 OS: " + platform.platform())
    print("M10 SQLite: " + sqlite3.sqlite_version)
    print("M10 Python: " + platform.python_version())
    run_sqlite(CASES, "M10")
    run_python_snippets("M10")
    run_sqlite_file_steps("M10")
    if "--postgres" in argv:
        run_postgres(CASES, "M10")
        executable = psql_executable()
        run_psql_scripts("M10", executable)
        run_roles_session("M10", executable)
    print("Only fixed M10 examples tested; pg_dump and pg_restore are documented, not executed.")


if __name__ == "__main__":
    run()
