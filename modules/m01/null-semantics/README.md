# NULL and three-valued logic

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Reason about NULL, unknown results and three-valued logic

## Prerequisites

[Core data types](../data-types/README.md).

## Concepts

NULL marks a missing or unknown value; it is not zero and not an empty string. Any comparison with NULL, even NULL = NULL, yields unknown instead of true or false. SQL therefore uses three-valued logic: true, false and unknown.

WHERE keeps only rows whose condition is true, so rows where the condition is unknown disappear. To test for NULL, use IS NULL or IS NOT NULL. COALESCE returns its first non-NULL argument and is useful for display defaults. NOT NULL constraints, used throughout this dataset, prevent missing values where they make no sense.

## Examples

Compare NULL in different ways:

```sql
SELECT NULL = NULL AS equals_null, NULL IS NULL AS is_null;
SELECT COUNT(*) AS matches FROM products WHERE NULL = NULL;
SELECT COALESCE(NULL, 'unknown') AS label;
```

## Expected results

The first query returns NULL for equals_null and true for is_null: SQLite shows true as 1, PostgreSQL as t, and clients may show NULL as an empty cell. The second returns 0, because an unknown condition never keeps a row. The third returns unknown.

## Common errors

Writing column = NULL instead of column IS NULL, which never matches. Expecting NOT (condition) to return the rows a condition excluded: rows with unknown stay excluded. Confusing NULL with an empty string or zero.

## Safety

These queries only read data. When you add nullable columns later, decide explicitly what NULL means for each one.

## Guided activity

Predict the result of NULL + 1, NULL OR TRUE and NULL AND FALSE, then run them in your engine and compare. Explain each result with three-valued logic.

## Summary

NULL means unknown; comparisons with it are unknown, WHERE drops unknown rows, and IS NULL is the correct test.

## Navigation

[Guide](../../../README.md) · [Previous: PostgreSQL types](../postgresql-types/README.md) · [Next: Naming and identifiers](../naming-and-identifiers/README.md)
