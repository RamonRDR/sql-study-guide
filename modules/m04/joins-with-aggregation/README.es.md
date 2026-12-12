# Joins con agregación

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Agregar a través de joins sin doble conteo

## Prerrequisitos

[LEFT JOIN y coincidencias ausentes](../left-join/README.es.md) y [GROUP BY](../../m03/group-by/README.es.md).

## Conceptos

Unir primero y agregar después es habitual: los ingresos por categoría necesitan las líneas de pedido unidas a orders, para dejar fuera los pedidos cancelados, y a products y categories. Aparecen dos trampas. Con un LEFT JOIN, COUNT(*) cuenta la fila extendida con NULL como 1; cuenta una clave de la derecha, que da 0 en las filas sin coincidencia. Y unir una fila a varias listas independientes las multiplica: un producto con dos líneas de pedido y dos movimientos de stock se convierte en cuatro filas unidas, así que cada suma se duplica.

Evita el doble conteo agregando cada lista antes de unirla, con una subconsulta en FROM, que la lección de tablas derivadas trata a fondo, o contando claves distintas cuando solo se necesita un recuento. Compara siempre un total obtenido con join con el mismo total calculado sobre una sola tabla.

## Ejemplos

Pedidos por cliente incluidos los que no tienen pedidos, ingresos por categoría, una suma duplicada y su corrección, y gasto por cliente:

```sql
SELECT c.customer_id, COUNT(o.order_id) AS orders, COUNT(*) AS joined_rows FROM customers AS c LEFT JOIN orders AS o ON o.customer_id = c.customer_id GROUP BY c.customer_id ORDER BY c.customer_id;
SELECT c.name AS category, SUM(oi.quantity * oi.unit_price_cents) AS revenue_cents FROM order_items AS oi JOIN orders AS o ON o.order_id = oi.order_id JOIN products AS p ON p.product_id = oi.product_id JOIN categories AS c ON c.category_id = p.category_id WHERE o.status <> 'cancelled' GROUP BY c.name ORDER BY revenue_cents DESC;
SELECT p.sku, SUM(oi.quantity) AS units_ordered, COUNT(*) AS joined_rows FROM products AS p JOIN order_items AS oi ON oi.product_id = p.product_id JOIN stock_movements AS m ON m.product_id = p.product_id WHERE p.product_id = 1 GROUP BY p.sku;
SELECT p.sku, s.units_ordered FROM products AS p JOIN (SELECT product_id, SUM(quantity) AS units_ordered FROM order_items GROUP BY product_id) AS s ON s.product_id = p.product_id WHERE p.product_id = 1;
SELECT o.customer_id, COUNT(DISTINCT o.order_id) AS orders, SUM(oi.quantity * oi.unit_price_cents) AS spent_cents FROM orders AS o JOIN order_items AS oi ON oi.order_id = o.order_id WHERE o.status <> 'cancelled' GROUP BY o.customer_id ORDER BY o.customer_id;
```

## Resultados esperados

Los clientes 1 a 5 tienen 2, 2, 1, 1 y 0 pedidos, mientras que COUNT(*) informa 1 fila unida para el cliente 5. Sin el pedido cancelado, los ingresos son 9600 céntimos en Office Supplies, 7750 en Cables, 5790 en Hand Tools y 5760 en Storage. Unir CAB-001 a ambas listas devuelve 4 filas unidas y 6 unidades, el doble de las 3 reales, que devuelve la consulta que agrega antes del join. Los clientes 1, 2 y 4 gastaron 8140, 13900 y 6860 céntimos en 2, 2 y 1 pedidos, sin el pedido cancelado.

## Errores comunes

Contar con COUNT(*) después de un LEFT JOIN. Unir varias tablas uno a muchos a la vez y sumar. Ocultar una suma duplicada con DISTINCT dentro de SUM, lo que también fusiona importes iguales que son realmente distintos.

## Seguridad

Estas consultas solo leen datos, pero los totales duplicados parecen plausibles. Concilia cada total obtenido con join con un total de una sola tabla antes de compartir un informe.

## Actividad guiada

Para cada producto, devuelve en dos columnas las unidades pedidas y el movimiento neto de stock sin doble conteo. Después comprueba un producto a mano en order_items y stock_movements.

## Resumen

Cuenta una clave de la derecha después de un LEFT JOIN, agrega cada lista uno a muchos antes de unirla y concilia los totales con join con totales de una sola tabla.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: UNION, INTERSECT y EXCEPT](../set-operations/README.es.md)
