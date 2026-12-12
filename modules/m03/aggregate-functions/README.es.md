# Funciones de agregación

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar COUNT, SUM, AVG, MIN y MAX y explicar cómo tratan NULL

## Prerrequisitos

[Filtrar con WHERE](../../m02/where-filters/README.es.md).

## Conceptos

Una función de agregación lee muchas filas y devuelve un solo valor. COUNT cuenta, SUM suma, AVG calcula la media aritmética, y MIN y MAX devuelven el valor menor y el mayor. Sin GROUP BY, todo el resultado filtrado es un único grupo, así que la consulta devuelve exactamente una fila.

Las agregaciones sobre una columna ignoran los valores NULL: SUM, AVG, MIN, MAX y COUNT de una columna solo ven las filas en las que la columna tiene valor. COUNT(*) cuenta filas, sea cual sea su contenido. Sobre cero filas, COUNT devuelve 0 y las demás agregaciones devuelven NULL; COALESCE convierte ese NULL en un valor como 0 cuando el informe lo necesita.

El dataset declara todas las columnas como NOT NULL, así que esta lección crea una pequeña tabla temporal, stock_counts, en la que falta un recuento. El tipo de AVG cambia según el motor: SQLite devuelve un número de coma flotante, mientras que PostgreSQL devuelve un valor numeric exacto con muchos decimales. ROUND mantiene el significado portable, pero la presentación sigue siendo distinta: 1723.0 en SQLite y 1723 en PostgreSQL.

## Ejemplos

Crea la tabla temporal; el DROP permite ejecutar la preparación de nuevo en la misma conexión:

```sql
DROP TABLE IF EXISTS stock_counts;
CREATE TEMP TABLE stock_counts (product_id INTEGER PRIMARY KEY, counted INTEGER);
INSERT INTO stock_counts (product_id, counted) VALUES (1, 10), (2, NULL), (3, 4);
```

Agregaciones con un NULL, agregaciones sobre el catálogo, la media de una categoría y una entrada vacía:

```sql
SELECT COUNT(*) AS row_count, COUNT(counted) AS counted_rows, SUM(counted) AS total, AVG(counted) AS average, MIN(counted) AS lowest, MAX(counted) AS highest FROM stock_counts;
SELECT COUNT(*) AS products, MIN(unit_price_cents) AS cheapest, MAX(unit_price_cents) AS dearest, SUM(unit_price_cents) AS price_sum FROM products;
SELECT AVG(unit_price_cents) AS avg_price FROM products WHERE category_id = 1;
SELECT ROUND(AVG(unit_price_cents)) AS avg_price FROM products WHERE category_id = 1;
SELECT SUM(quantity) AS units, COUNT(*) AS lines FROM order_items WHERE product_id = 99;
SELECT COALESCE(SUM(quantity), 0) AS units FROM order_items WHERE product_id = 99;
```

## Resultados esperados

La primera consulta devuelve 3 filas, 2 filas contadas, un total de 14, mínimo 4 y máximo 10; la media es 7.0 en SQLite y 7.0000000000000000 en PostgreSQL, porque la fila con NULL se ignora. La consulta del catálogo devuelve 12 productos, 450, 3490 y 17650. La media de la categoría 1 es 1723.3333333333333 en SQLite y 1723.3333333333333333 en PostgreSQL; redondeada, es 1723.0 y 1723. Ninguna línea de pedido tiene el producto 99, así que SUM devuelve NULL y COUNT devuelve 0; con COALESCE el resultado es 0.

## Errores comunes

Esperar que AVG de una columna cuente las filas NULL como cero. Esperar que SUM de un resultado vacío sea 0 en lugar de NULL. Comparar resultados de AVG como texto entre motores, donde el número de decimales es distinto. Sumar precios en coma flotante en lugar de céntimos enteros.

## Seguridad

Las agregaciones solo leen datos. La tabla temporal desaparece al cerrar la conexión y no modifica el dataset.

## Actividad guiada

Escribe una consulta que devuelva el número de líneas de pedido, el total de unidades y la mayor cantidad en una sola línea de la tabla order_items. Después fíltrala para el pedido 5 y comprueba el resultado a mano.

## Resumen

COUNT, SUM, AVG, MIN y MAX convierten muchas filas en un valor, ignoran NULL en columnas y devuelven NULL sobre una entrada vacía, salvo COUNT; redondea AVG cuando los motores deben coincidir.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: GROUP BY](../group-by/README.es.md)
