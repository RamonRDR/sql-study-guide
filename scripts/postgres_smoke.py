"""Fixed PostgreSQL bootstrap smoke test through psql. Not a compatibility certification.

Requires a reachable local PostgreSQL 16+ server and a login role (CI: Ubuntu
runner with the preinstalled server). Everything runs inside one transaction on
a temporary table and is rolled back; no database objects persist.
"""
import os
import platform
import shutil
import subprocess
from pathlib import Path

MINIMUM_VERSION_NUM = 160000
# Optional exact major check, e.g. "16" for the pinned CI service container.
EXPECT_MAJOR_VARIABLE = "SQL_GUIDE_EXPECT_PG_MAJOR"
SCRIPT = """\\set ON_ERROR_STOP on
SELECT current_setting('server_version_num');
BEGIN;
CREATE TEMP TABLE product (
  id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  sku text NOT NULL UNIQUE,
  stock integer NOT NULL CHECK (stock >= 0)
);
INSERT INTO product (sku, stock) VALUES ('A-1', 5), ('B-2', 3);
INSERT INTO product (sku, stock) VALUES ('A-1', 2)
  ON CONFLICT (sku) DO UPDATE SET stock = product.stock + EXCLUDED.stock;
WITH ranked AS (
  SELECT sku, stock, rank() OVER (ORDER BY stock DESC) AS position FROM product
)
SELECT sku || '|' || stock || '|' || position FROM ranked ORDER BY sku;
UPDATE product SET stock = stock - 1 WHERE sku = 'B-2' RETURNING stock;
ROLLBACK;
"""
EXPECTED_ROWS = ["A-1|7|1", "B-2|3|2", "2"]


def command(executable, database="postgres"):
    return [executable, "-X", "-q", "-A", "-t", "-v", "ON_ERROR_STOP=1",
            "-d", database, "-f", "-"]


def expected_major(environ=None):
    value = (os.environ if environ is None else environ).get(EXPECT_MAJOR_VARIABLE, "")
    if value == "":
        return None
    if not value.isdigit():
        raise RuntimeError(EXPECT_MAJOR_VARIABLE + " must be an integer major version")
    return int(value)


def parse(output, major=None):
    lines = [line.strip() for line in output.splitlines() if line.strip()]
    if not lines or not lines[0].isdigit():
        raise RuntimeError("missing or invalid PostgreSQL version evidence")
    version_num = int(lines[0])
    if version_num < MINIMUM_VERSION_NUM:
        raise RuntimeError("PostgreSQL server_version_num " + lines[0] + " is older than 160000")
    if major is not None and version_num // 10000 != major:
        raise RuntimeError("PostgreSQL major " + str(version_num // 10000) +
                           " does not match expected " + str(major))
    if lines[1:] != EXPECTED_ROWS:
        raise RuntimeError("unexpected PostgreSQL result: " + repr(lines[1:]))
    return version_num


def run():
    major = expected_major()
    located = shutil.which("psql")
    if located is None:
        raise RuntimeError("required client missing: psql")
    # Keep the located name: on Debian/Ubuntu psql is a symlink to pg_wrapper,
    # which selects the program from the invoked name, so it must not be resolved.
    executable = str(Path(located).absolute())
    print("OS: " + platform.platform())
    print("psql: executable=" + executable)
    client = subprocess.run([executable, "--version"], capture_output=True,
                            text=True, timeout=15, check=True)
    print("psql: " + client.stdout.strip())
    result = subprocess.run(command(executable), input=SCRIPT, capture_output=True,
                            text=True, timeout=30, check=True)
    if result.stderr.strip():
        raise RuntimeError("unexpected psql stderr: " + result.stderr.strip())
    version_num = parse(result.stdout, major)
    print("PostgreSQL: server_version_num=" + str(version_num) +
          ("" if major is None else " (expected major " + str(major) + ")"))
    print("PostgreSQL: fixed statements passed in a rolled-back transaction")
    print("Smoke scope only; Ubuntu runner, no Windows/macOS or full compatibility claim.")


if __name__ == "__main__":
    run()
