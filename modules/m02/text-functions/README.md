# Text functions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Apply concatenation, length, case, trimming and substring functions per dialect

## Prerequisites

[SELECT and column lists](../select-columns/README.md).

## Concepts

The standard concatenation operator is two vertical bars and works in SQLite and PostgreSQL. upper and lower change letter case, length counts characters, trim removes surrounding spaces, substr extracts part of a string from a one-based position, and replace substitutes text.

Concatenating NULL yields NULL in both engines. PostgreSQL also offers concat, which ignores NULL; SQLite only added concat in version 3.44, above this guide's minimum, so the lessons use the operator with COALESCE when a value may be missing.

## Examples

Concatenation, case, length, trimming, substrings and replacement:

```sql
SELECT sku || ' - ' || name AS label FROM products WHERE product_id = 4;
SELECT upper(name) AS upper_name, lower(sku) AS lower_sku, length(name) AS name_length FROM products WHERE product_id = 5;
SELECT '[' || trim('  boxed  ') || ']' AS trimmed;
SELECT substr(sku, 1, 3) AS prefix FROM products WHERE product_id = 10;
SELECT replace(sku, '-', '') AS compact_sku FROM products WHERE product_id = 1;
SELECT 'A' || NULL || 'B' AS joined;
```

## Expected results

The queries return TOL-001 - Screwdriver set; TAPE MEASURE 5 M, tol-002 and 16; [boxed]; STO; CAB001; and NULL for the last one, because any part that is NULL makes the whole concatenation NULL.

## Common errors

Using the plus sign to join text, which other dialects use but these engines do not. Forgetting that substr counts from 1. Expecting length to count bytes: both engines count characters for text.

## Safety

Text functions only shape the result. Never build SQL statements by concatenating user input; use parameters.

## Guided activity

Build a label such as CAB-001 (Cables) for every product of category 1 by concatenating sku and a fixed category name. Then extract the numeric part of each sku with substr.

## Summary

Use the concatenation operator, upper, lower, length, trim, substr and replace; guard against NULL with COALESCE.

## Navigation

[Guide](../../../README.md) · [Previous: CASE expressions](../case-expressions/README.md) · [Next: Date and time functions](../date-time-functions/README.md)
