# Denormalization trade-offs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Justify controlled denormalization with evidence

## Prerequisites

[BCNF and when to stop](../bcnf-and-limits/README.md).

## Concepts

Denormalization stores a fact more than once on purpose, usually to make frequent reads cheaper: an order total kept next to the order instead of summed from its lines each time. Every copy is a promise to keep the copies in step, and the promise breaks when one side changes and the other does not.

Denormalize only with evidence: a measured slow query, a read pattern that dominates, and a plan to keep the copy correct. Prefer options that keep consistency automatic: a view, which stores nothing; a generated column, which follows its row; or a summary table rebuilt in the same transaction as the change. Whatever you choose, keep a reconciliation query that compares the stored copy with the computed value, and run it regularly. Compare the keys on both sides as well as the values: an inner join hides an order whose lines were all deleted and an order that has lines but no summary.

## Examples

Copy the order lines into a temporary table, store a summary of totals and reconcile:

```sql
DROP TABLE IF EXISTS line_copy;
DROP TABLE IF EXISTS order_summaries;
CREATE TEMP TABLE line_copy AS SELECT order_id, product_id, quantity, unit_price_cents FROM order_items;
CREATE TEMP TABLE order_summaries AS SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM line_copy GROUP BY order_id;
SELECT k.order_id, s.total_cents AS stored_cents, t.total_cents AS computed_cents FROM (SELECT order_id FROM order_summaries UNION SELECT order_id FROM line_copy) AS k LEFT JOIN order_summaries AS s ON s.order_id = k.order_id LEFT JOIN (SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM line_copy GROUP BY order_id) AS t ON t.order_id = k.order_id WHERE s.total_cents IS NULL OR t.total_cents IS NULL OR s.total_cents <> t.total_cents ORDER BY k.order_id;
```

Change one line without updating the summary, and reconcile again:

```sql
UPDATE line_copy SET quantity = quantity + 1 WHERE order_id = 2 AND product_id = 4;
SELECT k.order_id, s.total_cents AS stored_cents, t.total_cents AS computed_cents FROM (SELECT order_id FROM order_summaries UNION SELECT order_id FROM line_copy) AS k LEFT JOIN order_summaries AS s ON s.order_id = k.order_id LEFT JOIN (SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM line_copy GROUP BY order_id) AS t ON t.order_id = k.order_id WHERE s.total_cents IS NULL OR t.total_cents IS NULL OR s.total_cents <> t.total_cents ORDER BY k.order_id;
```

Delete every line of order 2, add a line for a new order 7, and reconcile again:

```sql
DELETE FROM line_copy WHERE order_id = 2;
INSERT INTO line_copy (order_id, product_id, quantity, unit_price_cents) VALUES (7, 1, 1, 1290);
SELECT k.order_id, s.total_cents AS stored_cents, t.total_cents AS computed_cents FROM (SELECT order_id FROM order_summaries UNION SELECT order_id FROM line_copy) AS k LEFT JOIN order_summaries AS s ON s.order_id = k.order_id LEFT JOIN (SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM line_copy GROUP BY order_id) AS t ON t.order_id = k.order_id WHERE s.total_cents IS NULL OR t.total_cents IS NULL OR s.total_cents <> t.total_cents ORDER BY k.order_id;
```

## Expected results

Right after building the summary, the reconciliation returns no rows. After the line change, order 2 shows a stored total of 8470 and a computed total of 11960: the summary drifted by one unit of TOL-001. After the last step, the check returns order 2 with 8470 stored and NULL computed, and order 7 with NULL stored and 1290 computed: neither would appear with an inner join.

## Common errors

Denormalizing before measuring. Updating a copy in application code that some paths forget. Having no reconciliation query. Treating a cache or summary as the source of truth.

## Safety

The lines and summaries are temporary copies, so the change does not touch the dataset.

## Guided activity

Rebuild the summary as a view and repeat the line change. Explain why the drift disappears, and name one situation in which a stored summary would still be justified.

## Summary

Denormalization trades consistency work for faster reads; justify it with evidence, prefer automatic options, and reconcile stored copies regularly.

## Navigation

[Guide](../../../README.md) · [Previous: BCNF and when to stop](../bcnf-and-limits/README.md) · [Next: Reviewing a data model](../model-review/README.md)
