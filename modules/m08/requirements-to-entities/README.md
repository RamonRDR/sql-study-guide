# From requirements to entities

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Identify entities, attributes and relationships from requirements

## Prerequisites

[Declaring primary and foreign keys](../../m06/key-constraints/README.md).

## Concepts

Data modeling starts from requirements written in plain language. Nouns that the business tracks over time, such as customer, order or supplier, become candidate entities, and each entity becomes a table. Facts about an entity, such as a customer's email, become attributes, and each attribute becomes a column. Verbs that connect entities, such as a customer places orders, become relationships, implemented with foreign keys.

For every relationship, ask two questions in both directions: how many, and is it required? Each order belongs to exactly one customer; a customer may place many orders, or none. Check those answers with the people who own the requirement, and check them against existing data, because data often reveals rules nobody wrote down.

This lesson models a new requirement: purchasing. The business orders products from suppliers; each purchase order has one supplier, a date, a status and one or more lines, and each line names a product and a positive quantity. The model is built in temporary tables, so the dataset stays unchanged. In a permanent schema, supplier_id and product_id would reference the dataset tables; temporary tables in SQLite can only reference other temporary tables, so those two keys are not declared here.

## Examples

Test two assumptions about the existing model against the data:

```sql
SELECT COUNT(*) AS orders_without_customer FROM orders WHERE customer_id IS NULL;
SELECT customer_id, COUNT(*) AS orders FROM orders GROUP BY customer_id HAVING COUNT(*) > 1 ORDER BY customer_id;
```

The purchasing requirement as entities and relationships:

```text
suppliers       (1) ---- (0..*) purchase_orders
purchase_orders (1) ---- (1..*) purchase_lines (0..*) ---- (1) products
```

The model as tables, with one purchase order and two lines:

```sql
DROP TABLE IF EXISTS purchase_lines;
DROP TABLE IF EXISTS purchase_orders;
CREATE TEMP TABLE purchase_orders (purchase_id INTEGER PRIMARY KEY, supplier_id INTEGER NOT NULL, ordered_on DATE NOT NULL, status TEXT NOT NULL DEFAULT 'open' CHECK (status IN ('open', 'received')));
CREATE TEMP TABLE purchase_lines (purchase_id INTEGER NOT NULL REFERENCES purchase_orders (purchase_id), line_no INTEGER NOT NULL, product_id INTEGER NOT NULL, quantity INTEGER NOT NULL CHECK (quantity > 0), PRIMARY KEY (purchase_id, line_no));
INSERT INTO purchase_orders (purchase_id, supplier_id, ordered_on) VALUES (1, 2, '2026-02-03');
INSERT INTO purchase_lines (purchase_id, line_no, product_id, quantity) VALUES (1, 1, 1, 30), (1, 2, 12, 50);
SELECT po.purchase_id, po.status, pl.line_no, pl.product_id, pl.quantity FROM purchase_orders AS po JOIN purchase_lines AS pl ON pl.purchase_id = po.purchase_id ORDER BY pl.line_no;
```

A line for a purchase order that does not exist:

```sql
INSERT INTO purchase_lines (purchase_id, line_no, product_id, quantity) VALUES (2, 1, 5, 10);
```

## Expected results

No order lacks a customer, and customers 1 and 2 have two orders each, so a customer can have many orders. The purchase model returns purchase 1, status open from the default, with lines for product 1 (30 units) and product 12 (50 units). The orphan line fails with FOREIGN KEY constraint failed or violates foreign key constraint.

## Common errors

Turning every noun into a table, including values such as a status that fit in a column with a CHECK. Storing a relationship as text instead of a key. Skipping the question of whether a relationship is required. Trusting requirements without checking real data.

## Safety

Model in temporary tables or a disposable database. The queries on the dataset only read it.

## Guided activity

Extend the purchasing model with receipts: a purchase line can be received in several deliveries, each with a date and a quantity. Write the requirement sentences, list entities, attributes and relationships, and create the temporary table.

## Summary

Requirements give entities, attributes and relationships; ask how many and whether each relationship is required, and check the answers against data.

## Navigation

[Guide](../../../README.md) · [Next: ER diagrams and cardinality](../er-diagrams/README.md)
