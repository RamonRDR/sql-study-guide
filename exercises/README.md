# SQL exercises

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Solve 30 SQL exercises graded by deterministic result comparison

## Prerequisites

[The inventory practice dataset](../modules/m00/inventory-dataset/README.md)

## Instructions

Write one query per exercise and run it on a fresh copy of the practice dataset in a disposable database. It is correct when the result has the expected columns in order and the same values, compared as text, with the same row order when the exercise says order matters. Any query that produces that result is correct; the reference solution is one option. Report your score as x/30.

[Canonical catalog](../curriculum/assessment-catalog.json) · [Technical specification](../docs/specs/quizzes-exercises/README.md)

## Exercises

### EJ01 · Product price list

Difficulty: Foundational · Recommended seniority: Junior · Format: SQL query.

Curriculum references: [SELECT and column lists](../modules/m02/select-columns/README.md) · [Sorting with ORDER BY](../modules/m02/order-by/README.md)

List the SKU, name and unit price in cents of every product, cheapest first. Break ties by SKU.

Expected columns: `sku`, `name`, `unit_price_cents`. Row order matters.

### EJ02 · Inactive products

Difficulty: Foundational · Recommended seniority: Junior · Format: SQL query.

Curriculum references: [Filtering with WHERE](../modules/m02/where-filters/README.md)

Return the product_id and name of every inactive product.

Expected columns: `product_id`, `name`. Row order does not matter.

### EJ03 · Cables by SKU prefix

Difficulty: Foundational · Recommended seniority: Junior · Format: SQL query.

Curriculum references: [IN, BETWEEN and LIKE](../modules/m02/in-between-like/README.md)

Return the SKU and name of products whose SKU starts with CAB, ordered by SKU.

Expected columns: `sku`, `name`. Row order matters.

### EJ04 · Orders in a date range

Difficulty: Foundational · Recommended seniority: Junior · Format: SQL query.

Curriculum references: [IN, BETWEEN and LIKE](../modules/m02/in-between-like/README.md) · [Sorting with ORDER BY](../modules/m02/order-by/README.md)

Return order_id and ordered_on for orders placed from 2026-01-10 to 2026-01-20 inclusive, by date.

Expected columns: `order_id`, `ordered_on`. Row order matters.

### EJ05 · Orders per status

Difficulty: Foundational · Recommended seniority: Junior · Format: SQL query.

Curriculum references: [GROUP BY](../modules/m03/group-by/README.md) · [COUNT(*), COUNT(column) and COUNT(DISTINCT)](../modules/m03/count-variants/README.md)

Count the orders in each status. Return status and order_count, ordered by status.

Expected columns: `status`, `order_count`. Row order matters.

### EJ06 · Price statistics

Difficulty: Foundational · Recommended seniority: Junior · Format: SQL query.

Curriculum references: [Aggregate functions](../modules/m03/aggregate-functions/README.md)

Return the lowest and highest unit price among active products, as min_price and max_price.

Expected columns: `min_price`, `max_price`. Row order matters.

### EJ07 · Products with their category

Difficulty: Foundational · Recommended seniority: Junior · Format: SQL query.

Curriculum references: [INNER JOIN](../modules/m04/inner-join/README.md)

List each product name with its category name, ordered by product_id. Name the columns product and category.

Expected columns: `product`, `category`. Row order matters.

### EJ08 · Products per supplier

Difficulty: Foundational · Recommended seniority: Junior · Format: SQL query.

Curriculum references: [INNER JOIN](../modules/m04/inner-join/README.md) · [GROUP BY](../modules/m03/group-by/README.md)

Return each supplier name and its number of products as product_count, ordered by supplier name.

Expected columns: `supplier`, `product_count`. Row order matters.

### EJ09 · Orders per customer, including zero

Difficulty: Foundational · Recommended seniority: Junior · Format: SQL query.

