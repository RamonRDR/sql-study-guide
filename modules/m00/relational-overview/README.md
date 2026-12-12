# Relational databases at a glance

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Describe tables, rows, columns and relationships at an introductory level

## Prerequisites

[Databases and DBMSs](../what-is-a-database/README.md).

## Concepts

A relational database organizes data in tables. Each table describes one kind of thing, such as products. A row is one item, such as one product; a column is one attribute, such as its price, and every value in a column has the same type.

A primary key identifies each row uniquely. A foreign key in one table refers to the primary key of another table, which creates a relationship: every product belongs to one category, and one category has many products. The DBMS can enforce these rules so that invalid data is rejected.

## Examples

A sketch of two related tables from the inventory dataset you will load later:

```text
categories                 products
category_id | name         product_id | sku     | category_id
1           | Cables       1          | CAB-001 | 1
2           | Hand Tools   4          | TOL-001 | 2
```

The value 1 in products.category_id points to the Cables row in categories.

## Expected results

You can read the sketch as: product CAB-001 belongs to category Cables, and product TOL-001 belongs to Hand Tools. Nothing is executed in this lesson.

## Common errors

Repeating the category name in every product instead of referencing it by key, which invites inconsistent spellings. Assuming rows have a natural order: tables are sets of rows, and order only exists when a query asks for it.

## Safety

This lesson only reads a sketch. Later, the database itself enforces keys so that mistakes are rejected instead of silently stored.

## Guided activity

Draw a table named suppliers with three columns of your choice and two fictional rows. Mark its primary key, then describe how products could reference a supplier.

## Summary

Tables hold rows and columns; primary keys identify rows, and foreign keys relate tables to each other.

## Navigation

[Guide](../../../README.md) · [Previous: Databases and DBMSs](../what-is-a-database/README.md) · [Next: SQLite and PostgreSQL](../sqlite-and-postgresql/README.md)
