# Generated columns

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Define computed columns and compare dialect support

## Prerequisites

[CREATE TABLE](../create-table/README.md) and [Text functions](../../m02/text-functions/README.md).

## Concepts

A generated column computes its value from other columns of the same row, using an expression declared once in the table: GENERATED ALWAYS AS (expression). The value follows every insert and update, so it cannot drift from its inputs, and you cannot write it directly.

STORED computes the value when the row is written and keeps it on disk. VIRTUAL computes it when the row is read. SQLite (3.31 and later) supports both and defaults to VIRTUAL. PostgreSQL 16 supports only STORED; PostgreSQL 18 adds VIRTUAL. Write STORED for scripts that must run on both.

The expression may use only columns of the same row and deterministic functions; it cannot call subqueries or reference another table. In PostgreSQL it cannot reference another generated column either. SQLite's ALTER TABLE can add a VIRTUAL generated column but not a STORED one; PostgreSQL adds STORED columns and fills them for existing rows.

## Examples

A line total computed from quantity and price:

```sql
DROP TABLE IF EXISTS draft_order_lines;
CREATE TEMP TABLE draft_order_lines (line_id INTEGER PRIMARY KEY, quantity INTEGER NOT NULL, unit_price_cents INTEGER NOT NULL, line_total_cents INTEGER GENERATED ALWAYS AS (quantity * unit_price_cents) STORED);
INSERT INTO draft_order_lines (line_id, quantity, unit_price_cents) VALUES (1, 3, 450), (2, 2, 1290);
SELECT line_id, quantity, unit_price_cents, line_total_cents FROM draft_order_lines ORDER BY line_id;
```

The value follows an update:

```sql
UPDATE draft_order_lines SET quantity = 5 WHERE line_id = 1;
SELECT line_total_cents FROM draft_order_lines WHERE line_id = 1;
```

Writing the generated column directly:

```sql
INSERT INTO draft_order_lines (line_id, quantity, unit_price_cents, line_total_cents) VALUES (3, 1, 100, 999);
```

SQLite only, a VIRTUAL column:

```sql
DROP TABLE IF EXISTS draft_labels;
CREATE TEMP TABLE draft_labels (sku TEXT NOT NULL, label TEXT GENERATED ALWAYS AS (lower(sku)) VIRTUAL);
INSERT INTO draft_labels (sku) VALUES ('NEW-001');
SELECT sku, label FROM draft_labels;
```

Adding a STORED generated column to an existing table:

```sql
ALTER TABLE draft_order_lines ADD COLUMN doubled_cents INTEGER GENERATED ALWAYS AS (quantity * unit_price_cents * 2) STORED;
```

## Expected results

The lines show totals 1350 (3 × 450) and 2580 (2 × 1290). After the update, line 1 totals 2250. Writing line_total_cents fails: SQLite reports cannot INSERT into generated column and PostgreSQL reports cannot insert a non-DEFAULT value into column "line_total_cents". The SQLite virtual label is new-001. PostgreSQL adds doubled_cents; SQLite reports cannot add a STORED column.

## Common errors

Trying to insert or update a generated column. Using VIRTUAL in a script that must run on PostgreSQL 16. Putting a non-deterministic function such as the current time in the expression. Adding a STORED column with ALTER TABLE in SQLite.

## Safety

Generated columns only compute values; these tables are temporary. In a real table, adding a STORED column rewrites every row, so plan it like any other migration.

## Guided activity

Add to draft_order_lines a STORED column discounted_cents that applies a 10 percent discount with integer arithmetic. Update one quantity and confirm that both generated columns follow.

## Summary

Generated columns keep derived values consistent with their inputs; use STORED for portability, and remember that only the expression can write them.

## Navigation

[Guide](../../../README.md) · [Previous: Views](../views/README.md) · [Next: Schema migration basics](../schema-migrations/README.md)
