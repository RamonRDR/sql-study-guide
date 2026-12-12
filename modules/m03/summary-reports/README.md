# Building summary reports

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Combine filtering, grouping and ordering into inventory reports

## Prerequisites

[Filtering groups with HAVING](../having/README.md) and [Conditional aggregation](../conditional-aggregation/README.md).

## Concepts

A summary report answers one question at a stated grain: one row per warehouse, per product or per customer. Decide the grain first; it becomes the GROUP BY. Then decide which rows count, which becomes WHERE; which groups stay, which becomes HAVING; and how the reader scans the result, which becomes an ORDER BY with a tie-breaker.

Name every computed column, keep money in integer cents and order deterministically. A report that needs names from another table, such as product names, uses joins, which the next module covers; these reports stay on one table.

## Examples

Movements per warehouse, products with low stock, customer activity without cancelled orders, and large orders:

```sql
SELECT warehouse_id, COUNT(*) FILTER (WHERE reason = 'receipt') AS receipts, COUNT(*) FILTER (WHERE reason = 'sale') AS sales, COUNT(*) FILTER (WHERE reason = 'adjustment') AS adjustments, SUM(quantity) AS net_units FROM stock_movements GROUP BY warehouse_id ORDER BY warehouse_id;
SELECT product_id, SUM(quantity) AS on_hand, COUNT(*) AS movements FROM stock_movements GROUP BY product_id HAVING SUM(quantity) < 20 ORDER BY on_hand, product_id;
SELECT customer_id, COUNT(*) AS orders, MIN(ordered_on) AS first_order, MAX(ordered_on) AS last_order FROM orders WHERE status <> 'cancelled' GROUP BY customer_id ORDER BY orders DESC, customer_id;
SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents, SUM(quantity) AS units FROM order_items GROUP BY order_id HAVING SUM(quantity * unit_price_cents) >= 5000 ORDER BY total_cents DESC;
```

## Expected results

Warehouse 1 has 6 receipts, 4 sales, no adjustments and 270 net units; warehouse 2 has 6 receipts, 3 sales, 1 adjustment and 148 net units. The low stock report lists product 6 with 8 units and 1 movement, product 10 with 11 and 2, product 4 with 14 and 2, and product 3 with 19 and 2. Customers 1 and 2 have two orders each, from 2026-01-05 to 2026-01-12 and from 2026-01-07 to 2026-01-28; customer 4 has one, on 2026-01-20. Orders 2, 4, 5 and 6 reach 5000 cents, with 8470, 7960, 6860 and 5430 cents and 3, 4, 6 and 7 units.

## Common errors

Starting from columns instead of the question and grain. Ordering without a tie-breaker, so equal values swap between runs. Leaving a status or reason out of a pivot. Mixing row filters and group filters.

## Safety

Reports only read data, but people act on them. State the grain, the filters and the date of the data next to every shared report.

## Guided activity

Build a report with one row per order status: the number of orders, the number of customers and the first and last order date, ordered by the number of orders from highest to lowest and then by status. Write the grain and the filters as a comment above the query.

## Summary

Choose the grain, then the row filters, group filters and ordering; name each column and keep the report deterministic.

## Navigation

[Guide](../../../README.md) · [Previous: Grouping pitfalls](../grouping-pitfalls/README.md)
