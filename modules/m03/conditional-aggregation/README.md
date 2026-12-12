# Conditional aggregation

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Build pivot-style summaries with CASE or FILTER

## Prerequisites

[GROUP BY](../group-by/README.md) and [CASE expressions](../../m02/case-expressions/README.md).

## Concepts

Conditional aggregation computes several filtered aggregates in one pass, which turns rows into columns, like a pivot table. A CASE expression inside the aggregate decides what each row contributes: SUM(CASE WHEN condition THEN 1 ELSE 0 END) counts the matching rows, and COUNT(CASE WHEN condition THEN 1 END) does the same because a CASE without ELSE yields NULL, which COUNT skips.

The SQL standard also defines the FILTER clause: COUNT(*) FILTER (WHERE condition). PostgreSQL supports it, and so does SQLite from version 3.30, so it works in both engines of this guide. CASE inside the aggregate remains the most portable form for other engines.

## Examples

Orders per status as columns, written with FILTER and with CASE, units in and out per warehouse, and bulk lines per order:

```sql
SELECT COUNT(*) FILTER (WHERE status = 'shipped') AS shipped, COUNT(*) FILTER (WHERE status = 'pending') AS pending, COUNT(*) FILTER (WHERE status = 'cancelled') AS cancelled FROM orders;
SELECT COUNT(CASE WHEN status = 'shipped' THEN 1 END) AS shipped, COUNT(CASE WHEN status = 'pending' THEN 1 END) AS pending, COUNT(CASE WHEN status = 'cancelled' THEN 1 END) AS cancelled FROM orders;
SELECT warehouse_id, SUM(CASE WHEN quantity > 0 THEN quantity ELSE 0 END) AS units_in, SUM(CASE WHEN quantity < 0 THEN -quantity ELSE 0 END) AS units_out FROM stock_movements GROUP BY warehouse_id ORDER BY warehouse_id;
SELECT order_id, SUM(CASE WHEN quantity >= 3 THEN 1 ELSE 0 END) AS bulk_lines, COUNT(*) AS lines FROM order_items GROUP BY order_id ORDER BY order_id;
```

## Expected results

Both status queries return 3 shipped, 2 pending and 1 cancelled. Warehouse 1 received 280 units and sent out 10; warehouse 2 received 155 and sent out 7, including the adjustment. Orders 1 to 6 have 1, 0, 1, 1, 1 and 1 bulk lines out of 2, 2, 2, 1, 3 and 2 lines.

## Common errors

Writing SUM(CASE WHEN condition THEN 1 END) and getting NULL instead of 0 when no row matches. Putting the condition in WHERE and losing the rows the other columns need. Forgetting a status and silently leaving rows out of every column.

## Safety

These queries only read data. Check that the columns of a pivot add up to the total row count, so that no category is missed.

## Guided activity

For each category_id, return the number of active and of inactive products as two columns, once with FILTER and once with CASE. Then add a column with COUNT(*) and check that the two columns add up to it.

## Summary

Put a CASE expression or a FILTER clause inside an aggregate to compute several filtered summaries in one query; CASE is the most portable form.

## Navigation

[Guide](../../../README.md) · [Previous: COUNT(*), COUNT(column) and COUNT(DISTINCT)](../count-variants/README.md) · [Next: Grouping pitfalls](../grouping-pitfalls/README.md)
