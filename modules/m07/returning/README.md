# RETURNING

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Return modified rows with RETURNING

## Prerequisites

[UPSERT with ON CONFLICT](../upsert/README.md).

## Concepts

RETURNING makes INSERT, UPDATE and DELETE return the rows they changed, as a query would. It shows generated keys and defaults right after an insert, the new values after an update, and the removed rows after a delete, without a second query and without guessing which rows were affected. SQLite supports it since 3.35.

Two limits matter. The order of returned rows is not guaranteed, so do not rely on it when several rows change. In PostgreSQL a data-modifying statement with RETURNING can be a common table expression whose rows the main query reads; SQLite does not allow DELETE, INSERT or UPDATE inside a CTE.

## Examples

Insert, update and delete with RETURNING, then roll back:

```sql
BEGIN;
INSERT INTO products (product_id, sku, name, category_id, supplier_id, unit_price_cents) VALUES (13, 'CAB-004', 'USB-C cable 3 m', 1, 2, 1990) RETURNING product_id, sku, active;
UPDATE products SET unit_price_cents = unit_price_cents + 50 WHERE sku = 'OFF-001' RETURNING sku, unit_price_cents;
DELETE FROM stock_movements WHERE movement_id = 20 RETURNING movement_id, product_id, quantity;
ROLLBACK;
```

An upsert that returns the final row:

```sql
DROP TABLE IF EXISTS stock_levels;
CREATE TEMP TABLE stock_levels (product_id INTEGER PRIMARY KEY, on_hand INTEGER NOT NULL);
INSERT INTO stock_levels (product_id, on_hand) VALUES (1, 40), (2, 15);
INSERT INTO stock_levels (product_id, on_hand) VALUES (1, 10) ON CONFLICT (product_id) DO UPDATE SET on_hand = stock_levels.on_hand + excluded.on_hand RETURNING product_id, on_hand;
```

PostgreSQL only, count the rows a DELETE removed with a CTE. SQLite reports a syntax error:

```sql
BEGIN;
WITH removed AS (DELETE FROM stock_movements WHERE reason = 'adjustment' RETURNING product_id) SELECT COUNT(*) AS removed_rows FROM removed;
ROLLBACK;
```

## Expected results

The insert returns 13, CAB-004 and active 1. The update returns OFF-001 with 500. The delete returns movement 20 for product 6 with quantity 8. The upsert returns product 1 with 50. PostgreSQL counts 1 removed adjustment; SQLite reports a syntax error.

## Common errors

Expecting RETURNING rows in a specific order. Running a second SELECT to find a generated key instead of returning it. Using a data-modifying CTE in SQLite.

## Safety

RETURNING does not change what the statement does; the change still happens. Keep these examples inside transactions that roll back.

## Guided activity

Inside a transaction, delete all sale movements of warehouse 2 with RETURNING, and use the returned rows to say which products were affected. Then roll back.

## Summary

RETURNING shows the rows a modification changed; their order is not guaranteed, and only PostgreSQL lets a modification feed a CTE.

## Navigation

[Guide](../../../README.md) · [Previous: UPSERT with ON CONFLICT](../upsert/README.md) · [Next: Transactions and ACID](../transactions/README.md)
