# Agregación condicional

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Construir resúmenes tipo pivote con CASE o FILTER

## Prerrequisitos

[GROUP BY](../group-by/README.es.md) y [Expresiones CASE](../../m02/case-expressions/README.es.md).

## Conceptos

La agregación condicional calcula varias agregaciones filtradas en una sola pasada, lo que convierte filas en columnas, como una tabla dinámica. Una expresión CASE dentro de la agregación decide qué aporta cada fila: SUM(CASE WHEN condición THEN 1 ELSE 0 END) cuenta las filas que cumplen la condición, y COUNT(CASE WHEN condición THEN 1 END) hace lo mismo porque un CASE sin ELSE produce NULL, que COUNT ignora.

El estándar SQL también define la cláusula FILTER: COUNT(*) FILTER (WHERE condición). PostgreSQL la admite, y SQLite también desde la versión 3.30, así que funciona en los dos motores de esta guía. CASE dentro de la agregación sigue siendo la forma más portable para otros motores.

## Ejemplos

Pedidos por estado como columnas, escritos con FILTER y con CASE, unidades que entran y salen por almacén y líneas de volumen por pedido:

```sql
SELECT COUNT(*) FILTER (WHERE status = 'shipped') AS shipped, COUNT(*) FILTER (WHERE status = 'pending') AS pending, COUNT(*) FILTER (WHERE status = 'cancelled') AS cancelled FROM orders;
SELECT COUNT(CASE WHEN status = 'shipped' THEN 1 END) AS shipped, COUNT(CASE WHEN status = 'pending' THEN 1 END) AS pending, COUNT(CASE WHEN status = 'cancelled' THEN 1 END) AS cancelled FROM orders;
SELECT warehouse_id, SUM(CASE WHEN quantity > 0 THEN quantity ELSE 0 END) AS units_in, SUM(CASE WHEN quantity < 0 THEN -quantity ELSE 0 END) AS units_out FROM stock_movements GROUP BY warehouse_id ORDER BY warehouse_id;
SELECT order_id, SUM(CASE WHEN quantity >= 3 THEN 1 ELSE 0 END) AS bulk_lines, COUNT(*) AS lines FROM order_items GROUP BY order_id ORDER BY order_id;
```

## Resultados esperados

Las dos consultas de estado devuelven 3 enviados, 2 pendientes y 1 cancelado. El almacén 1 recibió 280 unidades y despachó 10; el almacén 2 recibió 155 y despachó 7, incluido el ajuste. Los pedidos 1 a 6 tienen 1, 0, 1, 1, 1 y 1 líneas de volumen, de 2, 2, 2, 1, 3 y 2 líneas.

## Errores comunes

Escribir SUM(CASE WHEN condición THEN 1 END) y obtener NULL en lugar de 0 cuando ninguna fila cumple. Poner la condición en WHERE y perder las filas que necesitan las demás columnas. Olvidar un estado y dejar filas fuera de todas las columnas sin notarlo.

## Seguridad

Estas consultas solo leen datos. Comprueba que las columnas de una tabla dinámica sumen el total de filas, para que ninguna categoría quede fuera.

## Actividad guiada

Para cada category_id, devuelve el número de productos activos e inactivos en dos columnas, una vez con FILTER y otra con CASE. Después añade una columna con COUNT(*) y comprueba que las dos columnas suman ese valor.

## Resumen

Pon una expresión CASE o una cláusula FILTER dentro de una agregación para calcular varios resúmenes filtrados en una consulta; CASE es la forma más portable.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: COUNT(*), COUNT(columna) y COUNT(DISTINCT)](../count-variants/README.es.md) · [Siguiente: Trampas del agrupamiento](../grouping-pitfalls/README.es.md)
