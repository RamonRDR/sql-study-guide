"""Fixed M09 examples on the inventory dataset. Not a compatibility certification.

Every statement here appears verbatim in an M09 lesson. The lessons build a
temporary event_lab table of 20000 generated rows and index it; the dataset
itself is only read. Query results run through the shared case runner. Plan
checks run EXPLAIN QUERY PLAN on SQLite and EXPLAIN on PostgreSQL and assert
only stable fragments of the plan text, such as the access method and the index
name, never costs or timings. SQLite runs in memory; with --postgres, PostgreSQL
runs through psql in rolled-back transactions in the session's temporary schema.
Lesson Markdown is never executed.
"""
import platform
import shutil
import sqlite3
import sys
from pathlib import Path

from scripts.m00_smoke import dataset_sql
from scripts.sql_cases import Error, postgres_prelude, psql, run_postgres, run_sqlite

LAB = (
    "DROP TABLE IF EXISTS event_lab",
    "CREATE TEMP TABLE event_lab AS WITH RECURSIVE n (i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n WHERE i < 20000)"
    " SELECT i AS event_id, i % 1000 AS customer_no, (i * 37) % 5000 AS amount_cents,"
    " CASE WHEN i % 10 = 0 THEN 'error' ELSE 'ok' END AS status, 'C' || (1000 + i % 1000) AS customer_code FROM n",
)
IDX_CUSTOMER = "CREATE INDEX idx_event_lab_customer ON event_lab (customer_no)"
IDX_STATUS = "CREATE INDEX idx_event_lab_status ON event_lab (status)"
IDX_CUSTOMER_AMOUNT = "CREATE INDEX idx_event_lab_customer_amount ON event_lab (customer_no, amount_cents)"
IDX_CODE = "CREATE INDEX idx_event_lab_code ON event_lab (customer_code)"
IDX_ID = "CREATE UNIQUE INDEX idx_event_lab_id ON event_lab (event_id)"
IDX_AMOUNT_ID = "CREATE INDEX idx_event_lab_amount_id ON event_lab (amount_cents, event_id)"
ANALYZE = "ANALYZE event_lab"
NEW_FIRST_EVENT = ("INSERT INTO event_lab (event_id, customer_no, amount_cents, status, customer_code)"
                   " VALUES (0, 0, 0, 'ok', 'C1000')")

CUSTOMER_7 = "SELECT event_id FROM event_lab WHERE customer_no = 7"
CUSTOMER_7_COUNT = "SELECT COUNT(*) AS events FROM event_lab WHERE customer_no = 7"
JOIN_QUERY = "SELECT p.sku, c.name FROM products AS p JOIN categories AS c ON c.category_id = p.category_id"
STATUS_OK = "SELECT event_id FROM event_lab WHERE status = 'ok'"
BOTH_COLUMNS = "SELECT event_id FROM event_lab WHERE customer_no = 7 AND amount_cents >= 2500"
SECOND_COLUMN = "SELECT event_id FROM event_lab WHERE amount_cents = 37"
COVERED = "SELECT amount_cents FROM event_lab WHERE customer_no = 7"
ARITHMETIC = "SELECT event_id FROM event_lab WHERE customer_no + 1 = 8"
FUNCTION = "SELECT event_id FROM event_lab WHERE substr(customer_code, 1, 4) = 'C100'"
RANGE = "SELECT event_id FROM event_lab WHERE customer_code >= 'C100' AND customer_code < 'C101'"
OFFSET_PAGE = "SELECT event_id, amount_cents FROM event_lab ORDER BY event_id LIMIT 3 OFFSET 15000"
KEYSET_PAGE = "SELECT event_id, amount_cents FROM event_lab WHERE event_id > 15000 ORDER BY event_id LIMIT 3"
KEYSET_TIES = ("SELECT event_id, amount_cents FROM event_lab WHERE (amount_cents, event_id) > (0, 10000)"
               " ORDER BY amount_cents, event_id LIMIT 3")
ORDER_TOTALS = ("SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM order_items"
                " GROUP BY order_id ORDER BY order_id")


def case(name, sql, setup=(), sqlite=None, postgresql=None):
    return {"name": name, "setup": tuple(setup), "sql": sql, "sqlite": sqlite, "postgresql": postgresql}


def both(rows):
    return {"sqlite": rows, "postgresql": rows}


def errors(sqlite, postgresql):
    return {"sqlite": Error(sqlite), "postgresql": Error(postgresql)}


def sqlite_explain(query):
    return "EXPLAIN QUERY PLAN " + query


def postgres_explain(query):
    return "EXPLAIN (COSTS OFF) " + query


