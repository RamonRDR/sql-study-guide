import json
import re
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import m01_smoke, sql_cases
from scripts.sql_cases import Error

ROOT = Path(__file__).resolve().parent.parent


def squeeze(text):
    return re.sub(r"\s+", "", text)


class M01SmokeTests(unittest.TestCase):
    def test_sqlite_cases_pass(self):
        with patch("builtins.print"):
            sql_cases.run_sqlite(m01_smoke.CASES, "M01")

    def test_every_case_covers_both_engines_or_is_marked_specific(self):
        for case in m01_smoke.CASES:
            with self.subTest(case=case["name"]):
                self.assertIn("sqlite", case)
                self.assertIn("postgresql", case)
                self.assertFalse(case["sqlite"] is None and case["postgresql"] is None)

    def test_statements_appear_verbatim_in_every_locale(self):
        manifest = json.loads((ROOT / "curriculum" / "manifest.json").read_text(encoding="utf-8"))
        for locale in ("en", "pt-BR", "es"):
            lessons = squeeze("".join(
                (ROOT / entry["localizedPaths"][locale]).read_text(encoding="utf-8")
                for entry in manifest["modules"][1]["entries"]))
            for case in m01_smoke.CASES:
                for statement in (*case.get("setup", ()), case["sql"]):
                    with self.subTest(locale=locale, case=case["name"], statement=statement):
                        self.assertIn(squeeze(statement + ";"), lessons)

    def test_wrong_expectation_is_reported(self):
        case = {"name": "wrong", "sql": "SELECT 1", "sqlite": [("2",)]}
        with self.assertRaisesRegex(RuntimeError, "wrong"):
            sql_cases.sqlite_case(case)

    def test_unexpected_error_is_reported(self):
        case = {"name": "broken", "sql": "SELECT * FROM missing_table", "sqlite": [("1",)]}
        with self.assertRaisesRegex(RuntimeError, "unexpected error"):
            sql_cases.sqlite_case(case)

    def test_missing_expected_error_is_reported(self):
        case = {"name": "no-error", "sql": "SELECT 1", "sqlite": Error("constraint")}
        with self.assertRaises(RuntimeError):
            sql_cases.sqlite_case(case)

    def test_null_rendering(self):
        self.assertEqual(sql_cases.text_rows([(None, 1, "a")]), [("NULL", "1", "a")])

    def test_postgres_scripts_roll_back_in_temp_schema(self):
        success = sql_cases.success_script(m01_smoke.CASES[:2])
        self.assertIn("SET LOCAL search_path TO pg_temp;", success)
        self.assertEqual(success.count("ROLLBACK TO SAVEPOINT lesson_case;"), 2)
        self.assertTrue(success.rstrip().endswith("ROLLBACK;"))
        for case in m01_smoke.CASES:
            self.assertNotIn("COMMIT", sql_cases.error_script(case).upper())

    def test_parse_cases_splits_fields(self):
        output = "case:a\nx\0y\ncase:b\nNULL\0t\n"
        self.assertEqual(sql_cases.parse_cases(output), {"a": [("x", "y")], "b": [("NULL", "t")]})

    def test_postgres_expected_error_must_match(self):
        completed = type("Completed", (), {"returncode": 3, "stdout": "",
                                           "stderr": "ERROR:  something else"})()
        case = {"name": "dup", "sql": "SELECT 1", "sqlite": None,
                "postgresql": Error("duplicate key")}
        with patch("scripts.sql_cases.shutil.which", return_value="/usr/bin/psql"), \
                patch("scripts.sql_cases.subprocess.run", return_value=completed):
            with self.assertRaisesRegex(RuntimeError, "duplicate key"):
                sql_cases.run_postgres([case], "T")


if __name__ == "__main__":
    unittest.main()
