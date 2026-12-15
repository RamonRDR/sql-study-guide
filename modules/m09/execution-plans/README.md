# Reading execution plans

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Read EXPLAIN QUERY PLAN in SQLite and EXPLAIN ANALYZE in PostgreSQL

## Prerequisites

[How a query is executed](../query-execution/README.md).

## Concepts

An execution plan is the planner's chosen recipe for a query. SQLite shows it with EXPLAIN QUERY PLAN, one line per step: SCAN means reading every row of a table, and SEARCH means using an index or a primary key to reach only the matching rows. SQLite 3.35 writes SCAN TABLE and SEARCH TABLE; from 3.36 the word TABLE is omitted. PostgreSQL shows plans with EXPLAIN as a tree of nodes, such as Seq Scan, Index Scan, Bitmap Heap Scan, Nested Loop or Hash Join, with the most indented node running first.

PostgreSQL's EXPLAIN shows estimates; EXPLAIN ANALYZE also runs the query and reports what actually happened, such as actual rows per node. The COSTS OFF, TIMING OFF and SUMMARY OFF options remove numbers that change between runs, which keeps plans readable and comparable. Because EXPLAIN ANALYZE executes the statement, wrap data-changing statements in a transaction that you roll back.

To have something worth planning, this module builds a temporary table, event_lab, with 20000 generated rows: an event_id, a customer_no from 0 to 999, an amount in cents, a status that is error for one row in ten, and a customer_code such as C1007. Plans depend on table sizes, statistics and the engine version, so read the shape of a plan rather than memorizing it.

## Examples

Build the lab table and check its size and one customer's events:

```sql
DROP TABLE IF EXISTS event_lab;
CREATE TEMP TABLE event_lab AS WITH RECURSIVE n (i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n WHERE i < 20000) SELECT i AS event_id, i % 1000 AS customer_no, (i * 37) % 5000 AS amount_cents, CASE WHEN i % 10 = 0 THEN 'error' ELSE 'ok' END AS status, 'C' || (1000 + i % 1000) AS customer_code FROM n;
SELECT COUNT(*) AS events, COUNT(DISTINCT customer_no) AS customers FROM event_lab;
SELECT COUNT(*) AS events FROM event_lab WHERE customer_no = 7;
```

Ask each engine how it finds customer 7's events:

```sql
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE customer_no = 7;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id FROM event_lab WHERE customer_no = 7;
```

```text
SQLite      SCAN event_lab
PostgreSQL  Seq Scan on event_lab
              Filter: (customer_no = 7)
```

On PostgreSQL, run the query and report actual row counts without timings:

```sql
-- PostgreSQL
EXPLAIN (ANALYZE, COSTS OFF, TIMING OFF, SUMMARY OFF) SELECT event_id FROM event_lab WHERE customer_no = 7;
```

A plan for a join on the dataset:

```sql
-- SQLite
EXPLAIN QUERY PLAN SELECT p.sku, c.name FROM products AS p JOIN categories AS c ON c.category_id = p.category_id;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT p.sku, c.name FROM products AS p JOIN categories AS c ON c.category_id = p.category_id;
```

```text
SCAN p
SEARCH c USING INTEGER PRIMARY KEY (rowid=?)
```

## Expected results

The lab table has 20000 events for 1000 customers, and customer 7 has 20. Without an index, SQLite reports SCAN event_lab and PostgreSQL reports Seq Scan on event_lab with a filter: every row is read to find 20. EXPLAIN ANALYZE shows actual rows=20 for the scan, together with the number of rows removed by the filter. In the join, SQLite scans products and finds each category through its integer primary key; PostgreSQL may choose a nested loop or a hash join on tables this small, and its plan names both tables.

## Common errors

Reading the top line of a PostgreSQL plan as the first step. Comparing plans with costs and timings left on. Running EXPLAIN ANALYZE on an UPDATE or DELETE outside a transaction. Assuming the plan on a tiny development table matches production.

## Safety

The lab table is temporary and disappears when the connection closes; EXPLAIN without ANALYZE does not run the query.

## Guided activity

Ask for the plan of a query that filters event_lab by status = 'error'. Then ask PostgreSQL for EXPLAIN ANALYZE of the same query and compare the estimated and actual rows.

## Summary

EXPLAIN QUERY PLAN and EXPLAIN show how a query will run; EXPLAIN ANALYZE shows what actually happened, and stable options make plans comparable.

## Navigation

[Guide](../../../README.md) · [Previous: How a query is executed](../query-execution/README.md) · [Next: B-tree indexes](../btree-indexes/README.md)