Curriculum references: [LEFT JOIN and missing matches](../modules/m04/left-join/README.md) · [COUNT(*), COUNT(column) and COUNT(DISTINCT)](../modules/m03/count-variants/README.md)

Return every customer name with the number of orders as order_count, including customers without orders, ordered by customer_id.

Expected columns: `name`, `order_count`. Row order matters.

### EJ10 · Value of each order

Difficulty: Foundational · Recommended seniority: Junior · Format: SQL query.

Curriculum references: [Aggregate functions](../modules/m03/aggregate-functions/README.md) · [INNER JOIN](../modules/m04/inner-join/README.md)

Return order_id and the order total in cents as total_cents (quantity times unit price), ordered by order_id.

Expected columns: `order_id`, `total_cents`. Row order matters.

### EJ11 · Customers with several orders

Difficulty: Foundational · Recommended seniority: Junior · Format: SQL query.

Curriculum references: [Filtering groups with HAVING](../modules/m03/having/README.md)

Return the customer_id of customers with more than one order, with order_count, ordered by customer_id.

Expected columns: `customer_id`, `order_count`. Row order matters.

### EJ12 · Price bands

Difficulty: Foundational · Recommended seniority: Junior · Format: SQL query.

Curriculum references: [CASE expressions](../modules/m02/case-expressions/README.md)

Return sku and a band column: 'low' under 1000 cents, 'mid' from 1000 to 2499, 'high' from 2500. Order by sku.

Expected columns: `sku`, `band`. Row order matters.

### EM01 · Products never ordered

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: SQL query.

Curriculum references: [Semi-joins and anti-joins](../modules/m04/semi-anti-joins/README.md) · [IN and EXISTS subqueries](../modules/m05/in-exists-subqueries/README.md)

Return the product_id and name of products that appear in no order item.

Expected columns: `product_id`, `name`. Row order does not matter.

### EM02 · Shipped revenue per category

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: SQL query.

Curriculum references: [LEFT JOIN and missing matches](../modules/m04/left-join/README.md) · [Conditional aggregation](../modules/m03/conditional-aggregation/README.md)

For each category, return name and revenue_cents from shipped orders only, including 0 for categories without shipped sales. Order by name.

Expected columns: `name`, `revenue_cents`. Row order matters.

### EM03 · Stock on hand per warehouse

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: SQL query.

Curriculum references: [GROUP BY](../modules/m03/group-by/README.md) · [INNER JOIN](../modules/m04/inner-join/README.md)

Return warehouse code, sku and on_hand (sum of movement quantities) for every pair with stock, ordered by code and sku.

Expected columns: `code`, `sku`, `on_hand`. Row order matters.

### EM04 · Most expensive product per category

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: SQL query.

Curriculum references: [Window function basics](../modules/m05/window-basics/README.md) · [Ranking functions](../modules/m05/ranking-functions/README.md)

Return category_id, sku and unit_price_cents of the most expensive product in each category, ordered by category_id.

Expected columns: `category_id`, `sku`, `unit_price_cents`. Row order matters.

### EM05 · Running revenue by date

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: SQL query.

Curriculum references: [Running totals and frames](../modules/m05/running-totals/README.md)

For shipped orders, return ordered_on, the order total as total_cents and running_cents, the running sum by date. Order by date.

Expected columns: `ordered_on`, `total_cents`, `running_cents`. Row order matters.

### EM06 · Previous order per customer

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: SQL query.

Curriculum references: [LAG, LEAD and period comparisons](../modules/m05/lag-lead/README.md)

For customers 1 and 2, return customer_id, order_id and previous_order_id (NULL for the first order), ordered by customer_id and ordered_on.

Expected columns: `customer_id`, `order_id`, `previous_order_id`. Row order matters.

### EM07 · Customers above average spend

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: SQL query.

Curriculum references: [Common table expressions](../modules/m05/common-table-expressions/README.md)

Using a CTE of non-cancelled spend per customer, return customer_id and spend_cents for customers above the average spend, ordered by customer_id.

