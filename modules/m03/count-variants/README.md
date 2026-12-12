# COUNT(*), COUNT(column) and COUNT(DISTINCT)

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Choose the COUNT form that answers the question asked

## Prerequisites

[Aggregate functions](../aggregate-functions/README.md).

## Concepts

COUNT has three forms that answer different questions. COUNT(*) counts rows. COUNT(column) counts the rows where the column is not NULL. COUNT(DISTINCT column) counts the different non-NULL values of the column.

Start from the question. How many movements happened is COUNT(*). How many products moved is COUNT(DISTINCT product_id), because one product can move many times. How many suppliers have a phone on file is COUNT(phone). This lesson reuses the temporary supplier_contacts table from the NULL filters lesson.

## Examples

Create the temporary table; if it still exists from the NULL filters lesson in the same connection, the DROP removes it first:

```sql
DROP TABLE IF EXISTS supplier_contacts;
CREATE TEMP TABLE supplier_contacts (supplier_id INTEGER PRIMARY KEY, phone TEXT, notes TEXT);
INSERT INTO supplier_contacts (supplier_id, phone, notes) VALUES (1, '555-0101', NULL), (2, NULL, 'Email only'), (3, NULL, NULL);
```

Rows versus distinct values, buyers among orders, order lines, and counting with NULL:

```sql
SELECT COUNT(*) AS movements, COUNT(DISTINCT product_id) AS products_moved, COUNT(DISTINCT warehouse_id) AS warehouses FROM stock_movements;
SELECT COUNT(DISTINCT customer_id) AS buyers FROM orders;
SELECT COUNT(*) AS lines, COUNT(DISTINCT product_id) AS products, COUNT(DISTINCT order_id) AS orders FROM order_items;
SELECT COUNT(*) AS contacts, COUNT(phone) AS with_phone, COUNT(DISTINCT notes) AS distinct_notes FROM supplier_contacts;
```

## Expected results

The movements query returns 20 movements, 12 products and 2 warehouses. The orders table has 4 different buyers: customer 5 never ordered. The order lines query returns 12 lines, 11 products and 6 orders, because product 1 appears in two orders. The contacts query returns 3 contacts, 1 with a phone and 1 distinct note: NULL values are not counted.

## Common errors

Using COUNT(*) when the question asks for distinct entities. Using COUNT(column) to count rows and losing the NULL rows. Expecting COUNT(DISTINCT column) to count NULL as a value.

## Safety

These queries only read data. The temporary table disappears when the connection closes and does not touch the dataset.

## Guided activity

Write one query that returns the number of orders, the number of customers who ordered and the number of different statuses in the orders table. For each column, write the question it answers.

## Summary

COUNT(*) counts rows, COUNT(column) counts non-NULL values and COUNT(DISTINCT column) counts different non-NULL values; choose the form from the question.

## Navigation

[Guide](../../../README.md) · [Previous: Filtering groups with HAVING](../having/README.md) · [Next: Conditional aggregation](../conditional-aggregation/README.md)
