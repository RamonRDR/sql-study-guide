# Order Processing with Transactions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Process orders atomically, decreasing stock and rolling back on failure

## Prerequisites

[Savepoints and error recovery](../../modules/m07/savepoints/README.md) · [RETURNING](../../modules/m07/returning/README.md).

## Scenario

The shop needs to accept orders without ever selling stock it does not have. An order inserts a row in orders, its items, a stock movement and a decrease in stock_levels, a table that keeps the current stock with a CHECK that it never goes below zero. Either all of these happen or none does.

## Tasks

1. Create stock_levels from the stock movements, with a CHECK that on_hand is never negative.
2. In one transaction, create order 7 for customer 5 with three OFF-001 sticky notes packs, decrease the stock with UPDATE ... RETURNING to see the new level, record the sale movement and commit.
3. In another transaction, try order 8 with twenty CAB-003 HDMI cables, more than the 19 in stock, and roll back when the stock update fails.
4. Verify that order 7 exists with its total, order 8 left no trace, and stock_levels still agrees with the movements.

## Expected results

Starting script:

```sql
DROP TABLE IF EXISTS stock_levels;
CREATE TABLE stock_levels (product_id INTEGER PRIMARY KEY REFERENCES products (product_id), on_hand INTEGER NOT NULL CHECK (on_hand >= 0));
INSERT INTO stock_levels (product_id, on_hand) SELECT p.product_id, COALESCE(SUM(m.quantity), 0) FROM products AS p LEFT JOIN stock_movements AS m ON m.product_id = p.product_id GROUP BY p.product_id;
```

The successful order:

```sql
BEGIN;
INSERT INTO orders (order_id, customer_id, ordered_on, status) VALUES (7, 5, '2026-02-02', 'pending');
INSERT INTO order_items (order_id, product_id, quantity, unit_price_cents) SELECT 7, product_id, 3, unit_price_cents FROM products WHERE sku = 'OFF-001';
UPDATE stock_levels SET on_hand = on_hand - 3 WHERE product_id = (SELECT product_id FROM products WHERE sku = 'OFF-001') RETURNING product_id, on_hand;
INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason) VALUES (21, 7, 1, '2026-02-02', -3, 'sale');
COMMIT;
```

The order that must fail:

```sql
BEGIN;
INSERT INTO orders (order_id, customer_id, ordered_on, status) VALUES (8, 5, '2026-02-03', 'pending');
INSERT INTO order_items (order_id, product_id, quantity, unit_price_cents) SELECT 8, product_id, 20, unit_price_cents FROM products WHERE sku = 'CAB-003';
UPDATE stock_levels SET on_hand = on_hand - 20 WHERE product_id = (SELECT product_id FROM products WHERE sku = 'CAB-003') RETURNING product_id, on_hand;
ROLLBACK;
```

The checks after both transactions:

```sql
SELECT o.order_id, o.status, SUM(oi.quantity * oi.unit_price_cents) AS total_cents FROM orders AS o JOIN order_items AS oi ON oi.order_id = o.order_id WHERE o.order_id IN (7, 8) GROUP BY o.order_id, o.status ORDER BY o.order_id;
SELECT s.product_id, s.on_hand, (SELECT SUM(m.quantity) FROM stock_movements AS m WHERE m.product_id = s.product_id) AS from_movements FROM stock_levels AS s WHERE s.product_id IN (3, 7) ORDER BY s.product_id;
```

```text
7 | pending | 1350

3 | 19 | 19
7 | 92 | 92
```

## Validation

The UPDATE of order 7 returns product 7 with 92 units left. The UPDATE of order 8 fails with CHECK constraint failed on SQLite and with violates check constraint stock_levels_on_hand_check on PostgreSQL, and after ROLLBACK the order, its item and the stock change are gone. The checks return only order 7, with a total of 1350 cents, and stock_levels matches the movements for both products. In psql, run the failing transaction with ON_ERROR_STOP off so that the ROLLBACK is still executed.

## Reference solution

The starting script and the two transactions above are the reference solution. As an extension, rewrite the order so that the stock check happens before any insert, and compare which version is easier to keep correct when several orders arrive at the same time.

## Rubric

- Atomicity, 40%: the failed order leaves no order, item or stock change behind.
- Correctness, 30%: order 7 and both stock levels match exactly.
- Evidence, 20%: RETURNING and the final checks show the effect of each step.
- Explanation, 10%: you can explain where SQLite and PostgreSQL behave differently after the error.

## Safety

Work only in your disposable practice database. The successful order changes orders, order_items and stock_movements. To start again, drop stock_levels first, because its foreign key would stop schema.sql from dropping products, then reload schema.sql and seed.sql:

```sql
DROP TABLE IF EXISTS stock_levels;
```

## Navigation

[Guide](../../README.md) · [Previous: Data Cleanup & Validation](../data-cleanup-validation/README.md) · [Next: Analytics with Window Functions](../window-analytics/README.md)
