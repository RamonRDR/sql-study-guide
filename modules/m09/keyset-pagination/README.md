# Keyset pagination

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Replace large OFFSET scans with keyset pagination

## Prerequisites

[Composite and covering indexes](../composite-indexes/README.md) · [LIMIT and OFFSET](../../m02/limit-offset/README.md).

## Concepts

OFFSET pagination asks for a page by skipping rows: page 5001 of 3 rows means producing and discarding 15000 rows first. The deeper the page, the more work, even with an index. Pages also shift when rows are inserted or deleted before them, so a reader can see a row twice or miss one.

Keyset pagination, also called seek pagination, remembers the last key of the previous page and asks for rows after it: WHERE event_id greater than the last id, ORDER BY event_id, LIMIT 3. With an index on the sort key, the engine jumps straight to the start of the page, and inserts before it do not move the page. The sort key must be unique; when it is not, add a unique column as a tiebreaker and compare both, which row values such as (amount_cents, event_id) make concise.

Keyset pagination cannot jump to an arbitrary page number, so it suits next and previous navigation and data exports, while OFFSET remains acceptable for small tables.

## Examples

Rebuild the lab table with indexes for both sort orders:

```sql
DROP TABLE IF EXISTS event_lab;
CREATE TEMP TABLE event_lab AS WITH RECURSIVE n (i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n WHERE i < 20000) SELECT i AS event_id, i % 1000 AS customer_no, (i * 37) % 5000 AS amount_cents, CASE WHEN i % 10 = 0 THEN 'error' ELSE 'ok' END AS status, 'C' || (1000 + i % 1000) AS customer_code FROM n;
CREATE UNIQUE INDEX idx_event_lab_id ON event_lab (event_id);
CREATE INDEX idx_event_lab_amount_id ON event_lab (amount_cents, event_id);
```

The same page with OFFSET and with a key:

```sql
SELECT event_id, amount_cents FROM event_lab ORDER BY event_id LIMIT 3 OFFSET 15000;
SELECT event_id, amount_cents FROM event_lab WHERE event_id > 15000 ORDER BY event_id LIMIT 3;
```

How each version uses the index:

```sql
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id, amount_cents FROM event_lab ORDER BY event_id LIMIT 3 OFFSET 15000;
EXPLAIN QUERY PLAN SELECT event_id, amount_cents FROM event_lab WHERE event_id > 15000 ORDER BY event_id LIMIT 3;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id, amount_cents FROM event_lab WHERE event_id > 15000 ORDER BY event_id LIMIT 3;
```

```text
OFFSET   SCAN event_lab USING INDEX idx_event_lab_id
keyset   SEARCH event_lab USING INDEX idx_event_lab_id (event_id>?)
```

Insert an event before the page and ask again:

```sql
INSERT INTO event_lab (event_id, customer_no, amount_cents, status, customer_code) VALUES (0, 0, 0, 'ok', 'C1000');
SELECT event_id, amount_cents FROM event_lab ORDER BY event_id LIMIT 3 OFFSET 15000;
SELECT event_id, amount_cents FROM event_lab WHERE event_id > 15000 ORDER BY event_id LIMIT 3;
```

A page ordered by amount, with event_id as the tiebreaker:

```sql
SELECT event_id, amount_cents FROM event_lab WHERE (amount_cents, event_id) > (0, 10000) ORDER BY amount_cents, event_id LIMIT 3;
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id, amount_cents FROM event_lab WHERE (amount_cents, event_id) > (0, 10000) ORDER BY amount_cents, event_id LIMIT 3;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id, amount_cents FROM event_lab WHERE (amount_cents, event_id) > (0, 10000) ORDER BY amount_cents, event_id LIMIT 3;
```

## Expected results

Both page queries return events 15001, 15002 and 15003 with amounts 37, 74 and 111. For OFFSET, SQLite walks the index from the start and discards 15000 entries, but for the key it searches the index directly; PostgreSQL's keyset plan shows Index Cond: (event_id > 15000). After inserting event 0, the OFFSET page shifts to 15000, 15001 and 15002, while the keyset page is unchanged. The page after (0, 10000) returns 15000 and 20000 with amount 0, then 2973 with amount 1, and both engines search idx_event_lab_amount_id with the row-value condition.

## Common errors

Paginating with a non-unique sort key and no tiebreaker. Using OFFSET for deep pages of large tables. Mixing sort directions without an index that matches. Remembering a page number instead of the last key.

## Safety

The inserted event goes into the temporary lab table only.

## Guided activity

Write the query for the page after (37, 15001) in the amount order, and the query for the page before event 15001 in the event_id order, using ORDER BY event_id DESC and reversing the result.

## Summary

Keyset pagination seeks after the last key instead of skipping rows, which keeps deep pages fast and stable when rows are inserted.

## Navigation

[Guide](../../../README.md) · [Previous: N+1 queries and batching](../n-plus-one/README.md) · [Next: Statistics and maintenance](../statistics-maintenance/README.md)
