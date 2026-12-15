import json
import re
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import m09_smoke, sql_cases

ROOT = Path(__file__).resolve().parent.parent


def squeeze(text):
    return re.sub(r"\s+", "", text)


class M09SmokeTests(unittest.TestCase):
    def test_sqlite_cases_pass(self):
        with patch("builtins.print"):
            sql_cases.run_sqlite(m09_smoke.CASES, "M09")

    def test_sqlite_plans_pass(self):
        with patch("builtins.print"):
            m09_smoke.run_sqlite_plans("M09")

    def test_cases_continue_in_one_sqlite_connection(self):
        sql_cases.sqlite_sequence(m09_smoke.CASES)

    def test_names_are_unique_and_cover_an_engine(self):
        for checks in (m09_smoke.CASES, m09_smoke.PLANS):
            names = [check["name"] for check in checks]
            self.assertEqual(len(names), len(set(names)))
            for check in checks:
                self.assertFalse(check["sqlite"] is None and check["postgresql"] is None, check["name"])

    def test_plan_checks_assert_no_costs_or_timings(self):
        for check in m09_smoke.PLANS:
            self.assertIn("COSTS OFF", check["postgresql_statement"], check["name"])
            for fragment in (*(check["sqlite"] or ()), *(check["postgresql"] or ())):
                self.assertNotIn("cost=", fragment)
                self.assertNotIn("time=", fragment)

    def test_statements_appear_verbatim_in_every_locale(self):
        manifest = json.loads((ROOT / "curriculum" / "manifest.json").read_text(encoding="utf-8"))
        statements = []
        for case in m09_smoke.CASES:
            statements.extend((*case.get("setup", ()), case["sql"]))
        for check in m09_smoke.PLANS:
            statements.extend(check["setup"])
            if check["sqlite"] is not None:
                statements.append(check["sqlite_statement"])
            if check["postgresql"] is not None:
                statements.append(check["postgresql_statement"])
        for locale in ("en", "pt-BR", "es"):
            lessons = squeeze("".join(
                (ROOT / entry["localizedPaths"][locale]).read_text(encoding="utf-8")
                for entry in manifest["modules"][9]["entries"]))
            for statement in statements:
                with self.subTest(locale=locale, statement=statement[:60]):
                    self.assertIn(squeeze(statement + ";"), lessons)

    def test_engine_differences_are_declared(self):
        differing = {c["name"] for c in m09_smoke.CASES if c["sqlite"] != c["postgresql"]}
        self.assertTrue({"alias-in-where", "runtime-division", "sqlite-stat1",
                         "postgresql-reltuples-before", "postgresql-status-statistics"} <= differing)


if __name__ == "__main__":
    unittest.main()
