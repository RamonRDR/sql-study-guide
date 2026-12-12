# Why joins exist

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Explain how keys connect tables and why data is split across them

## Prerequisites

[Foreign keys and relationships](../../m01/foreign-keys/README.md) and [SELECT and column lists](../../m02/select-columns/README.md).

## Concepts

A relational database stores each fact once, in the table where it belongs. An order line keeps only the product_id of the product it sells; the product's sku, name and price live in products. Splitting data this way avoids contradictions, such as two different names for the same product, but a question that needs facts from both tables must put them back together.

A join does exactly that: it combines rows of two tables whose key values match, usually a foreign key on one side and the primary key it refers to on the other. The ON clause states the matching condition. Table aliases, such as oi for order_items and p for products, keep the query short and make every column reference unambiguous.

## Examples

The keys of order 2, the products they refer to, and the join that reads both at once:

```sql
SELECT order_id, product_id, quantity FROM order_items WHERE order_id = 2 ORDER BY product_id;
SELECT product_id, sku, name FROM products WHERE product_id IN (4, 9) ORDER BY product_id;
SELECT oi.order_id, p.sku, p.name, oi.quantity FROM order_items AS oi JOIN products AS p ON p.product_id = oi.product_id WHERE oi.order_id = 2 ORDER BY p.sku;
```

## Expected results

Order 2 has two lines: product 4 with quantity 1 and product 9 with quantity 2. Product 4 is TOL-001, Screwdriver set, and product 9 is OFF-003, A4 paper ream. The join returns the same two lines with sku and name: OFF-003, A4 paper ream, 2 and TOL-001, Screwdriver set, 1.

## Common errors

Copying names into every table to avoid joins and then letting the copies disagree. Joining on columns that only look related, such as two columns both called id, instead of the declared foreign key. Leaving out the ON clause.

## Safety

Joins only read data. Declared foreign keys document which joins are meaningful; the dataset declares them for every relationship.

## Guided activity

List the lines of order 5 with product_id only, then look up each product by hand in products. Finally write the join that returns sku, name and quantity for order 5 and compare it with your manual lookup.

## Summary

Data is split across tables so each fact lives once; joins match key values to combine those facts again in a query.

## Navigation

[Guide](../../../README.md) · [Next: INNER JOIN](../inner-join/README.md)
