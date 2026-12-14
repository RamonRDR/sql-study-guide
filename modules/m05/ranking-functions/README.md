# Ranking functions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Use ROW_NUMBER, RANK and DENSE_RANK for top-N per group

## Prerequisites

[Window function basics](../window-basics/README.md).

## Concepts

ROW_NUMBER numbers the rows of each partition 1, 2, 3 in the window's ORDER BY. RANK gives tied rows the same rank and then skips numbers, so two rows tied for fourth are followed by sixth. DENSE_RANK also shares ranks but does not skip: the next rank is fifth.

The classic use is top N per group: rank the rows in a derived table or CTE and keep the ranks you want in the outer query. With ROW_NUMBER, add a tie-breaker to the window's ORDER BY so the chosen row is deterministic. This is the portable answer to the bare-column problem of the grouping pitfalls lesson: it returns the whole row behind each maximum.

## Examples

Price rank within two categories, RANK and DENSE_RANK side by side, and the most expensive product per category:

```sql
SELECT category_id, sku, unit_price_cents, ROW_NUMBER() OVER (PARTITION BY category_id ORDER BY unit_price_cents DESC) AS price_rank FROM products WHERE category_id IN (2, 3) ORDER BY category_id, price_rank;
SELECT order_id, product_id, quantity, RANK() OVER (ORDER BY quantity DESC) AS rnk, DENSE_RANK() OVER (ORDER BY quantity DESC) AS dense_rnk FROM order_items ORDER BY quantity DESC, order_id, product_id;
SELECT category_id, sku, unit_price_cents FROM (SELECT category_id, sku, unit_price_cents, ROW_NUMBER() OVER (PARTITION BY category_id ORDER BY unit_price_cents DESC, sku) AS rn FROM products) AS ranked WHERE rn = 1 ORDER BY category_id;
```

## Expected results

Category 2 ranks TOL-001, TOL-002 and TOL-003 and category 3 ranks OFF-003, OFF-002 and OFF-001 as 1, 2 and 3. By quantity, the two lines with 3 units share rank 4 under both functions; the next quantity, 2, gets rank 6 with RANK and 5 with DENSE_RANK, and quantity 1 gets 9 and 6. The top product per category is CAB-003, TOL-001, OFF-003 and STO-001.

## Common errors

Using ROW_NUMBER without a tie-breaker and getting a different row between runs. Choosing RANK when gaps confuse the report, or DENSE_RANK when the position should count tied rows. Filtering on the rank in the same query level.

## Safety

Ranking only reads data. When a ranking drives a decision, such as which product to reorder first, state the tie-breaker in the report.

## Guided activity

Return the two most expensive active products of each supplier with ROW_NUMBER. Then rank customers by number of orders with DENSE_RANK and explain the ranks of the tied customers.

## Summary

ROW_NUMBER numbers rows, RANK shares ranks and skips, DENSE_RANK shares without skipping; rank in a subquery and filter outside for top N per group.

## Navigation

[Guide](../../../README.md) · [Previous: Window function basics](../window-basics/README.md) · [Next: Running totals and frames](../running-totals/README.md)
