# N+1 queries and batching

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Detect N+1 access patterns and replace them with set-based queries

## Prerequisites

[Reading execution plans](../execution-plans/README.md) · [INNER JOIN](../../m04/inner-join/README.md).

## Concepts

The N+1 pattern appears when application code runs one query to fetch a list, then one more query for each item in it: one query for the orders, then N queries for each order's total or customer. Each query is fast on its own, but every round trip to the database adds latency and work, so the total time grows with the length of the list. The pattern often hides inside loops and object mappers, and shows up in logs as many nearly identical statements.

Databases work best on sets. Replace the loop with one query that computes all the totals with GROUP BY, or that brings related data with a join. When the list of keys comes from the application, batch them: ask for a group of keys with IN, or join with a temporary list, instead of asking one by one.

Measure before and after by counting the statements the application sends, not only by timing a single query.

## Examples

The loop: one statement per order, repeated for every order:

```sql
SELECT SUM(quantity * unit_price_cents) AS total_cents FROM order_items WHERE order_id = 1;
SELECT SUM(quantity * unit_price_cents) AS total_cents FROM order_items WHERE order_id = 2;
```

The same totals in one set-based statement:

```sql
SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM order_items GROUP BY order_id ORDER BY order_id;
```

A batch for a known list of orders:

```sql
SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM order_items WHERE order_id IN (1, 2, 3) GROUP BY order_id ORDER BY order_id;
```

Related data in one join instead of a lookup per order:

```sql
SELECT o.order_id, c.name FROM orders AS o JOIN customers AS c ON c.customer_id = o.customer_id ORDER BY o.order_id;
```

## Expected results

Order 1 totals 4830 and order 2 totals 8470. The set-based query returns all six orders in one statement: 4830, 8470, 3310, 7960, 6860 and 5430. The batch returns orders 1, 2 and 3. The join returns each order with its customer name, from Ana Example for order 1 to Bruno Sample for order 6.

## Common errors

Timing one query of the loop and calling it fast. Fixing N+1 with a cache instead of a set-based query. Building IN lists by concatenating text instead of using parameters. Fetching whole tables to avoid N+1 when only a batch is needed.

## Safety

The examples only read the dataset.

## Guided activity

Write the N+1 version of a report that shows each product with its total quantity sold, then replace it with one LEFT JOIN and GROUP BY query. Count how many statements each version needs for the 12 products.

## Summary

Replace one-query-per-item loops with set-based queries, joins or batches, and measure the number of statements sent.

## Navigation

[Guide](../../../README.md) · [Previous: Index-friendly predicates](../index-friendly-predicates/README.md) · [Next: Keyset pagination](../keyset-pagination/README.md)
