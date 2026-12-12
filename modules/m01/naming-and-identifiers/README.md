# Naming and identifiers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Apply consistent naming, quoting rules and identifier case sensitivity per dialect

## Prerequisites

[Tables, rows and columns](../tables-rows-columns/README.md).

## Concepts

Identifiers name tables, columns and other objects. A consistent convention, such as lowercase snake_case with plural table names, makes schemas easy to read; this dataset follows it. Avoid reserved words and spaces in names.

Unquoted identifiers are case-insensitive in both engines, but in different ways: PostgreSQL folds them to lowercase, while SQLite compares them without regard to case. Double quotes create a quoted identifier: PostgreSQL then matches the exact case, so "SKU" is not the same as sku. SQLite still matches it case-insensitively. Quoted identifiers allow spaces, which is useful for display aliases.

## Examples

Unquoted names in capitals, a quoted name in capitals and a quoted alias:

```sql
SELECT SKU FROM PRODUCTS WHERE PRODUCT_ID = 1;
SELECT "SKU" FROM products WHERE product_id = 1;
SELECT sku AS "Product Code" FROM products WHERE product_id = 1;
```

## Expected results

The first and third queries return CAB-001 in both engines; the third labels the column Product Code. The second returns CAB-001 in SQLite but fails in PostgreSQL with column "SKU" does not exist, because the quoted name keeps its case.

## Common errors

Creating objects with quoted mixed-case names, which then must be quoted forever in PostgreSQL. Using double quotes for text values. Naming a column with a reserved word such as order or user.

## Safety

These queries only read data. Agree on a naming convention before creating tables, because renaming later affects every query.

## Guided activity

Rewrite three invented names, such as Order Date, customerEmail and USER, into this guide's convention. Then explain which ones would need quotes in PostgreSQL and why.

## Summary

Use lowercase snake_case without quotes; quoted identifiers keep their exact case in PostgreSQL and are best reserved for display aliases.

## Navigation

[Guide](../../../README.md) · [Previous: NULL and three-valued logic](../null-semantics/README.md)
