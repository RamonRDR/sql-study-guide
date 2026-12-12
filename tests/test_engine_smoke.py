import sqlite3
import subprocess
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import postgres_smoke, sqlite_smoke


class SQLiteSmokeTests(unittest.TestCase):
    def test_fixed_statements_verify_expected_rows(self):
        connection = sqlite3.connect(":memory:")
        try:
            self.assertEqual(sqlite_smoke.check(connection), sqlite_smoke.EXPECTED)
        finally:
            connection.close()

    def test_run_reports_actual_version(self):
        with patch("builtins.print") as output:
            sqlite_smoke.run()
        lines = [call.args[0] for call in output.call_args_list]
        self.assertIn("SQLite: version=" + sqlite3.sqlite_version, lines)

    def test_version_parsing(self):
        self.assertEqual(sqlite_smoke.parse_version("3.35.0"), (3, 35, 0))
        self.assertEqual(sqlite_smoke.parse_version("3.45"), (3, 45, 0))
        for bad in ("", "3", "3.x.1", "three.35"):
            with self.subTest(bad=bad), self.assertRaises(RuntimeError):
                sqlite_smoke.parse_version(bad)

    def test_old_version_fails_before_execution(self):
        with patch("scripts.sqlite_smoke.sqlite3.connect") as connect, \
             patch("builtins.print"):
            with self.assertRaisesRegex(RuntimeError, "3.35.0 minimum"):
                sqlite_smoke.run("3.34.1")
        connect.assert_not_called()

    def test_minimum_version_is_accepted(self):
        with patch("builtins.print"):
            sqlite_smoke.run("3.35.0")

    def test_wrong_result_is_rejected(self):
        connection = sqlite3.connect(":memory:")
        try:
            with patch.object(sqlite_smoke, "EXPECTED", [("A-1", 5, 1)]):
                with self.assertRaisesRegex(RuntimeError, "unexpected SQLite result"):
                    sqlite_smoke.check(connection)
        finally:
            connection.close()

    def test_check_constraint_must_reject(self):
        connection = sqlite3.connect(":memory:")
        try:
            relaxed = (sqlite_smoke.STATEMENTS[0].replace(" CHECK (stock >= 0)", ""),) + \
                sqlite_smoke.STATEMENTS[1:]
            with patch.object(sqlite_smoke, "STATEMENTS", relaxed):
                with self.assertRaisesRegex(RuntimeError, "CHECK constraint"):
                    sqlite_smoke.check(connection)
        finally:
            connection.close()


class PostgresSmokeTests(unittest.TestCase):
    VALID = "160015\nA-1|7|1\nB-2|3|2\n2\n"

    def test_parse_valid_output(self):
        self.assertEqual(postgres_smoke.parse(self.VALID), 160015)

    def test_parse_rejects_old_server(self):
        with self.assertRaisesRegex(RuntimeError, "older than 160000"):
            postgres_smoke.parse(self.VALID.replace("160015", "150008"))

    def test_parse_rejects_missing_version(self):
        for output in ("", "A-1|7|1\n", "sixteen\nA-1|7|1\n"):
            with self.subTest(output=output), \
                 self.assertRaisesRegex(RuntimeError, "version evidence"):
                postgres_smoke.parse(output)

    def test_parse_rejects_unexpected_rows(self):
        with self.assertRaisesRegex(RuntimeError, "unexpected PostgreSQL result"):
            postgres_smoke.parse("160015\nA-1|5|1\nB-2|3|2\n2\n")

    def test_expected_major_is_enforced(self):
        self.assertEqual(postgres_smoke.parse(self.VALID, 16), 160015)
        with self.assertRaisesRegex(RuntimeError, "does not match expected 16"):
            postgres_smoke.parse(self.VALID.replace("160015", "180007"), 16)

    def test_expected_major_variable(self):
        name = postgres_smoke.EXPECT_MAJOR_VARIABLE
        self.assertIsNone(postgres_smoke.expected_major({}))
        self.assertIsNone(postgres_smoke.expected_major({name: ""}))
        self.assertEqual(postgres_smoke.expected_major({name: "16"}), 16)
        for bad in ("16.4", "x", "-16"):
            with self.subTest(bad=bad), self.assertRaisesRegex(RuntimeError, "integer major"):
                postgres_smoke.expected_major({name: bad})

    def test_script_is_rolled_back_and_fail_fast(self):
        statements = postgres_smoke.SCRIPT.strip().splitlines()
        self.assertEqual(statements[0], "\\set ON_ERROR_STOP on")
        self.assertIn("BEGIN;", statements)
        self.assertEqual(statements[-1], "ROLLBACK;")
        self.assertIn("CREATE TEMP TABLE", postgres_smoke.SCRIPT)
        self.assertNotIn("COMMIT", postgres_smoke.SCRIPT.upper())

    def test_command_is_fixed_and_reads_stdin(self):
        argv = postgres_smoke.command("/usr/bin/psql")
        self.assertEqual(argv[0], "/usr/bin/psql")
        self.assertIn("-X", argv)  # ignore user psqlrc
        self.assertEqual(argv[-2:], ["-f", "-"])
        self.assertIn("ON_ERROR_STOP=1", argv)

    def test_missing_client_fails(self):
        with patch("scripts.postgres_smoke.shutil.which", return_value=None), \
             patch("scripts.postgres_smoke.subprocess.run") as invoke:
            with self.assertRaisesRegex(RuntimeError, "psql"):
                postgres_smoke.run()
        invoke.assert_not_called()

    def test_symlinked_client_name_is_preserved(self):
        responses = [subprocess.CompletedProcess([], 0, "psql (PostgreSQL) 16.4\n", ""),
                     subprocess.CompletedProcess([], 0, self.VALID, "")]
        with patch("scripts.postgres_smoke.shutil.which", return_value="/usr/bin/psql"), \
             patch.dict("os.environ", {postgres_smoke.EXPECT_MAJOR_VARIABLE: "16"}), \
             patch("scripts.postgres_smoke.subprocess.run", side_effect=responses) as invoke, \
             patch("scripts.postgres_smoke.platform.platform", return_value="fixture-OS"), \
             patch("builtins.print"):
            postgres_smoke.run()
        self.assertEqual(invoke.call_count, 2)
        first, second = invoke.call_args_list
        # Absolute but unresolved: the invoked name survives (no symlink resolution).
        expected = str(Path("/usr/bin/psql").absolute())
        self.assertEqual(first.args[0][0], expected)
        self.assertEqual(second.args[0][0], expected)
        self.assertEqual(Path(expected).name, "psql")
        self.assertEqual(second.kwargs["input"], postgres_smoke.SCRIPT)
        self.assertTrue(second.kwargs["check"])

    def test_stderr_is_rejected(self):
        responses = [subprocess.CompletedProcess([], 0, "psql (PostgreSQL) 16.4\n", ""),
                     subprocess.CompletedProcess([], 0, self.VALID, "WARNING: x\n")]
        with patch("scripts.postgres_smoke.shutil.which", return_value="/usr/bin/psql"), \
             patch("scripts.postgres_smoke.subprocess.run", side_effect=responses), \
             patch("scripts.postgres_smoke.platform.platform", return_value="fixture-OS"), \
             patch("builtins.print"):
            with self.assertRaisesRegex(RuntimeError, "stderr"):
                postgres_smoke.run()


if __name__ == "__main__":
    unittest.main()
