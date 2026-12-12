# PostgreSQL types

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Use PostgreSQL types such as numeric, text, timestamptz, boolean and identity columns

## Prerequisites

[Core data types](../data-types/README.md) and the optional [PostgreSQL setup](../../m00/installing-postgresql/README.md).

## Concepts

PostgreSQL enforces column types strictly and rejects values that cannot be converted. Key types: integer and bigint for whole numbers; numeric(p, s) for exact decimals with precision and scale; text for strings of any length; boolean for true and false; date for calendar days; and timestamptz for moments in time, stored in UTC and displayed in the session time zone.

An identity column generates surrogate keys automatically: GENERATED ALWAYS AS IDENTITY creates numbers that the application cannot overwrite by accident. Identity columns follow the SQL standard and replace the older serial notation.

## Examples

Create a temporary table with several types and read it back:

```sql
CREATE TEMP TABLE price_check (
  id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  amount numeric(10, 2) NOT NULL,
  in_stock boolean NOT NULL,
  checked_at timestamptz NOT NULL);
INSERT INTO price_check (amount, in_stock, checked_at) VALUES (12.9, true, '2026-01-05 10:00:00+00');
SELECT id, amount, in_stock, checked_at AT TIME ZONE 'UTC' FROM price_check;
```

Then try an invalid value:

```sql
CREATE TEMP TABLE typed_values (value integer);
INSERT INTO typed_values (value) VALUES ('twelve');
```

These statements are PostgreSQL-specific.

## Expected results

The SELECT returns 1, 12.90, t and 2026-01-05 10:00:00: the identity produced 1, numeric kept two decimal places and the timestamp is shown in UTC. The last insert fails with invalid input syntax for type integer.

## Common errors

Using timestamp without time zone for real events and losing the offset. Expecting numeric(10, 2) to keep more than two decimal places: values are rounded to the scale. Inserting explicit values into a GENERATED ALWAYS identity column, which is rejected.

## Safety

Temporary tables vanish when the session ends. Run these examples in sql_guide_practice, never in a database you want to keep.

## Guided activity

Add a row with amount 7.456 to price_check and predict the stored value. Then run SET TIME ZONE to a zone of your choice and select checked_at without AT TIME ZONE to see how the display changes.

## Summary

PostgreSQL types are enforced: numeric for exact values, timestamptz for moments, boolean for flags and identity columns for surrogate keys.

## Navigation

[Guide](../../../README.md) · [Previous: SQLite type affinity and STRICT tables](../sqlite-type-affinity/README.md) · [Next: NULL and three-valued logic](../null-semantics/README.md)
