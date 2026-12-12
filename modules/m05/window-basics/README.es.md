# Fundamentos de window functions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar OVER, PARTITION BY y ORDER BY en window functions

## Prerrequisitos

[GROUP BY](../../m03/group-by/README.es.md) y [Ordenar con ORDER BY](../../m02/order-by/README.es.md).

## Conceptos

Una window function calcula un valor sobre un conjunto de filas relacionadas con la fila actual, llamado ventana, y conserva todas las filas. GROUP BY reduce cada grupo a una fila; una window function añade el valor del grupo a cada fila del grupo. La cláusula OVER define la ventana: PARTITION BY divide las filas en particiones, y ORDER BY dentro de OVER ordena las filas de cada partición, lo que importa para totales acumulados y rankings.

OVER () vacío hace de todo el resultado una sola ventana. Las window functions se calculan después de WHERE, GROUP BY y HAVING, así que solo ven las filas que pasaron los filtros, y no pueden aparecer en WHERE. Filtra por un resultado de ventana en una consulta externa. Los dos motores de esta guía admiten window functions; SQLite desde la versión 3.25.

## Ejemplos

Unidades por pedido en cada línea, cada precio como fracción del máximo de su categoría, un total sobre las filas filtradas y una window function en WHERE:

```sql
SELECT order_id, product_id, quantity, SUM(quantity) OVER (PARTITION BY order_id) AS order_units FROM order_items WHERE order_id IN (1, 5) ORDER BY order_id, product_id;
SELECT sku, unit_price_cents, MAX(unit_price_cents) OVER (PARTITION BY category_id) AS category_max, unit_price_cents * 100 / MAX(unit_price_cents) OVER (PARTITION BY category_id) AS pct_of_max FROM products WHERE category_id IN (1, 2) ORDER BY sku;
SELECT sku, unit_price_cents, SUM(unit_price_cents) OVER () AS listed_total FROM products WHERE category_id = 4 ORDER BY sku;
SELECT sku FROM products WHERE SUM(unit_price_cents) OVER () > 0;
```

## Resultados esperados

Las líneas del pedido 1 muestran 7 unidades para el pedido y las del pedido 5 muestran 6. La consulta de fracción devuelve 58, 77 y 100 por ciento para los cables y 100, 32 y 25 para las herramientas, con división entera. La consulta de Storage muestra un total de 3220 en cada fila, la suma solo de los tres productos filtrados. La última consulta falla: SQLite informa misuse of window function SUM() y PostgreSQL informa window functions are not allowed in WHERE.

## Errores comunes

Esperar que una window function reduzca el número de filas. Filtrar por un resultado de ventana en WHERE. Olvidar PARTITION BY y calcular sobre todo el resultado.

## Seguridad

Las window functions solo leen datos. En tablas grandes cada ventana distinta puede necesitar su propia ordenación; reutiliza la misma cláusula OVER cuando puedas.

## Actividad guiada

Para cada producto, devuelve en la misma fila su precio y el precio medio de su proveedor, redondeado con ROUND. Después conserva solo los productos por encima de la media de su proveedor envolviendo la consulta en una tabla derivada.

## Resumen

Las window functions añaden un valor calculado sobre filas relacionadas conservando todas las filas; OVER, PARTITION BY y ORDER BY definen la ventana, después de WHERE y GROUP BY.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: CTEs recursivas](../recursive-ctes/README.es.md) · [Siguiente: Funciones de ranking](../ranking-functions/README.es.md)
