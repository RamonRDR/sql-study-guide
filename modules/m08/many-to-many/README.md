# Many-to-many relationships

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Model many-to-many relationships with junction tables

## Prerequisites

[ER diagrams and cardinality](../er-diagrams/README.md).

## Concepts

In a many-to-many relationship, each row on one side relates to many rows on the other, and the reverse. An order contains many products, and a product appears in many orders. A column cannot hold this, and a list in a column breaks the first normal form. The relational answer is a junction table, also called an associative or link table, with one foreign key to each side and one row per pair.

Make the pair the primary key, or declare it UNIQUE, so the same pair cannot be stored twice. A junction table often carries attributes of the relationship itself: order_items stores the quantity and the unit price at the time of the order, which belong neither to the order nor to the product alone. Queries cross a many-to-many relationship with two joins.

## Examples

The orders that contain CAB-001, through the order_items junction table:

```sql
SELECT o.order_id, p.sku FROM orders AS o JOIN order_items AS oi ON oi.order_id = o.order_id JOIN products AS p ON p.product_id = oi.product_id WHERE p.sku = 'CAB-001' ORDER BY o.order_id;
```

Tags for products, as a many-to-many relationship:

```text
products (1) ---- (0..*) product_tags (0..*) ---- (1) tags
```

Create and fill the tag tables, then find bulky products and count tags per product:

```sql
DROP TABLE IF EXISTS product_tags;
DROP TABLE IF EXISTS tags;
CREATE TEMP TABLE tags (tag_id INTEGER PRIMARY KEY, label TEXT NOT NULL UNIQUE);
CREATE TEMP TABLE product_tags (product_id INTEGER NOT NULL, tag_id INTEGER NOT NULL REFERENCES tags (tag_id), PRIMARY KEY (product_id, tag_id));
INSERT INTO tags (tag_id, label) VALUES (1, 'fragile'), (2, 'bulky'), (3, 'bestseller');
INSERT INTO product_tags (product_id, tag_id) VALUES (1, 3), (3, 1), (9, 2), (10, 2), (10, 3);
SELECT p.sku FROM products AS p JOIN product_tags AS pt ON pt.product_id = p.product_id JOIN tags AS t ON t.tag_id = pt.tag_id WHERE t.label = 'bulky' ORDER BY p.sku;
SELECT pt.product_id, COUNT(*) AS tag_count FROM product_tags AS pt GROUP BY pt.product_id ORDER BY pt.product_id;
```

The same pair twice:

```sql
INSERT INTO product_tags (product_id, tag_id) VALUES (10, 3);
```

## Expected results

CAB-001 appears in orders 1 and 6. The bulky products are OFF-003 and STO-001. Products 1, 3 and 9 have one tag each and product 10 has two. The repeated pair fails with UNIQUE constraint failed: product_tags.product_id, product_tags.tag_id or duplicate key value violates unique constraint.

## Common errors

Storing a list of keys in one column. Forgetting the unique pair, which lets duplicates double-count in reports. Putting relationship attributes, such as quantity, in one of the two entity tables. Joining through the junction table with only one of the two conditions.

## Safety

The tag tables are temporary; the junction query only reads the dataset.

## Guided activity

Model which warehouses stock which products, with a minimum stock level per pair. Create the temporary junction table with a composite primary key, add three rows, and list the products stocked in WH-N.

## Summary

A junction table with one foreign key per side and a unique pair implements a many-to-many relationship and can hold attributes of that relationship.

## Navigation

[Guide](../../../README.md) · [Previous: ER diagrams and cardinality](../er-diagrams/README.md) · [Next: First normal form](../first-normal-form/README.md)
