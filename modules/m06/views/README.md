# Views

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Encapsulate queries in views and recognize their limits

## Prerequisites

[Derived tables](../../m05/derived-tables/README.md) and [Joins with aggregation](../../m04/joins-with-aggregation/README.md).

## Concepts

A view is a stored query with a name. Selecting from it runs the query against the current data, so a view never goes stale and stores no rows. Views give a complex query a stable name, hide columns a reader does not need and let you join an aggregate like a table.

Views have limits. Changing data through a view works only in some cases: PostgreSQL updates simple views over one table automatically, but not views with GROUP BY, DISTINCT or joins; SQLite never changes data through a view unless you write INSTEAD OF triggers. A view also adds no speed by itself, because the query runs each time. Like the tables in this module, the views here are temporary.

## Examples

A view of order totals, filtered and joined to orders:

```sql
DROP VIEW IF EXISTS order_totals;
CREATE TEMP VIEW order_totals AS SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM order_items GROUP BY order_id;
SELECT order_id, total_cents FROM order_totals WHERE total_cents > 6000 ORDER BY order_id;
SELECT o.status, SUM(t.total_cents) AS revenue_cents FROM orders AS o JOIN order_totals AS t ON t.order_id = o.order_id GROUP BY o.status ORDER BY o.status;
```

The view reflects the current data. Inside a transaction, delete one order's items and count again, then roll back:

```sql
BEGIN;
DELETE FROM order_items WHERE order_id = 6;
SELECT COUNT(*) AS orders_with_items FROM order_totals;
ROLLBACK;
```

Inserting into the aggregate view:

```sql
INSERT INTO order_totals (order_id, total_cents) VALUES (7, 100);
```

Updating through a simple view, inside a transaction that is rolled back:

```sql
DROP VIEW IF EXISTS storage_products;
CREATE TEMP VIEW storage_products AS SELECT product_id, sku, unit_price_cents FROM products WHERE category_id = 4;
BEGIN;
UPDATE storage_products SET unit_price_cents = unit_price_cents + 10 WHERE sku = 'STO-001';
ROLLBACK;
```

## Expected results

Orders 2 (8470), 4 (7960) and 5 (6860) have totals above 6000. Revenue by status is cancelled 7960, pending 8740 and shipped 20160. After the delete, the view counts 5 orders with items; ROLLBACK restores order 6. Inserting into order_totals fails: SQLite reports cannot modify order_totals because it is a view and PostgreSQL reports cannot insert into view "order_totals". The simple view update succeeds in PostgreSQL and changes STO-001 in products, then ROLLBACK undoes it; SQLite reports cannot modify storage_products because it is a view.

## Common errors

Expecting a view to store a snapshot. Writing through a view and forgetting that the change lands in the base table. Stacking views on views until no one can read the plan. Using SELECT * in a view and expecting new columns to appear automatically.

## Safety

The two examples that change data run inside BEGIN ... ROLLBACK, so the dataset is restored. Always check which base table a writable view changes before running UPDATE through it.

## Guided activity

Create a temporary view customer_order_counts with each customer's name and number of orders, including customers with none. Query it for customers without orders, and explain why the view still answers correctly after a new order is inserted.

## Summary

A view names a query and always reads current data; it stores nothing, speeds nothing up by itself and is writable only in limited cases.

## Navigation

[Guide](../../../README.md) · [Previous: Dropping objects safely](../dropping-safely/README.md) · [Next: Generated columns](../generated-columns/README.md)
