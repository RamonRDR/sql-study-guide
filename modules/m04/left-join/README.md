# LEFT JOIN and missing matches

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Keep unmatched rows and reason about NULL-extended results

## Prerequisites

[INNER JOIN](../inner-join/README.md).

## Concepts

LEFT JOIN, or LEFT OUTER JOIN, keeps every row of the left table. When a left row has no match, the columns of the right table are filled with NULL; this is a NULL-extended row. Use it when the question must include things with no related rows, such as customers who never ordered.

Where a condition goes matters. A condition in ON decides which right rows match and never removes left rows. The same condition in WHERE runs after the join and removes the NULL-extended rows, which turns the LEFT JOIN back into an inner join. To find rows with no match, test a right-side column that cannot be NULL in a real match, such as its primary key, with IS NULL.

## Examples

All customers with their orders, the product nobody ordered, and the same condition in ON and in WHERE:

```sql
SELECT c.customer_id, c.name, o.order_id FROM customers AS c LEFT JOIN orders AS o ON o.customer_id = c.customer_id ORDER BY c.customer_id, o.order_id;
SELECT p.sku, oi.order_id FROM products AS p LEFT JOIN order_items AS oi ON oi.product_id = p.product_id WHERE oi.order_id IS NULL;
SELECT c.customer_id, o.order_id FROM customers AS c LEFT JOIN orders AS o ON o.customer_id = c.customer_id AND o.status = 'pending' ORDER BY c.customer_id;
SELECT c.customer_id, o.order_id FROM customers AS c LEFT JOIN orders AS o ON o.customer_id = c.customer_id WHERE o.status = 'pending' ORDER BY c.customer_id;
```

## Expected results

The first query returns seven rows: two orders each for customers 1 and 2, one each for customers 3 and 4, and Elena Mock with order_id NULL. The only product without order lines is TOL-003. With the status condition in ON, all five customers remain, and only customers 1 and 2 show their pending orders 3 and 6. With the same condition in WHERE, only those two rows remain.

## Common errors

Putting a condition on the right table in WHERE and losing the unmatched rows. Testing IS NULL on a right column that can be NULL in a real match. Expecting NULL-extended rows to compare equal to anything.

## Safety

Joins only read data. When a report must list every customer or product, check that the number of distinct left-side keys, such as COUNT(DISTINCT c.customer_id), matches the row count of the left table; the joined row count can be larger, because one left row appears once per match.

## Guided activity

List every warehouse with the number of adjustment movements it had, including warehouses with none. Decide whether the reason condition belongs in ON or in WHERE, and check both versions.

## Summary

LEFT JOIN keeps all left rows and fills missing matches with NULL; put right-side conditions in ON and find unmatched rows with IS NULL on a key.

## Navigation

[Guide](../../../README.md) · [Previous: INNER JOIN](../inner-join/README.md) · [Next: RIGHT and FULL OUTER JOIN](../right-full-join/README.md)