def plan(name, query, setup=(), sqlite=None, postgresql=None, sqlite_absent=(), postgresql_absent=(),
         postgresql_statement=None):
    """A plan check: fragments that must (or must not) appear in the plan text per engine."""
    return {"name": name, "setup": tuple(setup), "query": query,
            "sqlite_statement": sqlite_explain(query),
            "postgresql_statement": postgresql_statement or postgres_explain(query),
            "sqlite": sqlite, "postgresql": postgresql,
            "sqlite_absent": tuple(sqlite_absent), "postgresql_absent": tuple(postgresql_absent)}


CASES = (
    # query-execution
    case("parse-error", "SELEC sku FROM products", **errors("syntax error", "syntax error")),
    case("unknown-column", "SELECT nme FROM products", **errors("no such column: nme", 'column "nme" does not exist')),
    case("alias-in-where",
         "SELECT sku, unit_price_cents / 100 AS price_units FROM products WHERE price_units >= 20 ORDER BY sku",
         sqlite=[("CAB-003", "21"), ("OFF-003", "24"), ("TOL-001", "34")],
         postgresql=Error('column "price_units" does not exist')),
    case("alias-in-order-by",
         "SELECT sku, unit_price_cents / 100 AS price_units FROM products ORDER BY price_units DESC, sku LIMIT 3",
         **both([("TOL-001", "34"), ("OFF-003", "24"), ("CAB-003", "21")])),
    case("runtime-division",
         "SELECT sku, unit_price_cents / (1 - active) AS per_inactive FROM products WHERE sku = 'CAB-001'",
         sqlite=[("CAB-001", "NULL")], postgresql=Error("division by zero")),
    # execution-plans
    case("lab-rows", "SELECT COUNT(*) AS events, COUNT(DISTINCT customer_no) AS customers FROM event_lab", LAB,
         **both([("20000", "1000")])),
    case("customer-7-events", CUSTOMER_7_COUNT, LAB, **both([("20",)])),
    # btree-indexes
    case("same-result-with-index", CUSTOMER_7_COUNT, (*LAB, IDX_CUSTOMER), **both([("20",)])),
    case("unique-index-rejects", "CREATE UNIQUE INDEX idx_event_lab_customer_unique ON event_lab (customer_no)", LAB,
         **errors("UNIQUE constraint failed: event_lab.customer_no", "could not create unique index")),
    # composite-indexes
    case("both-columns-count", "SELECT COUNT(*) AS events FROM event_lab WHERE customer_no = 7 AND amount_cents >= 2500",
         (*LAB, IDX_CUSTOMER_AMOUNT), **both([("8",)])),
    case("second-column-count", "SELECT COUNT(*) AS events FROM event_lab WHERE amount_cents = 37",
         (*LAB, IDX_CUSTOMER_AMOUNT), **both([("4",)])),
    # index-friendly-predicates
    case("arithmetic-count", "SELECT COUNT(*) AS events FROM event_lab WHERE customer_no + 1 = 8",
         (*LAB, IDX_CUSTOMER), **both([("20",)])),
    case("function-count", "SELECT COUNT(*) AS events FROM event_lab WHERE substr(customer_code, 1, 4) = 'C100'",
         (*LAB, IDX_CODE), **both([("200",)])),
    case("range-count",
         "SELECT COUNT(*) AS events FROM event_lab WHERE customer_code >= 'C100' AND customer_code < 'C101'",
         (*LAB, IDX_CODE), **both([("200",)])),
    # n-plus-one
    case("one-order-total", "SELECT SUM(quantity * unit_price_cents) AS total_cents FROM order_items WHERE order_id = 1",
         **both([("4830",)])),
    case("next-order-total", "SELECT SUM(quantity * unit_price_cents) AS total_cents FROM order_items WHERE order_id = 2",
         **both([("8470",)])),
    case("all-order-totals", ORDER_TOTALS,
         **both([("1", "4830"), ("2", "8470"), ("3", "3310"), ("4", "7960"), ("5", "6860"), ("6", "5430")])),
    case("batched-order-totals",
         "SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM order_items"
         " WHERE order_id IN (1, 2, 3) GROUP BY order_id ORDER BY order_id",
         **both([("1", "4830"), ("2", "8470"), ("3", "3310")])),
    case("customers-joined",
         "SELECT o.order_id, c.name FROM orders AS o JOIN customers AS c ON c.customer_id = o.customer_id"
         " ORDER BY o.order_id",
         **both([("1", "Ana Example"), ("2", "Bruno Sample"), ("3", "Ana Example"), ("4", "Carla Demo"),
                 ("5", "Diego Test"), ("6", "Bruno Sample")])),
    # keyset-pagination
    case("offset-page", OFFSET_PAGE, (*LAB, IDX_ID), **both([("15001", "37"), ("15002", "74"), ("15003", "111")])),
    case("keyset-page", KEYSET_PAGE, (*LAB, IDX_ID), **both([("15001", "37"), ("15002", "74"), ("15003", "111")])),
    case("keyset-ties", KEYSET_TIES, (*LAB, IDX_AMOUNT_ID), **both([("15000", "0"), ("20000", "0"), ("2973", "1")])),
    case("offset-page-shifts", OFFSET_PAGE, (*LAB, IDX_ID, NEW_FIRST_EVENT),
         **both([("15000", "0"), ("15001", "37"), ("15002", "74")])),
    case("keyset-page-stable", KEYSET_PAGE, (*LAB, IDX_ID, NEW_FIRST_EVENT),
         **both([("15001", "37"), ("15002", "74"), ("15003", "111")])),
    # statistics-maintenance
    case("postgresql-reltuples-before", "SELECT reltuples FROM pg_class WHERE oid = 'event_lab'::regclass", LAB,
         postgresql=[("-1",)]),
    case("postgresql-reltuples-after", "SELECT reltuples FROM pg_class WHERE oid = 'event_lab'::regclass",
         (*LAB, ANALYZE), postgresql=[("20000",)]),
    case("postgresql-status-statistics",
         "SELECT n_distinct, most_common_vals::text, most_common_freqs::text FROM pg_stats"
         " WHERE tablename = 'event_lab' AND attname = 'status'",
         (*LAB, IDX_STATUS, ANALYZE), postgresql=[("2", "{ok,error}", "{0.9,0.1}")]),
    case("sqlite-stat1", "SELECT tbl, idx, stat FROM temp.sqlite_stat1 WHERE tbl = 'event_lab'",
         (*LAB, IDX_STATUS, ANALYZE), sqlite=[("event_lab", "idx_event_lab_status", "20000 10000")]),
)

