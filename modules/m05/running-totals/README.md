# Running totals and frames

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compute cumulative and moving aggregates with window frames

## Prerequisites

[Window function basics](../window-basics/README.md).

## Concepts

An aggregate with ORDER BY inside OVER becomes cumulative: SUM over the rows from the start of the partition up to the current row is a running total. PARTITION BY restarts it for each group, such as the stock of each product.

The rows that count are defined by the window frame. With ORDER BY and no explicit frame, the default is RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW, which includes every row that ties with the current one in the ordering. Rows with the same date therefore get the same running total. ROWS BETWEEN counts physical rows instead; with a unique ordering it gives a true row-by-row total, and ROWS BETWEEN 1 PRECEDING AND CURRENT ROW gives a moving sum of two rows.

## Examples

A running total of order totals, stock per product over time, the default frame against a ROWS frame, and a moving sum:

```sql
SELECT order_id, total_cents, SUM(total_cents) OVER (ORDER BY order_id) AS running_cents FROM (SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM order_items GROUP BY order_id) AS t ORDER BY order_id;
SELECT product_id, movement_id, quantity, SUM(quantity) OVER (PARTITION BY product_id ORDER BY moved_on, movement_id) AS on_hand FROM stock_movements WHERE product_id IN (1, 4) ORDER BY product_id, movement_id;
SELECT movement_id, moved_on, quantity, SUM(quantity) OVER (ORDER BY moved_on) AS range_total, SUM(quantity) OVER (ORDER BY moved_on, movement_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS rows_total FROM stock_movements WHERE warehouse_id = 1 AND moved_on <= '2026-01-03' ORDER BY movement_id;
SELECT order_id, total_cents, SUM(total_cents) OVER (ORDER BY order_id ROWS BETWEEN 1 PRECEDING AND CURRENT ROW) AS last_two_cents FROM (SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM order_items GROUP BY order_id) AS t ORDER BY order_id;
```

## Expected results

The running total grows 4830, 13300, 16610, 24570, 31430 and 36860. Product 1 goes from 50 to 48 units and product 4 from 15 to 14. In warehouse 1, the default frame gives 80 to both movements of 2026-01-02 and 195 to both of 2026-01-03, while the ROWS frame gives 50, 80, 95 and 195. The moving sum of two orders is 4830, 13300, 11780, 11270, 14820 and 12290.

## Common errors

Relying on the default RANGE frame when the ordering has ties. Ordering the window by a non-unique column with ROWS and getting a non-deterministic total. Forgetting PARTITION BY and running one total across all products.

## Safety

Running totals only read data. Reconcile the last running value with a plain SUM before using it in a report.

## Guided activity

Compute the running stock of each warehouse ordered by moved_on and movement_id, with an explicit ROWS frame. Then compute a three-order moving sum of order totals.

## Summary

ORDER BY inside OVER makes aggregates cumulative; the default RANGE frame groups ties, and an explicit ROWS frame counts rows one by one.

## Navigation

[Guide](../../../README.md) · [Previous: Ranking functions](../ranking-functions/README.md) · [Next: LAG, LEAD and period comparisons](../lag-lead/README.md)
