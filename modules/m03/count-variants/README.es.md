# COUNT(*), COUNT(columna) y COUNT(DISTINCT)

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Elegir la forma de COUNT que responde a la pregunta planteada

## Prerrequisitos

[Funciones de agregación](../aggregate-functions/README.es.md).

## Conceptos

COUNT tiene tres formas que responden a preguntas distintas. COUNT(*) cuenta filas. COUNT(columna) cuenta las filas en las que la columna no es NULL. COUNT(DISTINCT columna) cuenta los valores distintos y no NULL de la columna.

Empieza por la pregunta. Cuántos movimientos hubo es COUNT(*). Cuántos productos se movieron es COUNT(DISTINCT product_id), porque un producto puede moverse muchas veces. Cuántos proveedores tienen teléfono registrado es COUNT(phone). Esta lección reutiliza la tabla temporal supplier_contacts de la lección de filtros de NULL.

## Ejemplos

Crea la tabla temporal; si todavía existe de la lección de filtros de NULL en la misma conexión, el DROP la elimina antes:

```sql
DROP TABLE IF EXISTS supplier_contacts;
CREATE TEMP TABLE supplier_contacts (supplier_id INTEGER PRIMARY KEY, phone TEXT, notes TEXT);
INSERT INTO supplier_contacts (supplier_id, phone, notes) VALUES (1, '555-0101', NULL), (2, NULL, 'Email only'), (3, NULL, NULL);
```

Filas frente a valores distintos, compradores entre los pedidos, líneas de pedido y recuento con NULL:

```sql
SELECT COUNT(*) AS movements, COUNT(DISTINCT product_id) AS products_moved, COUNT(DISTINCT warehouse_id) AS warehouses FROM stock_movements;
SELECT COUNT(DISTINCT customer_id) AS buyers FROM orders;
SELECT COUNT(*) AS lines, COUNT(DISTINCT product_id) AS products, COUNT(DISTINCT order_id) AS orders FROM order_items;
SELECT COUNT(*) AS contacts, COUNT(phone) AS with_phone, COUNT(DISTINCT notes) AS distinct_notes FROM supplier_contacts;
```

## Resultados esperados

La consulta de movimientos devuelve 20 movimientos, 12 productos y 2 almacenes. La tabla orders tiene 4 compradores distintos: el cliente 5 nunca hizo un pedido. La consulta de líneas de pedido devuelve 12 líneas, 11 productos y 6 pedidos, porque el producto 1 aparece en dos pedidos. La consulta de contactos devuelve 3 contactos, 1 con teléfono y 1 nota distinta: los valores NULL no se cuentan.

## Errores comunes

Usar COUNT(*) cuando la pregunta pide entidades distintas. Usar COUNT(columna) para contar filas y perder las filas con NULL. Esperar que COUNT(DISTINCT columna) cuente NULL como un valor.

## Seguridad

Estas consultas solo leen datos. La tabla temporal desaparece al cerrar la conexión y no modifica el dataset.

## Actividad guiada

Escribe una consulta que devuelva el número de pedidos, el número de clientes que hicieron pedidos y el número de estados distintos en la tabla orders. Para cada columna, escribe la pregunta que responde.

## Resumen

COUNT(*) cuenta filas, COUNT(columna) cuenta valores no NULL y COUNT(DISTINCT columna) cuenta valores distintos no NULL; elige la forma a partir de la pregunta.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Filtrar grupos con HAVING](../having/README.es.md) · [Siguiente: Agregación condicional](../conditional-aggregation/README.es.md)