PLANS = (
    # execution-plans
    plan("scan-without-index", CUSTOMER_7, LAB, sqlite=["SCAN event_lab"], postgresql=["Seq Scan on event_lab"]),
    plan("analyze-actual-rows", CUSTOMER_7, LAB, postgresql=["Seq Scan on event_lab", "actual rows=20"],
         postgresql_statement="EXPLAIN (ANALYZE, COSTS OFF, TIMING OFF, SUMMARY OFF) " + CUSTOMER_7),
    plan("join-plan", JOIN_QUERY, sqlite=["SCAN p", "SEARCH c USING INTEGER PRIMARY KEY (rowid=?)"],
         postgresql=["products", "categories"]),
    # btree-indexes
    plan("index-search", CUSTOMER_7, (*LAB, IDX_CUSTOMER),
         sqlite=["SEARCH event_lab USING INDEX idx_event_lab_customer (customer_no=?)"],
         postgresql=["idx_event_lab_customer"], postgresql_absent=["Seq Scan"]),
    plan("low-selectivity", STATUS_OK, (*LAB, IDX_STATUS, ANALYZE),
         sqlite=["idx_event_lab_status"], postgresql=["Seq Scan on event_lab"], postgresql_absent=["idx_event_lab_status"]),
    plan("after-drop-index", CUSTOMER_7, (*LAB, IDX_CUSTOMER, "DROP INDEX idx_event_lab_customer"),
         sqlite=["SCAN event_lab"], postgresql=["Seq Scan on event_lab"]),
    # composite-indexes
    plan("both-columns", BOTH_COLUMNS, (*LAB, IDX_CUSTOMER_AMOUNT),
         sqlite=["SEARCH event_lab USING INDEX idx_event_lab_customer_amount (customer_no=? AND amount_cents>?)"],
         postgresql=["idx_event_lab_customer_amount"], postgresql_absent=["Seq Scan"]),
    plan("second-column-only", SECOND_COLUMN, (*LAB, IDX_CUSTOMER_AMOUNT), sqlite=["SCAN event_lab"],
         sqlite_absent=["idx_event_lab_customer_amount"]),
    plan("covering-index", COVERED, (*LAB, IDX_CUSTOMER_AMOUNT),
         sqlite=["USING COVERING INDEX idx_event_lab_customer_amount (customer_no=?)"],
         postgresql=["idx_event_lab_customer_amount"], postgresql_absent=["Seq Scan"]),
    # index-friendly-predicates
    plan("arithmetic-on-column", ARITHMETIC, (*LAB, IDX_CUSTOMER), sqlite=["SCAN event_lab"],
         postgresql=["Seq Scan on event_lab"], sqlite_absent=["idx_event_lab_customer"],
         postgresql_absent=["idx_event_lab_customer"]),
    plan("rewritten-equality", CUSTOMER_7, (*LAB, IDX_CUSTOMER),
         sqlite=["SEARCH event_lab USING INDEX idx_event_lab_customer (customer_no=?)"],
         postgresql=["idx_event_lab_customer"], postgresql_absent=["Seq Scan"]),
    plan("function-on-column", FUNCTION, (*LAB, IDX_CODE), sqlite=["SCAN event_lab"],
         postgresql=["Seq Scan on event_lab"], sqlite_absent=["idx_event_lab_code"],
         postgresql_absent=["idx_event_lab_code"]),
    plan("range-rewrite", RANGE, (*LAB, IDX_CODE),
         sqlite=["SEARCH event_lab USING INDEX idx_event_lab_code (customer_code>? AND customer_code<?)"],
         postgresql=["idx_event_lab_code"], postgresql_absent=["Seq Scan"]),
    # keyset-pagination
    plan("offset-plan", OFFSET_PAGE, (*LAB, IDX_ID), sqlite=["SCAN event_lab USING INDEX idx_event_lab_id"]),
    plan("keyset-plan", KEYSET_PAGE, (*LAB, IDX_ID),
         sqlite=["SEARCH event_lab USING INDEX idx_event_lab_id (event_id>?)"],
         postgresql=["idx_event_lab_id", "Index Cond: (event_id > 15000)"]),
    plan("keyset-ties-plan", KEYSET_TIES, (*LAB, IDX_AMOUNT_ID),
         sqlite=["idx_event_lab_amount_id ((amount_cents,event_id)>(?,?))"],
         postgresql=["idx_event_lab_amount_id", "ROW(amount_cents, event_id) > ROW(0, 10000)"]),
    # statistics-maintenance
    plan("before-analyze", STATUS_OK, (*LAB, IDX_STATUS), sqlite=["idx_event_lab_status"],
         postgresql=["idx_event_lab_status"]),
    plan("after-analyze", STATUS_OK, (*LAB, IDX_STATUS, ANALYZE), sqlite=["idx_event_lab_status"],
         postgresql=["Seq Scan on event_lab"], postgresql_absent=["idx_event_lab_status"]),
)


