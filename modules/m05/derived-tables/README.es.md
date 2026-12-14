# Tablas derivadas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Consultar subconsultas ubicadas en FROM

## Prerrequisitos

[Subconsultas escalares](../scalar-subqueries/README.es.md).

## Conceptos

Una tabla derivada es una subconsulta en FROM. Su resultado se comporta como una tabla temporal para el resto de la consulta: se puede filtrar, unir y volver a agregar. Así una consulta aplica dos niveles de agregación, como la media de los totales de pedido, o filtra por una columna calculada sin HAVING.

Pon un alias a toda tabla derivada; PostgreSQL anterior a la versión 16 lo exige, y el alias es la forma en que la consulta externa se refiere a sus columnas. Pon nombre también a las columnas calculadas. Agregar en una tabla derivada antes del join es además la corrección habitual del doble conteo de la lección de joins con agregación.

## Ejemplos

Pedidos grandes a partir de una tabla de totales, el total medio de los pedidos y un join preagregado:

```sql
SELECT t.order_id, t.total_cents FROM (SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM order_items GROUP BY order_id) AS t WHERE t.total_cents > 6000 ORDER BY t.order_id;
SELECT AVG(t.total_cents) AS avg_order_cents FROM (SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM order_items GROUP BY order_id) AS t;
SELECT c.name, t.orders FROM customers AS c JOIN (SELECT customer_id, COUNT(*) AS orders FROM orders GROUP BY customer_id) AS t ON t.customer_id = c.customer_id WHERE t.orders > 1 ORDER BY c.name;
```

## Resultados esperados

Los pedidos 2, 4 y 5 tienen totales superiores a 6000 céntimos: 8470, 7960 y 6860. El total medio de los pedidos es 6143.333333333333 en SQLite y 6143.3333333333333333 en PostgreSQL. Ana Example y Bruno Sample tienen más de un pedido, 2 cada uno.

## Errores comunes

Olvidar el alias. Referirse a una columna interna con un nombre que la tabla derivada no expuso. Anidar tablas derivadas en varios niveles cuando una CTE se leería mejor.

## Seguridad

Estas consultas solo leen datos. Una tabla derivada se recalcula en cada consulta que la usa; no guarda nada.

## Actividad guiada

Construye una tabla derivada con las unidades vendidas por producto y únela a products para listar el sku de cada producto con más de 3 unidades vendidas. Después calcula el máximo de unidades vendidas con un segundo nivel de agregación.

## Resumen

Una tabla derivada es una subconsulta con nombre en FROM; permite agregar en dos niveles, filtrar por columnas calculadas y agregar antes de los joins.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Subconsultas correlacionadas](../correlated-subqueries/README.es.md) · [Siguiente: Common table expressions](../common-table-expressions/README.es.md)
