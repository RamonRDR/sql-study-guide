# Connection settings and secrets

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Keep credentials out of code and version control

## Prerequisites

[Parameterized queries](../parameterized-queries/README.md).

## Concepts

A connection needs settings, such as the database file, host, port, database name and user, and often a secret, such as a password. Settings change between your computer, a test server and production; secrets must never be written in code, committed to version control, printed in logs or shared in chat. Once a secret reaches a repository, assume it is compromised: rotate it, because history and forks keep it.

The common pattern is to read settings from environment variables and to fail clearly when a required one is missing. Files such as .env that hold local values are listed in .gitignore, and so are database files. PostgreSQL clients built on libpq read PGHOST, PGPORT, PGDATABASE and PGUSER, and read passwords from a password file, ~/.pgpass, which must be readable only by its owner. Production systems use a secret manager instead of files.

Prefer authentication that avoids passwords in files where possible, and keep passwords hashed with SCRAM on the server, which is the default since PostgreSQL 14.

## Examples

Read the database path from an environment variable, with a default for local practice:

```python
import os
import sqlite3

database_path = os.environ.get("INVENTORY_DB_PATH", "inventory-practice.db")
connection = sqlite3.connect(database_path)
count = connection.execute("SELECT COUNT(*) FROM products").fetchone()[0]
print(database_path, count)
connection.close()
```

```text
inventory-practice.db 12
```

```sh
INVENTORY_DB_PATH=other-practice.db python3 count_products.py
```

Fail clearly when a required secret is missing, without printing any value:

```python
import os

try:
    password = os.environ["INVENTORY_DB_PASSWORD"]
except KeyError:
    raise SystemExit("INVENTORY_DB_PASSWORD is not set")
```

```text
INVENTORY_DB_PASSWORD is not set
```

Lines for .gitignore:

```text
.env
*.db
.pgpass
```

The format of each line in ~/.pgpass, and a session that takes its settings from the environment:

```text
hostname:port:database:username:password
```

```sh
export PGHOST=localhost
export PGDATABASE=sql_guide_practice
chmod 600 ~/.pgpass
psql -X
```

How the server stores passwords:

```sql
-- PostgreSQL
SHOW password_encryption;
```

## Expected results

Without INVENTORY_DB_PATH, the program uses inventory-practice.db and prints inventory-practice.db 12; with the variable set, it opens the file it names. The second program stops with status 1 and the message INVENTORY_DB_PASSWORD is not set, and never prints the value. SHOW password_encryption returns scram-sha-256 on a default PostgreSQL 16 installation.

## Common errors

Hard-coding passwords or connection strings with passwords. Committing .env files or database files. Printing settings, including secrets, while debugging. Giving ~/.pgpass permissions that other users can read, which makes libpq ignore it.

## Safety

Use invented values in practice and never paste real credentials into lessons, issues, chats or commits. If a secret leaks, rotate it first and clean up afterwards.

## Guided activity

Change the first program so that it also reads a required INVENTORY_DB_TIMEOUT setting, converts it to a number and passes it to sqlite3.connect as timeout, failing with a clear message when the setting is missing or not a number.

## Summary

Keep settings in the environment, secrets out of code and repositories, and fail clearly when something required is missing.

## Navigation

[Guide](../../../README.md) · [Previous: Roles and privileges](../roles-privileges/README.md) · [Next: Backup and restore](../backup-restore/README.md)
