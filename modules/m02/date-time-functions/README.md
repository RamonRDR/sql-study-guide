# Date and time functions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Filter and format dates and times, comparing SQLite and PostgreSQL

## Prerequisites

[Filtering with WHERE](../where-filters/README.md) and [Core data types](../../m01/data-types/README.md).

## Concepts

Date filtering works the same way in both engines when dates are stored in ISO format: compare with ISO literals. A half-open range, start included and end excluded, avoids gaps and overlaps between consecutive periods.

Date arithmetic and formatting differ. SQLite works with ISO text through date, datetime, strftime and julianday. PostgreSQL has real date and timestamp types: adding an integer to a date adds days, subtracting two dates returns days, and to_char formats values. CURRENT_DATE exists in both, but its result changes every day, so exercises avoid it.

## Examples

A half-open range that works in both engines:

```sql
SELECT order_id FROM orders WHERE ordered_on >= '2026-01-10' AND ordered_on < '2026-01-20' ORDER BY order_id;
```

SQLite only:

```sql
SELECT date('2026-01-28', '+7 days') AS due_on;
SELECT order_id, strftime('%Y-%m', ordered_on) AS order_month FROM orders WHERE order_id = 1;
SELECT julianday('2026-01-28') - julianday('2026-01-05') AS days;
```

PostgreSQL only:

```sql
SELECT DATE '2026-01-28' + 7 AS due_on;
SELECT order_id, to_char(ordered_on, 'YYYY-MM') AS order_month FROM orders WHERE order_id = 1;
SELECT DATE '2026-01-28' - DATE '2026-01-05' AS days;
```

## Expected results

The range returns orders 3 and 4. Both engines compute the due date 2026-02-04 and the month 2026-01 for order 1. The day difference is 23.0 in SQLite, a real number, and 23 in PostgreSQL, an integer.

## Common errors

Using BETWEEN with timestamps and missing events late on the last day. Storing dates in a local format that does not sort. Mixing engine-specific functions in code that must run on both.

## Safety

These queries only read data. Avoid CURRENT_DATE in tests and exercises because results change over time.

## Guided activity

List orders placed in the second half of January 2026 with a half-open range. Then compute, in your engine, the date 30 days after each order.

## Summary

Filter with ISO literals and half-open ranges in both engines; date arithmetic and formatting use engine-specific functions.

## Navigation

[Guide](../../../README.md) · [Previous: Text functions](../text-functions/README.md)
