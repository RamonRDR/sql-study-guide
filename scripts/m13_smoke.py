"""M13 quiz checks and SQL exercise solutions on disposable databases. Not a compatibility certification.

Every quiz check and every exercise reference solution in
curriculum/assessment-catalog.json runs through the shared case runner on a
fresh copy of the practice dataset: an in-memory SQLite database, or
rolled-back statements in the PostgreSQL temporary schema. Results are compared
as text with the catalog. When an exercise says row order does not matter, the
solution is wrapped in an outer ORDER BY over every column, so the comparison
stays deterministic. Generated pages are never executed.
"""
import platform
import sqlite3
import sys

from scripts import sql_cases
from scripts.assessment_catalog import CATALOG, validate_repository
from scripts.validate import ROOT
from scripts.validate_curriculum import parse_json


def comparable(sql, columns, ordered):
    if ordered:
        return sql
    keys = ", ".join(str(i + 1) for i in range(len(columns)))
    return f"SELECT * FROM ({sql}) AS result ORDER BY {keys}"


def build_cases(catalog):
    """One case per quiz check; one per exercise solution, shared when both engines use the same SQL."""
    cases = []
    for record in catalog["records"]:
        if record["kind"] == "quiz":
            if "check" in record:
                rows = [tuple(row) for row in record["check"]["rows"]]
                cases.append({"name": record["id"], "setup": list(record["check"].get("setup", [])),
                              "sql": record["check"]["sql"], "sqlite": rows, "postgresql": rows})
            continue
        rows = [tuple(row) for row in record["expected"]["rows"]]
        solutions = record["solutions"]
        engines = [("sqlite", "postgresql")] if solutions["sqlite"] == solutions["postgresql"] \
            else [("sqlite",), ("postgresql",)]
        for group in engines:
            case = {"name": record["id"], "setup": list(record.get("setup", [])),
                    "sql": comparable(solutions[group[0]], record["columns"], record["ordered"]),
                    "sqlite": None, "postgresql": None}
            for engine in group:
                case[engine] = rows
            cases.append(case)
    return cases


def load_cases():
    errors = validate_repository()
    if errors:
        raise RuntimeError("assessment catalog invalid: " + "; ".join(errors[:5]))
    return build_cases(parse_json((ROOT / CATALOG).read_text(encoding="utf-8")))


def run(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    print("M13 OS:", platform.platform())
    print("M13 SQLite:", sqlite3.sqlite_version)
    print("M13 Python:", platform.python_version())
    cases = load_cases()
    sql_cases.run_sqlite(cases, "M13")
    if "--postgres" in argv:
        sql_cases.run_postgres(cases, "M13")
    print("Only M13 quiz checks and exercise reference solutions tested; answers without a check are reviewed.")


if __name__ == "__main__":
    run()
