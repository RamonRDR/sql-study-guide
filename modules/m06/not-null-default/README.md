# NOT NULL and DEFAULT

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Enforce required values and sensible defaults

## Prerequisites

[CREATE TABLE](../create-table/README.md) and [NULL and three-valued logic](../../m01/null-semantics/README.md).

## Concepts

NOT NULL makes a column required: every INSERT or UPDATE that would leave it empty fails. Declare it on every column whose absence would make the row meaningless, such as a product's name or price.

DEFAULT fills a column only when the INSERT does not mention it. An explicit NULL is still a value the statement asked for, so the default is not applied: on a NOT NULL column the statement fails, and on a nullable column NULL is stored. PostgreSQL also accepts the keyword DEFAULT inside VALUES to request the default explicitly; SQLite does not, so omit the column there.

Combine the two for columns such as status: NOT NULL DEFAULT 'draft' makes the value required while letting most inserts skip it.

## Examples

A missing name, and an explicit NULL for a column that has a default:

```sql
DROP TABLE IF EXISTS draft_products;
CREATE TEMP TABLE draft_products (draft_id INTEGER PRIMARY KEY, sku TEXT NOT NULL, name TEXT NOT NULL, unit_price_cents INTEGER NOT NULL, status TEXT NOT NULL DEFAULT 'draft');
INSERT INTO draft_products (draft_id, sku, unit_price_cents) VALUES (4, 'NEW-004', 990);
INSERT INTO draft_products (draft_id, sku, name, unit_price_cents, status) VALUES (5, 'NEW-005', 'Tape Dispenser', 1490, NULL);
```

The DEFAULT keyword works in PostgreSQL and is a syntax error in SQLite:

```sql
INSERT INTO draft_products (draft_id, sku, name, unit_price_cents, status) VALUES (5, 'NEW-005', 'Tape Dispenser', 1490, DEFAULT);
```

A nullable column with a default:

```sql
DROP TABLE IF EXISTS draft_notes;
CREATE TEMP TABLE draft_notes (note_id INTEGER PRIMARY KEY, note TEXT DEFAULT 'none');
INSERT INTO draft_notes (note_id) VALUES (1);
INSERT INTO draft_notes (note_id, note) VALUES (2, NULL);
SELECT note_id, note FROM draft_notes ORDER BY note_id;
```

## Expected results

The first INSERT fails: SQLite reports NOT NULL constraint failed: draft_products.name and PostgreSQL reports null value in column "name". The second fails the same way for status, even though status has a default. The DEFAULT keyword inserts a row with status draft in PostgreSQL; SQLite reports near "DEFAULT": syntax error. In draft_notes, row 1 received the default none and row 2 kept the explicit NULL.

## Common errors

Expecting a default to replace an explicit NULL. Adding DEFAULT without NOT NULL and then finding NULL values anyway. Using the DEFAULT keyword in a script that must also run on SQLite. Using an empty string as a placeholder instead of declaring the rule.

## Safety

Constraint failures leave the table unchanged, so the failing examples are safe to repeat. Everything happens in temporary tables.

## Guided activity

Add a temporary table draft_reviews with a required rating and an optional comment that defaults to 'no comment'. Insert one row that omits the comment and one that sets it to NULL, and explain the two results.

## Summary

NOT NULL makes a value required; DEFAULT applies only when the column is omitted, never to an explicit NULL.

## Navigation

[Guide](../../../README.md) · [Previous: CREATE TABLE](../create-table/README.md) · [Next: UNIQUE and CHECK constraints](../unique-and-check/README.md)