Expected columns: `customer_id`, `spend_cents`. Row order matters.

### EM08 · Products ordered together

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: SQL query.

Curriculum references: [Self joins](../modules/m04/self-join/README.md)

Return each pair of product_ids that appear in the same order, once per pair with first_id < second_id, ordered by both IDs.

Expected columns: `first_id`, `second_id`. Row order matters.

### EM09 · Order status pivot

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: SQL query.

Curriculum references: [Conditional aggregation](../modules/m03/conditional-aggregation/README.md)

Return one row with columns shipped, pending and cancelled holding the number of orders in each status.

Expected columns: `shipped`, `pending`, `cancelled`. Row order matters.

### EM10 · Products both received and sold

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: SQL query.

Curriculum references: [UNION, INTERSECT and EXCEPT](../modules/m04/set-operations/README.md)

Return the product_ids with at least one receipt movement and at least one sale movement, ordered by product_id.

Expected columns: `product_id`. Row order matters.

### EM11 · SKU list per category

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: SQL query.

Curriculum references: [Text functions](../modules/m02/text-functions/README.md) · [GROUP BY](../modules/m03/group-by/README.md)

Return category_id and the SKUs of its products as one text value, sorted and separated by ', ', as skus. Order by category_id.

Expected columns: `category_id`, `skus`. Row order matters.

### EM12 · Upsert a category

Difficulty: Intermediate · Recommended seniority: Mid-level · Format: SQL query.

Curriculum references: [UPSERT with ON CONFLICT](../modules/m07/upsert/README.md)

In a scratch copy, insert category 4 'Storage Boxes' or rename it if the ID exists, returning category_id and name.

Expected columns: `category_id`, `name`. Row order matters.

### ES01 · Calendar of January order days

Difficulty: Advanced · Recommended seniority: Senior · Format: SQL query.

Curriculum references: [Recursive CTEs](../modules/m05/recursive-ctes/README.md)

Generate every date from 2026-01-05 to 2026-01-12 and return day and order_count (0 when none), ordered by day.

Expected columns: `day`, `order_count`. Row order matters.

### ES02 · Reconcile sales with stock

Difficulty: Advanced · Recommended seniority: Senior · Format: SQL query.

Curriculum references: [Sales & Stock Reports](../projects/sales-stock-reports/README.md) · [Joins with aggregation](../modules/m04/joins-with-aggregation/README.md)

For shipped orders, compare units sold per product with the units in sale movements. Return product_id, sold_units and moved_units where they differ, ordered by product_id.

Expected columns: `product_id`, `sold_units`, `moved_units`. Row order matters.

### ES03 · Revenue share per category

Difficulty: Advanced · Recommended seniority: Senior · Format: SQL query.

Curriculum references: [Ranking functions](../modules/m05/ranking-functions/README.md) · [Window function basics](../modules/m05/window-basics/README.md)

For non-cancelled orders, return category name, revenue_cents and share_pct, the percentage of total revenue rounded to one decimal place, ordered by revenue descending.

Expected columns: `name`, `revenue_cents`, `share_pct`. Row order matters.

### ES04 · Second page with keyset pagination

Difficulty: Advanced · Recommended seniority: Senior · Format: SQL query.

Curriculum references: [Keyset pagination](../modules/m09/keyset-pagination/README.md)

Pages hold 3 products ordered by unit_price_cents descending, then product_id. The last row of page 1 was (2190, 3). Return product_id and unit_price_cents of page 2.

Expected columns: `product_id`, `unit_price_cents`. Row order matters.

### ES05 · Customers with several cables

Difficulty: Advanced · Recommended seniority: Senior · Format: SQL query.

Curriculum references: [Many-to-many relationships](../modules/m08/many-to-many/README.md) · [Filtering groups with HAVING](../modules/m03/having/README.md)

Return the customer_id of customers who, across all their orders, bought at least two different products from category 1 (Cables). Order by customer_id.

Expected columns: `customer_id`. Row order matters.

