# Common table expressions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Estructurar consultas de varios pasos con WITH

## Prerrequisitos

[Tablas derivadas](../derived-tables/README.es.md).

## Conceptos

Una common table expression, o CTE, pone nombre a una subconsulta con WITH antes de la consulta principal. Cada CTE es un paso con un nombre legible; las CTEs posteriores y la consulta principal pueden referirse a ella, y una sola sentencia puede definir varias, separadas por comas. Una CTE puede referenciarse más de una vez, cosa que una tabla derivada no permite.

Una CTE solo existe durante la sentencia que la define. Ambos motores pueden calcular una CTE una vez o integrarla en la consulta principal; el resultado es el mismo, y PostgreSQL ofrece MATERIALIZED y NOT MATERIALIZED para controlar la elección cuando el rendimiento lo exige.

## Ejemplos

Gasto por cliente a partir de una CTE de totales, dos pasos para un informe de poco stock y la misma CTE usada dos veces:

```sql
WITH order_totals AS (SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM order_items GROUP BY order_id) SELECT o.customer_id, SUM(t.total_cents) AS spent_cents FROM orders AS o JOIN order_totals AS t ON t.order_id = o.order_id WHERE o.status <> 'cancelled' GROUP BY o.customer_id ORDER BY spent_cents DESC;
WITH stock AS (SELECT product_id, SUM(quantity) AS on_hand FROM stock_movements GROUP BY product_id), ordered AS (SELECT product_id, SUM(quantity) AS units FROM order_items GROUP BY product_id) SELECT p.sku, s.on_hand, COALESCE(d.units, 0) AS units_ordered FROM products AS p JOIN stock AS s ON s.product_id = p.product_id LEFT JOIN ordered AS d ON d.product_id = p.product_id WHERE s.on_hand < 20 ORDER BY p.sku;
WITH order_totals AS (SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM order_items GROUP BY order_id) SELECT order_id, total_cents FROM order_totals WHERE total_cents = (SELECT MAX(total_cents) FROM order_totals);
```

## Resultados esperados

El cliente 2 gastó 13900 céntimos, el cliente 1 8140 y el cliente 4 6860, sin el pedido cancelado. El informe de poco stock lista CAB-003 con 19 unidades en stock y 1 pedida, STO-001 con 11 y 4, TOL-001 con 14 y 1, y TOL-003 con 8 y 0. El pedido más grande es el 2, con 8470 céntimos.

## Errores comunes

Escribir una CTE enorme en lugar de pasos pequeños con nombre. Esperar que una CTE persista después de la sentencia. Repetir un filtro en todos los pasos en lugar de aplicarlo una vez en el paso adecuado.

## Seguridad

Aquí las CTEs solo leen datos. En PostgreSQL una CTE también puede contener INSERT, UPDATE o DELETE; el módulo de modificación de datos trata las sentencias que cambian datos.

## Actividad guiada

Reescribe como CTE la consulta con tabla derivada de los pedidos de más de 6000 céntimos. Después añade una segunda CTE con el número de líneas por pedido y une ambas en la consulta principal.

## Resumen

WITH pone nombre a pasos de consulta que los pasos siguientes pueden reutilizar; las CTEs hacen legibles las consultas de varios pasos y duran una sola sentencia.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Tablas derivadas](../derived-tables/README.es.md) · [Siguiente: CTEs recursivas](../recursive-ctes/README.es.md)