def check_plan(engine, check, text):
    for fragment in check[engine]:
        if fragment not in text:
            raise RuntimeError(f"{engine} plan {check['name']}: missing {fragment!r} in {text!r}")
    for fragment in check[engine + "_absent"]:
        if fragment in text:
            raise RuntimeError(f"{engine} plan {check['name']}: unexpected {fragment!r} in {text!r}")


def sqlite_plan(check):
    connection = sqlite3.connect(":memory:")
    try:
        connection.execute("PRAGMA foreign_keys = ON")
        for script in dataset_sql():
            connection.executescript(script)
        for statement in check["setup"]:
            connection.execute(statement)
        return "\n".join(row[-1] for row in connection.execute(check["sqlite_statement"]).fetchall())
    finally:
        connection.close()


def run_sqlite_plans(prefix, plans=None):
    for check in PLANS if plans is None else plans:
        if check["sqlite"] is None:
            continue
        check_plan("sqlite", check, sqlite_plan(check))
        print(f"{prefix} SQLite plan {check['name']}: PASS")


def postgres_plans(plans=None):
    checks = [c for c in (PLANS if plans is None else plans) if c["postgresql"] is not None]
    parts = postgres_prelude()
    for check in checks:
        parts.append("SAVEPOINT plan_check;")
        parts.extend(statement + ";" for statement in check["setup"])
        parts.append(f"SELECT 'plan:{check['name']}';")
        parts.append(check["postgresql_statement"] + ";")
        parts.append("ROLLBACK TO SAVEPOINT plan_check;")
    parts.append("ROLLBACK;")
    return checks, "\n".join(parts) + "\n"


def run_postgres_plans(prefix, plans=None):
    located = shutil.which("psql")
    if located is None:
        raise RuntimeError("required client missing: psql")
    checks, script = postgres_plans(plans)
    result = psql(str(Path(located).absolute()), script)
    if result.returncode != 0 or result.stderr.strip():
        raise RuntimeError("unexpected psql failure: " + result.stderr.strip())
    texts, current = {}, None
    for line in result.stdout.splitlines():
        if line.startswith("plan:"):
            current = line[5:]
            texts[current] = []
        elif current is not None:
            texts[current].append(line)
    for check in checks:
        check_plan("postgresql", check, "\n".join(texts.get(check["name"], [])))
        print(f"{prefix} PostgreSQL plan {check['name']}: PASS")


def run(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    print("M09 OS: " + platform.platform())
    print("M09 SQLite: " + sqlite3.sqlite_version)
    run_sqlite(CASES, "M09")
    run_sqlite_plans("M09")
    if "--postgres" in argv:
        run_postgres(CASES, "M09")
        run_postgres_plans("M09")
    print("Only fixed M09 statements and stable plan fragments tested; costs, timings and plan choices"
          " on other versions or data sizes remain unverified.")


if __name__ == "__main__":
    run()