### ES06 · Stock balance after each movement

Difficulty: Advanced · Recommended seniority: Senior · Format: SQL query.

Curriculum references: [LAG, LEAD and period comparisons](../modules/m05/lag-lead/README.md) · [Analytics with Window Functions](../projects/window-analytics/README.md)

For product 1 in any warehouse, return movement_id, quantity and balance, the running stock after each movement, ordered by moved_on and movement_id.

Expected columns: `movement_id`, `quantity`, `balance`. Row order matters.

## Answer key

**EJ01 · Reference solution**

SQLite and PostgreSQL:

```sql
SELECT sku, name, unit_price_cents FROM products ORDER BY unit_price_cents, sku;
```

Expected result:

```text
sku | name | unit_price_cents
OFF-001 | Sticky notes pack | 450
STO-003 | Label holder (5) | 540
STO-002 | Shelf divider | 690
OFF-002 | Ballpoint pens (10) | 790
TOL-003 | Utility knife | 890
TOL-002 | Tape measure 5 m | 1150
CAB-001 | USB-C cable 1 m | 1290
CAB-002 | USB-C cable 2 m | 1690
STO-001 | Plastic bin 20 L | 1990
CAB-003 | HDMI cable 2 m | 2190
OFF-003 | A4 paper ream | 2490
TOL-001 | Screwdriver set | 3490
```

Select the three columns and sort by price, with sku as a deterministic tie-breaker.

**EJ02 · Reference solution**

SQLite and PostgreSQL:

```sql
SELECT product_id, name FROM products WHERE active = 0;
```

Expected result:

```text
product_id | name
6 | Utility knife
```

active is stored as 0 or 1 in both engines, so compare with 0.

**EJ03 · Reference solution**

SQLite and PostgreSQL:

```sql
SELECT sku, name FROM products WHERE sku LIKE 'CAB-%' ORDER BY sku;
```

Expected result:

```text
sku | name
CAB-001 | USB-C cable 1 m
CAB-002 | USB-C cable 2 m
CAB-003 | HDMI cable 2 m
```

LIKE with a trailing % matches the prefix; the SKUs are upper case, so case sensitivity does not matter here.

**EJ04 · Reference solution**

SQLite and PostgreSQL:

```sql
SELECT order_id, ordered_on FROM orders WHERE ordered_on BETWEEN '2026-01-10' AND '2026-01-20' ORDER BY ordered_on;
```

Expected result:

```text
order_id | ordered_on
3 | 2026-01-12
4 | 2026-01-15
5 | 2026-01-20
```

BETWEEN includes both ends. ISO dates compare correctly as text in SQLite and as DATE in PostgreSQL.

**EJ05 · Reference solution**

SQLite and PostgreSQL:

```sql
SELECT status, count(*) AS order_count FROM orders GROUP BY status ORDER BY status;
```

Expected result:

```text
status | order_count
cancelled | 1
pending | 2
shipped | 3
```

Group by status and count rows in each group.

**EJ06 · Reference solution**

SQLite and PostgreSQL:

```sql
SELECT min(unit_price_cents) AS min_price, max(unit_price_cents) AS max_price FROM products WHERE active = 1;
```

Expected result:

```text
min_price | max_price
450 | 3490
```

Filter first with WHERE, then aggregate the remaining rows into one.

**EJ07 · Reference solution**

SQLite and PostgreSQL:

```sql
SELECT p.name AS product, c.name AS category FROM products AS p JOIN categories AS c ON c.category_id = p.category_id ORDER BY p.product_id;
```

Expected result:

```text
product | category
USB-C cable 1 m | Cables
USB-C cable 2 m | Cables
HDMI cable 2 m | Cables
Screwdriver set | Hand Tools
Tape measure 5 m | Hand Tools
Utility knife | Hand Tools
Sticky notes pack | Office Supplies
Ballpoint pens (10) | Office Supplies
A4 paper ream | Office Supplies
Plastic bin 20 L | Storage
Shelf divider | Storage
Label holder (5) | Storage
```

