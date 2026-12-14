# Isolation levels and anomalies

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Explain dirty, non-repeatable and phantom reads and isolation levels per dialect

## Prerequisites

[Savepoints and error recovery](../savepoints/README.md).

## Concepts

Isolation decides what a transaction sees of other transactions running at the same time. The SQL standard names anomalies to prevent. A dirty read sees another transaction's uncommitted change. A non-repeatable read reads the same row twice and gets different committed values. A phantom read repeats a query and finds new rows. Isolation levels trade protection for concurrency: READ UNCOMMITTED, READ COMMITTED, REPEATABLE READ and SERIALIZABLE.

PostgreSQL defaults to READ COMMITTED. It never shows dirty reads, even when READ UNCOMMITTED is requested. REPEATABLE READ gives the transaction one snapshot, which in PostgreSQL also prevents phantoms. SERIALIZABLE additionally aborts transactions whose combined effect could not happen in any serial order, with a serialization failure that the application must retry. Choose the level when the transaction starts, with BEGIN ISOLATION LEVEL.

SQLite allows one writer at a time, so its transactions are serializable. A reader never sees uncommitted changes from another connection; PRAGMA read_uncommitted only matters in the rarely used shared-cache mode. The next lesson shows SQLite's locks in practice.

The anomalies need two concurrent sessions. The smoke tests check the levels each engine reports and SQLite's two-connection behaviour, but not PostgreSQL scenarios with two sessions; try those with two psql windows on a disposable database.

## Examples

PostgreSQL only, the current level:

```sql
SELECT current_setting('transaction_isolation') AS isolation;
```

SQLite only, the read_uncommitted setting:

```sql
PRAGMA read_uncommitted;
```

PostgreSQL only, start transactions at stricter levels:

```sql
BEGIN ISOLATION LEVEL REPEATABLE READ;
SELECT current_setting('transaction_isolation') AS isolation;
ROLLBACK;
BEGIN ISOLATION LEVEL SERIALIZABLE;
SELECT current_setting('transaction_isolation') AS isolation;
ROLLBACK;
```

To see a non-repeatable read in PostgreSQL, open two sessions on a disposable database. In session A run BEGIN and read the price of CAB-001. In session B, update that price and commit. Read again in A: under READ COMMITTED the new price appears; under REPEATABLE READ the old one remains until A ends.

## Expected results

PostgreSQL reports read committed by default, then repeatable read and serializable inside the explicit transactions. SQLite returns 0 for read_uncommitted.

## Common errors

Assuming READ COMMITTED gives a stable view across a whole transaction. Using SERIALIZABLE without retrying serialization failures. Expecting PostgreSQL to show dirty reads under READ UNCOMMITTED. Expecting SQLite to allow two concurrent writers.

## Safety

Experiment with concurrency only on a disposable database, and end every transaction you open, or it will hold locks and snapshots.

## Guided activity

With two PostgreSQL sessions, reproduce the non-repeatable read under READ COMMITTED, then repeat the experiment under REPEATABLE READ and describe the difference. Write down which statements you ran in each session and in which order.

## Summary

Isolation levels decide which anomalies a transaction can see; PostgreSQL defaults to READ COMMITTED and offers stricter levels, while SQLite serializes writers.

## Navigation

[Guide](../../../README.md) · [Previous: Savepoints and error recovery](../savepoints/README.md) · [Next: Locking and concurrency](../locking-concurrency/README.md)
