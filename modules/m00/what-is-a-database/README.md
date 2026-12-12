# Databases and DBMSs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Explain what a database, a DBMS and SQL are and how they relate

## Prerequisites

None. You only need a computer where you can read these lessons; installation starts in a later lesson.

## Concepts

A database is an organized, persistent collection of data designed to be stored, queried and changed reliably. A database management system (DBMS) is the software that stores that data, enforces its rules, controls concurrent access and answers requests. SQL (Structured Query Language) is the standard language you use to describe what data you want or how it should change; the DBMS decides how to do it.

A spreadsheet or a text file can hold data, but a DBMS adds integrity rules, transactions, concurrent users and efficient searching. SQLite and PostgreSQL are two DBMSs; both understand SQL, with dialect differences you will learn to recognize.

## Examples

The same statement asks a DBMS for one value. It works in SQLite and PostgreSQL:

```sql
SELECT 'hello, SQL' AS greeting;
```

You will run it in the installation lessons. Examples are instructional; see the [evidence scope](../../../docs/specs/getting-started/README.md) for what is actually tested.

## Expected results

The DBMS returns a result with one column named greeting and one row containing hello, SQL. How the result is drawn on screen depends on the client and its settings.

## Common errors

Calling the DBMS itself SQL: SQL is the language, SQLite or PostgreSQL is the system. Thinking a database is a single file in every case: SQLite stores one file, while PostgreSQL runs a server that manages its own storage.

## Safety

No data is changed in this lesson. Throughout the guide you practice only on disposable databases with fictional data, never on a database that holds real or production data.

## Guided activity

Write one sentence each defining database, DBMS and SQL. Then name one application you use daily and guess which data it must store persistently.

## Summary

A database keeps data, a DBMS manages it, and SQL is the language you use to ask the DBMS for data or changes.

## Navigation

[Guide](../../../README.md) · [Next: Relational databases at a glance](../relational-overview/README.md)