Join on the foreign key and alias both name columns so they do not collide.

**EJ08 · Reference solution**

SQLite and PostgreSQL:

```sql
SELECT s.name AS supplier, count(*) AS product_count FROM suppliers AS s JOIN products AS p ON p.supplier_id = s.supplier_id GROUP BY s.supplier_id, s.name ORDER BY s.name;
```

Expected result:

```text
supplier | product_count
Atlas Parts Co. | 4
Blue Harbor Supply | 4
Cedar Line Goods | 4
```

Every supplier has products, so an inner join is enough; group by the key and the name.

**EJ09 · Reference solution**

SQLite and PostgreSQL:

```sql
SELECT c.name, count(o.order_id) AS order_count FROM customers AS c LEFT JOIN orders AS o ON o.customer_id = c.customer_id GROUP BY c.customer_id, c.name ORDER BY c.customer_id;
```

Expected result:

```text
name | order_count
Ana Example | 2
Bruno Sample | 2
Carla Demo | 1
Diego Test | 1
Elena Mock | 0
```

LEFT JOIN keeps Elena Mock, and count(o.order_id) ignores the NULL so she gets 0; count(*) would give 1.

**EJ10 · Reference solution**

SQLite and PostgreSQL:

```sql
SELECT order_id, sum(quantity * unit_price_cents) AS total_cents FROM order_items GROUP BY order_id ORDER BY order_id;
```

Expected result:

```text
order_id | total_cents
1 | 4830
2 | 8470
3 | 3310
4 | 7960
5 | 6860
6 | 5430
```

Use the price stored on the order line, which is the price at the time of sale.

**EJ11 · Reference solution**

SQLite and PostgreSQL:

```sql
SELECT customer_id, count(*) AS order_count FROM orders GROUP BY customer_id HAVING count(*) > 1 ORDER BY customer_id;
```

Expected result:

```text
customer_id | order_count
1 | 2
2 | 2
```

HAVING filters groups after aggregation; WHERE cannot use count(*).

**EJ12 · Reference solution**

SQLite and PostgreSQL:

```sql
SELECT sku, CASE WHEN unit_price_cents < 1000 THEN 'low' WHEN unit_price_cents < 2500 THEN 'mid' ELSE 'high' END AS band FROM products ORDER BY sku;
```

Expected result:

```text
sku | band
CAB-001 | mid
CAB-002 | mid
CAB-003 | mid
OFF-001 | low
OFF-002 | low
OFF-003 | mid
STO-001 | mid
STO-002 | low
STO-003 | low
TOL-001 | high
TOL-002 | mid
TOL-003 | low
```

CASE returns the first matching branch, so the conditions only need the upper bounds.

**EM01 · Reference solution**

SQLite and PostgreSQL:

```sql
SELECT p.product_id, p.name FROM products AS p WHERE NOT EXISTS (SELECT 1 FROM order_items AS oi WHERE oi.product_id = p.product_id);
```

Expected result:

```text
product_id | name
6 | Utility knife
```

NOT EXISTS is an anti-join that stays correct even if the subquery could return NULLs, unlike NOT IN.

**EM02 · Reference solution**

SQLite and PostgreSQL:

```sql
SELECT c.name, coalesce(sum(CASE WHEN o.status = 'shipped' THEN oi.quantity * oi.unit_price_cents END), 0) AS revenue_cents FROM categories AS c LEFT JOIN products AS p ON p.category_id = c.category_id LEFT JOIN order_items AS oi ON oi.product_id = p.product_id LEFT JOIN orders AS o ON o.order_id = oi.order_id GROUP BY c.category_id, c.name ORDER BY c.name;
```

Expected result:

```text
name | revenue_cents
Cables | 4770
Hand Tools | 5790
Office Supplies | 9600
Storage | 0
```

Putting the status test in WHERE would drop Storage; conditional aggregation keeps every category, and coalesce turns the empty sum into 0.

