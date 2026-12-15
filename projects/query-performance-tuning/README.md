# Query Performance Tuning

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Improve slow queries with plans, indexes and before/after evidence

## Prerequisites

[Composite and covering indexes](../../modules/m09/composite-indexes/README.md) · [Keyset pagination](../../modules/m09/keyset-pagination/README.md).

## Scenario

Three queries on a 20000-row event table are reported as slow: a customer's large events, a count by customer code prefix and a deep page of a listing. You will collect evidence before changing anything, apply targeted fixes, and prove that results stay the same while the plans improve.

## Tasks

1. Build the event_lab table of the performance module.
2. Run the three slow queries, save their results and read their plans.
3. Add a composite index for the customer and amount filter, an index on customer_code and a unique index on event_id, then run ANALYZE.
4. Rewrite the prefix filter as a range and the deep OFFSET page as a keyset page.
5. Compare results and plans before and after, and write a short before-and-after summary.

## Expected results

Build the lab table:

```sql
DROP TABLE IF EXISTS event_lab;
CREATE TEMP TABLE event_lab AS WITH RECURSIVE n (i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n WHERE i < 20000) SELECT i AS event_id, i % 1000 AS customer_no, (i * 37) % 5000 AS amount_cents, CASE WHEN i % 10 = 0 THEN 'error' ELSE 'ok' END AS status, 'C' || (1000 + i % 1000) AS customer_code FROM n;
```

The slow queries and their results:

```sql
SELECT event_id, amount_cents FROM event_lab WHERE customer_no = 42 AND amount_cents >= 4500 ORDER BY amount_cents, event_id;
SELECT COUNT(*) AS events FROM event_lab WHERE substr(customer_code, 1, 4) = 'C104';
SELECT event_id, amount_cents FROM event_lab ORDER BY event_id LIMIT 3 OFFSET 19000;
```

```text
4042 | 4554
9042 | 4554
14042 | 4554
19042 | 4554

200

19001 | 3037
19002 | 3074
19003 | 3111
```

Plans before the changes:

```sql
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id, amount_cents FROM event_lab WHERE customer_no = 42 AND amount_cents >= 4500 ORDER BY amount_cents, event_id;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id, amount_cents FROM event_lab WHERE customer_no = 42 AND amount_cents >= 4500 ORDER BY amount_cents, event_id;
```

Plans after the changes:

```sql
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id, amount_cents FROM event_lab WHERE customer_no = 42 AND amount_cents >= 4500 ORDER BY amount_cents, event_id;
EXPLAIN QUERY PLAN SELECT COUNT(*) AS events FROM event_lab WHERE substr(customer_code, 1, 4) = 'C104';
EXPLAIN QUERY PLAN SELECT COUNT(*) AS events FROM event_lab WHERE customer_code >= 'C104' AND customer_code < 'C105';
EXPLAIN QUERY PLAN SELECT event_id, amount_cents FROM event_lab WHERE event_id > 19000 ORDER BY event_id LIMIT 3;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id, amount_cents FROM event_lab WHERE customer_no = 42 AND amount_cents >= 4500 ORDER BY amount_cents, event_id;
EXPLAIN (COSTS OFF) SELECT COUNT(*) AS events FROM event_lab WHERE substr(customer_code, 1, 4) = 'C104';
EXPLAIN (COSTS OFF) SELECT COUNT(*) AS events FROM event_lab WHERE customer_code >= 'C104' AND customer_code < 'C105';
EXPLAIN (COSTS OFF) SELECT event_id, amount_cents FROM event_lab WHERE event_id > 19000 ORDER BY event_id LIMIT 3;
```

```text
query          before                      after
range filter   SCAN / Seq Scan             idx_event_lab_customer_amount
code prefix    SCAN / Seq Scan             idx_event_lab_code, after the range rewrite
deep page      skips 19000 rows            idx_event_lab_id, event_id > 19000
```

## Validation

Your tuning passes when every rewritten query returns exactly the rows saved in task 2, and the plans change as summarized: before the indexes both engines scan the whole table; afterwards the range filter uses idx_event_lab_customer_amount, the prefix count searches idx_event_lab_code only after the range rewrite, because with the function every entry must still be read, so SQLite at best scans the whole index and PostgreSQL scans the table, and the keyset page searches idx_event_lab_id from event_id 19000. Compare plan shapes, never costs or timings.

## Reference solution

Try the tasks before reading this:

```sql
CREATE INDEX idx_event_lab_customer_amount ON event_lab (customer_no, amount_cents);
CREATE INDEX idx_event_lab_code ON event_lab (customer_code);
CREATE UNIQUE INDEX idx_event_lab_id ON event_lab (event_id);
ANALYZE event_lab;
SELECT COUNT(*) AS events FROM event_lab WHERE customer_code >= 'C104' AND customer_code < 'C105';
SELECT event_id, amount_cents FROM event_lab WHERE event_id > 19000 ORDER BY event_id LIMIT 3;
```

## Rubric

- Evidence, 35%: results and plans are recorded before and after every change.
- Correctness, 30%: rewritten queries return the same rows.
- Targeted fixes, 25%: each index serves a named query, and the function on the column is removed rather than indexed blindly.
- Communication, 10%: the summary states what changed and why.

## Safety

Work only in your disposable practice database. The lab table and its indexes are temporary and disappear when the connection closes.

## Navigation

[Guide](../../README.md) · [Previous: Schema Migration & Refactoring](../schema-migration-refactoring/README.md) · [Next: Secure Data Access Layer](../secure-data-access-layer/README.md)
