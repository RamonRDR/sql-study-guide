# Inventory Catalog Database

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Create a constrained inventory schema, load fictional data and answer basic questions

## Prerequisites

[Declaring primary and foreign keys](../../modules/m06/key-constraints/README.md) · [Building summary reports](../../modules/m03/summary-reports/README.md).

## Scenario

A small hardware shop keeps its catalog in a spreadsheet and keeps finding typos, negative prices and duplicate codes. You will design two tables whose constraints make those mistakes impossible, load the shop's fictional data, and answer the owner's first questions with SQL.

## Tasks

1. Create catalog_brands, with a key and a unique, required name.
2. Create catalog_items, with a key, a unique SKU of exactly seven characters, a required name, a required brand that must exist, a price in cents that cannot be negative, and a stock that defaults to 0 and cannot be negative.
3. Load four brands, Acorn Tools, Lumen Office, Harbor Storage and Pine Kitchen, and the six items listed in the reference solution.
4. Answer four questions: how many brands and items exist; how many items each brand has, including brands without items; which items have fewer than 5 units in stock; and the total stock value in cents.
5. Prove that the constraints work: try a negative price, a duplicate SKU, an unknown brand and a short SKU.

## Expected results

Run the questions:

```sql
SELECT (SELECT COUNT(*) FROM catalog_brands) AS brands, (SELECT COUNT(*) FROM catalog_items) AS items;
SELECT b.name, COUNT(i.item_id) AS items FROM catalog_brands AS b LEFT JOIN catalog_items AS i ON i.brand_id = b.brand_id GROUP BY b.brand_id, b.name ORDER BY b.name;
SELECT sku, stock FROM catalog_items WHERE stock < 5 ORDER BY stock, sku;
SELECT SUM(price_cents * stock) AS stock_value_cents FROM catalog_items;
```

```text
4 | 6

Acorn Tools | 2
Harbor Storage | 2
Lumen Office | 2
Pine Kitchen | 0

LUM-002 | 0
HAR-002 | 2
ACR-002 | 3

72550
```

Each of these statements must fail, leaving the data unchanged:

```sql
INSERT INTO catalog_items (item_id, sku, name, brand_id, price_cents) VALUES (7, 'ACR-003', 'Tape', 1, -100);
INSERT INTO catalog_items (item_id, sku, name, brand_id, price_cents) VALUES (7, 'ACR-001', 'Tape', 1, 300);
INSERT INTO catalog_items (item_id, sku, name, brand_id, price_cents) VALUES (7, 'PIN-001', 'Tea towel', 9, 450);
INSERT INTO catalog_items (item_id, sku, name, brand_id, price_cents) VALUES (7, 'PIN-1', 'Tea towel', 4, 450);
```

In SQLite, foreign keys are only enforced after this statement in the same connection:

```sql
-- SQLite
PRAGMA foreign_keys = ON;
```

## Validation

Your tables pass when the four questions return exactly the results above and the four guard statements fail with a CHECK, UNIQUE, CHECK and foreign key error respectively. SQLite reports CHECK constraint failed, UNIQUE constraint failed: catalog_items.sku and FOREIGN KEY constraint failed; PostgreSQL reports violates check constraint, duplicate key value violates unique constraint and violates foreign key constraint.

## Reference solution

Try the tasks before reading this. The script drops the project tables first, so it can be run again:

```sql
DROP TABLE IF EXISTS catalog_items;
DROP TABLE IF EXISTS catalog_brands;
CREATE TABLE catalog_brands (brand_id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE);
CREATE TABLE catalog_items (item_id INTEGER PRIMARY KEY, sku TEXT NOT NULL UNIQUE CHECK (length(sku) = 7), name TEXT NOT NULL, brand_id INTEGER NOT NULL REFERENCES catalog_brands (brand_id), price_cents INTEGER NOT NULL CHECK (price_cents >= 0), stock INTEGER NOT NULL DEFAULT 0 CHECK (stock >= 0));
INSERT INTO catalog_brands (brand_id, name) VALUES (1, 'Acorn Tools'), (2, 'Lumen Office'), (3, 'Harbor Storage'), (4, 'Pine Kitchen');
INSERT INTO catalog_items (item_id, sku, name, brand_id, price_cents, stock) VALUES (1, 'ACR-001', 'Claw hammer', 1, 1890, 12), (2, 'ACR-002', 'Hex key set', 1, 990, 3), (3, 'LUM-001', 'Desk organizer', 2, 1490, 8), (4, 'LUM-002', 'Stapler', 2, 690, 0), (5, 'HAR-001', 'Storage box 10 L', 3, 1290, 20), (6, 'HAR-002', 'Drawer unit', 3, 4590, 2);
```

## Rubric

- Correctness, 40%: the four answers match exactly, including Pine Kitchen with 0 items.
- Integrity, 30%: every guard statement fails because of a constraint, not because of a typo.
- Design, 20%: keys, NOT NULL, UNIQUE, CHECK and DEFAULT are used where the rules ask for them, and money is stored in integer cents.
- Repeatability, 10%: the script can be run twice without errors.

## Safety

Work only in your disposable practice database. The project creates only the catalog_brands and catalog_items tables and drops them first; the brands and items are fictional.

## Navigation

[Guide](../../README.md) · [Next: Sales & Stock Reports](../sales-stock-reports/README.md)