**EM03 · Reference solution**

SQLite and PostgreSQL:

```sql
SELECT w.code, p.sku, sum(m.quantity) AS on_hand FROM stock_movements AS m JOIN warehouses AS w ON w.warehouse_id = m.warehouse_id JOIN products AS p ON p.product_id = m.product_id GROUP BY w.code, p.sku HAVING sum(m.quantity) > 0 ORDER BY w.code, p.sku;
```

Expected result:

```text
code | sku | on_hand
WH-N | CAB-001 | 48
WH-N | CAB-002 | 30
WH-N | OFF-001 | 95
WH-N | OFF-003 | 38
WH-N | STO-003 | 45
WH-N | TOL-001 | 14
WH-S | CAB-003 | 19
WH-S | OFF-002 | 57
WH-S | STO-001 | 11
WH-S | STO-002 | 30
WH-S | TOL-002 | 23
WH-S | TOL-003 | 8
```

Sales are stored as negative movements, so the plain sum is the balance; HAVING keeps only positive balances.

**EM04 · Reference solution**

SQLite and PostgreSQL:

```sql
SELECT category_id, sku, unit_price_cents FROM (SELECT category_id, sku, unit_price_cents, row_number() OVER (PARTITION BY category_id ORDER BY unit_price_cents DESC, sku) AS rn FROM products) AS ranked WHERE rn = 1 ORDER BY category_id;
```

Expected result:

```text
category_id | sku | unit_price_cents
1 | CAB-003 | 2190
2 | TOL-001 | 3490
3 | OFF-003 | 2490
4 | STO-001 | 1990
```

row_number in a derived table picks one row per group; the sku tie-breaker keeps the result deterministic.

**EM05 · Reference solution**

SQLite and PostgreSQL:

```sql
SELECT o.ordered_on, sum(oi.quantity * oi.unit_price_cents) AS total_cents, sum(sum(oi.quantity * oi.unit_price_cents)) OVER (ORDER BY o.ordered_on) AS running_cents FROM orders AS o JOIN order_items AS oi ON oi.order_id = o.order_id WHERE o.status = 'shipped' GROUP BY o.order_id, o.ordered_on ORDER BY o.ordered_on;
```

Expected result:

```text
ordered_on | total_cents | running_cents
2026-01-05 | 4830 | 4830
2026-01-07 | 8470 | 13300
2026-01-20 | 6860 | 20160
```

A window over an aggregate runs after GROUP BY, so sum(sum(...)) OVER accumulates the per-order totals.

**EM06 · Reference solution**

SQLite and PostgreSQL:

```sql
SELECT customer_id, order_id, lag(order_id) OVER (PARTITION BY customer_id ORDER BY ordered_on) AS previous_order_id FROM orders WHERE customer_id IN (1, 2) ORDER BY customer_id, ordered_on;
```

Expected result:

```text
customer_id | order_id | previous_order_id
1 | 1 | NULL
1 | 3 | 1
2 | 2 | NULL
2 | 6 | 2
```

lag reads the previous row inside each partition and returns NULL when there is none.

**EM07 · Reference solution**

SQLite and PostgreSQL:

```sql
WITH spend AS (SELECT o.customer_id, sum(oi.quantity * oi.unit_price_cents) AS spend_cents FROM orders AS o JOIN order_items AS oi ON oi.order_id = o.order_id WHERE o.status <> 'cancelled' GROUP BY o.customer_id) SELECT customer_id, spend_cents FROM spend WHERE spend_cents > (SELECT avg(spend_cents) FROM spend) ORDER BY customer_id;
```

Expected result:

```text
customer_id | spend_cents
2 | 13900
```

The CTE is referenced twice: once for the rows and once inside the scalar subquery for the average.

**EM08 · Reference solution**

SQLite and PostgreSQL:

