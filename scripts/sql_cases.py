"""Fixed lesson SQL cases on disposable databases. Not a compatibility certification.

Each case runs on a fresh copy of the inventory dataset: an in-memory SQLite
database, or a PostgreSQL session whose objects live in the temporary schema
inside a transaction that is rolled back (or aborted by the expected error).
Lesson Markdown is never executed; only the statements defined in code are.

A case is a dict: name, optional setup (statements), sql (one statement), and
per-engine expectations under "sqlite" and "postgresql": a list of rows (each
a tuple of text values, NULL rendered as "NULL"), Error("text") for a statement
that must fail with a message containing text, or None to skip that engine.
"""
import shutil
import sqlite3
import subprocess
from pathlib import Path

from scripts import postgres_smoke
from scripts.m00_smoke import dataset_sql

NULL = "NULL"
SEPARATOR = "\0"


class Error:
    def __init__(self, text):
        self.text = text

    def __repr__(self):
        return "Error(" + repr(self.text) + ")"


def text_rows(rows):
    return [tuple(NULL if value is None else str(value) for value in row) for row in rows]


def sqlite_case(case):
    expected = case.get("sqlite")
    connection = sqlite3.connect(":memory:")
    try:
        connection.execute("PRAGMA foreign_keys = ON")
        for script in dataset_sql():
            connection.executescript(script)
        for statement in case.get("setup", ()):
            connection.execute(statement)
        try:
            rows = text_rows(connection.execute(case["sql"]).fetchall())
        except sqlite3.Error as exc:
            if isinstance(expected, Error) and expected.text in str(exc):
                return "error: " + str(exc)
            raise RuntimeError(f"SQLite {case['name']}: unexpected error {exc}") from exc
        if rows != expected:
            raise RuntimeError(f"SQLite {case['name']}: unexpected result {rows!r}")
        return f"{len(rows)} row(s)"
    finally:
        connection.close()


def sqlite_sequence(cases):
    """Run the SQLite cases in order in one connection, as a learner would."""
    connection = sqlite3.connect(":memory:")
    try:
        connection.execute("PRAGMA foreign_keys = ON")
        for script in dataset_sql():
            connection.executescript(script)
        for case in cases:
            expected = case.get("sqlite")
            if expected is None:
                continue
            try:
                for statement in case.get("setup", ()):
                    connection.execute(statement)
                rows = text_rows(connection.execute(case["sql"]).fetchall())
            except sqlite3.Error as exc:
                if isinstance(expected, Error) and expected.text in str(exc):
                    continue
                raise RuntimeError(f"SQLite sequence {case['name']}: unexpected error {exc}") from exc
            if rows != expected:
                raise RuntimeError(f"SQLite sequence {case['name']}: unexpected result {rows!r}")
    finally:
        connection.close()


def run_sqlite(cases, prefix):
    for case in cases:
        if case.get("sqlite") is None:
            continue
        print(f"{prefix} SQLite {case['name']}: {sqlite_case(case)}; PASS")


def postgres_prelude():
    schema, seed = dataset_sql()
    return ["\\set ON_ERROR_STOP on", "\\pset null " + NULL, "\\pset fieldsep_zero on",
            "SET client_min_messages TO warning;", "BEGIN;",
            "SET LOCAL search_path TO pg_temp;", schema, seed]


def success_script(cases):
    parts = postgres_prelude()
    for case in cases:
        parts.append("SAVEPOINT lesson_case;")
        parts.extend(statement + ";" for statement in case.get("setup", ()))
        parts.append(f"SELECT 'case:{case['name']}';")
        parts.append(case["sql"] + ";")
        parts.append("ROLLBACK TO SAVEPOINT lesson_case;")
    parts.append("ROLLBACK;")
    return "\n".join(parts) + "\n"


def error_script(case):
    parts = postgres_prelude()
    parts.extend(statement + ";" for statement in case.get("setup", ()))
    parts.append(case["sql"] + ";")
    parts.append("ROLLBACK;")
    return "\n".join(parts) + "\n"


def parse_cases(output):
    results = {}
    current = None
    for line in output.splitlines():
        if line.startswith("case:"):
            current = line[5:]
            results[current] = []
        elif line:
            if current is None:
                raise RuntimeError("unexpected psql output before first case: " + line)
            results[current].append(tuple(line.split(SEPARATOR)))
    return results


def psql(executable, script):
    return subprocess.run(postgres_smoke.command(executable), input=script,
                          capture_output=True, text=True, timeout=60)


def run_postgres(cases, prefix):
    located = shutil.which("psql")
    if located is None:
        raise RuntimeError("required client missing: psql")
    executable = str(Path(located).absolute())
    success = [c for c in cases if isinstance(c.get("postgresql"), list)]
    failure = [c for c in cases if isinstance(c.get("postgresql"), Error)]
    if success:
        result = psql(executable, success_script(success))
        if result.returncode != 0 or result.stderr.strip():
            raise RuntimeError("unexpected psql failure: " + result.stderr.strip())
        results = parse_cases(result.stdout)
        for case in success:
            if results.get(case["name"]) != case["postgresql"]:
                raise RuntimeError(f"PostgreSQL {case['name']}: unexpected result "
                                   f"{results.get(case['name'])!r}")
            print(f"{prefix} PostgreSQL {case['name']}: {len(case['postgresql'])} row(s); PASS")
    for case in failure:
        result = psql(executable, error_script(case))
        if result.returncode == 0 or case["postgresql"].text not in result.stderr:
            raise RuntimeError(f"PostgreSQL {case['name']}: expected error "
                               f"{case['postgresql'].text!r}, got {result.returncode} "
                               f"{result.stderr.strip()!r}")
        print(f"{prefix} PostgreSQL {case['name']}: expected error; PASS")
