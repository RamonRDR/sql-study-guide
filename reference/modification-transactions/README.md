# Modification & Transactions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare intent, syntax, effect and dialect support for 10 logical operations

## Scope

One entry per logical operation, with a Standard SQL form and SQLite and PostgreSQL variants. Examples run on the fictional practice dataset; similar syntax is never taken as proof of equivalent behaviour, and each difference is stated in a note.

Statuses:

- `standard`: Form defined by the SQL standard, shown as the conceptual baseline; not executed.
- `extension`: No standard form is claimed; each engine uses its own syntax.
- `verified`: Example run by scripts/m12_smoke.py on a fresh copy of the practice dataset, with the result shown.
- `documentary`: Syntax shown but not run by the reference checks; the evidence line names the lesson whose checks cover it, or none.
- `unsupported`: The engine has no direct equivalent; see the note.

Related lessons: [INSERT](../../modules/m07/insert/README.md) · [UPDATE](../../modules/m07/update/README.md) · [DELETE](../../modules/m07/delete/README.md) · [UPSERT with ON CONFLICT](../../modules/m07/upsert/README.md) · [RETURNING](../../modules/m07/returning/README.md) · [Transactions and ACID](../../modules/m07/transactions/README.md) · [Savepoints and error recovery](../../modules/m07/savepoints/README.md) · [Isolation levels and anomalies](../../modules/m07/isolation-levels/README.md) · [Locking and concurrency](../../modules/m07/locking-concurrency/README.md)

[Canonical catalog](../../curriculum/reference-catalog.json) · [Technical specification](../../docs/specs/sql-reference/README.md)

## Operations

### Insert rows · `m12.modification-transactions.insert-values`

Add rows with explicit columns and values.

Effect: Changes rows; practice on a disposable copy of the dataset. · Related lessons: [INSERT](../../modules/m07/insert/README.md)

**Standard SQL** · `standard`: `INSERT INTO name (column_a, column_b) VALUES (1, 'x')`

**SQLite · PostgreSQL** · `verified`

```sql
INSERT INTO warehouses (warehouse_id, code, name) VALUES (3, 'WH-E', 'East Hub');
SELECT count(*) FROM warehouses;
```

Result:

```text
3
```

### Insert from a query · `m12.modification-transactions.insert-select`

Copy the rows returned by a query into a table.

Effect: Changes rows; practice on a disposable copy of the dataset. · Related lessons: [INSERT](../../modules/m07/insert/README.md)

**Standard SQL** · `standard`: `INSERT INTO target (column_a) SELECT column_a FROM source WHERE ...`

**SQLite · PostgreSQL** · `verified`

```sql
CREATE TABLE ref_archive (order_id INTEGER PRIMARY KEY, status TEXT NOT NULL);
INSERT INTO ref_archive (order_id, status) SELECT order_id, status FROM orders WHERE status = 'cancelled';
SELECT order_id, status FROM ref_archive;
```

Result:

```text
4 | cancelled
```

### Update rows · `m12.modification-transactions.update-rows`

Change column values in the rows that match WHERE; without WHERE, every row changes.

Effect: Changes rows; practice on a disposable copy of the dataset. · Related lessons: [UPDATE](../../modules/m07/update/README.md)

**Standard SQL** · `standard`: `UPDATE name SET column_a = column_a + 100 WHERE ...`

**SQLite · PostgreSQL** · `verified`

```sql
UPDATE products SET unit_price_cents = unit_price_cents + 100 WHERE category_id = 4;
SELECT sum(unit_price_cents) FROM products WHERE category_id = 4;
```

Result:

```text
3520
```

### Delete rows · `m12.modification-transactions.delete-rows`

Remove the rows that match WHERE; check the condition with a SELECT first.

Effect: Changes rows; practice on a disposable copy of the dataset. · Related lessons: [DELETE](../../modules/m07/delete/README.md)

**Standard SQL** · `standard`: `DELETE FROM name WHERE ...`

**SQLite · PostgreSQL** · `verified`

```sql
DELETE FROM stock_movements WHERE reason = 'adjustment';
SELECT count(*) FROM stock_movements;
```

Result:

```text
19
```

### Insert or update · `m12.modification-transactions.upsert`

Insert a row or update the existing one when the key conflicts.

Effect: Changes rows; practice on a disposable copy of the dataset. · Related lessons: [UPSERT with ON CONFLICT](../../modules/m07/upsert/README.md)

