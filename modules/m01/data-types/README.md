# Core data types

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Select appropriate numeric, text, boolean and date/time types

## Prerequisites

[Tables, rows and columns](../tables-rows-columns/README.md).

## Concepts

A data type defines which values a column accepts and how they compare, sort and calculate. The core families are integers, exact decimals, approximate floating-point numbers, text, booleans and dates or timestamps.

Money and quantities need exact arithmetic. Floating-point types store binary approximations, so 0.1 + 0.2 is not exactly 0.3. This dataset stores prices as integer cents to stay exact in every engine. Dates use ISO 8601 text such as 2026-01-20, which sorts correctly as text and is understood by both engines. Store booleans as a true boolean type where available, or as constrained 0 and 1 values.

## Examples

Exact integer cents, a decimal literal comparison and a date filter:

```sql
SELECT sku, unit_price_cents FROM products WHERE unit_price_cents BETWEEN 1000 AND 1500 ORDER BY unit_price_cents;
SELECT 0.1 + 0.2 = 0.3 AS exact;
SELECT order_id, ordered_on FROM orders WHERE ordered_on >= '2026-01-20' ORDER BY ordered_on;
```

## Expected results

The first query returns TOL-002 with 1150 and CAB-001 with 1290. The second returns 0 in SQLite, which uses floating point, and t (true) in PostgreSQL, which treats these literals as exact numeric. The third returns orders 5 (2026-01-20) and 6 (2026-01-28).

## Common errors

Storing money in floating-point columns. Storing dates in a local format such as 20/01/2026, which neither sorts nor compares correctly. Storing numbers as text and getting text ordering, where 10 sorts before 9.

## Safety

These queries only read data. When you design tables later, choose types on the practice database first and test edge values.

## Guided activity

For each column of orders and order_items, name its type family and explain why it fits. Then write the price of every product in currency units by dividing unit_price_cents by 100 in your head, and check two of them against the dataset.

## Summary

Choose exact types for money, ISO dates for time, and real booleans or constrained flags; types define valid values and correct comparisons.

## Navigation

[Guide](../../../README.md) · [Previous: Foreign keys and relationships](../foreign-keys/README.md) · [Next: SQLite type affinity and STRICT tables](../sqlite-type-affinity/README.md)
