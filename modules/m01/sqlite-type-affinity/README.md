# SQLite type affinity and STRICT tables

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Explain SQLite type affinity, its risks and STRICT tables

## Prerequisites

[Core data types](../data-types/README.md).

## Concepts

In ordinary SQLite tables, a declared type is a preference called type affinity, not a rule. A column declared INTEGER converts text that looks like a number into an integer, but stores other text as text. Each value keeps its own storage class: NULL, INTEGER, REAL, TEXT or BLOB, which typeof reveals.

This flexibility is convenient but risky: wrong values enter silently and comparisons behave unexpectedly. Since SQLite 3.37, a STRICT table enforces the declared types and rejects values that cannot be stored exactly. STRICT tables only allow the types INTEGER, INT, REAL, TEXT, BLOB and ANY. This guide's minimum, 3.35, does not support STRICT, so check your version first.

## Examples

Create two temporary tables. The first uses affinity, the second is STRICT:

```sql
CREATE TEMP TABLE loose_values (value INTEGER);
INSERT INTO loose_values (value) VALUES ('12'), ('twelve');
SELECT value, typeof(value) FROM loose_values ORDER BY rowid;
CREATE TEMP TABLE strict_values (value INTEGER) STRICT;
INSERT INTO strict_values (value) VALUES ('twelve');
```

These statements are SQLite-specific.

## Expected results

The SELECT returns 12 with storage class integer and twelve with storage class text: both rows were accepted. The last insert fails with cannot store TEXT value in INTEGER column, and the STRICT table stays empty.

## Common errors

Assuming a declared INTEGER column only contains integers. Using STRICT on SQLite older than 3.37, which reports a syntax error. Declaring types such as VARCHAR(20) in a STRICT table, which only accepts the six listed types.

## Safety

Temporary tables disappear when the connection closes, so these examples leave nothing behind in the practice file.

## Guided activity

Insert 3.5, '007' and an empty string into loose_values and predict their storage classes before checking typeof. Then repeat with a STRICT version of the table and record which values are rejected.

## Summary

SQLite affinity converts when it can and stores otherwise; STRICT tables, from 3.37, make declared types binding.

## Navigation

[Guide](../../../README.md) · [Previous: Core data types](../data-types/README.md) · [Next: PostgreSQL types](../postgresql-types/README.md)
