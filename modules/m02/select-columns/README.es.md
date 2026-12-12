# SELECT y lista de columnas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Seleccionar columnas explícitas, expresiones y alias en lugar de SELECT *

## Prerrequisitos

[Tablas, filas y columnas](../../m01/tables-rows-columns/README.es.md).

## Conceptos

La lista del SELECT indica las columnas y expresiones que debe tener el resultado, en orden. Listar las columnas explícitamente documenta la intención, devuelve solo lo necesario y sigue funcionando cuando alguien añade una columna a la tabla. SELECT * es práctico para un primer vistazo, pero frágil en código de aplicación e informes.

Una expresión calcula un valor por fila, como quantity * unit_price_cents. Un alias, escrito con AS, nombra una columna del resultado. Los alias hacen legible el resultado y dan un nombre estable a las columnas calculadas; no renombran nada en la tabla.

## Ejemplos

Una columna calculada con alias y dos columnas renombradas:

```sql
SELECT order_id, product_id, quantity * unit_price_cents AS line_total_cents FROM order_items WHERE order_id = 1 ORDER BY product_id;
SELECT sku AS code, name AS product_name FROM products WHERE product_id = 3;
```

## Resultados esperados

La primera consulta devuelve dos líneas del pedido 1: el producto 1 con 2580 céntimos y el producto 7 con 2250 céntimos. La segunda devuelve CAB-003 y HDMI cable 2 m con los nombres code y product_name.

## Errores comunes

Usar SELECT * en consultas guardadas y romperlas cuando cambian las columnas. Olvidar AS y crear un alias por accidente, por ejemplo cuando falta una coma entre dos nombres de columna. Esperar que un alias definido en el SELECT pueda usarse en el WHERE: el WHERE se evalúa antes que el SELECT.

## Seguridad

SELECT solo lee. Prefiere columnas explícitas también para no exponer columnas sensibles que una tabla pueda ganar más adelante.

## Actividad guiada

Escribe una consulta que devuelva el sku de cada producto y su precio en unidades enteras de moneda, como unit_price_cents dividido entre 100, con el nombre price_units. Después reescribe un SELECT * sobre customers como una lista explícita de columnas.

## Resumen

Lista las columnas que necesitas, calcula valores con expresiones y nómbralos con AS; evita SELECT * fuera de exploraciones rápidas.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Filtrar con WHERE](../where-filters/README.es.md)
