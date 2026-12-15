# ER diagrams and cardinality

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Draw ER diagrams with cardinality and optionality

## Prerequisites

[From requirements to entities](../requirements-to-entities/README.md).

## Concepts

An entity-relationship (ER) diagram draws entities as boxes and relationships as lines. Each end of a line states the cardinality, how many rows can be related, and the optionality, whether at least one is required. This guide writes both as a range: (1) means exactly one, (0..1) at most one, (0..*) any number including none, and (1..*) at least one. Crow's-foot and other notations show the same facts with symbols.

The diagram is a model of rules, and only some rules are enforced by the schema. A NOT NULL foreign key enforces the (1) side: each order has exactly one customer. Nothing in the schema forces an order to have at least one item; that (1..*) is a business rule that the application must keep. A one-to-one relationship is enforced by making the foreign key also the primary key, or UNIQUE, in the dependent table. Queries can test what the diagram claims about the current data.

## Examples

The dataset as an ER diagram:

```text
categories (1) ---- (0..*) products (0..*) ---- (1) suppliers
customers  (1) ---- (0..*) orders
orders     (1) ---- (1..*) order_items (0..*) ---- (1) products
products   (1) ---- (0..*) stock_movements (0..*) ---- (1) warehouses
```

Customers without orders, and the fewest and most products per category:

```sql
SELECT c.name FROM customers AS c WHERE NOT EXISTS (SELECT 1 FROM orders AS o WHERE o.customer_id = c.customer_id);
SELECT MIN(products) AS fewest, MAX(products) AS most FROM (SELECT category_id, COUNT(*) AS products FROM products GROUP BY category_id) AS per_category;
```

A one-to-one relationship enforced by the primary key, and a second row for the same account:

```sql
DROP TABLE IF EXISTS account_settings;
DROP TABLE IF EXISTS accounts;
CREATE TEMP TABLE accounts (account_id INTEGER PRIMARY KEY, login TEXT NOT NULL UNIQUE);
CREATE TEMP TABLE account_settings (account_id INTEGER PRIMARY KEY REFERENCES accounts (account_id), language TEXT NOT NULL);
INSERT INTO accounts (account_id, login) VALUES (1, 'ana'), (2, 'bruno');
INSERT INTO account_settings (account_id, language) VALUES (1, 'pt-BR');
SELECT a.login, s.language FROM accounts AS a LEFT JOIN account_settings AS s ON s.account_id = a.account_id ORDER BY a.account_id;
INSERT INTO account_settings (account_id, language) VALUES (1, 'es');
```

## Expected results

Elena Mock has no orders, which confirms the (0..*) end on orders. Every category has exactly 3 products, but the schema would allow 0. Account ana has pt-BR settings and bruno has none, so the dependent side is (0..1). A second settings row for account 1 fails with UNIQUE constraint failed: account_settings.account_id or duplicate key value violates unique constraint.

## Common errors

Drawing only the happy path and forgetting optionality. Confusing a diagram rule with a constraint the schema enforces. Modeling one-to-one with an ordinary foreign key and no UNIQUE. Leaving cardinality unstated on one end.

## Safety

These queries only read the dataset; the one-to-one example uses temporary tables.

## Guided activity

Draw the ER diagram of the purchasing model, with cardinality and optionality on both ends of each line. Mark which ends the schema enforces and which only the application can keep.

## Summary

ER diagrams show entities, relationships, cardinality and optionality; only part of the diagram is enforced by keys and constraints.

## Navigation

[Guide](../../../README.md) · [Previous: From requirements to entities](../requirements-to-entities/README.md) · [Next: Many-to-many relationships](../many-to-many/README.md)
