# Transactions and ACID

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Group statements with BEGIN, COMMIT and ROLLBACK and explain ACID

## Prerequisites

[DELETE](../delete/README.md).

## Concepts

A transaction groups statements into one unit. BEGIN starts it, COMMIT makes all its changes permanent, and ROLLBACK discards them all. Outside an explicit transaction, each statement runs in its own.

ACID names the guarantees. Atomicity: all changes of a transaction happen or none do. Consistency: constraints hold when it commits. Isolation: concurrent transactions do not see each other's unfinished work. Durability: committed changes survive a crash.

A stock transfer needs two rows, one leaving a warehouse and one arriving in another; with a transaction, nobody sees only half. When a statement fails inside a transaction, the engines differ. PostgreSQL marks the whole transaction as failed and rejects every further statement with current transaction is aborted until you ROLLBACK. SQLite undoes only the failing statement, keeps the transaction open with the earlier changes, and leaves the decision to you.

## Examples

Product 1's stock per warehouse:

```sql
SELECT warehouse_id, SUM(quantity) AS on_hand FROM stock_movements WHERE product_id = 1 GROUP BY warehouse_id ORDER BY warehouse_id;
```

A transfer inside a transaction, checked and then rolled back:

```sql
BEGIN;
INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason) VALUES (21, 1, 1, '2026-02-01', -5, 'adjustment');
INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason) VALUES (22, 1, 2, '2026-02-01', 5, 'adjustment');
SELECT warehouse_id, SUM(quantity) AS on_hand FROM stock_movements WHERE product_id = 1 GROUP BY warehouse_id ORDER BY warehouse_id;
ROLLBACK;
SELECT warehouse_id, SUM(quantity) AS on_hand FROM stock_movements WHERE product_id = 1 GROUP BY warehouse_id ORDER BY warehouse_id;
```

A transfer whose second row names a warehouse that does not exist:

```sql
BEGIN;
INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason) VALUES (21, 1, 1, '2026-02-01', -5, 'adjustment');
INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason) VALUES (22, 1, 9, '2026-02-01', 5, 'adjustment');
SELECT warehouse_id, SUM(quantity) AS on_hand FROM stock_movements WHERE product_id = 1 GROUP BY warehouse_id ORDER BY warehouse_id;
ROLLBACK;
```

## Expected results

Product 1 has 48 units, all in warehouse 1. Inside the transaction the transfer shows 43 in warehouse 1 and 5 in warehouse 2; after ROLLBACK the query returns 48 again. In the failing transfer the second INSERT fails with a foreign key error. SQLite then still shows 43 in warehouse 1, because the first INSERT remains part of the open transaction. PostgreSQL rejects the SELECT with current transaction is aborted, commands ignored until end of transaction block. In both, ROLLBACK restores 48.

## Common errors

Assuming separate statements form a unit without BEGIN. Committing in SQLite after an error without checking what remained. Continuing to send statements to an aborted PostgreSQL transaction. Leaving a transaction open.

## Safety

Keep transactions short and end each with COMMIT or ROLLBACK. The examples roll back, so the dataset is not changed.

## Guided activity

Write a transaction that cancels order 6: change its status and add back its items as receipt movements. Check the result inside the transaction, then roll back. Explain what would remain in each engine if one statement failed.

## Summary

BEGIN, COMMIT and ROLLBACK make several statements one atomic unit; after an error, PostgreSQL aborts the transaction while SQLite keeps it open.

## Navigation

[Guide](../../../README.md) · [Previous: RETURNING](../returning/README.md) · [Next: Savepoints and error recovery](../savepoints/README.md)
