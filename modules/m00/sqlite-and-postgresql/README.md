# SQLite and PostgreSQL

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare SQLite and PostgreSQL by architecture, use cases and limits

## Prerequisites

[Relational databases at a glance](../relational-overview/README.md).

## Concepts

SQLite is an embedded DBMS: a library that reads and writes a single database file directly from your application, with no server process. It suits local tools, tests, mobile and desktop apps, and learning. It allows one writer at a time and has flexible typing.

PostgreSQL is a client-server DBMS: a server process manages the data and many clients connect to it over a connection. It suits multi-user applications and offers strict types, roles and permissions, and many advanced features. This guide uses SQLite 3.35 or newer as the primary engine and PostgreSQL 16 or newer as the secondary engine, and marks where their behaviour differs.

## Examples

Each engine reports its version with a different statement:

```sql
-- SQLite
SELECT sqlite_version();
-- PostgreSQL
SHOW server_version;
```

Writing engine-specific SQL is sometimes necessary; the lessons label it explicitly.

## Expected results

SQLite returns a version such as 3.45.1; PostgreSQL returns one such as 16.4. Exact numbers depend on what you install.

## Common errors

Expecting every statement to behave the same in both engines: functions, types and some syntax differ. Assuming SQLite is only a toy: it is widely used in production for embedded workloads.

## Safety

Choosing an engine does not require installing anything yet. You can complete the whole primary path with SQLite alone.

## Guided activity

For three scenarios (a phone notes app, an online store with many simultaneous users, a test suite), choose SQLite or PostgreSQL and justify each choice in one sentence.

## Summary

SQLite is an embedded single-file engine; PostgreSQL is a client-server engine. Both speak SQL with differences this guide makes explicit.

## Navigation

[Guide](../../../README.md) · [Previous: Relational databases at a glance](../relational-overview/README.md) · [Next: Installing and opening SQLite](../installing-sqlite/README.md)
