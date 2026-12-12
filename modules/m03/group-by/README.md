# GROUP BY

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Group rows and compute aggregates per group

## Prerequisites

[Aggregate functions](../aggregate-functions/README.md).

## Concepts

GROUP BY splits the filtered rows into groups that share the same values in the grouping columns and computes the aggregates once per group. The result has one row per group. Several grouping columns form one key: GROUP BY warehouse_id, reason creates a group for each combination that occurs in the data.

Every column in the SELECT list must be a grouping column or appear inside an aggregate, because a group has many rows but returns only one. Rows whose grouping column is NULL form a single group of their own. GROUP BY does not promise any order; add ORDER BY to make the result deterministic.

## Examples

Products per category, the total of each order, movements per warehouse and reason, and orders per status:

```sql
SELECT category_id, COUNT(*) AS products, MIN(unit_price_cents) AS cheapest FROM products GROUP BY category_id ORDER BY category_id;
SELECT order_id, SUM(quantity * unit_price_cents) AS order_total_cents FROM order_items GROUP BY order_id ORDER BY order_id;
SELECT warehouse_id, reason, SUM(quantity) AS units FROM stock_movements GROUP BY warehouse_id, reason ORDER BY warehouse_id, reason;
SELECT status, COUNT(*) AS orders FROM orders GROUP BY status ORDER BY status;
```

## Expected results

Each of the four categories has 3 products; the cheapest are 1290, 890, 450 and 540. The order totals are 4830, 8470, 3310, 7960, 6860 and 5430 cents for orders 1 to 6. Warehouse 1 has receipts of 280 units and sales of -10; warehouse 2 has an adjustment of -1, receipts of 155 and sales of -6. There are 1 cancelled, 2 pending and 3 shipped orders.

## Common errors

Selecting a column that is neither grouped nor aggregated; the grouping pitfalls lesson shows how engines react. Relying on the order in which groups come back. Grouping by too many columns and getting one row per detail instead of one per summary.

## Safety

These queries only read data. A wrong grouping key produces plausible but wrong totals, so check one group by hand before trusting a report.

## Guided activity

Write a query that returns the units sold per product from order_items, sorted by units sold from highest to lowest and then by product_id. Then group products by category_id and active and explain why category 2 appears twice.

## Summary

GROUP BY returns one row per combination of grouping values, with aggregates computed per group; select only grouped or aggregated columns and sort with ORDER BY.

## Navigation

[Guide](../../../README.md) · [Previous: Aggregate functions](../aggregate-functions/README.md) · [Next: Filtering groups with HAVING](../having/README.md)
