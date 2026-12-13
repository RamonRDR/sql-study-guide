# UPDATE

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Update rows safely with WHERE and verify the affected rows

## Prerequisites

[INSERT](../insert/README.md) and [Filtering with WHERE](../../m02/where-filters/README.md).

## Concepts

UPDATE changes columns in the rows that match its WHERE clause. Without WHERE it changes every row of the table, which is rarely what you want. Before an UPDATE, run a SELECT with the same WHERE to see exactly which rows will change, and after it, check the count of changed rows: psql prints it as UPDATE n, and SQLite's changes() function returns it.

The new value can use the old one, as in unit_price_cents + 50, and WHERE can use a subquery to select rows by data in another table. Constraints apply as for INSERT: an update that breaks a CHECK or a foreign key is rejected as a whole.

## Examples

Preview the rows first:

```sql
SELECT sku, unit_price_cents FROM products WHERE category_id = 3 ORDER BY sku;
```

Raise the price of office supplies and check the result:

```sql
BEGIN;
UPDATE products SET unit_price_cents = unit_price_cents + 50 WHERE category_id = 3;
SELECT sku, unit_price_cents FROM products WHERE category_id = 3 ORDER BY sku;
ROLLBACK;
```

SQLite only, count the changed rows:

```sql
BEGIN;
UPDATE products SET unit_price_cents = unit_price_cents + 50 WHERE category_id = 3;
SELECT changes() AS changed_rows;
ROLLBACK;
```

What happens without WHERE:

```sql
BEGIN;
UPDATE products SET active = 0;
SELECT COUNT(*) AS active_products FROM products WHERE active = 1;
ROLLBACK;
```

Ship Ana Example's pending orders, chosen with a subquery:

```sql
BEGIN;
UPDATE orders SET status = 'shipped' WHERE status = 'pending' AND customer_id IN (SELECT customer_id FROM customers WHERE name = 'Ana Example');
SELECT order_id, status FROM orders WHERE status = 'pending' ORDER BY order_id;
ROLLBACK;
```

A value that breaks a CHECK constraint:

```sql
UPDATE orders SET status = 'lost' WHERE order_id = 3;
```

## Expected results

The preview shows OFF-001 450, OFF-002 790 and OFF-003 2490; after the update they are 500, 840 and 2540, and changes() returns 3. Without WHERE every product becomes inactive, so the active count is 0. After the subquery update only order 6 is still pending. Status lost fails with CHECK constraint failed or violates check constraint. Each ROLLBACK restores the original data.

## Common errors

Forgetting WHERE. Writing a WHERE that matches more rows than intended, for example on a name that is not unique. Not checking the number of changed rows. Updating a key that other tables reference.

## Safety

Preview with SELECT, run the UPDATE inside a transaction, check the count and the rows, and only then decide between COMMIT and ROLLBACK. These examples always roll back.

## Guided activity

Inside a transaction, mark product TOL-003 as active again and reduce its price by 10 percent using integer arithmetic. Preview, update, check the changed-row count, then roll back.

## Summary

UPDATE changes the rows its WHERE selects; preview them, check the count, and keep the change inside a transaction until it is verified.

## Navigation

[Guide](../../../README.md) · [Previous: INSERT](../insert/README.md) · [Next: DELETE](../delete/README.md)
