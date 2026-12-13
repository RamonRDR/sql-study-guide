# Semi-joins y anti-joins

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Encontrar filas con o sin filas relacionadas usando EXISTS, NOT EXISTS y LEFT JOIN con IS NULL

## Prerrequisitos

[LEFT JOIN y coincidencias ausentes](../left-join/README.es.md).

## Conceptos

Un semi-join pregunta qué filas tienen al menos una fila relacionada; un anti-join pregunta cuáles no tienen ninguna. Ninguno necesita columnas de la otra tabla, así que un join normal es la herramienta equivocada: repite un cliente una vez por pedido.

EXISTS ejecuta una subconsulta por cada fila externa y es verdadero en cuanto existe una fila relacionada, así que cada cliente aparece una vez. NOT EXISTS es el anti-join. Un LEFT JOIN con IS NULL en una clave de la tabla derecha es otra forma de escribir un anti-join; pon toda condición sobre la tabla derecha en ON. Las subconsultas en general se tratan en el próximo módulo; aquí solo prueban existencia, y SELECT 1 es una convención porque los valores seleccionados no importan.

## Ejemplos

Clientes con un pedido enviado, los duplicados de un join normal, clientes sin pedidos y dos formas de encontrar productos sin ventas:

```sql
SELECT c.name FROM customers AS c WHERE EXISTS (SELECT 1 FROM orders AS o WHERE o.customer_id = c.customer_id AND o.status = 'shipped') ORDER BY c.name;
SELECT c.name FROM customers AS c JOIN orders AS o ON o.customer_id = c.customer_id ORDER BY c.name;
SELECT c.name FROM customers AS c WHERE NOT EXISTS (SELECT 1 FROM orders AS o WHERE o.customer_id = c.customer_id);
SELECT p.sku FROM products AS p LEFT JOIN stock_movements AS m ON m.product_id = p.product_id AND m.reason = 'sale' WHERE m.movement_id IS NULL ORDER BY p.sku;
SELECT p.sku FROM products AS p WHERE NOT EXISTS (SELECT 1 FROM stock_movements AS m WHERE m.product_id = p.product_id AND m.reason = 'sale') ORDER BY p.sku;
```

## Resultados esperados

EXISTS devuelve Ana Example, Bruno Sample y Diego Test una vez cada uno. El join normal devuelve seis nombres, con Ana Example y Bruno Sample dos veces. NOT EXISTS devuelve Elena Mock. Los dos anti-joins devuelven CAB-002, STO-001, STO-002, STO-003 y TOL-003, los productos sin movimiento de venta.

## Errores comunes

Usar un join para una pregunta de sí o no y obtener duplicados. Corregir esos duplicados con DISTINCT en lugar de EXISTS. En la forma con LEFT JOIN, poner la condición de reason en WHERE, lo que la convierte otra vez en un inner join y no devuelve ninguna fila.

## Seguridad

Estas consultas solo leen datos. NOT IN se comporta de otra manera cuando la subconsulta devuelve NULL; la lección de subconsultas con IN y EXISTS trata esa trampa.

## Actividad guiada

Encuentra con EXISTS las categorías que tienen al menos un producto inactivo. Después encuentra los almacenes sin ningún movimiento de ajuste, una vez con NOT EXISTS y otra con LEFT JOIN e IS NULL.

## Resumen

EXISTS encuentra filas con una fila relacionada y NOT EXISTS filas sin ninguna, cada fila una vez; LEFT JOIN con IS NULL en una clave es un anti-join equivalente.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: CROSS JOIN y productos cartesianos accidentales](../cross-join/README.es.md) · [Siguiente: UNION, INTERSECT y EXCEPT](../set-operations/README.es.md)
