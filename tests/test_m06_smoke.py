import json
import re
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import m06_smoke, sql_cases

ROOT = Path(__file__).resolve().parent.parent


def squeeze(text):
    return re.sub(r"\s+", "", text)


class M06SmokeTests(unittest.TestCase):
    def test_sqlite_cases_pass(self):
        with patch("builtins.print"):
            sql_cases.run_sqlite(m06_smoke.CASES, "M06")

    def test_cases_continue_in_one_sqlite_connection(self):
        sql_cases.sqlite_sequence(m06_smoke.CASES)

    def test_case_names_are_unique_and_cover_an_engine(self):
        names = [case["name"] for case in m06_smoke.CASES]
        self.assertEqual(len(names), len(set(names)))
        for case in m06_smoke.CASES:
            self.assertFalse(case["sqlite"] is None and case["postgresql"] is None, case["name"])

    def test_statements_appear_verbatim_in_every_locale(self):
        manifest = json.loads((ROOT / "curriculum" / "manifest.json").read_text(encoding="utf-8"))
        for locale in ("en", "pt-BR", "es"):
            lessons = squeeze("".join(
                (ROOT / entry["localizedPaths"][locale]).read_text(encoding="utf-8")
                for entry in manifest["modules"][6]["entries"]))
            for case in m06_smoke.CASES:
                for statement in (*case.get("setup", ()), case["sql"]):
                    with self.subTest(locale=locale, case=case["name"]):
                        self.assertIn(squeeze(statement + ";"), lessons)

    def test_engine_differences_are_declared(self):
        differing = {c["name"] for c in m06_smoke.CASES if c["sqlite"] != c["postgresql"]}
        self.assertTrue({"loose-type-insert", "default-keyword", "alter-column-type", "drop-with-dependent-view",
                         "simple-view-update", "add-stored-column"} <= differing)


if __name__ == "__main__":
    unittest.main()
