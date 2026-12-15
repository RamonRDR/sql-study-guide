# Composite and covering indexes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Design multi-column and covering indexes by column order

## Prerequisites

[B-tree indexes](../btree-indexes/README.md).

## Concepts

A composite index covers several columns in a fixed order, sorted by the first column, then by the second within each first value, and so on, like a phone book sorted by surname and then first name. It can serve conditions on a leading prefix of its columns: an index on (customer_no, amount_cents) helps customer_no = 7, and customer_no = 7 AND amount_cents >= 2500, but not amount_cents alone, just as a phone book does not help you find everyone named Ana. PostgreSQL 18 adds skip scans, which can use such an index without the first column when that column has few distinct values, but the plan must show it.

Order the columns for your queries: put columns compared with equality first and a range or sort column after them. A covering index contains every column a query needs, so the engine can answer from the index alone. SQLite reports this as USING COVERING INDEX; PostgreSQL may show an Index Only Scan, which also depends on how recently the table was vacuumed.

Each extra column makes the index bigger and its maintenance costlier, so cover only the queries that matter.

## Examples

Rebuild the lab table, create a composite index, and filter on both columns:

```sql
DROP TABLE IF EXISTS event_lab;
CREATE TEMP TABLE event_lab AS WITH RECURSIVE n (i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n WHERE i < 20000) SELECT i AS event_id, i % 1000 AS customer_no, (i * 37) % 5000 AS amount_cents, CASE WHEN i % 10 = 0 THEN 'error' ELSE 'ok' END AS status, 'C' || (1000 + i % 1000) AS customer_code FROM n;
CREATE INDEX idx_event_lab_customer_amount ON event_lab (customer_no, amount_cents);
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE customer_no = 7 AND amount_cents >= 2500;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id FROM event_lab WHERE customer_no = 7 AND amount_cents >= 2500;
-- SQLite and PostgreSQL
SELECT COUNT(*) AS events FROM event_lab WHERE customer_no = 7 AND amount_cents >= 2500;
```

```text
SEARCH event_lab USING INDEX idx_event_lab_customer_amount (customer_no=? AND amount_cents>?)
```

Filter on the second column only:

```sql
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE amount_cents = 37;
-- SQLite and PostgreSQL
SELECT COUNT(*) AS events FROM event_lab WHERE amount_cents = 37;
```

Ask only for columns that the index contains:

```sql
-- SQLite
EXPLAIN QUERY PLAN SELECT amount_cents FROM event_lab WHERE customer_no = 7;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT amount_cents FROM event_lab WHERE customer_no = 7;
```

```text
SEARCH event_lab USING COVERING INDEX idx_event_lab_customer_amount (customer_no=?)
```

## Expected results

With both columns, SQLite searches with customer_no=? AND amount_cents>? and PostgreSQL's plan names idx_event_lab_customer_amount; customer 7 has 8 such events. With only amount_cents, SQLite scans the table and the count is 4; PostgreSQL 16 typically scans too, while PostgreSQL 18 may choose a skip scan. Asking only for amount_cents lets SQLite use the covering index without touching the table.

## Common errors

Putting a range column before an equality column. Expecting a composite index to serve its second column alone. Creating overlapping indexes, such as (a) and (a, b), without need. Adding columns to cover queries that run rarely.

## Safety

The indexes are created on the temporary lab table and disappear with it.

## Guided activity

Create an index on (amount_cents, customer_no) and compare the plans of the three queries above. Decide which column order fits a report that lists one customer's events by amount.

## Summary

A composite index serves a leading prefix of its columns; order columns by equality then range, and cover only frequent queries.

## Navigation

[Guide](../../../README.md) · [Previous: B-tree indexes](../btree-indexes/README.md) · [Next: Index-friendly predicates](../index-friendly-predicates/README.md)
