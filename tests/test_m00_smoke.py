import json
import re
import sqlite3
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import m00_smoke

ROOT = Path(__file__).resolve().parent.parent


class M00SmokeTests(unittest.TestCase):
    def test_sqlite_cases_pass(self):
        with patch("builtins.print"):
            m00_smoke.run_sqlite()

    def test_dataset_recreation_is_idempotent_and_consistent(self):
        connection = sqlite3.connect(":memory:")
        connection.execute("PRAGMA foreign_keys = ON")
        schema, seed = m00_smoke.dataset_sql()
        counts = []
        for _ in range(2):
            connection.executescript(schema)
            connection.executescript(seed)
            counts.append([connection.execute("SELECT COUNT(*) FROM " + t).fetchone()[0]
                           for t in m00_smoke.TABLES])
        self.assertEqual(counts[0], counts[1])
        self.assertEqual(connection.execute("PRAGMA foreign_key_check").fetchall(), [])
        connection.close()

    def test_constraints_reject_invalid_rows(self):
        connection = sqlite3.connect(":memory:")
        connection.execute("PRAGMA foreign_keys = ON")
        for script in m00_smoke.dataset_sql():
            connection.executescript(script)
        invalid = (
            "INSERT INTO products VALUES (99, 'BAD-1', 'x', 999, 1, 100, 1)",
            "INSERT INTO products VALUES (99, 'BAD-1', 'x', 1, 1, -1, 1)",
            "INSERT INTO orders VALUES (99, 1, '2026-02-01', 'lost')",
            "INSERT INTO stock_movements VALUES (99, 1, 1, '2026-02-01', 0, 'receipt')",
            "INSERT INTO customers VALUES (99, 'x', 'ana@example.com')",
        )
        for statement in invalid:
            with self.subTest(statement=statement):
                with self.assertRaises(sqlite3.IntegrityError):
                    connection.execute(statement)
        connection.close()

    def test_dataset_has_no_real_contact_domains(self):
        _, seed = m00_smoke.dataset_sql()
        addresses = re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+", seed)
        self.assertEqual(len(addresses), 5)
        for address in addresses:
            self.assertTrue(address.endswith("@example.com"), address)

    def test_published_examples_match_smoke_cases(self):
        manifest = json.loads((ROOT / "curriculum" / "manifest.json").read_text(encoding="utf-8"))
        lessons = "".join((ROOT / path).read_text(encoding="utf-8")
                          for entry in manifest["modules"][0]["entries"]
                          for path in entry["localizedPaths"].values())
        for name, statement, _ in m00_smoke.CASES:
            if name == "table-counts":
                continue
            with self.subTest(case=name):
                self.assertIn(statement + ";", lessons)

    def test_postgres_script_is_rolled_back_in_temp_schema(self):
        script = m00_smoke.postgres_script()
        self.assertIn("SET LOCAL search_path TO pg_temp;", script)
        self.assertTrue(script.rstrip().endswith("ROLLBACK;"))
        self.assertNotIn("COMMIT", script.upper())

    def test_parse_postgres_groups_rows_by_case(self):
        output = "case:greeting\nhello, SQL\ncase:first-products\nA|b c|1\nB|d|2\n"
        self.assertEqual(m00_smoke.parse_postgres(output),
                         {"greeting": [("hello, SQL",)],
                          "first-products": [("A", "b c", "1"), ("B", "d", "2")]})
        with self.assertRaises(RuntimeError):
            m00_smoke.parse_postgres("stray\ncase:greeting\n")

    def test_postgres_mismatch_is_reported(self):
        completed = type("Completed", (), {"stdout": "case:greeting\nwrong\n", "stderr": ""})()
        with patch("scripts.m00_smoke.shutil.which", return_value="/usr/bin/psql"), \
                patch("scripts.m00_smoke.subprocess.run", return_value=completed):
            with self.assertRaisesRegex(RuntimeError, "greeting"):
                m00_smoke.run_postgres()


if __name__ == "__main__":
    unittest.main()
