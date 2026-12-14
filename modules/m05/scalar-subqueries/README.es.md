# Subconsultas escalares

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar subconsultas de un solo valor en SELECT y WHERE

## Prerrequisitos

[INNER JOIN](../../m04/inner-join/README.es.md) y [Funciones de agregación](../../m03/aggregate-functions/README.es.md).

## Conceptos

Una subconsulta es una consulta entre paréntesis dentro de otra sentencia. Una subconsulta escalar devuelve una columna y como máximo una fila, así que puede ir en cualquier lugar donde cabe un solo valor: en WHERE, para comparar con un valor calculado como el precio medio, o en SELECT, para añadir ese valor a cada fila. Cuando no devuelve ninguna fila, su valor es NULL.

Una subconsulta escalar que devuelve más de una fila es un error. PostgreSQL se detiene con un error. SQLite no: usa en silencio la primera fila que produce la subconsulta, así que la consulta se ejecuta y puede responder a otra pregunta. Haz que la subconsulta devuelva una fila por diseño, con una agregación o un filtro por una clave única.

## Ejemplos

Productos por encima del precio medio, la distancia al precio más barato, una subconsulta vacía y una subconsulta que devuelve dos filas:

```sql
SELECT sku FROM products WHERE unit_price_cents > (SELECT AVG(unit_price_cents) FROM products) ORDER BY sku;
SELECT sku, unit_price_cents - (SELECT MIN(unit_price_cents) FROM products) AS above_cheapest_cents FROM products WHERE category_id = 2 ORDER BY sku;
SELECT (SELECT sku FROM products WHERE product_id = 99) AS missing_sku;
SELECT sku FROM products WHERE supplier_id = (SELECT supplier_id FROM suppliers WHERE country_code <> 'BR' ORDER BY supplier_id) ORDER BY sku;
```

## Resultados esperados

El precio medio es de unos 1470.83 céntimos, así que la primera consulta devuelve CAB-002, CAB-003, OFF-003, STO-001 y TOL-001. Los productos de la categoría 2 están 3040, 700 y 440 céntimos por encima del precio más barato, 450. La subconsulta vacía devuelve NULL. La última subconsulta devuelve los proveedores 2 y 3: SQLite usa el proveedor 2, la primera fila, y devuelve CAB-001, CAB-002, OFF-001 y STO-003; PostgreSQL falla con more than one row returned by a subquery used as an expression.

## Errores comunes

Escribir una subconsulta escalar que puede devolver varias filas y confiar en la elección silenciosa de SQLite. Olvidar que una subconsulta escalar vacía produce NULL, lo que vuelve desconocidas las comparaciones. Recalcular la misma subconsulta escalar en varios lugares en lugar de una vez en una CTE.

## Seguridad

Aquí las subconsultas solo leen datos. Prueba antes la subconsulta escalar sola y comprueba que devuelve exactamente una fila.

## Actividad guiada

Devuelve los pedidos realizados en la misma fecha que el pedido más reciente, con una subconsulta escalar con MAX. Después devuelve el precio de cada producto como porcentaje del producto más caro, con división entera.

## Resumen

Una subconsulta escalar aporta un valor a WHERE o a SELECT; es NULL cuando está vacía, y más de una fila es un error en PostgreSQL pero se acepta en silencio en SQLite.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Subconsultas con IN y EXISTS](../in-exists-subqueries/README.es.md)
