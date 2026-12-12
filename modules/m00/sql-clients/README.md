# SQL clients and tools

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Use the sqlite3 shell, psql and a graphical client, distinguishing client from server

## Prerequisites

[Installing and opening SQLite](../installing-sqlite/README.md).

## Concepts

A client sends SQL and displays results; the engine executes it. With SQLite, the sqlite3 shell embeds the engine and opens the file directly. With PostgreSQL, psql is a separate program that connects to the server, so the same server can serve many clients at once.

Both shells understand two kinds of input: SQL statements, which end with a semicolon and are executed by the engine, and client commands, which control the shell itself. sqlite3 commands start with a dot, such as `.tables`; psql commands start with a backslash, such as `\dt`. Graphical clients, such as DB Browser for SQLite or pgAdmin, show the same data in windows; they are optional.

## Examples

Client commands in sqlite3:

```text
.tables
.schema products
.headers on
.mode column
```

Client commands in psql:

```text
\dt
\d products
\q
```

These are client commands, not SQL, so they do not run in other tools.

## Expected results

After you load the dataset in the next lesson, `.tables` and `\dt` list the eight inventory tables, and `.schema products` or `\d products` describe the products table. Before loading, the list is empty.

## Common errors

Ending a client command with a semicolon, or sending it from a graphical client that only accepts SQL. Confusing client and server: closing psql does not stop the PostgreSQL server.

## Safety

Graphical clients can edit data with a click. Open only practice databases with them, and prefer reading over editing until the modification lessons.

## Guided activity

Open an in-memory sqlite3 session, run .help and find the commands that change the output mode. If you installed PostgreSQL, run `\?` in psql and compare the two lists.

## Summary

The client sends SQL and shows results; the engine executes it. Dot commands and backslash commands control the shells, not the data.

## Navigation

[Guide](../../../README.md) · [Previous: Optional PostgreSQL setup](../installing-postgresql/README.md) · [Next: The inventory practice dataset](../inventory-dataset/README.md)
