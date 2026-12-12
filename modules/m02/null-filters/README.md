# Filtering NULL values

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Use IS NULL, IS NOT NULL and COALESCE correctly

## Prerequisites

[Filtering with WHERE](../where-filters/README.md) and [NULL and three-valued logic](../../m01/null-semantics/README.md).

## Concepts

The dataset declares every column NOT NULL, so this lesson creates a small temporary table, supplier_contacts, where some phones and notes are missing. Tests for missing values must use IS NULL or IS NOT NULL; an equality with NULL is unknown and never keeps a row.

The not-equal operator also yields unknown when one side is NULL, so a filter such as notes different from Email only silently drops the rows whose notes are NULL. COALESCE returns its first non-NULL argument and can chain several fallbacks.

## Examples

Create the temporary table:

```sql
CREATE TEMP TABLE supplier_contacts (supplier_id INTEGER PRIMARY KEY, phone TEXT, notes TEXT);
INSERT INTO supplier_contacts (supplier_id, phone, notes) VALUES (1, '555-0101', NULL), (2, NULL, 'Email only'), (3, NULL, NULL);
```

Then filter it:

```sql
SELECT supplier_id FROM supplier_contacts WHERE phone IS NULL ORDER BY supplier_id;
SELECT supplier_id FROM supplier_contacts WHERE phone = NULL;
SELECT supplier_id FROM supplier_contacts WHERE phone IS NOT NULL;
SELECT supplier_id FROM supplier_contacts WHERE notes <> 'Email only' ORDER BY supplier_id;
SELECT supplier_id, COALESCE(phone, notes, 'no contact') AS contact FROM supplier_contacts ORDER BY supplier_id;
```

## Expected results

IS NULL returns suppliers 2 and 3; the equality with NULL returns no rows; IS NOT NULL returns supplier 1. The not-equal filter returns no rows: supplier 2 is excluded by its value and suppliers 1 and 3 by their NULL notes. COALESCE returns 555-0101, Email only and no contact.

## Common errors

Writing = NULL. Expecting a not-equal filter to include rows where the column is NULL. Replacing NULL with a value that hides a real problem, such as treating a missing phone as an empty string in reports.

## Safety

The temporary table disappears when the connection closes and does not touch the dataset.

## Guided activity

Write a query that returns the suppliers whose notes are not Email only, including those with no notes at all, by combining the not-equal test with IS NULL.

## Summary

Use IS NULL and IS NOT NULL to test missing values, remember that comparisons skip NULL rows, and use COALESCE for fallbacks.

## Navigation

[Guide](../../../README.md) · [Previous: Filtering with WHERE](../where-filters/README.md) · [Next: IN, BETWEEN and LIKE](../in-between-like/README.md)
