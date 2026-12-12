# Optional PostgreSQL setup

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Install PostgreSQL locally, connect with psql and use a disposable database without real credentials

## Prerequisites

[SQLite and PostgreSQL](../sqlite-and-postgresql/README.md). This lesson is optional: the primary path uses SQLite.

## Concepts

PostgreSQL runs as a local server. Install it with the official installer for Windows or macOS, or your Linux distribution's packages; installers may need administrator rights. psql is the command-line client that connects to the server.

Each connection uses a role (a database user). Create a separate, disposable database for practice so that you can drop it without affecting anything else. Never use real passwords or production credentials for practice; prefer the local authentication your installation configures.

## Examples

Check the client, create a practice database, connect, then remove it when you are done:

```sh
psql --version
createdb sql_guide_practice
psql -d sql_guide_practice
```

Inside psql:

```sql
SHOW server_version;
SELECT 'hello, SQL' AS greeting;
```

Type `\q` to leave psql, then run `dropdb sql_guide_practice` to delete the practice database.

## Expected results

psql reports version 16 or newer, the server version is 16 or newer, and the greeting query returns hello, SQL. After dropdb, the practice database no longer exists.

## Common errors

Connection refused: the server is not running. Role does not exist: your operating system user has no matching role; create one or connect as the role your installer created. Running SQL in the operating system terminal instead of inside psql.

## Safety

Work only in sql_guide_practice or another database created for practice. Never store passwords in lessons, scripts or repositories, and do not commit password files.

## Guided activity

Install PostgreSQL, create sql_guide_practice, connect with psql and run the two statements. Then drop the database and confirm that connecting to it fails.

## Summary

PostgreSQL is a local server you reach with psql; practice in a disposable database that you can drop at any time.

## Navigation

[Guide](../../../README.md) · [Previous: Installing and opening SQLite](../installing-sqlite/README.md) · [Next: SQL clients and tools](../sql-clients/README.md)
