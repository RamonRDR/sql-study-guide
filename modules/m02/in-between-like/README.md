# IN, BETWEEN and LIKE

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Filter with IN, BETWEEN, LIKE and case-insensitive matching per dialect

## Prerequisites

[Filtering with WHERE](../where-filters/README.md).

## Concepts

IN tests membership in a list of values and replaces a chain of OR equalities. BETWEEN tests an inclusive range: both limits belong to the result. LIKE matches text patterns: the percent sign stands for any sequence of characters and the underscore for exactly one character.

Case sensitivity differs by dialect. In SQLite, LIKE ignores case for ASCII letters by default; in PostgreSQL, LIKE is case-sensitive and ILIKE ignores case. For a portable case-insensitive match on ASCII text, apply lower to the column and compare with a lowercase pattern. Stock SQLite lower and LIKE only fold ASCII letters, so lower('ÁRVORE') LIKE 'árvore' is false there; Unicode-aware matching depends on the engine: SQLite needs an extension such as ICU, while PostgreSQL lower and ILIKE follow the database encoding and locale.

## Examples

Membership, an inclusive date range and three ways to match a prefix:

```sql
SELECT sku FROM products WHERE category_id IN (1, 4) AND unit_price_cents < 1000 ORDER BY sku;
SELECT order_id FROM orders WHERE ordered_on BETWEEN '2026-01-07' AND '2026-01-15' ORDER BY order_id;
SELECT sku FROM products WHERE name LIKE 'USB%' ORDER BY sku;
SELECT sku FROM products WHERE name LIKE 'usb%' ORDER BY sku;
SELECT sku FROM products WHERE lower(name) LIKE 'usb%' ORDER BY sku;
```

PostgreSQL only:

```sql
SELECT sku FROM products WHERE name ILIKE 'usb%' ORDER BY sku;
```

## Expected results

IN returns STO-002 and STO-003. BETWEEN returns orders 2, 3 and 4, including both limit dates. LIKE 'USB%' returns CAB-001 and CAB-002 in both engines. LIKE 'usb%' returns the same two in SQLite but no rows in PostgreSQL. The lower version and ILIKE return CAB-001 and CAB-002.

## Common errors

Forgetting that BETWEEN includes both limits. Assuming LIKE behaves the same in every engine. Using a leading percent sign on large tables without knowing it prevents ordinary index use, a topic covered in the performance module.

## Safety

These queries only read data. Patterns that come from users must be passed as parameters, never concatenated into SQL; the security module covers this.

## Guided activity

Find products whose sku has exactly three letters, a hyphen and the digits 00 followed by any single digit, using the underscore wildcard. Then find orders from customers 1 or 2 placed between 2026-01-01 and 2026-01-10.

## Summary

IN tests lists, BETWEEN inclusive ranges and LIKE patterns; case-insensitive matching differs by dialect, and lower makes it portable for ASCII text only.

## Navigation

[Guide](../../../README.md) · [Previous: Filtering NULL values](../null-filters/README.md) · [Next: Sorting with ORDER BY](../order-by/README.md)
