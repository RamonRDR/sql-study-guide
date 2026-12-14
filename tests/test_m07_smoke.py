import json
import re
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import m07_smoke, sql_cases

ROOT = Path(__file__).resolve().parent.parent
HARNESS_ONLY = {"SAVEPOINT session_start", "ROLLBACK TO SAVEPOINT session_start"}


def squeeze(text):
    return re.sub(r"\s+", "", text)


def published_statements():
    for case in m07_smoke.CASES:
        for statement in (*case.get("setup", ()), case["sql"]):
            yield case["name"], statement
    for name, steps in m07_smoke.SQLITE_SESSIONS:
        for _, statement, _ in steps:
            yield name, statement
    for name, statements, _, _ in m07_smoke.POSTGRESQL_SESSIONS:
        for statement in statements:
            if statement not in HARNESS_ONLY:
                yield name, statement
    for name, statements, _, _ in m07_smoke.POSTGRESQL_BARE_SESSIONS:
        for statement in statements:
            yield name, statement
    for begin, _ in m07_smoke.POSTGRESQL_ISOLATION:
        yield "isolation", begin
    yield "isolation", m07_smoke.ISOLATION_QUERY


class M07SmokeTests(unittest.TestCase):
    def test_sqlite_cases_pass(self):
        with patch("builtins.print"):
            sql_cases.run_sqlite(m07_smoke.CASES, "M07")

    def test_sqlite_sessions_pass(self):
        with patch("builtins.print"):
            m07_smoke.run_sqlite_sessions("M07")

    def test_case_names_are_unique_and_cover_an_engine(self):
        names = [case["name"] for case in m07_smoke.CASES] + [name for name, _ in m07_smoke.SQLITE_SESSIONS]
        names += [name for name, *_ in m07_smoke.POSTGRESQL_SESSIONS]
        names += [name for name, *_ in m07_smoke.POSTGRESQL_BARE_SESSIONS]
        self.assertEqual(len(names), len(set(names)))
        for case in m07_smoke.CASES:
            self.assertFalse(case["sqlite"] is None and case["postgresql"] is None, case["name"])

    def test_statements_appear_verbatim_in_every_locale(self):
        manifest = json.loads((ROOT / "curriculum" / "manifest.json").read_text(encoding="utf-8"))
        for locale in ("en", "pt-BR", "es"):
            lessons = squeeze("".join(
                (ROOT / entry["localizedPaths"][locale]).read_text(encoding="utf-8")
                for entry in manifest["modules"][7]["entries"]))
            for name, statement in published_statements():
                with self.subTest(locale=locale, case=name):
                    self.assertIn(squeeze(statement + ";"), lessons)

    def test_engine_differences_are_declared(self):
        differing = {c["name"] for c in m07_smoke.CASES if c["sqlite"] != c["postgresql"]}
        self.assertTrue({"insert-without-columns", "truncate", "upsert-same-key-twice", "returning-in-cte",
                         "postgresql-for-update"} <= differing)


if __name__ == "__main__":
    unittest.main()
