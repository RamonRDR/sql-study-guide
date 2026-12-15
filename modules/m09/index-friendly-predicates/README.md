# Index-friendly predicates

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Rewrite predicates that prevent index use

## Prerequisites

[B-tree indexes](../btree-indexes/README.md).

## Concepts

A predicate is index-friendly, sometimes called sargable, when the engine can turn it into a search on the index: the indexed column stands alone on one side of the comparison. Wrapping the column in arithmetic or a function hides it, because the index stores customer_no, not customer_no + 1, and stores customer_code, not substr(customer_code, 1, 4). The engine must then compute the expression for every row.

The fix is to rewrite the condition so the column stays bare: move the arithmetic to the constant side, and replace a prefix extracted with a function by a range on the column itself. When a function is unavoidable, an index on the expression is another option, but it serves only that exact expression. Keep comparisons between matching types too, so the engine does not have to convert the column.

The rewritten condition must return the same rows, so check the results as well as the plans.

## Examples

Rebuild the lab table with indexes on customer_no and customer_code:

```sql
DROP TABLE IF EXISTS event_lab;
CREATE TEMP TABLE event_lab AS WITH RECURSIVE n (i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n WHERE i < 20000) SELECT i AS event_id, i % 1000 AS customer_no, (i * 37) % 5000 AS amount_cents, CASE WHEN i % 10 = 0 THEN 'error' ELSE 'ok' END AS status, 'C' || (1000 + i % 1000) AS customer_code FROM n;
CREATE INDEX idx_event_lab_customer ON event_lab (customer_no);
CREATE INDEX idx_event_lab_code ON event_lab (customer_code);
```

Arithmetic on the column, then the same condition rewritten:

```sql
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE customer_no + 1 = 8;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id FROM event_lab WHERE customer_no + 1 = 8;
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE customer_no = 7;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id FROM event_lab WHERE customer_no = 7;
-- SQLite and PostgreSQL
SELECT COUNT(*) AS events FROM event_lab WHERE customer_no + 1 = 8;
SELECT COUNT(*) AS events FROM event_lab WHERE customer_no = 7;
```

A function on the column, then the same prefix as a range:

```sql
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE substr(customer_code, 1, 4) = 'C100';
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id FROM event_lab WHERE substr(customer_code, 1, 4) = 'C100';
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE customer_code >= 'C100' AND customer_code < 'C101';
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id FROM event_lab WHERE customer_code >= 'C100' AND customer_code < 'C101';
-- SQLite and PostgreSQL
SELECT COUNT(*) AS events FROM event_lab WHERE substr(customer_code, 1, 4) = 'C100';
SELECT COUNT(*) AS events FROM event_lab WHERE customer_code >= 'C100' AND customer_code < 'C101';
```

## Expected results

customer_no + 1 = 8 scans the whole table on both engines, while customer_no = 7 searches idx_event_lab_customer; both counts are 20. substr(customer_code, 1, 4) = 'C100' scans the table, while the range from C100 up to C101 searches idx_event_lab_code; both counts are 200, the events of customers C1000 to C1009.

## Common errors

Applying functions such as lower or substr to an indexed column in WHERE. Writing date or arithmetic conditions on the column side. Rewriting a predicate without checking that it returns the same rows. Creating an expression index for a query shape that later changes.

## Safety

The indexes are created on the temporary lab table and disappear with it.

## Guided activity

Rewrite amount_cents / 100 = 25 so that it could use an index on amount_cents, prove that both forms return the same count, and compare their plans after creating that index.

## Summary

Keep the indexed column bare in comparisons; move calculations to the constant side and turn prefixes into ranges.

## Navigation

[Guide](../../../README.md) · [Previous: Composite and covering indexes](../composite-indexes/README.md) · [Next: N+1 queries and batching](../n-plus-one/README.md)
