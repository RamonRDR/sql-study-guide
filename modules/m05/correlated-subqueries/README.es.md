# Subconsultas correlacionadas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escribir subconsultas correlacionadas y razonar sobre su evaluación

## Prerrequisitos

[Subconsultas con IN y EXISTS](../in-exists-subqueries/README.es.md).

## Conceptos

Una subconsulta correlacionada se refiere a una columna de la consulta externa, así que su resultado depende de la fila externa actual. Lógicamente se evalúa una vez por fila externa: para cada producto, calcular el precio medio de la categoría de ese producto; para cada pedido, encontrar la fecha más reciente del cliente de ese pedido. Los alias en ambos niveles, como p fuera y x dentro, mantienen claras las referencias.

Las subconsultas correlacionadas expresan comparaciones por fila de forma directa. Los motores suelen reescribirlas como joins, pero en tablas grandes una subconsulta correlacionada en SELECT todavía puede ejecutarse una vez por fila; un join con una tabla derivada preagregada o una window function es la alternativa habitual.

## Ejemplos

Un valor de otra tabla por fila, productos por encima de la media de su categoría, el pedido más reciente de cada cliente y un recuento por cliente:

```sql
SELECT o.order_id, (SELECT c.name FROM customers AS c WHERE c.customer_id = o.customer_id) AS customer FROM orders AS o WHERE o.status = 'pending' ORDER BY o.order_id;
SELECT p.sku, p.unit_price_cents FROM products AS p WHERE p.unit_price_cents > (SELECT AVG(x.unit_price_cents) FROM products AS x WHERE x.category_id = p.category_id) ORDER BY p.sku;
SELECT o.customer_id, o.order_id, o.ordered_on FROM orders AS o WHERE o.ordered_on = (SELECT MAX(x.ordered_on) FROM orders AS x WHERE x.customer_id = o.customer_id) ORDER BY o.customer_id;
SELECT c.name, (SELECT COUNT(*) FROM orders AS o WHERE o.customer_id = c.customer_id) AS orders FROM customers AS c ORDER BY c.customer_id;
```

## Resultados esperados

Los pedidos pendientes 3 y 6 son de Ana Example y Bruno Sample. Por encima de la media de su categoría están CAB-003 (2190), OFF-003 (2490), STO-001 (1990) y TOL-001 (3490). Los pedidos más recientes son el 3 del cliente 1, el 6 del cliente 2, el 4 del cliente 3 y el 5 del cliente 4. Los recuentos son 2, 2, 1, 1 y 0; a diferencia de un LEFT JOIN con COUNT(*), el COUNT correlacionado devuelve 0 para Elena Mock.

## Errores comunes

Olvidar la condición de correlación, lo que convierte la subconsulta en un único valor para toda la tabla. Usar el mismo alias dentro y fuera. Devolver varias filas de una subconsulta correlacionada usada como valor.

## Seguridad

Estas consultas solo leen datos. En una tabla grande, revisa el plan antes de poner una subconsulta correlacionada en SELECT; el módulo de rendimiento muestra cómo.

## Actividad guiada

Para cada línea de pedido, devuelve la cantidad de la línea y la mayor cantidad de cualquier línea del mismo pedido, con una subconsulta correlacionada. Después conserva solo las líneas cuya cantidad es igual a ese máximo.

## Resumen

Una subconsulta correlacionada depende de la fila externa y se evalúa por fila; expresa comparaciones por fila, con joins y window functions como alternativas a escala.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Subconsultas con IN y EXISTS](../in-exists-subqueries/README.es.md) · [Siguiente: Tablas derivadas](../derived-tables/README.es.md)
