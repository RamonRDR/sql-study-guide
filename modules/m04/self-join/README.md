# Self joins

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Join a table to itself for hierarchies and comparisons

## Prerequisites

[INNER JOIN](../inner-join/README.md).

## Concepts

A self join joins a table to itself under two aliases, so each alias plays a role: child and parent, cheaper and pricier. It answers questions about relationships between rows of the same table.

Hierarchies store a parent key in each row that points to another row of the same table. The dataset has no hierarchy, so this lesson creates a temporary locations table in which aisles belong to hubs and hubs belong to the main site. One self join reaches the parent; each extra level needs another join, and the recursive CTE lesson walks any depth. A LEFT JOIN keeps the root, whose parent is NULL.

## Examples

Create the temporary table:

```sql
DROP TABLE IF EXISTS locations;
CREATE TEMP TABLE locations (location_id INTEGER PRIMARY KEY, name TEXT NOT NULL, parent_id INTEGER REFERENCES locations (location_id));
INSERT INTO locations (location_id, name, parent_id) VALUES (1, 'Main site', NULL), (2, 'North Hub', 1), (3, 'South Hub', 1), (4, 'Aisle N1', 2), (5, 'Aisle N2', 2), (6, 'Aisle S1', 3);
```

Each location with its parent, the root, two levels at once, and a comparison between products of the same category:

```sql
SELECT child.name AS location, parent.name AS parent FROM locations AS child JOIN locations AS parent ON parent.location_id = child.parent_id ORDER BY child.location_id;
SELECT child.name AS location, parent.name AS parent FROM locations AS child LEFT JOIN locations AS parent ON parent.location_id = child.parent_id WHERE child.parent_id IS NULL;
SELECT a.name AS aisle, h.name AS hub, s.name AS site FROM locations AS a JOIN locations AS h ON h.location_id = a.parent_id JOIN locations AS s ON s.location_id = h.parent_id ORDER BY a.location_id;
SELECT a.sku AS cheaper, b.sku AS pricier FROM products AS a JOIN products AS b ON b.category_id = a.category_id AND a.unit_price_cents < b.unit_price_cents WHERE a.category_id = 1 ORDER BY a.sku, b.sku;
```

## Expected results

The parent query returns North Hub and South Hub under Main site, Aisle N1 and Aisle N2 under North Hub, and Aisle S1 under South Hub. The root query returns Main site with parent NULL. The two-level query returns each aisle with its hub and Main site. The comparison returns CAB-001 with CAB-002, CAB-001 with CAB-003 and CAB-002 with CAB-003.

## Common errors

Using the same alias twice or no aliases at all. Using INNER JOIN and losing the root. Comparing with a not-equal condition and getting every pair twice, once in each order.

## Safety

Joins only read data. The temporary table disappears when the connection closes and does not touch the dataset.

## Guided activity

List the pairs of active products from the same supplier whose prices differ by less than 500 cents, each pair only once. Then list the locations that have no children, using a LEFT JOIN from parent to child.

## Summary

A self join uses two aliases of one table to relate its rows; it reaches one level of a hierarchy per join and compares rows within a table.

## Navigation

[Guide](../../../README.md) · [Previous: RIGHT and FULL OUTER JOIN](../right-full-join/README.md) · [Next: CROSS JOIN and accidental Cartesian products](../cross-join/README.md)
