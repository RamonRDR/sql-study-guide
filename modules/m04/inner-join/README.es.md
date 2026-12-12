# INNER JOIN

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Combinar filas coincidentes de dos o más tablas

## Prerrequisitos

[Por qué existen los joins](../why-joins/README.es.md).

## Conceptos

INNER JOIN, o simplemente JOIN, devuelve una fila por cada par de filas que cumple la condición del ON. Las filas sin coincidencia en el otro lado no aparecen. Más tablas se unen de una en una: cada nuevo JOIN añade una tabla y su propia condición ON.

Cuando dos tablas tienen una columna con el mismo nombre, como name en products y categories, una referencia sin calificar es ambigua y ambos motores la rechazan. Califica cada columna con el alias de su tabla en cuanto la consulta tenga más de una tabla.

## Ejemplos

Pedidos con sus clientes, productos con sus categorías, cuatro tablas en una consulta, un recuento que muestra cómo desaparece el cliente sin coincidencia y una columna ambigua:

```sql
SELECT o.order_id, c.name AS customer, o.status FROM orders AS o INNER JOIN customers AS c ON c.customer_id = o.customer_id ORDER BY o.order_id;
SELECT p.sku, c.name AS category FROM products AS p JOIN categories AS c ON c.category_id = p.category_id WHERE p.supplier_id = 2 ORDER BY p.sku;
SELECT o.order_id, c.name AS customer, p.sku, oi.quantity FROM orders AS o JOIN customers AS c ON c.customer_id = o.customer_id JOIN order_items AS oi ON oi.order_id = o.order_id JOIN products AS p ON p.product_id = oi.product_id WHERE o.order_id = 5 ORDER BY p.sku;
SELECT COUNT(DISTINCT c.customer_id) AS customers_with_orders FROM customers AS c JOIN orders AS o ON o.customer_id = c.customer_id;
SELECT name FROM products JOIN categories ON categories.category_id = products.category_id;
```

## Resultados esperados

La primera consulta devuelve los pedidos 1 a 6 con Ana Example, Bruno Sample, Ana Example, Carla Demo, Diego Test y Bruno Sample. El proveedor 2 vende CAB-001 y CAB-002 en Cables, OFF-001 en Office Supplies y STO-003 en Storage. El pedido 5 es de Diego Test y contiene CAB-003 (1), OFF-002 (3) y TOL-002 (2). Solo 4 de los 5 clientes aparecen en el join, porque el cliente 5 no tiene pedidos. La última consulta falla: SQLite informa ambiguous column name: name y PostgreSQL informa column reference name is ambiguous.

## Errores comunes

Olvidar que INNER JOIN descarta las filas sin coincidencia. Dejar columnas sin calificar. Escribir la condición del join con la columna equivocada, que se ejecuta igual y devuelve pares erróneos sin avisar.

## Seguridad

Los joins solo leen datos. Compara el resultado de un join con el número de filas que esperas; un recuento sorprendente es la primera señal de una condición equivocada.

## Actividad guiada

Escribe una consulta que devuelva cada línea de pedido con la fecha del pedido, el nombre del cliente, el sku del producto y el total de la línea en céntimos, ordenada por order_id y sku. Después cuenta sus filas y explica por qué el recuento coincide con el número de líneas de pedido.

## Resumen

INNER JOIN conserva solo los pares que coinciden; une una tabla cada vez con su propia condición ON y califica todas las columnas.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Por qué existen los joins](../why-joins/README.es.md) · [Siguiente: LEFT JOIN y coincidencias ausentes](../left-join/README.es.md)
