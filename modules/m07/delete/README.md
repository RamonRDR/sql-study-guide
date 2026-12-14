# DELETE

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Delete rows safely and distinguish DELETE, TRUNCATE and DROP

## Prerequisites

[UPDATE](../update/README.md) and [Dropping objects safely](../../m06/dropping-safely/README.md).

## Concepts

DELETE removes the rows that match its WHERE clause; without WHERE it removes every row but keeps the table. Foreign keys protect references: deleting a parent that child rows still reference fails, unless the key was declared with an action such as ON DELETE CASCADE. To remove such a parent, delete its children first, in the same transaction.

DELETE, TRUNCATE and DROP differ. DELETE removes rows one by one and can be filtered. TRUNCATE, in PostgreSQL, empties whole tables at once, much faster on large tables; it refuses a table that other tables reference unless you add CASCADE, and it is transactional in PostgreSQL. SQLite has no TRUNCATE, but it optimizes a DELETE without WHERE. DROP removes the table itself.

## Examples

Delete the adjustments and count what remains:

```sql
BEGIN;
DELETE FROM stock_movements WHERE reason = 'adjustment';
SELECT reason, COUNT(*) AS movements FROM stock_movements GROUP BY reason ORDER BY reason;
ROLLBACK;
```

A customer who still has orders:

```sql
DELETE FROM customers WHERE customer_id = 1;
```

Children first, then the parent:

```sql
BEGIN;
DELETE FROM order_items WHERE order_id = 4;
DELETE FROM orders WHERE order_id = 4;
SELECT COUNT(*) AS orders FROM orders;
ROLLBACK;
```

Empty a temporary staging table:

```sql
DROP TABLE IF EXISTS import_staging;
CREATE TEMP TABLE import_staging (line TEXT NOT NULL);
INSERT INTO import_staging (line) VALUES ('a'), ('b'), ('c');
DELETE FROM import_staging;
SELECT COUNT(*) AS staged FROM import_staging;
```

PostgreSQL only, TRUNCATE the staging table. SQLite reports a syntax error:

```sql
DROP TABLE IF EXISTS import_staging;
CREATE TEMP TABLE import_staging (line TEXT NOT NULL);
INSERT INTO import_staging (line) VALUES ('a'), ('b'), ('c');
TRUNCATE import_staging;
```

PostgreSQL only, TRUNCATE a referenced table, inside a transaction:

```sql
BEGIN;
TRUNCATE customers;
ROLLBACK;
```

## Expected results

After deleting adjustments, 12 receipts and 7 sales remain. Deleting customer 1 fails with FOREIGN KEY constraint failed or violates foreign key constraint. Deleting order 4's items and then order 4 leaves 5 orders. The staging table is empty after DELETE. PostgreSQL truncates it, and SQLite reports near "TRUNCATE": syntax error. TRUNCATE customers fails with cannot truncate a table referenced in a foreign key constraint.

## Common errors

Running DELETE without WHERE. Deleting parents before children. Using CASCADE to make an error go away. Expecting TRUNCATE in SQLite.

## Safety

DELETE is permanent once committed. Preview with SELECT, delete inside a transaction, check what remains, and keep a backup of any database that matters. These examples roll back or touch only a temporary table.

## Guided activity

Inside a transaction, delete the stock movements of the inactive product TOL-003 and then the product itself. Explain why the order matters, check the counts, and roll back.

## Summary

DELETE removes selected rows and respects foreign keys; TRUNCATE empties whole tables in PostgreSQL, and DROP removes the table.

## Navigation

[Guide](../../../README.md) · [Previous: UPDATE](../update/README.md) · [Next: UPSERT with ON CONFLICT](../upsert/README.md)
