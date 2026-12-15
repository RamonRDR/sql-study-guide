"""M12 SQL reference checks on disposable databases. Not a compatibility certification.

Every verified SQLite and PostgreSQL variant of curriculum/reference-catalog.json
runs through the shared case runner on a fresh copy of the practice dataset:
an in-memory SQLite database, or rolled-back statements in the PostgreSQL
temporary schema. Documentary and unsupported variants are not executed; the
catalog validator checks that they name their evidence or carry a note.
Generated reference pages are never executed.
"""
import platform
import sqlite3
import sys

from scripts import sql_cases
from scripts.reference_catalog import validate_repository
from scripts.validate import ROOT
from scripts.validate_curriculum import parse_json

def expectation(variant):
    expected = variant["expected"]
    if "error" in expected:
        return sql_cases.Error(expected["error"])
    return [tuple(row) for row in expected["rows"]]


def build_cases(catalog):
    """One case per verified variant; identical variants share one case."""
    cases = []
    for record in catalog["records"]:
        _, sqlite, postgresql = record["variants"]
        verified = [v for v in (sqlite, postgresql) if v["status"] == "verified"]
        shared = (len(verified) == 2 and sqlite.get("setup") == postgresql.get("setup")
                  and sqlite["example"] == postgresql["example"])
        groups = [verified] if shared else [[v] for v in verified]
        for group in groups:
            case = {"name": record["intentId"], "setup": list(group[0].get("setup", [])),
                    "sql": group[0]["example"], "sqlite": None, "postgresql": None}
            for variant in group:
                case[variant["engine"]] = expectation(variant)
            cases.append(case)
    return cases


def load_cases():
    errors = validate_repository()
    if errors:
        raise RuntimeError("reference catalog invalid: " + "; ".join(errors[:5]))
    catalog = parse_json((ROOT / "curriculum/reference-catalog.json").read_text(encoding="utf-8"))
    return build_cases(catalog)


def run(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    print("M12 OS:", platform.platform())
    print("M12 SQLite:", sqlite3.sqlite_version)
    print("M12 Python:", platform.python_version())
    cases = load_cases()
    sql_cases.run_sqlite(cases, "M12")
    if "--postgres" in argv:
        sql_cases.run_postgres(cases, "M12")
    print("Only verified M12 reference variants tested; documentary variants name their evidence.")


if __name__ == "__main__":
    run()