```sql
SELECT DISTINCT a.product_id AS first_id, b.product_id AS second_id FROM order_items AS a JOIN order_items AS b ON b.order_id = a.order_id AND a.product_id < b.product_id ORDER BY first_id, second_id;
```

Expected result:

```text
first_id | second_id
1 | 7
1 | 11
2 | 12
3 | 5
3 | 8
4 | 9
5 | 8
```

A self-join on order_id pairs the lines; the < condition removes self-pairs and mirrored duplicates.

**EM09 · Reference solution**

SQLite and PostgreSQL:

```sql
SELECT sum(CASE WHEN status = 'shipped' THEN 1 ELSE 0 END) AS shipped, sum(CASE WHEN status = 'pending' THEN 1 ELSE 0 END) AS pending, sum(CASE WHEN status = 'cancelled' THEN 1 ELSE 0 END) AS cancelled FROM orders;
```

Expected result:

```text
shipped | pending | cancelled
3 | 2 | 1
```

Conditional aggregation pivots without engine-specific syntax. PostgreSQL also offers count(*) FILTER (WHERE ...), and SQLite supports FILTER since 3.30.

**EM10 · Reference solution**

SQLite and PostgreSQL:

```sql
SELECT product_id FROM stock_movements WHERE reason = 'receipt' INTERSECT SELECT product_id FROM stock_movements WHERE reason = 'sale' ORDER BY product_id;
```

Expected result:

```text
product_id
1
3
4
5
7
8
9
```

INTERSECT returns distinct rows present in both inputs; ORDER BY applies to the whole compound query.

**EM11 · Reference solution**

SQLite:

```sql
SELECT category_id, group_concat(sku, ', ') AS skus FROM (SELECT category_id, sku FROM products ORDER BY category_id, sku) AS s GROUP BY category_id ORDER BY category_id;
```

PostgreSQL:

```sql
SELECT category_id, string_agg(sku, ', ' ORDER BY sku) AS skus FROM products GROUP BY category_id ORDER BY category_id;
```

Expected result:

```text
category_id | skus
1 | CAB-001, CAB-002, CAB-003
2 | TOL-001, TOL-002, TOL-003
3 | OFF-001, OFF-002, OFF-003
4 | STO-001, STO-002, STO-003
```

The function differs: SQLite has group_concat and PostgreSQL has string_agg with ORDER BY inside the call. On SQLite before 3.44, feeding group_concat from an ordered subquery follows that order in practice but is not guaranteed; SQLite 3.44+ accepts group_concat(sku, ', ' ORDER BY sku), which is.

**EM12 · Reference solution**

SQLite and PostgreSQL:

```sql
INSERT INTO categories (category_id, name) VALUES (4, 'Storage Boxes') ON CONFLICT (category_id) DO UPDATE SET name = excluded.name RETURNING category_id, name;
```

Expected result:

```text
category_id | name
4 | Storage Boxes
```

ON CONFLICT ... DO UPDATE with excluded is shared by both engines; RETURNING shows the final row.

**ES01 · Reference solution**

SQLite:

```sql
WITH RECURSIVE days(day) AS (SELECT '2026-01-05' UNION ALL SELECT date(day, '+1 day') FROM days WHERE day < '2026-01-12') SELECT d.day, count(o.order_id) AS order_count FROM days AS d LEFT JOIN orders AS o ON o.ordered_on = d.day GROUP BY d.day ORDER BY d.day;
```

PostgreSQL:

```sql
WITH RECURSIVE days(day) AS (SELECT DATE '2026-01-05' UNION ALL SELECT day + 1 FROM days WHERE day < DATE '2026-01-12') SELECT d.day, count(o.order_id) AS order_count FROM days AS d LEFT JOIN orders AS o ON o.ordered_on = d.day GROUP BY d.day ORDER BY d.day;
```

Expected result:

```text
day | order_count
2026-01-05 | 1
2026-01-06 | 0
2026-01-07 | 1
2026-01-08 | 0
2026-01-09 | 0
2026-01-10 | 0
2026-01-11 | 0
2026-01-12 | 1
```