**Standard SQL** · `standard`: `MERGE INTO target USING source ON ... WHEN MATCHED THEN UPDATE ... WHEN NOT MATCHED THEN INSERT ...`

**SQLite · PostgreSQL** · `verified`

```sql
INSERT INTO categories (category_id, name) VALUES (4, 'Bins') ON CONFLICT (category_id) DO UPDATE SET name = excluded.name;
SELECT name FROM categories WHERE category_id = 4;
```

Result:

```text
Bins
```

Note: INSERT ... ON CONFLICT is an extension shared by both engines. The standard MERGE exists in PostgreSQL since 15 and is not available in SQLite.

### Return changed rows · `m12.modification-transactions.returning`

Get the inserted, updated or deleted rows back with RETURNING.

Effect: Changes rows; practice on a disposable copy of the dataset. · Related lessons: [RETURNING](../../modules/m07/returning/README.md)

**Standard SQL** · `extension`. No standard form is claimed; each engine uses its own syntax.

**SQLite · PostgreSQL** · `verified`

```sql
INSERT INTO warehouses (warehouse_id, code, name) VALUES (3, 'WH-E', 'East Hub') RETURNING warehouse_id, code;
```

Result:

```text
3 | WH-E
```

Note: RETURNING is an extension; SQLite supports it since 3.35.

### Commit a transaction · `m12.modification-transactions.commit-transaction`

Group statements so that they take effect together when COMMIT succeeds.

Effect: Controls transaction boundaries. · Related lessons: [Transactions and ACID](../../modules/m07/transactions/README.md)

**Standard SQL** · `standard`: `START TRANSACTION; ...; COMMIT`

**SQLite · PostgreSQL** · `documentary`

```sql
BEGIN; UPDATE products SET active = 0 WHERE product_id = 6; COMMIT;
```

Evidence: [Transactions and ACID](../../modules/m07/transactions/README.md)

Note: The reference checks run inside their own transaction, so transaction control is covered by the M07 session checks.

### Roll back a transaction · `m12.modification-transactions.rollback-transaction`

Discard every change made since BEGIN.

Effect: Controls transaction boundaries. · Related lessons: [Transactions and ACID](../../modules/m07/transactions/README.md)

**Standard SQL** · `standard`: `START TRANSACTION; ...; ROLLBACK`

**SQLite · PostgreSQL** · `documentary`

```sql
BEGIN; DELETE FROM order_items WHERE order_id = 6; ROLLBACK;
```

Evidence: [Transactions and ACID](../../modules/m07/transactions/README.md)

### Savepoint · `m12.modification-transactions.savepoint`

Undo part of a transaction by rolling back to a named savepoint.

Effect: Controls transaction boundaries. · Related lessons: [Savepoints and error recovery](../../modules/m07/savepoints/README.md)

**Standard SQL** · `standard`: `SAVEPOINT name; ...; ROLLBACK TO SAVEPOINT name`

**SQLite · PostgreSQL** · `verified`

```sql
SAVEPOINT ref_step;
UPDATE products SET active = 0 WHERE product_id = 1;
ROLLBACK TO SAVEPOINT ref_step;
RELEASE SAVEPOINT ref_step;
SELECT active FROM products WHERE product_id = 1;
```

Result:

```text
1
```

### Choose an isolation level · `m12.modification-transactions.isolation-level`

Select how much a transaction sees of concurrent changes.

Effect: Controls transaction boundaries. · Related lessons: [Isolation levels and anomalies](../../modules/m07/isolation-levels/README.md) · [Locking and concurrency](../../modules/m07/locking-concurrency/README.md)

**Standard SQL** · `standard`: `SET TRANSACTION ISOLATION LEVEL REPEATABLE READ`

**SQLite** · `unsupported`. The engine has no direct equivalent; see the note.

**PostgreSQL** · `documentary`

```sql
BEGIN ISOLATION LEVEL REPEATABLE READ; SELECT count(*) FROM orders; COMMIT;
```

Evidence: [Isolation levels and anomalies](../../modules/m07/isolation-levels/README.md)

Note: SQLite has no isolation level setting: transactions are serializable, and BEGIN IMMEDIATE takes the write lock early. PostgreSQL defaults to READ COMMITTED.

## Navigation

[Guide](../../README.md) · [Previous: Constraints](../constraints/README.md) · [Next: Indexes & Performance](../indexes-performance/README.md)
