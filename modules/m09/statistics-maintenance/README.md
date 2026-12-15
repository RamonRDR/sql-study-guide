# Statistics and maintenance

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Explain ANALYZE, VACUUM and their effect on plans

## Prerequisites

[Reading execution plans](../execution-plans/README.md).

## Concepts

The planner estimates how many rows each step will return and picks the cheapest plan for those estimates. Estimates come from statistics: row counts, distinct values and the most common values with their frequencies. ANALYZE collects them. In PostgreSQL, the autovacuum daemon analyzes tables after enough changes, but not temporary tables, and a table that was never analyzed has reltuples of -1. In SQLite, ANALYZE stores a summary per index in sqlite_stat1, and PRAGMA optimize runs it when it seems useful.

Stale or missing statistics lead to bad plans: the planner may use an index for a value that matches almost every row, or scan a table for a value that matches a few. Run ANALYZE after bulk loads and large changes, and before reading plans that matter.

VACUUM is a separate task. PostgreSQL keeps old row versions after updates and deletes; VACUUM makes that space reusable and updates the visibility information that index-only scans need, and autovacuum runs it automatically. SQLite's VACUUM rebuilds the database file to reclaim space. Neither can run inside a transaction, so this lesson explains VACUUM but does not run it.

## Examples

Rebuild the lab table with an index on status, and look at the plan before any statistics exist:

```sql
DROP TABLE IF EXISTS event_lab;
CREATE TEMP TABLE event_lab AS WITH RECURSIVE n (i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n WHERE i < 20000) SELECT i AS event_id, i % 1000 AS customer_no, (i * 37) % 5000 AS amount_cents, CASE WHEN i % 10 = 0 THEN 'error' ELSE 'ok' END AS status, 'C' || (1000 + i % 1000) AS customer_code FROM n;
CREATE INDEX idx_event_lab_status ON event_lab (status);
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE status = 'ok';
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id FROM event_lab WHERE status = 'ok';
SELECT reltuples FROM pg_class WHERE oid = 'event_lab'::regclass;
```

Collect statistics and look again:

```sql
ANALYZE event_lab;
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE status = 'ok';
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id FROM event_lab WHERE status = 'ok';
SELECT reltuples FROM pg_class WHERE oid = 'event_lab'::regclass;
```

Read the statistics that each engine stored:

```sql
-- SQLite
SELECT tbl, idx, stat FROM temp.sqlite_stat1 WHERE tbl = 'event_lab';
-- PostgreSQL
SELECT n_distinct, most_common_vals::text, most_common_freqs::text FROM pg_stats WHERE tablename = 'event_lab' AND attname = 'status';
```

## Expected results

Before ANALYZE, PostgreSQL has no statistics, reltuples is -1, and its plan for status = 'ok' uses idx_event_lab_status as if few rows matched. After ANALYZE, reltuples is 20000 and the plan becomes Seq Scan on event_lab, because the statistics show that ok covers 90% of the rows: pg_stats reports n_distinct 2, the values ok and error, and frequencies 0.9 and 0.1. SQLite stores event_lab, idx_event_lab_status, 20000 10000 in sqlite_stat1, meaning 20000 rows and about 10000 rows per status value, and keeps using the index on both occasions.

## Common errors

Reading plans on a table that was never analyzed. Forgetting ANALYZE after a bulk load. Running VACUUM inside a transaction. Expecting autovacuum to analyze temporary tables.

## Safety

ANALYZE only reads the temporary lab table and writes statistics about it.

## Guided activity

Before ANALYZE, compare PostgreSQL plans for status = 'ok' and status = 'error'. Run ANALYZE event_lab and compare them again, then explain which plan changed and why.

## Summary

ANALYZE gives the planner the statistics it needs; keep them fresh after large changes, and leave space reclamation to VACUUM and autovacuum.

## Navigation

[Guide](../../../README.md) · [Previous: Keyset pagination](../keyset-pagination/README.md)
