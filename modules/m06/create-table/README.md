# CREATE TABLE

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Create tables with columns, types and defaults

## Prerequisites

[Core data types](../../m01/data-types/README.md) and [SQLite type affinity and STRICT tables](../../m01/sqlite-type-affinity/README.md).

## Concepts

CREATE TABLE names a table and lists its columns. Each column has a name, a type and optional constraints such as NOT NULL, DEFAULT, PRIMARY KEY or CHECK. A DEFAULT supplies a value when an INSERT omits the column. CREATE TABLE ... AS SELECT copies the result of a query into a new table, but it copies only column names and values: no keys, constraints or defaults.

Every table this module creates is temporary (CREATE TEMP TABLE). It lives only in the current connection, disappears when the connection closes and never touches the dataset tables. Each setup starts with DROP TABLE IF EXISTS so you can rerun it.

Types differ between the engines. PostgreSQL checks every value against the declared type. Ordinary SQLite tables use type affinity: a declared INTEGER column tries to convert the value, and keeps text that cannot be converted. Since SQLite 3.37, a STRICT table rejects such values. Generated keys differ too: in SQLite an INTEGER PRIMARY KEY column receives the next number when you omit it; PostgreSQL uses GENERATED ALWAYS AS IDENTITY.

## Examples

A table with a default, and a row that omits status:

```sql
DROP TABLE IF EXISTS draft_products;
CREATE TEMP TABLE draft_products (draft_id INTEGER PRIMARY KEY, sku TEXT NOT NULL, name TEXT NOT NULL, unit_price_cents INTEGER NOT NULL, status TEXT NOT NULL DEFAULT 'draft');
INSERT INTO draft_products (draft_id, sku, name, unit_price_cents) VALUES (1, 'NEW-001', 'Desk Lamp', 2590);
SELECT draft_id, sku, name, unit_price_cents, status FROM draft_products;
```

A snapshot copied from a query:

```sql
DROP TABLE IF EXISTS storage_snapshot;
CREATE TEMP TABLE storage_snapshot AS SELECT sku, unit_price_cents FROM products WHERE category_id = 4;
SELECT sku, unit_price_cents FROM storage_snapshot ORDER BY sku;
```

A text value in an INTEGER column. PostgreSQL rejects the INSERT; SQLite stores the text, and typeof shows it:

```sql
DROP TABLE IF EXISTS draft_products;
CREATE TEMP TABLE draft_products (draft_id INTEGER PRIMARY KEY, sku TEXT NOT NULL, name TEXT NOT NULL, unit_price_cents INTEGER NOT NULL, status TEXT NOT NULL DEFAULT 'draft');
INSERT INTO draft_products (draft_id, sku, name, unit_price_cents) VALUES (2, 'NEW-002', 'Shelf Label', 'cheap');
SELECT unit_price_cents, typeof(unit_price_cents) FROM draft_products;
```

SQLite only, a STRICT table:

```sql
DROP TABLE IF EXISTS strict_drafts;
CREATE TEMP TABLE strict_drafts (draft_id INTEGER PRIMARY KEY, unit_price_cents INTEGER NOT NULL) STRICT;
INSERT INTO strict_drafts (draft_id, unit_price_cents) VALUES (1, 'cheap');
```

SQLite only, a key assigned by INTEGER PRIMARY KEY:

```sql
DROP TABLE IF EXISTS draft_products;
CREATE TEMP TABLE draft_products (draft_id INTEGER PRIMARY KEY, sku TEXT NOT NULL, name TEXT NOT NULL, unit_price_cents INTEGER NOT NULL, status TEXT NOT NULL DEFAULT 'draft');
INSERT INTO draft_products (sku, name, unit_price_cents) VALUES ('NEW-003', 'Cable Clip', 120);
SELECT draft_id, sku FROM draft_products;
```

PostgreSQL only, an identity column:

```sql
DROP TABLE IF EXISTS draft_tags;
CREATE TEMP TABLE draft_tags (tag_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY, label TEXT NOT NULL);
INSERT INTO draft_tags (label) VALUES ('seasonal'), ('fragile');
SELECT tag_id, label FROM draft_tags ORDER BY tag_id;
```

## Expected results

The first query returns 1, NEW-001, Desk Lamp, 2590 and draft: status came from the default. The snapshot holds STO-001 (1990), STO-002 (690) and STO-003 (540). PostgreSQL stops the text insert with invalid input syntax for type integer; SQLite accepts it, and typeof returns cheap and text. The STRICT table fails with cannot store TEXT value in INTEGER column. SQLite assigns draft_id 1 to NEW-003. PostgreSQL numbers the tags 1 (seasonal) and 2 (fragile).

## Common errors

Expecting CREATE TABLE AS to copy keys and constraints. Trusting SQLite to reject a value of the wrong type in an ordinary table. Writing INTEGER PRIMARY KEY and expecting PostgreSQL to fill it in. Creating practice tables without TEMP in a database that matters.

## Safety

Run these examples only on a disposable database. TEMP keeps every object in the current connection, and the DROP TABLE IF EXISTS lines affect only the practice tables named in this lesson.

## Guided activity

Create a temporary table draft_suppliers with an id, a name and a country_code that defaults to 'BR'. Insert one row without country_code and read it back. Then copy the Cables products into a snapshot table with CREATE TABLE AS and list its columns.

## Summary

CREATE TABLE declares columns, types and defaults; CREATE TABLE AS copies data without constraints; PostgreSQL enforces types strictly, while SQLite needs STRICT tables for that.

## Navigation

[Guide](../../../README.md) · [Next: NOT NULL and DEFAULT](../not-null-default/README.md)
