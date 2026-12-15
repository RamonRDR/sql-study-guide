import json
import re
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import m10_smoke, sql_cases

ROOT = Path(__file__).resolve().parent.parent


def squeeze(text):
    return re.sub(r"\s+", "", text)


def lessons(locale):
    manifest = json.loads((ROOT / "curriculum" / "manifest.json").read_text(encoding="utf-8"))
    return "".join((ROOT / entry["localizedPaths"][locale]).read_text(encoding="utf-8")
                   for entry in manifest["modules"][10]["entries"])


class M10SmokeTests(unittest.TestCase):
    def test_sqlite_cases_pass(self):
        with patch("builtins.print"):
            sql_cases.run_sqlite(m10_smoke.CASES, "M10")

    def test_cases_continue_in_one_sqlite_connection(self):
        sql_cases.sqlite_sequence(m10_smoke.CASES)

    def test_python_snippets_pass(self):
        with patch("builtins.print"):
            m10_smoke.run_python_snippets("M10")

    def test_sqlite_backup_file_steps_pass(self):
        with patch("builtins.print"):
            m10_smoke.run_sqlite_file_steps("M10")

    def test_names_are_unique_and_cover_an_engine(self):
        names = [case["name"] for case in m10_smoke.CASES]
        names += [snippet[0] for snippet in m10_smoke.PYTHON_SNIPPETS]
        names += [script[0] for script in m10_smoke.PSQL_SCRIPTS]
        self.assertEqual(len(names), len(set(names)))
        for case in m10_smoke.CASES:
            self.assertFalse(case["sqlite"] is None and case["postgresql"] is None, case["name"])

    def test_examples_appear_verbatim_in_every_locale(self):
        examples = []
        for case in m10_smoke.CASES:
            examples.extend(statement + ";" for statement in (*case.get("setup", ()), case["sql"]))
        examples.extend(statement + ";" for statement in m10_smoke.ROLE_STATEMENTS)
        examples.append(m10_smoke.VACUUM_INTO + ";")
        for _, codes, output, _ in m10_smoke.PYTHON_SNIPPETS:
            examples.extend(codes)
            examples.append(output)
        examples.extend(script[1] for script in m10_smoke.PSQL_SCRIPTS)
        examples.append(m10_smoke.EXPORT_FILE[1])
        examples.append(m10_smoke.REQUIRED_SETTING_MESSAGE)
        for locale in ("en", "pt-BR", "es"):
            text = squeeze(lessons(locale))
            for example in examples:
                with self.subTest(locale=locale, example=example[:60]):
                    self.assertIn(squeeze(example), text)

    def test_snippets_hold_no_real_secret(self):
        for _, codes, _, _ in m10_smoke.PYTHON_SNIPPETS:
            for code in codes:
                self.assertNotIn("print(password", code)
                self.assertNotRegex(code, r"password\s*=\s*['\"]")

    def test_roles_requirement_is_explicit(self):
        self.assertTrue(m10_smoke.roles_required({"SQL_GUIDE_REQUIRE_PG_ROLES": "1"}))
        self.assertFalse(m10_smoke.roles_required({}))

    def test_session_statements_map_transaction_control(self):
        mapped = m10_smoke.session_statements(("BEGIN", "SELECT 1", "ROLLBACK"))
        self.assertEqual(mapped, ["SAVEPOINT session_start;", "SELECT 1;", "ROLLBACK TO SAVEPOINT session_start;"])

    def test_engine_differences_are_declared(self):
        differing = {c["name"] for c in m10_smoke.CASES if c["sqlite"] != c["postgresql"]}
        self.assertTrue({"sqlite-masked-emails", "postgresql-masked-emails", "postgresql-prepared-lookup",
                         "integrity-check", "postgresql-password-encryption"} <= differing)


if __name__ == "__main__":
    unittest.main()
