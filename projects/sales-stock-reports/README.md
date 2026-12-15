# Sales & Stock Reports

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Produce verified sales and stock reports with joins and aggregation

## Prerequisites

[LEFT JOIN and missing matches](../../modules/m04/left-join/README.md) · [Building summary reports](../../modules/m03/summary-reports/README.md).

## Scenario

The operations team wants three recurring reports from the inventory dataset: sales by category, revenue by customer and products that are running low. Reports that disagree with each other destroy trust, so the project ends with a reconciliation that proves the totals match.

## Tasks

1. Create the view report_category_sales with units and revenue per category, counting every order that is not cancelled.
2. Create the view report_customer_revenue with the number of orders and the revenue of every customer, including customers without orders, who must show 0.
3. Create the view report_stock_on_hand with the stock of every product, computed from stock movements, with 0 for products without movements.
4. List the products with fewer than 20 units on hand.
5. Reconcile: the total revenue by category, by customer and straight from the orders must be the same number.

## Expected results

Run the reports and the reconciliation:

```sql
SELECT category, units, revenue_cents FROM report_category_sales ORDER BY revenue_cents DESC, category;
SELECT customer_id, name, orders, revenue_cents FROM report_customer_revenue ORDER BY revenue_cents DESC, customer_id;
SELECT sku, on_hand FROM report_stock_on_hand WHERE on_hand < 20 ORDER BY on_hand, sku;
SELECT (SELECT SUM(revenue_cents) FROM report_category_sales) AS by_category, (SELECT SUM(revenue_cents) FROM report_customer_revenue) AS by_customer, (SELECT SUM(oi.quantity * oi.unit_price_cents) FROM order_items AS oi JOIN orders AS o ON o.order_id = oi.order_id WHERE o.status <> 'cancelled') AS from_orders;
```

```text
Office Supplies | 10 | 9600
Cables | 5 | 7750
Hand Tools | 3 | 5790
Storage | 9 | 5760

2 | Bruno Sample | 2 | 13900
1 | Ana Example | 2 | 8140
4 | Diego Test | 1 | 6860
3 | Carla Demo | 0 | 0
5 | Elena Mock | 0 | 0

TOL-003 | 8
STO-001 | 11
TOL-001 | 14
CAB-003 | 19

28900 | 28900 | 28900
```

## Validation

The reports pass when they return exactly the rows above. The reconciliation is the key check: three independent paths to total revenue return 28900 cents. Carla's only order is cancelled and Elena has no orders, so both appear with 0, which only works if the status filter sits in the join condition rather than in WHERE.

## Reference solution

Try the tasks before reading this:

```sql
DROP VIEW IF EXISTS report_category_sales;
DROP VIEW IF EXISTS report_customer_revenue;
DROP VIEW IF EXISTS report_stock_on_hand;
CREATE VIEW report_category_sales AS SELECT c.name AS category, SUM(oi.quantity) AS units, SUM(oi.quantity * oi.unit_price_cents) AS revenue_cents FROM order_items AS oi JOIN orders AS o ON o.order_id = oi.order_id JOIN products AS p ON p.product_id = oi.product_id JOIN categories AS c ON c.category_id = p.category_id WHERE o.status <> 'cancelled' GROUP BY c.category_id, c.name;
CREATE VIEW report_customer_revenue AS SELECT cu.customer_id, cu.name, COUNT(DISTINCT o.order_id) AS orders, COALESCE(SUM(oi.quantity * oi.unit_price_cents), 0) AS revenue_cents FROM customers AS cu LEFT JOIN orders AS o ON o.customer_id = cu.customer_id AND o.status <> 'cancelled' LEFT JOIN order_items AS oi ON oi.order_id = o.order_id GROUP BY cu.customer_id, cu.name;
CREATE VIEW report_stock_on_hand AS SELECT p.sku, p.name, COALESCE(SUM(m.quantity), 0) AS on_hand FROM products AS p LEFT JOIN stock_movements AS m ON m.product_id = p.product_id GROUP BY p.product_id, p.sku, p.name;
```

## Rubric

- Correctness, 40%: every report matches, including customers with 0 revenue.
- Reconciliation, 25%: the three totals agree, and you can explain why a filter in WHERE would remove Carla and Elena.
- Clarity, 20%: views have meaningful column names, units are explicit, and every report has a deterministic ORDER BY.
- Reuse, 15%: reports read from views instead of repeating the joins.

## Safety

Work only in your disposable practice database. The project only reads the dataset and creates three views, dropped first. The views depend on dataset tables, so drop them before you reload schema.sql and seed.sql:

```sql
DROP VIEW IF EXISTS report_category_sales;
DROP VIEW IF EXISTS report_customer_revenue;
DROP VIEW IF EXISTS report_stock_on_hand;
```

## Navigation

[Guide](../../README.md) · [Previous: Inventory Catalog Database](../inventory-catalog-database/README.md) · [Next: Data Cleanup & Validation](../data-cleanup-validation/README.md)
