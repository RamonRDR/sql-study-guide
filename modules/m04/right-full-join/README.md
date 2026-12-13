# RIGHT and FULL OUTER JOIN

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Use RIGHT and FULL joins and check dialect support by version

## Prerequisites

[LEFT JOIN and missing matches](../left-join/README.md).

## Concepts

RIGHT JOIN keeps every row of the right table; it is a LEFT JOIN with the tables swapped, and most teams write LEFT JOIN for consistency. FULL OUTER JOIN keeps the unmatched rows of both sides, filling the missing side with NULL. It fits reconciliations, such as comparing a shelf count with the system count, where an item may be missing from either list.

PostgreSQL has supported both for a long time. SQLite added RIGHT and FULL OUTER JOIN in version 3.39.0; older versions, which this guide still accepts from 3.35, fail with RIGHT and FULL OUTER JOINs are not currently supported. Check the version with SELECT sqlite_version() before relying on them, or rewrite a RIGHT JOIN as a LEFT JOIN. This lesson creates two small temporary tables for the reconciliation.

## Examples

A RIGHT JOIN that matches the earlier LEFT JOIN, then create the two counts:

```sql
SELECT c.customer_id, c.name, o.order_id FROM orders AS o RIGHT JOIN customers AS c ON c.customer_id = o.customer_id ORDER BY c.customer_id, o.order_id;
```

```sql
DROP TABLE IF EXISTS shelf_count;
DROP TABLE IF EXISTS system_count;
CREATE TEMP TABLE shelf_count (sku TEXT PRIMARY KEY, counted INTEGER NOT NULL);
CREATE TEMP TABLE system_count (sku TEXT PRIMARY KEY, expected INTEGER NOT NULL);
INSERT INTO shelf_count (sku, counted) VALUES ('CAB-001', 48), ('CAB-002', 30), ('OFF-009', 5);
INSERT INTO system_count (sku, expected) VALUES ('CAB-001', 48), ('CAB-002', 29), ('TOL-001', 14);
```

Reconcile both lists, then keep only the differences:

```sql
SELECT COALESCE(s.sku, y.sku) AS item, s.counted, y.expected FROM shelf_count AS s FULL OUTER JOIN system_count AS y ON y.sku = s.sku ORDER BY item;
SELECT COALESCE(s.sku, y.sku) AS item, s.counted, y.expected FROM shelf_count AS s FULL OUTER JOIN system_count AS y ON y.sku = s.sku WHERE s.sku IS NULL OR y.sku IS NULL OR s.counted <> y.expected ORDER BY item;
```

## Expected results

The RIGHT JOIN returns the same seven rows as the LEFT JOIN of customers and orders, including Elena Mock with order_id NULL. The FULL OUTER JOIN returns CAB-001 with 48 and 48, CAB-002 with 30 and 29, OFF-009 with 5 and NULL, and TOL-001 with NULL and 14. The mismatch query returns the last three. On SQLite before 3.39.0, these queries fail with the error above.

## Common errors

Mixing LEFT and RIGHT JOIN in one query and losing track of which side is preserved. Ordering or grouping a FULL OUTER JOIN by a column from one side only, which is NULL for the other side's unmatched rows; COALESCE the key instead. Assuming every SQLite build supports these joins.

## Safety

Joins only read data. The temporary tables disappear when the connection closes; the DROP statements make the setup safe to run again.

## Guided activity

Rewrite the RIGHT JOIN example as a LEFT JOIN that returns the same rows. Then add a row to shelf_count for TOL-001 with 14 and predict how the mismatch query changes before running it.

## Summary

RIGHT JOIN mirrors LEFT JOIN and FULL OUTER JOIN keeps unmatched rows from both sides; SQLite needs 3.39.0 or newer for both.

## Navigation

[Guide](../../../README.md) · [Previous: LEFT JOIN and missing matches](../left-join/README.md) · [Next: Self joins](../self-join/README.md)
