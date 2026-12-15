# Data Cleanup & Validation

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Find duplicates, missing values and orphan rows and fix them under constraints

## Prerequisites

[Semi-joins and anti-joins](../../modules/m04/semi-anti-joins/README.md) · [UPDATE](../../modules/m07/update/README.md).

## Scenario

A partner sent a customer and order export full of problems: the same email typed with different spaces and capitals, a customer without an email, and an order for a customer who does not exist. You will measure the problems, fix them in a staging area, keep a record of what was rejected, and load clean tables whose constraints stop the problems from coming back.

## Tasks

1. Run the starting script, which creates and loads import_customers and import_orders.
2. Find duplicate emails after trimming spaces and lowering case, customers without an email, and orders whose customer does not exist.
3. Normalize the emails, point every order to the first copy of its customer, and delete the other copies.
4. Record customers without an email and orders without a customer in import_rejects, then remove them from staging.
5. Create clean_customers and clean_orders with constraints that reject missing, duplicate or unnormalized emails and orders without a customer, and load them from staging.

## Expected results

Starting script:

```sql
DROP TABLE IF EXISTS clean_orders;
DROP TABLE IF EXISTS clean_customers;
DROP TABLE IF EXISTS import_rejects;
DROP TABLE IF EXISTS import_orders;
DROP TABLE IF EXISTS import_customers;
CREATE TABLE import_customers (raw_id INTEGER PRIMARY KEY, name TEXT, email TEXT);
CREATE TABLE import_orders (raw_order_id INTEGER PRIMARY KEY, raw_customer_id INTEGER, total_cents INTEGER);
INSERT INTO import_customers (raw_id, name, email) VALUES (1, 'Iris Sample', ' iris@example.com'), (2, 'Iris Sample', 'IRIS@example.com'), (3, 'Jonas Demo', 'jonas@example.com'), (4, 'Kai Test', NULL), (5, 'Lia Mock', 'lia@example.com '), (6, 'Lia Mock', 'lia@example.com');
INSERT INTO import_orders (raw_order_id, raw_customer_id, total_cents) VALUES (1, 1, 1500), (2, 3, 2300), (3, 9, 700), (4, 5, 1200), (5, 2, 800);
```

What the checks of task 2 find:

```sql
SELECT lower(trim(email)) AS normalized_email, COUNT(*) AS copies FROM import_customers WHERE email IS NOT NULL GROUP BY lower(trim(email)) HAVING COUNT(*) > 1 ORDER BY normalized_email;
SELECT raw_id, name FROM import_customers WHERE email IS NULL OR trim(email) = '' ORDER BY raw_id;
SELECT o.raw_order_id, o.raw_customer_id FROM import_orders AS o WHERE NOT EXISTS (SELECT 1 FROM import_customers AS c WHERE c.raw_id = o.raw_customer_id) ORDER BY o.raw_order_id;
```

```text
iris@example.com | 2
lia@example.com | 2

4 | Kai Test

3 | 9
```

After the cleanup:

```sql
SELECT customer_id, name, email FROM clean_customers ORDER BY customer_id;
SELECT order_id, customer_id, total_cents FROM clean_orders ORDER BY order_id;
SELECT source, raw_id, reason FROM import_rejects ORDER BY source, raw_id;
INSERT INTO clean_customers (customer_id, name, email) VALUES (7, 'Mo Draft', 'Mo@example.com');
INSERT INTO clean_customers (customer_id, name, email) VALUES (7, 'Mo Draft', '');
```

```text
1 | Iris Sample | iris@example.com
3 | Jonas Demo | jonas@example.com
5 | Lia Mock | lia@example.com

1 | 1 | 1500
2 | 3 | 2300
4 | 5 | 1200
5 | 1 | 800

customer | 4 | missing email
order | 3 | unknown customer
```

## Validation

The cleanup passes when the clean tables hold exactly the rows above, the rejects table explains every row that was left out, and the last two statements fail: Mo@example.com is not lowercase, and an empty email counts as missing. No order may be lost silently: order 5 belonged to the second copy of Iris and now points to customer 1.

## Reference solution

Try the tasks before reading this. Run it after the starting script:

```sql
CREATE TABLE import_rejects (source TEXT NOT NULL, raw_id INTEGER NOT NULL, reason TEXT NOT NULL);
UPDATE import_customers SET email = lower(trim(email)) WHERE email IS NOT NULL;
UPDATE import_orders SET raw_customer_id = (SELECT MIN(k.raw_id) FROM import_customers AS c JOIN import_customers AS k ON k.email = c.email WHERE c.raw_id = import_orders.raw_customer_id) WHERE raw_customer_id IN (SELECT raw_id FROM import_customers WHERE email IS NOT NULL);
DELETE FROM import_customers WHERE raw_id > (SELECT MIN(k.raw_id) FROM import_customers AS k WHERE k.email = import_customers.email);
INSERT INTO import_rejects (source, raw_id, reason) SELECT 'customer', raw_id, 'missing email' FROM import_customers WHERE email IS NULL OR email = '';
INSERT INTO import_rejects (source, raw_id, reason) SELECT 'order', o.raw_order_id, 'unknown customer' FROM import_orders AS o WHERE NOT EXISTS (SELECT 1 FROM import_customers AS c WHERE c.raw_id = o.raw_customer_id);
DELETE FROM import_orders WHERE raw_order_id IN (SELECT raw_id FROM import_rejects WHERE source = 'order');
DELETE FROM import_customers WHERE raw_id IN (SELECT raw_id FROM import_rejects WHERE source = 'customer');
CREATE TABLE clean_customers (customer_id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT NOT NULL UNIQUE CHECK (email <> '' AND email = lower(trim(email))));
CREATE TABLE clean_orders (order_id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL REFERENCES clean_customers (customer_id), total_cents INTEGER NOT NULL CHECK (total_cents >= 0));
INSERT INTO clean_customers (customer_id, name, email) SELECT raw_id, name, email FROM import_customers;
INSERT INTO clean_orders (order_id, customer_id, total_cents) SELECT raw_order_id, raw_customer_id, total_cents FROM import_orders;
```

## Rubric

- Detection, 25%: the three checks find every problem and nothing else.
- Correctness, 35%: the clean tables match exactly, and order 5 is remapped instead of deleted.
- Traceability, 20%: every rejected row is recorded with a reason.
- Prevention, 20%: the constraints of the clean tables reject the same problems on future loads.

## Safety

Work only in your disposable practice database. The project uses only its own staging and clean tables, dropped first, with fictional people and reserved example domains.

## Navigation

[Guide](../../README.md) · [Previous: Sales & Stock Reports](../sales-stock-reports/README.md) · [Next: Order Processing with Transactions](../order-processing-transactions/README.md)
