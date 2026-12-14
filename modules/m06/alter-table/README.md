# ALTER TABLE

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Evolve tables and recognize dialect limits of ALTER TABLE

## Prerequisites

[CREATE TABLE](../create-table/README.md) and [Declaring primary and foreign keys](../key-constraints/README.md).

## Concepts

ALTER TABLE changes an existing table. Both engines can add a column, rename a column or table, and, since SQLite 3.35, drop a column. A new NOT NULL column needs a DEFAULT: SQLite always rejects one without it, and PostgreSQL rejects it as soon as the table has rows.

PostgreSQL can change much more in place: ALTER COLUMN ... TYPE, SET or DROP NOT NULL, and ADD CONSTRAINT for checks, keys and foreign keys. SQLite cannot change a column's type, and adding constraints to an existing table is not portable across SQLite versions. The portable route is to rebuild the table: create a new table with the desired definition, copy the rows, drop the old table and rename the new one. SQLite's documentation describes the full procedure, including disabling foreign keys during the change.

## Examples

Every example in this lesson starts from this table; rerun the block before each one:

```sql
DROP TABLE IF EXISTS draft_products;
CREATE TEMP TABLE draft_products (draft_id INTEGER PRIMARY KEY, sku TEXT NOT NULL, name TEXT NOT NULL, unit_price_cents INTEGER NOT NULL, status TEXT NOT NULL DEFAULT 'draft');
INSERT INTO draft_products (draft_id, sku, name, unit_price_cents) VALUES (1, 'NEW-001', 'Desk Lamp', 2590);
```

Add a nullable column:

```sql
ALTER TABLE draft_products ADD COLUMN weight_grams INTEGER;
SELECT sku, weight_grams FROM draft_products;
```

Add a NOT NULL column without a default:

```sql
ALTER TABLE draft_products ADD COLUMN color TEXT NOT NULL;
```

Add it with a default:

```sql
ALTER TABLE draft_products ADD COLUMN color TEXT NOT NULL DEFAULT 'unspecified';
SELECT sku, color FROM draft_products;
```

Rename a column:

```sql
ALTER TABLE draft_products RENAME COLUMN name TO product_name;
SELECT sku, product_name FROM draft_products;
```

Drop a column:

```sql
ALTER TABLE draft_products DROP COLUMN status;
SELECT * FROM draft_products;
```

PostgreSQL only: change a type and add a constraint. SQLite rejects the first statement with a syntax error:

```sql
ALTER TABLE draft_products ALTER COLUMN unit_price_cents TYPE BIGINT;
ALTER TABLE draft_products ADD CONSTRAINT positive_price CHECK (unit_price_cents > 0);
```

The portable rebuild, adding a CHECK:

```sql
DROP TABLE IF EXISTS draft_products_new;
CREATE TEMP TABLE draft_products_new (draft_id INTEGER PRIMARY KEY, sku TEXT NOT NULL, name TEXT NOT NULL, unit_price_cents INTEGER NOT NULL CHECK (unit_price_cents > 0), status TEXT NOT NULL DEFAULT 'draft');
INSERT INTO draft_products_new (draft_id, sku, name, unit_price_cents, status) SELECT draft_id, sku, name, unit_price_cents, status FROM draft_products;
DROP TABLE draft_products;
ALTER TABLE draft_products_new RENAME TO draft_products;
SELECT draft_id, sku, status FROM draft_products;
```

## Expected results

The new weight_grams column is NULL for NEW-001. The NOT NULL column without a default fails: SQLite reports Cannot add a NOT NULL column with default value NULL and PostgreSQL reports column "color" of relation "draft_products" contains null values. With the default, color is unspecified. The renamed column returns Desk Lamp. After dropping status, SELECT * returns 1, NEW-001, Desk Lamp and 2590. PostgreSQL changes the type and adds the check; SQLite reports a syntax error for ALTER COLUMN. The rebuilt table returns 1, NEW-001 and draft.

## Common errors

Adding a NOT NULL column without a default to a table with rows. Expecting SQLite to support ALTER COLUMN. Rebuilding a table without copying every column, or in the wrong order. Renaming a column that views or application code still use.

## Safety

ALTER TABLE changes structure for every user of the table. Practise on temporary tables, and run real changes as reviewed migrations on a backup-protected database.

## Guided activity

Starting from draft_products, add a required currency column that defaults to 'BRL', rename unit_price_cents to price_cents, and then rebuild the table so price_cents must be positive. Check the rows after each step.

## Summary

ALTER TABLE adds, renames and drops columns in both engines; PostgreSQL also changes types and constraints in place, while SQLite needs the rebuild pattern.

## Navigation

[Guide](../../../README.md) · [Previous: Declaring primary and foreign keys](../key-constraints/README.md) · [Next: Dropping objects safely](../dropping-safely/README.md)
