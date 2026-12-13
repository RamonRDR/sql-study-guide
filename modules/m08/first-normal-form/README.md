# First normal form

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Detect repeating groups and non-atomic values

## Prerequisites

[ER diagrams and cardinality](../er-diagrams/README.md).

## Concepts

Normal forms are rules that remove redundancy and the anomalies it causes. The first normal form (1NF) requires that each column hold a single value of its domain, and that a table have no repeating groups, such as item1, item2 and item3 columns or a comma-separated list in one column.

Lists in a column look convenient but defeat the database. Searching needs pattern matching, which finds false matches; counting, joining and constraining the elements needs string tricks; and no foreign key can check them. The 1NF fix moves each element to its own row in a separate table, keyed by the parent and the element. Atomicity depends on use: a full address can be one value if nobody queries its parts.

## Examples

A legacy table with a list of SKUs per order, searched with LIKE:

```sql
DROP TABLE IF EXISTS legacy_orders;
CREATE TEMP TABLE legacy_orders (order_ref TEXT PRIMARY KEY, customer TEXT NOT NULL, skus TEXT NOT NULL);
INSERT INTO legacy_orders (order_ref, customer, skus) VALUES ('A-1', 'Ana Example', 'CAB-001,OFF-002'), ('A-2', 'Bruno Sample', 'CAB-0015,STO-001'), ('A-3', 'Carla Demo', 'TOL-001');
SELECT order_ref FROM legacy_orders WHERE skus LIKE '%CAB-001%' ORDER BY order_ref;
```

The same data with one row per order line:

```sql
DROP TABLE IF EXISTS legacy_order_lines;
CREATE TEMP TABLE legacy_order_lines (order_ref TEXT NOT NULL, sku TEXT NOT NULL, PRIMARY KEY (order_ref, sku));
INSERT INTO legacy_order_lines (order_ref, sku) VALUES ('A-1', 'CAB-001'), ('A-1', 'OFF-002'), ('A-2', 'CAB-0015'), ('A-2', 'STO-001'), ('A-3', 'TOL-001');
SELECT order_ref FROM legacy_order_lines WHERE sku = 'CAB-001' ORDER BY order_ref;
SELECT order_ref, COUNT(*) AS lines FROM legacy_order_lines GROUP BY order_ref ORDER BY order_ref;
```

## Expected results

LIKE returns A-1 and A-2, because the pattern also matches CAB-0015 inside A-2's list. The atomic table returns only A-1 for CAB-001 and counts 2, 2 and 1 lines per order with a plain GROUP BY.

## Common errors

Storing comma-separated values and splitting them in every query. Adding numbered columns for repeating values. Treating a value as non-atomic just because it has parts nobody uses. Forgetting the primary key of the new child table.

## Safety

Both tables are temporary; nothing in the dataset changes.

## Guided activity

A supplier table stores phone numbers as phone1 and phone2. Design a 1NF alternative, create it as temporary tables, and write the query that lists suppliers with no phone number.

## Summary

1NF stores one value per column and moves repeating groups and lists into rows of a separate table.

## Navigation

[Guide](../../../README.md) · [Previous: Many-to-many relationships](../many-to-many/README.md) · [Next: Second and third normal forms](../second-third-normal-forms/README.md)
