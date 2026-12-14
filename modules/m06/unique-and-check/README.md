# UNIQUE and CHECK constraints

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Express business rules with UNIQUE and CHECK constraints

## Prerequisites

[NOT NULL and DEFAULT](../not-null-default/README.md).

## Concepts

UNIQUE forbids two rows with the same value in a column, or the same combination in a list of columns. NULL is not equal to anything, so both engines accept many NULLs in a UNIQUE column. PostgreSQL 15 and later can declare UNIQUE NULLS NOT DISTINCT to allow only one NULL; SQLite has no such option.

CHECK states a condition every row must meet. A column check such as quantity > 0 protects one value; a table check that keeps starts_on no later than ends_on relates several columns. A CHECK fails only when its condition is false. When the condition is unknown because a value is NULL, the row is accepted, so pair CHECK with NOT NULL when the value is required.

Name your constraints with CONSTRAINT name. The name appears in error messages and makes the rule easy to find and change later.

## Examples

A duplicate SKU:

```sql
DROP TABLE IF EXISTS draft_skus;
CREATE TEMP TABLE draft_skus (draft_id INTEGER PRIMARY KEY, sku TEXT NOT NULL UNIQUE, barcode TEXT UNIQUE, quantity INTEGER CONSTRAINT positive_quantity CHECK (quantity > 0));
INSERT INTO draft_skus (draft_id, sku, quantity) VALUES (1, 'NEW-001', 5);
INSERT INTO draft_skus (draft_id, sku, quantity) VALUES (2, 'NEW-001', 3);
```

Two rows without a barcode:

```sql
DROP TABLE IF EXISTS draft_skus;
CREATE TEMP TABLE draft_skus (draft_id INTEGER PRIMARY KEY, sku TEXT NOT NULL UNIQUE, barcode TEXT UNIQUE, quantity INTEGER CONSTRAINT positive_quantity CHECK (quantity > 0));
INSERT INTO draft_skus (draft_id, sku, barcode) VALUES (1, 'NEW-001', NULL), (2, 'NEW-002', NULL);
SELECT COUNT(*) AS without_barcode FROM draft_skus WHERE barcode IS NULL;
```

PostgreSQL only, one NULL at most:

```sql
DROP TABLE IF EXISTS draft_barcodes;
CREATE TEMP TABLE draft_barcodes (barcode TEXT UNIQUE NULLS NOT DISTINCT);
INSERT INTO draft_barcodes (barcode) VALUES (NULL);
INSERT INTO draft_barcodes (barcode) VALUES (NULL);
```

A failing check, and a NULL that passes it:

```sql
DROP TABLE IF EXISTS draft_skus;
CREATE TEMP TABLE draft_skus (draft_id INTEGER PRIMARY KEY, sku TEXT NOT NULL UNIQUE, barcode TEXT UNIQUE, quantity INTEGER CONSTRAINT positive_quantity CHECK (quantity > 0));
INSERT INTO draft_skus (draft_id, sku, quantity) VALUES (1, 'NEW-001', 0);
INSERT INTO draft_skus (draft_id, sku, quantity) VALUES (1, 'NEW-001', NULL);
SELECT draft_id, quantity FROM draft_skus;
```

A table check across two columns:

```sql
DROP TABLE IF EXISTS price_windows;
CREATE TEMP TABLE price_windows (window_id INTEGER PRIMARY KEY, starts_on DATE NOT NULL, ends_on DATE NOT NULL, CONSTRAINT ordered_dates CHECK (starts_on <= ends_on));
INSERT INTO price_windows (window_id, starts_on, ends_on) VALUES (1, '2026-02-10', '2026-02-01');
```

## Expected results

The second NEW-001 fails: SQLite reports UNIQUE constraint failed: draft_skus.sku and PostgreSQL reports duplicate key value violates unique constraint. Both rows without a barcode are accepted, so the count is 2. With NULLS NOT DISTINCT, PostgreSQL rejects the second NULL. Quantity 0 fails positive_quantity in both engines, while quantity NULL is accepted and returns 1 and NULL. The reversed date window fails ordered_dates.

## Common errors

Assuming UNIQUE also blocks repeated NULLs. Relying on CHECK to require a value. Writing checks that call functions whose results change over time, such as the current date. Leaving constraints unnamed and then struggling to read the error.

## Safety

A failed constraint rejects the whole statement and leaves the table unchanged. These tables are temporary.

## Guided activity

Create a temporary table draft_discounts with a unique code, a percent that must lie between 1 and 90, and a required valid_until date. Try a duplicate code, a percent of 95 and a NULL percent, and predict each outcome before running it.

## Summary

UNIQUE blocks duplicate values but allows repeated NULLs; CHECK rejects false conditions but accepts unknown ones, so combine it with NOT NULL.

## Navigation

[Guide](../../../README.md) · [Previous: NOT NULL and DEFAULT](../not-null-default/README.md) · [Next: Declaring primary and foreign keys](../key-constraints/README.md)
