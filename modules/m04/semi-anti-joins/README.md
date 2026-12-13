# Semi-joins and anti-joins

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Find rows with or without related rows using EXISTS, NOT EXISTS and LEFT JOIN with IS NULL

## Prerequisites

[LEFT JOIN and missing matches](../left-join/README.md).

## Concepts

A semi-join asks which rows have at least one related row; an anti-join asks which rows have none. Neither needs columns from the other table, so a plain join is the wrong tool: it repeats a customer once per order.

EXISTS runs a subquery for each outer row and is true as soon as one related row exists, so each customer appears once. NOT EXISTS is the anti-join. A LEFT JOIN with IS NULL on a key of the right table is another way to write an anti-join; put every condition about the right table in ON. Subqueries in general are covered in the next module; here they only test existence, and SELECT 1 is a convention because the selected values do not matter.

## Examples

Customers with a shipped order, the duplicates of a plain join, customers with no orders, and two ways to find products with no sale:

```sql
SELECT c.name FROM customers AS c WHERE EXISTS (SELECT 1 FROM orders AS o WHERE o.customer_id = c.customer_id AND o.status = 'shipped') ORDER BY c.name;
SELECT c.name FROM customers AS c JOIN orders AS o ON o.customer_id = c.customer_id ORDER BY c.name;
SELECT c.name FROM customers AS c WHERE NOT EXISTS (SELECT 1 FROM orders AS o WHERE o.customer_id = c.customer_id);
SELECT p.sku FROM products AS p LEFT JOIN stock_movements AS m ON m.product_id = p.product_id AND m.reason = 'sale' WHERE m.movement_id IS NULL ORDER BY p.sku;
SELECT p.sku FROM products AS p WHERE NOT EXISTS (SELECT 1 FROM stock_movements AS m WHERE m.product_id = p.product_id AND m.reason = 'sale') ORDER BY p.sku;
```

## Expected results

EXISTS returns Ana Example, Bruno Sample and Diego Test once each. The plain join returns six names, with Ana Example and Bruno Sample twice. NOT EXISTS returns Elena Mock. Both anti-joins return CAB-002, STO-001, STO-002, STO-003 and TOL-003, the products with no sale movement.

## Common errors

Using a join for a yes-or-no question and getting duplicates. Fixing those duplicates with DISTINCT instead of EXISTS. In the LEFT JOIN form, putting the reason condition in WHERE, which turns it back into an inner join and returns no rows.

## Safety

These queries only read data. NOT IN behaves differently when the subquery returns NULL; the IN and EXISTS subqueries lesson covers that trap.

## Guided activity

Find the categories that have at least one inactive product with EXISTS. Then find the warehouses with no adjustment movement, once with NOT EXISTS and once with LEFT JOIN and IS NULL.

## Summary

EXISTS finds rows with a related row and NOT EXISTS rows without one, each row once; LEFT JOIN with IS NULL on a key is an equivalent anti-join.

## Navigation

[Guide](../../../README.md) · [Previous: CROSS JOIN and accidental Cartesian products](../cross-join/README.md) · [Next: UNION, INTERSECT and EXCEPT](../set-operations/README.md)
