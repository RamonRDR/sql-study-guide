# Trampas del agrupamiento

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Detectar columnas no agregadas, resultados ambiguos y el comportamiento de columnas sueltas en SQLite

## Prerrequisitos

[GROUP BY](../group-by/README.es.md).

## Conceptos

SQLite acepta columnas sueltas (bare columns): columnas de la lista del SELECT que no están agrupadas ni agregadas. Cuando la consulta tiene un único MIN o MAX, SQLite toma las columnas sueltas de la fila que contiene ese valor; en los demás casos elige una fila arbitraria del grupo. PostgreSQL sigue el estándar y rechaza la consulta. El código portable nunca depende de columnas sueltas; encontrar la fila detrás de un máximo es tema de los módulos de subconsultas y de funciones de ventana.

SQLite también permite que HAVING y GROUP BY usen un alias definido en la lista del SELECT, mientras que PostgreSQL rechaza un alias en HAVING porque el alias se define más tarde en el orden lógico. Repite la agregación. Por último, la división entera trunca: SUM dividido entre COUNT de columnas enteras descarta la fracción en ambos motores, mientras que AVG la conserva.

## Ejemplos

Una columna suelta, su forma portable, un alias en HAVING, su forma portable y una media calculada con división entera:

```sql
SELECT category_id, sku, MAX(unit_price_cents) AS top_price FROM products GROUP BY category_id ORDER BY category_id;
SELECT category_id, MAX(unit_price_cents) AS top_price FROM products GROUP BY category_id ORDER BY category_id;
SELECT category_id, COUNT(*) AS product_count FROM products GROUP BY category_id HAVING product_count > 2 ORDER BY category_id;
SELECT category_id, COUNT(*) AS products FROM products GROUP BY category_id HAVING COUNT(*) > 2 ORDER BY category_id;
SELECT SUM(quantity) / COUNT(*) AS avg_units FROM order_items;
SELECT AVG(quantity) AS avg_units FROM order_items;
```

## Resultados esperados

La consulta con columna suelta devuelve CAB-003, TOL-001, OFF-003 y STO-001 con 2190, 3490, 2490 y 1990 en SQLite; PostgreSQL falla con column products.sku must appear in the GROUP BY clause or be used in an aggregate function. La forma portable devuelve los mismos precios en ambos motores. El alias en HAVING devuelve cuatro categorías con 3 productos en SQLite; PostgreSQL falla con column product_count does not exist. Repetir COUNT(*) funciona en ambos. La división entera devuelve 2 en ambos motores; AVG devuelve 2.5833333333333335 en SQLite y 2.5833333333333333 en PostgreSQL.

## Errores comunes

Confiar en una consulta que se ejecuta en SQLite y falla en otros motores. Leer una columna suelta como si viniera de una fila significativa cuando la consulta tiene más de una agregación. Usar un alias en HAVING. Calcular una media con división entera.

## Seguridad

Ejecuta las consultas que vas a compartir en todos los motores que admites; las pruebas de humo de esta guía hacen exactamente eso con cada sentencia publicada.

## Actividad guiada

Reescribe SELECT supplier_id, sku, COUNT(*) AS products FROM products GROUP BY supplier_id para que sea válida en PostgreSQL, manteniendo una fila por proveedor. Después calcula el precio medio de la categoría 2 con AVG y con SUM dividido entre COUNT y compara.

## Resumen

Selecciona solo columnas agrupadas o agregadas, repite las agregaciones en lugar de usar alias en HAVING y usa AVG en lugar de la división entera; SQLite acepta cosas que PostgreSQL rechaza.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Agregación condicional](../conditional-aggregation/README.es.md) · [Siguiente: Construir informes de resumen](../summary-reports/README.es.md)
