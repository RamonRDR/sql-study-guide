# UNION, INTERSECT y EXCEPT

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Combinar conjuntos de resultados y distinguir UNION de UNION ALL

## Prerrequisitos

[DISTINCT y duplicados](../../m02/distinct/README.es.md).

## Conceptos

Las operaciones de conjunto combinan verticalmente los resultados de dos consultas. UNION devuelve las filas de ambas y elimina duplicados; UNION ALL los conserva y es más barato porque no compara filas. INTERSECT devuelve las filas presentes en ambos resultados y EXCEPT devuelve las filas de la primera que no están en la segunda; ambas eliminan duplicados.

Las dos consultas deben devolver el mismo número de columnas con tipos compatibles; los nombres de las columnas vienen de la primera consulta. ORDER BY aparece una vez, al final, y ordena el resultado combinado. PostgreSQL también admite INTERSECT ALL y EXCEPT ALL, que conservan duplicados; SQLite no los admite e informa un error de sintaxis.

## Ejemplos

Clientes con pedidos enviados o pendientes en cuatro combinaciones, una variante solo de PostgreSQL y dos tablas distintas en una lista:

```sql
SELECT customer_id FROM orders WHERE status = 'shipped' UNION SELECT customer_id FROM orders WHERE status = 'pending' ORDER BY customer_id;
SELECT customer_id FROM orders WHERE status = 'shipped' UNION ALL SELECT customer_id FROM orders WHERE status = 'pending' ORDER BY customer_id;
SELECT customer_id FROM orders WHERE status = 'shipped' INTERSECT SELECT customer_id FROM orders WHERE status = 'pending' ORDER BY customer_id;
SELECT customer_id FROM orders WHERE status = 'shipped' EXCEPT SELECT customer_id FROM orders WHERE status = 'pending' ORDER BY customer_id;
SELECT customer_id FROM orders WHERE status = 'shipped' INTERSECT ALL SELECT customer_id FROM orders WHERE status = 'pending' ORDER BY customer_id;
SELECT sku AS code FROM products WHERE category_id = 4 UNION ALL SELECT code FROM warehouses ORDER BY code;
```

## Resultados esperados

UNION devuelve los clientes 1, 2 y 4. UNION ALL devuelve 1, 1, 2, 2 y 4. INTERSECT devuelve 1 y 2, los clientes con un pedido enviado y uno pendiente. EXCEPT devuelve 4, que tiene pedidos enviados pero ninguno pendiente. INTERSECT ALL devuelve 1 y 2 en PostgreSQL y falla en SQLite con near ALL: syntax error. La última consulta devuelve STO-001, STO-002, STO-003, WH-N y WH-S en la columna code.

## Errores comunes

Usar UNION cuando los duplicados importan, o UNION ALL cuando no importan y hay que eliminarlos. Poner ORDER BY en la primera consulta en lugar de al final. Combinar columnas de significado distinto solo porque los tipos coinciden.

## Seguridad

Las operaciones de conjunto solo leen datos. Identifica el origen de cada parte con una columna constante cuando una lista combinada mezcla filas de distinto tipo.

## Actividad guiada

Devuelve los valores de product_id que aparecen tanto en order_items como en movimientos de venta, y después los que aparecen en order_items pero no tienen movimiento de venta. Explica cada resultado con el dataset.

## Resumen

UNION, INTERSECT y EXCEPT combinan resultados de consultas y eliminan duplicados; UNION ALL los conserva, y ORDER BY ordena el resultado combinado una vez.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Semi-joins y anti-joins](../semi-anti-joins/README.es.md) · [Siguiente: Joins con agregación](../joins-with-aggregation/README.es.md)
