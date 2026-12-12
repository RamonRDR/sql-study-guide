# CASE expressions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Derive categories and labels with CASE expressions

## Prerequisites

[Filtering with WHERE](../where-filters/README.md).

## Concepts

A CASE expression returns a value chosen by conditions and can appear anywhere a value can. A searched CASE tests conditions in order and uses the first that is true. A simple CASE compares one expression with several values. ELSE gives the value when nothing matches; without ELSE the result is NULL.

CASE derives categories and labels without changing stored data, for example price bands for a report or readable names for status codes.

## Examples

A searched CASE, a simple CASE and a CASE without ELSE:

```sql
SELECT sku, CASE WHEN unit_price_cents >= 2000 THEN 'premium' WHEN unit_price_cents >= 1000 THEN 'standard' ELSE 'budget' END AS price_band FROM products WHERE category_id = 1 OR category_id = 3 ORDER BY sku;
SELECT order_id, CASE status WHEN 'shipped' THEN 'done' WHEN 'pending' THEN 'open' ELSE 'closed' END AS stage FROM orders ORDER BY order_id;
SELECT sku, CASE WHEN active = 0 THEN 'inactive' END AS flag FROM products WHERE category_id = 2 ORDER BY sku;
```

## Expected results

The first query labels CAB-001 and CAB-002 standard, CAB-003 premium, OFF-001 and OFF-002 budget and OFF-003 premium. The second returns done, done, open, closed, done and open for orders 1 to 6. The third returns NULL for TOL-001 and TOL-002 and inactive for TOL-003.

## Common errors

Ordering conditions from the widest to the narrowest, so later branches never match. Forgetting ELSE and getting unexpected NULLs. Returning values of different types from different branches.

## Safety

CASE only computes values in the result; stored data stays unchanged.

## Guided activity

Label each stock movement as incoming when quantity is positive and outgoing otherwise, and add a third label for adjustments based on the reason column. Check that every row receives a label.

## Summary

CASE returns the value of the first matching branch, or ELSE, or NULL; use it to derive labels without changing data.

## Navigation

[Guide](../../../README.md) · [Previous: DISTINCT and duplicates](../distinct/README.md) · [Next: Text functions](../text-functions/README.md)
