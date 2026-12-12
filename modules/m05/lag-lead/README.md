# LAG, LEAD and period comparisons

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare rows with previous and next values

## Prerequisites

[Window function basics](../window-basics/README.md).

## Concepts

LAG returns a value from a previous row of the window and LEAD from a following row, by default one row away. With PARTITION BY the lookup stays inside each partition, so the next order of a customer never comes from another customer. The first row has no previous row and gets NULL, unless a default is passed as the third argument.

Comparing a row with its neighbour answers period questions: the change since the previous order, the days between orders, the next planned event. Date arithmetic differs by engine: SQLite subtracts julianday values and returns a floating-point number of days, while PostgreSQL subtracts DATE values and returns an integer.

## Examples

The previous order date, each customer's next order, and the change since the previous total with a default:

```sql
SELECT order_id, ordered_on, LAG(ordered_on) OVER (ORDER BY ordered_on, order_id) AS previous_order FROM orders ORDER BY order_id;
SELECT customer_id, order_id, LEAD(order_id) OVER (PARTITION BY customer_id ORDER BY ordered_on) AS next_order FROM orders ORDER BY customer_id, order_id;
SELECT order_id, total_cents, total_cents - LAG(total_cents, 1, 0) OVER (ORDER BY order_id) AS change_cents FROM (SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM order_items GROUP BY order_id) AS t ORDER BY order_id;
```

Days since the previous order, in SQLite and in PostgreSQL:

```sql
SELECT order_id, julianday(ordered_on) - julianday(LAG(ordered_on) OVER (ORDER BY ordered_on, order_id)) AS days_since_previous FROM orders ORDER BY order_id;
SELECT order_id, ordered_on - LAG(ordered_on) OVER (ORDER BY ordered_on, order_id) AS days_since_previous FROM orders ORDER BY order_id;
```

## Expected results

Order 1 has no previous order, so LAG returns NULL; each later order shows the date of the one before. Customer 1's order 1 is followed by order 3, customer 2's order 2 by order 6, and the last order of each customer has NULL. The change column is 4830, 3640, -5160, 4650, -1100 and -1430; the default 0 makes the first change equal to the first total. The gaps are NULL, 2, 5, 3, 5 and 8 days: 2.0, 5.0 and so on in SQLite, and 2, 5 and so on in PostgreSQL.

## Common errors

Forgetting PARTITION BY and comparing rows of different customers. Ordering the window differently from the result and misreading the previous row. Treating the NULL of the first row as zero without saying so.

## Safety

These functions only read data. State the order used for previous and next in any report, because it defines the comparison.

## Guided activity

For each stock movement of product 1, return the quantity and the quantity of the previous movement of the same product. Then compute the days between consecutive movements in the engine you use.

## Summary

LAG and LEAD read previous and following rows inside the window; partition them per entity, choose defaults explicitly, and mind the engine's date arithmetic.

## Navigation

[Guide](../../../README.md) · [Previous: Running totals and frames](../running-totals/README.md)
