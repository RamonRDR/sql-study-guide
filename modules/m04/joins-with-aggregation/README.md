# Joins with aggregation

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Aggregate across joins without double counting

## Prerequisites

[LEFT JOIN and missing matches](../left-join/README.md) and [GROUP BY](../../m03/group-by/README.md).

## Concepts

Joining first and aggregating afterwards is common: revenue per category needs order lines joined to orders, to leave out cancelled orders, and to products and categories. Two traps follow. With a LEFT JOIN, COUNT(*) counts the NULL-extended row as 1; count a right-side key instead, which yields 0 for unmatched rows. And joining one row to several independent lists multiplies them: a product with two order lines and two stock movements becomes four joined rows, so every sum doubles.

Avoid double counting by aggregating each list before joining it, with a subquery in FROM, which the derived tables lesson covers in depth, or by counting distinct keys when only a count is needed. Always compare a joined total with the same total computed on one table.

## Examples

Orders per customer including those without orders, revenue per category, a doubled sum and its fix, and spending per customer:

```sql
SELECT c.customer_id, COUNT(o.order_id) AS orders, COUNT(*) AS joined_rows FROM customers AS c LEFT JOIN orders AS o ON o.customer_id = c.customer_id GROUP BY c.customer_id ORDER BY c.customer_id;
SELECT c.name AS category, SUM(oi.quantity * oi.unit_price_cents) AS revenue_cents FROM order_items AS oi JOIN orders AS o ON o.order_id = oi.order_id JOIN products AS p ON p.product_id = oi.product_id JOIN categories AS c ON c.category_id = p.category_id WHERE o.status <> 'cancelled' GROUP BY c.name ORDER BY revenue_cents DESC;
SELECT p.sku, SUM(oi.quantity) AS units_ordered, COUNT(*) AS joined_rows FROM products AS p JOIN order_items AS oi ON oi.product_id = p.product_id JOIN stock_movements AS m ON m.product_id = p.product_id WHERE p.product_id = 1 GROUP BY p.sku;
SELECT p.sku, s.units_ordered FROM products AS p JOIN (SELECT product_id, SUM(quantity) AS units_ordered FROM order_items GROUP BY product_id) AS s ON s.product_id = p.product_id WHERE p.product_id = 1;
SELECT o.customer_id, COUNT(DISTINCT o.order_id) AS orders, SUM(oi.quantity * oi.unit_price_cents) AS spent_cents FROM orders AS o JOIN order_items AS oi ON oi.order_id = o.order_id WHERE o.status <> 'cancelled' GROUP BY o.customer_id ORDER BY o.customer_id;
```

## Expected results

Customers 1 to 5 have 2, 2, 1, 1 and 0 orders, while COUNT(*) reports 1 joined row for customer 5. Without the cancelled order, revenue is 9600 cents for Office Supplies, 7750 for Cables, 5790 for Hand Tools and 5760 for Storage. Joining CAB-001 to both lists returns 4 joined rows and 6 units, double the true 3, which the aggregate-before-join query returns. Customers 1, 2 and 4 spent 8140, 13900 and 6860 cents on 2, 2 and 1 orders, without the cancelled order.

## Common errors

Counting with COUNT(*) after a LEFT JOIN. Joining several one-to-many tables at once and summing. Hiding a doubled sum with DISTINCT inside SUM, which also merges equal amounts that are genuinely different.

## Safety

These queries only read data, but doubled totals look plausible. Reconcile every joined total with a single-table total before sharing a report.

## Guided activity

For each product, return the units ordered and the net stock movement in two columns without double counting. Then check one product by hand against order_items and stock_movements.

## Summary

Count a right-side key after LEFT JOIN, aggregate each one-to-many list before joining it, and reconcile joined totals with single-table totals.

## Navigation

[Guide](../../../README.md) · [Previous: UNION, INTERSECT and EXCEPT](../set-operations/README.md)
