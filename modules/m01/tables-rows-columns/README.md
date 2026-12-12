# Tables, rows and columns

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Relate relations, tuples and attributes to tables, rows and columns

## Prerequisites

[Your first queries](../../m00/first-queries/README.md), with the inventory dataset loaded into a practice database.

## Concepts

The relational model, proposed by E. F. Codd, describes data as relations. A relation is a set of tuples that share the same attributes; each attribute has a domain, the set of values it may take. SQL uses friendlier names: a relation is a table, a tuple is a row and an attribute is a column with a data type.

Two ideas from the model matter every day. First, a relation is a set, so rows have no inherent order and should not be duplicated. Second, every column holds a single value of its type per row. SQL tables relax some rules, for example they allow duplicate rows when no key forbids them, which is why keys and constraints matter.

## Examples

Read one row of the products table. Each column of the result is an attribute, and the row is one tuple:

```sql
SELECT product_id, sku, name FROM products WHERE product_id = 4;
```

Use `.schema products` in sqlite3 or `\d products` in psql to see the columns and their types.

## Expected results

One row: 4, TOL-001, Screwdriver set. The schema lists seven columns, from product_id to active, each with a declared type.

## Common errors

Treating row position as meaningful, for example the fourth row, instead of identifying rows by values. Storing several values in one column, such as a comma-separated list of tags, which breaks the one-value-per-column rule.

## Safety

This lesson only reads data. Keep using the practice database or :memory: for every example.

## Guided activity

Describe the orders table in relational terms: name the relation, list its attributes with their domains, and write one tuple from the dataset as a parenthesized list of values.

## Summary

Tables, rows and columns are SQL's names for relations, tuples and attributes; rows are an unordered set identified by values.

## Navigation

[Guide](../../../README.md) · [Next: Primary keys](../primary-keys/README.md)