A recursive CTE builds the calendar and a LEFT JOIN fills the gaps with 0. Date arithmetic differs: SQLite uses date(day, '+1 day'), PostgreSQL adds an integer to a DATE.

**ES02 · Reference solution**

SQLite and PostgreSQL:

```sql
WITH sold AS (SELECT oi.product_id, sum(oi.quantity) AS units FROM order_items AS oi JOIN orders AS o ON o.order_id = oi.order_id WHERE o.status = 'shipped' GROUP BY oi.product_id), moved AS (SELECT product_id, -sum(quantity) AS units FROM stock_movements WHERE reason = 'sale' GROUP BY product_id) SELECT s.product_id, s.units AS sold_units, coalesce(m.units, 0) AS moved_units FROM sold AS s LEFT JOIN moved AS m ON m.product_id = s.product_id WHERE s.units <> coalesce(m.units, 0) ORDER BY s.product_id;
```

Expected result:

```text
product_id | sold_units | moved_units
(no rows)
```

Aggregate each side before joining, so neither sum multiplies the other. The dataset is consistent, so the expected result is empty: an empty reconciliation is the success case.

**ES03 · Reference solution**

SQLite and PostgreSQL:

```sql
SELECT c.name, sum(oi.quantity * oi.unit_price_cents) AS revenue_cents, round(100.0 * sum(oi.quantity * oi.unit_price_cents) / sum(sum(oi.quantity * oi.unit_price_cents)) OVER (), 1) AS share_pct FROM order_items AS oi JOIN orders AS o ON o.order_id = oi.order_id JOIN products AS p ON p.product_id = oi.product_id JOIN categories AS c ON c.category_id = p.category_id WHERE o.status <> 'cancelled' GROUP BY c.category_id, c.name ORDER BY revenue_cents DESC;
```

Expected result:

```text
name | revenue_cents | share_pct
Office Supplies | 9600 | 33.2
Cables | 7750 | 26.8
Hand Tools | 5790 | 20.0
Storage | 5760 | 19.9
```

An empty OVER () window gives the grand total next to each group. Multiply by 100.0 to avoid integer division; round(numeric, 1) works on both engines.

**ES04 · Reference solution**

SQLite and PostgreSQL:

```sql
SELECT product_id, unit_price_cents FROM products WHERE unit_price_cents < 2190 OR (unit_price_cents = 2190 AND product_id > 3) ORDER BY unit_price_cents DESC, product_id LIMIT 3;
```

Expected result:

```text
product_id | unit_price_cents
10 | 1990
2 | 1690
1 | 1290
```

With mixed sort directions a row-value comparison does not apply, so spell out the condition: lower price, or the same price with a higher ID.

**ES05 · Reference solution**

SQLite and PostgreSQL:

```sql
SELECT o.customer_id FROM orders AS o JOIN order_items AS oi ON oi.order_id = o.order_id JOIN products AS p ON p.product_id = oi.product_id WHERE p.category_id = 1 GROUP BY o.customer_id HAVING count(DISTINCT oi.product_id) >= 2 ORDER BY o.customer_id;
```

Expected result:

```text
customer_id
1
```

count(DISTINCT ...) in HAVING counts different products across orders, so buying the same cable twice does not count twice.

**ES06 · Reference solution**

SQLite and PostgreSQL:

```sql
SELECT movement_id, quantity, sum(quantity) OVER (ORDER BY moved_on, movement_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS balance FROM stock_movements WHERE product_id = 1 ORDER BY moved_on, movement_id;
```

Expected result:

```text
movement_id | quantity | balance
1 | 50 | 50
12 | -2 | 48
```

A ROWS frame with a unique ordering makes each balance depend on exactly the earlier rows, even when two movements share a date.

## Navigation

[Guide](../README.md) · [Previous: Senior quizzes](../quizzes/senior/README.md) · [Next: Technical interview questions](../interviews/questions/README.md)
