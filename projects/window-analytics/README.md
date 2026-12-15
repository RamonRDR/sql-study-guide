# Analytics with Window Functions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Build rankings, running totals and period comparisons for inventory data

## Prerequisites

[Ranking functions](../../modules/m05/ranking-functions/README.md) · [Running totals and frames](../../modules/m05/running-totals/README.md) · [LAG, LEAD and period comparisons](../../modules/m05/lag-lead/README.md).

## Scenario

The sales manager wants to see which products lead each category, how revenue builds up day by day, how one product's stock evolved, and each customer's share of revenue, all without losing the detail rows. Window functions answer each question in one query.

## Tasks

1. Rank the products of each category by revenue from orders that are not cancelled.
2. For every order date, show the day's revenue, the running total and the change from the previous order date.
3. Show the stock balance of CAB-001 after each movement.
4. Show each customer's revenue and percentage of the total, rounded to one decimal place.

## Expected results

Product ranking:

```sql
WITH product_sales AS (SELECT p.category_id, p.sku, SUM(oi.quantity * oi.unit_price_cents) AS revenue_cents FROM order_items AS oi JOIN orders AS o ON o.order_id = oi.order_id JOIN products AS p ON p.product_id = oi.product_id WHERE o.status <> 'cancelled' GROUP BY p.category_id, p.sku) SELECT category_id, sku, revenue_cents, RANK() OVER (PARTITION BY category_id ORDER BY revenue_cents DESC) AS category_rank FROM product_sales ORDER BY category_id, category_rank, sku;
```

```text
1 | CAB-001 | 3870 | 1
1 | CAB-003 | 2190 | 2
1 | CAB-002 | 1690 | 3
2 | TOL-001 | 3490 | 1
2 | TOL-002 | 2300 | 2
3 | OFF-003 | 4980 | 1
3 | OFF-002 | 2370 | 2
3 | OFF-001 | 2250 | 3
4 | STO-002 | 4140 | 1
4 | STO-003 | 1620 | 2
```

Daily revenue, running total and change:

```sql
WITH daily AS (SELECT o.ordered_on, SUM(oi.quantity * oi.unit_price_cents) AS revenue_cents FROM orders AS o JOIN order_items AS oi ON oi.order_id = o.order_id WHERE o.status <> 'cancelled' GROUP BY o.ordered_on) SELECT ordered_on, revenue_cents, SUM(revenue_cents) OVER (ORDER BY ordered_on ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_cents, revenue_cents - LAG(revenue_cents) OVER (ORDER BY ordered_on) AS change_cents FROM daily ORDER BY ordered_on;
```

```text
2026-01-05 | 4830 | 4830 | NULL
2026-01-07 | 8470 | 13300 | 3640
2026-01-12 | 3310 | 16610 | -5160
2026-01-20 | 6860 | 23470 | 3550
2026-01-28 | 5430 | 28900 | -1430
```

Stock balance of product 1:

```sql
SELECT movement_id, moved_on, quantity, SUM(quantity) OVER (ORDER BY moved_on, movement_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS balance FROM stock_movements WHERE product_id = 1 ORDER BY moved_on, movement_id;
```

```text
1 | 2026-01-02 | 50 | 50
12 | 2026-01-05 | -2 | 48
```

Share of revenue per customer:

```sql
WITH customer_revenue AS (SELECT o.customer_id, SUM(oi.quantity * oi.unit_price_cents) AS revenue_cents FROM orders AS o JOIN order_items AS oi ON oi.order_id = o.order_id WHERE o.status <> 'cancelled' GROUP BY o.customer_id) SELECT customer_id, revenue_cents, ROUND(100.0 * revenue_cents / SUM(revenue_cents) OVER (), 1) AS share_percent FROM customer_revenue ORDER BY revenue_cents DESC, customer_id;
```

```text
2 | 13900 | 48.1
1 | 8140 | 28.2
4 | 6860 | 23.7
```

## Validation

Your queries pass when they return exactly these rows. The first change is NULL, shown as an empty value in psql, because the first date has no previous row. The running total ends at 28900, the same total as the reconciliation of the reports project, and the shares add up to 100.

## Reference solution

The queries above are one reference solution. Try writing your own first, and compare them on the details that change results: the frame of the running total, ties in the ranking and the use of 100.0 to avoid integer division.

## Rubric

- Correctness, 40%: every result matches, including the NULL change and the order of ties.
- Window design, 30%: partitions, ordering and frames are explicit and match the question.
- Readability, 20%: common table expressions separate aggregation from windowing.
- Cross-checks, 10%: totals are compared with an independent query.

## Safety

Work only in your disposable practice database. The project only reads the dataset.

## Navigation

[Guide](../../README.md) · [Previous: Order Processing with Transactions](../order-processing-transactions/README.md) · [Next: Schema Migration & Refactoring](../schema-migration-refactoring/README.md)
