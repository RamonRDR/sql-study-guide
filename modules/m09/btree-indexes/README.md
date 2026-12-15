# B-tree indexes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Create indexes and explain when they help or hurt

## Prerequisites

[Reading execution plans](../execution-plans/README.md) · [CREATE TABLE](../../m06/create-table/README.md).

## Concepts

An index is a separate, sorted structure that maps column values to rows. Most indexes are B-trees: balanced trees that find a value, or the start of a range, in a few steps, then read neighbours in order. An index helps when a query selects a small part of a table by the indexed column, sorts by it, or joins on it. Primary keys and UNIQUE constraints create indexes automatically, and a unique index also enforces the rule.

Indexes are not free. Every INSERT, UPDATE and DELETE must also maintain each index, and indexes take space. An index rarely helps when a condition matches a large share of the rows: reading most of the table in order is cheaper than jumping through an index for each row. PostgreSQL uses statistics about value frequencies to make that choice; SQLite's default statistics are simpler and it tends to keep using an available index.

Add an index for a measured need, such as a frequent query with a selective condition, and check the plan before and after. Remove indexes that no query uses.

## Examples

Rebuild the lab table:

```sql
DROP TABLE IF EXISTS event_lab;
CREATE TEMP TABLE event_lab AS WITH RECURSIVE n (i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n WHERE i < 20000) SELECT i AS event_id, i % 1000 AS customer_no, (i * 37) % 5000 AS amount_cents, CASE WHEN i % 10 = 0 THEN 'error' ELSE 'ok' END AS status, 'C' || (1000 + i % 1000) AS customer_code FROM n;
```

Create an index on customer_no, compare the plan with the previous lesson and check that the result is unchanged:

```sql
CREATE INDEX idx_event_lab_customer ON event_lab (customer_no);
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE customer_no = 7;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id FROM event_lab WHERE customer_no = 7;
-- SQLite and PostgreSQL
SELECT COUNT(*) AS events FROM event_lab WHERE customer_no = 7;
```

```text
SEARCH event_lab USING INDEX idx_event_lab_customer (customer_no=?)
```

A unique index on a column with repeated values cannot be built:

```sql
CREATE UNIQUE INDEX idx_event_lab_customer_unique ON event_lab (customer_no);
```

An index on status, a column where 90% of the rows are ok, after refreshing statistics:

```sql
CREATE INDEX idx_event_lab_status ON event_lab (status);
ANALYZE event_lab;
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE status = 'ok';
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id FROM event_lab WHERE status = 'ok';
```

Drop the customer index and look at the plan again:

```sql
DROP INDEX idx_event_lab_customer;
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE customer_no = 7;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id FROM event_lab WHERE customer_no = 7;
```

## Expected results

With the index, SQLite reports SEARCH event_lab USING INDEX idx_event_lab_customer (customer_no=?), and PostgreSQL's plan names idx_event_lab_customer in an Index Scan or a Bitmap Index Scan instead of a Seq Scan. The count is still 20. The unique index fails with UNIQUE constraint failed: event_lab.customer_no on SQLite and could not create unique index on PostgreSQL. For status = 'ok', PostgreSQL chooses Seq Scan on event_lab even though the index exists, while SQLite still uses idx_event_lab_status. After DROP INDEX, both engines scan the whole table again.

## Common errors

Indexing every column just in case. Expecting an index to help a condition that matches most rows. Forgetting that indexes slow down writes. Creating an index without checking that the plan uses it.

## Safety

The indexes are created on the temporary lab table and disappear with it.

## Guided activity

Index status, then compare the PostgreSQL plans for status = 'ok' and status = 'error' after ANALYZE event_lab. Explain why the planner treats them differently.

## Summary

A B-tree index finds selective rows quickly and can enforce uniqueness, but it costs writes and space and helps only when the plan actually uses it.

## Navigation

[Guide](../../../README.md) · [Previous: Reading execution plans](../execution-plans/README.md) · [Next: Composite and covering indexes](../composite-indexes/README.md)
