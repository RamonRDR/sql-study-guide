# Savepoints and error recovery

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Use savepoints for partial rollback

## Prerequisites

[Transactions and ACID](../transactions/README.md).

## Concepts

A savepoint marks a point inside a transaction. ROLLBACK TO SAVEPOINT name undoes the work done after that point and keeps the transaction and the earlier work. RELEASE SAVEPOINT name removes the mark and keeps the work. Both engines support savepoints with the same syntax; in SQLite, a SAVEPOINT outside a transaction also starts one.

Savepoints are how you recover from an error without losing a whole transaction. In PostgreSQL, rolling back to a savepoint set before the failing statement clears the aborted state, so the transaction can continue. In SQLite the transaction is not aborted, but the same pattern undoes any partial work cleanly. Rolling back to a savepoint that does not exist is an error.

## Examples

Undo only the product, keep the category:

```sql
BEGIN;
INSERT INTO categories (category_id, name) VALUES (5, 'Lighting');
SAVEPOINT before_products;
INSERT INTO products (product_id, sku, name, category_id, supplier_id, unit_price_cents) VALUES (13, 'LGT-001', 'Desk lamp', 5, 1, 2590);
ROLLBACK TO SAVEPOINT before_products;
SELECT (SELECT COUNT(*) FROM categories) AS categories, (SELECT COUNT(*) FROM products) AS products;
ROLLBACK;
```

Keep both by releasing the savepoint:

```sql
BEGIN;
INSERT INTO categories (category_id, name) VALUES (5, 'Lighting');
SAVEPOINT before_products;
INSERT INTO products (product_id, sku, name, category_id, supplier_id, unit_price_cents) VALUES (13, 'LGT-001', 'Desk lamp', 5, 1, 2590);
RELEASE SAVEPOINT before_products;
SELECT (SELECT COUNT(*) FROM categories) AS categories, (SELECT COUNT(*) FROM products) AS products;
ROLLBACK;
```

Recover from a failed statement and continue:

```sql
BEGIN;
INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason) VALUES (21, 1, 1, '2026-02-01', -5, 'adjustment');
SAVEPOINT before_move_in;
INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason) VALUES (22, 1, 9, '2026-02-01', 5, 'adjustment');
ROLLBACK TO SAVEPOINT before_move_in;
INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason) VALUES (22, 1, 2, '2026-02-01', 5, 'adjustment');
SELECT warehouse_id, SUM(quantity) AS on_hand FROM stock_movements WHERE product_id = 1 GROUP BY warehouse_id ORDER BY warehouse_id;
ROLLBACK;
```

A savepoint that was never created:

```sql
BEGIN;
ROLLBACK TO SAVEPOINT never_created;
ROLLBACK;
```

## Expected results

After ROLLBACK TO SAVEPOINT there are 5 categories and 12 products; after RELEASE there are 5 categories and 13 products. In the recovery example the bad INSERT fails, the rollback to before_move_in clears it, and the corrected INSERT succeeds: the stock shows 43 in warehouse 1 and 5 in warehouse 2 before the final ROLLBACK. The missing savepoint fails with no such savepoint: never_created or savepoint "never_created" does not exist.

## Common errors

Expecting ROLLBACK TO SAVEPOINT to end the transaction. Forgetting that RELEASE does not commit anything. Reusing one savepoint name for different purposes. Trying to continue in PostgreSQL after an error without rolling back to a savepoint.

## Safety

Savepoints do not replace COMMIT or ROLLBACK; the outer transaction still decides. These examples end with ROLLBACK.

## Guided activity

Inside a transaction, insert three new customers, each after its own savepoint, where the second one reuses an existing email. Recover from that error with the savepoint and check that the first and third customers remain before rolling back.

## Summary

Savepoints mark points inside a transaction; ROLLBACK TO undoes later work, RELEASE keeps it, and both enable recovery from errors.

## Navigation

[Guide](../../../README.md) · [Previous: Transactions and ACID](../transactions/README.md) · [Next: Isolation levels and anomalies](../isolation-levels/README.md)
