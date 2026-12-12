# Installing and opening SQLite

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Install or locate SQLite and open an in-memory or disposable database file

## Prerequisites

[SQLite and PostgreSQL](../sqlite-and-postgresql/README.md).

## Concepts

The sqlite3 command-line shell lets you type SQL and see results. macOS and many Linux distributions already include it. On Windows, use the official precompiled command-line tools from the SQLite website or a package manager; on Linux, use your distribution's package. Package managers may ask for administrator rights to install software; practicing SQL never requires them.

Opening sqlite3 without a file name, or with :memory:, creates a temporary in-memory database that disappears when you exit. Giving a file name creates or opens that file. Use a dedicated practice file that you can delete at any time.

## Examples

Check the version, then open an in-memory database:

```sh
sqlite3 --version
sqlite3 :memory:
```

At the sqlite prompt, run:

```sql
SELECT sqlite_version();
SELECT 1 + 1 AS two;
SELECT 'hello, SQL' AS greeting;
```

Type .quit to leave the shell.

## Expected results

The version is 3.35 or newer. The second statement returns 2 and the third returns hello, SQL. If you opened a file name instead of :memory:, a new file now exists in the current folder.

## Common errors

Typing SQL statements in the operating system terminal instead of at the sqlite prompt. Forgetting the final semicolon: the shell waits for more input and shows a continuation prompt. An old version below 3.35, which lacks features used later such as RETURNING.

## Safety

Use :memory: or a practice file such as inventory-practice.db in a dedicated folder. Do not open database files that belong to other applications; you could damage them.

## Guided activity

Install or locate sqlite3, record its version, open an in-memory database and run the three statements. Exit and confirm that nothing was left on disk.

## Summary

sqlite3 is the SQLite shell; :memory: gives a throwaway database and a file name gives a persistent practice database.

## Navigation

[Guide](../../../README.md) · [Previous: SQLite and PostgreSQL](../sqlite-and-postgresql/README.md) · [Next: Optional PostgreSQL setup](../installing-postgresql/README.md)
