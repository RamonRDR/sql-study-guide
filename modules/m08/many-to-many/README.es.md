# Relaciones muchos a muchos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Modelar relaciones muchos a muchos con tablas intermedias

## Prerrequisitos

[Diagramas ER y cardinalidad](../er-diagrams/README.es.md).

## Conceptos

En una relación muchos a muchos, cada fila de un lado se relaciona con muchas filas del otro, y viceversa. Un pedido contiene muchos productos, y un producto aparece en muchos pedidos. Una columna no puede guardarlo, y una lista en una columna rompe la primera forma normal. La respuesta relacional es una tabla de unión, también llamada asociativa o de enlace, con una clave foránea hacia cada lado y una fila por par.

Haz que el par sea la clave primaria, o declara UNIQUE, para que el mismo par no pueda guardarse dos veces. Una tabla de unión suele llevar atributos de la propia relación: order_items guarda la cantidad y el precio unitario en el momento del pedido, que no pertenecen solo al pedido ni solo al producto. Las consultas cruzan una relación muchos a muchos con dos joins.

## Ejemplos

Los pedidos que contienen CAB-001, a través de la tabla de unión order_items:

```sql
SELECT o.order_id, p.sku FROM orders AS o JOIN order_items AS oi ON oi.order_id = o.order_id JOIN products AS p ON p.product_id = oi.product_id WHERE p.sku = 'CAB-001' ORDER BY o.order_id;
```

Etiquetas de productos, como relación muchos a muchos:

```text
products (1) ---- (0..*) product_tags (0..*) ---- (1) tags
```

Crea y llena las tablas de etiquetas y después encuentra los productos voluminosos y cuenta las etiquetas por producto:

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

El mismo par dos veces:

```sql
INSERT INTO product_tags (product_id, tag_id) VALUES (10, 3);
```

## Resultados esperados

CAB-001 aparece en los pedidos 1 y 6. Los productos voluminosos son OFF-003 y STO-001. Los productos 1, 3 y 9 tienen una etiqueta cada uno y el producto 10 tiene dos. El par repetido falla con UNIQUE constraint failed: product_tags.product_id, product_tags.tag_id o duplicate key value violates unique constraint.

## Errores comunes

Guardar una lista de claves en una columna. Olvidar el par único, lo que deja que los duplicados cuenten dos veces en los informes. Poner atributos de la relación, como la cantidad, en una de las dos tablas de entidad. Hacer el join a través de la tabla de unión con solo una de las dos condiciones.

## Seguridad

Las tablas de etiquetas son temporales; la consulta de unión solo lee el dataset.

## Actividad guiada

Modela qué almacenes tienen qué productos, con un stock mínimo por par. Crea la tabla de unión temporal con clave primaria compuesta, añade tres filas y enumera los productos que hay en WH-N.

## Resumen

Una tabla de unión con una clave foránea por lado y un par único implementa una relación muchos a muchos y puede guardar atributos de esa relación.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Diagramas ER y cardinalidad](../er-diagrams/README.es.md) · [Siguiente: Primera forma normal](../first-normal-form/README.es.md)
