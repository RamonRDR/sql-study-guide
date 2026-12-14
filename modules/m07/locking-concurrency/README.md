# Locking and concurrency

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Explain write contention in SQLite and row-level locking in PostgreSQL

## Prerequisites

[Isolation levels and anomalies](../isolation-levels/README.md).

## Concepts

Locks keep concurrent writes from corrupting each other. SQLite locks the whole database file for writing: many connections can read, but only one transaction can write at a time. BEGIN starts a deferred transaction that takes the write lock only at its first change; BEGIN IMMEDIATE takes it at once. A second writer gets database is locked (SQLITE_BUSY), or waits up to the busy timeout its connection sets. In WAL journal mode readers keep reading a consistent snapshot while a writer works, and they see the change after COMMIT.

PostgreSQL locks individual rows. UPDATE, DELETE and SELECT ... FOR UPDATE lock the rows they touch until the transaction ends; another transaction that wants to change the same rows waits, while plain reads never wait, because each sees a snapshot. NOWAIT fails immediately instead of waiting, and SKIP LOCKED skips locked rows, which is how job queues hand out work. When two transactions wait for each other, PostgreSQL detects the deadlock and aborts one of them.

The SQLite examples use two connections to one practice database file. The smoke tests run them with two real connections; the PostgreSQL locking statements are checked in one session only.

## Examples

SQLite, connection A takes the write lock:

```sql
BEGIN IMMEDIATE;
```

SQLite, connection B tries to write, then reads:

```sql
BEGIN IMMEDIATE;
SELECT unit_price_cents FROM products WHERE sku = 'CAB-001';
```

SQLite, connection A ends its transaction:

```sql
ROLLBACK;
```

SQLite in WAL mode, connection A changes a price without committing:

```sql
PRAGMA journal_mode = WAL;
BEGIN;
UPDATE products SET unit_price_cents = 1390 WHERE sku = 'CAB-001';
```

Connection B reads:

```sql
SELECT unit_price_cents FROM products WHERE sku = 'CAB-001';
```

Connection A commits:

```sql
COMMIT;
```

Connection B reads again:

```sql
SELECT unit_price_cents FROM products WHERE sku = 'CAB-001';
```

PostgreSQL only, lock rows for update, skip locked rows, or fail instead of waiting:

```sql
BEGIN;
SELECT sku, unit_price_cents FROM products WHERE sku = 'CAB-001' FOR UPDATE;
SELECT order_id FROM orders WHERE status = 'pending' ORDER BY order_id LIMIT 1 FOR UPDATE SKIP LOCKED;
SELECT order_id FROM orders WHERE order_id = 6 FOR UPDATE NOWAIT;
ROLLBACK;
```

## Expected results

Connection B's BEGIN IMMEDIATE fails with database is locked, yet its SELECT still returns 1290. In WAL mode, PRAGMA journal_mode returns wal; B reads 1290 while A's change is uncommitted and 1390 after A commits. In a single PostgreSQL session, FOR UPDATE returns CAB-001 with 1290, SKIP LOCKED returns pending order 3 and NOWAIT returns order 6; a second session would wait, skip or fail on those rows.

## Common errors

Holding a SQLite write transaction open while waiting for user input. Not setting a busy timeout in applications. Locking more rows than needed with FOR UPDATE. Acquiring locks in different orders in different transactions, which invites deadlocks.

## Safety

Use a throwaway database file for the SQLite steps: journal_mode = WAL is stored in the file and persists after the connection closes. Keep lock-holding transactions short, and end every transaction you start.

## Guided activity

With two SQLite connections to a practice file, set a busy timeout of 5000 milliseconds in connection B with PRAGMA busy_timeout, repeat the write conflict, and commit A within five seconds. Describe what B experiences. Then explain how SKIP LOCKED would let two PostgreSQL workers take different pending orders.

## Summary

SQLite allows one writer for the whole database, with WAL letting readers continue; PostgreSQL locks rows and offers FOR UPDATE, NOWAIT and SKIP LOCKED to control waiting.

## Navigation

[Guide](../../../README.md) · [Previous: Isolation levels and anomalies](../isolation-levels/README.md)
