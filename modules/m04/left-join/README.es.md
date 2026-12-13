# LEFT JOIN y coincidencias ausentes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Conservar filas sin coincidencia y razonar sobre resultados completados con NULL

## Prerrequisitos

[INNER JOIN](../inner-join/README.es.md).

## Conceptos

LEFT JOIN, o LEFT OUTER JOIN, conserva todas las filas de la tabla izquierda. Cuando una fila izquierda no tiene coincidencia, las columnas de la tabla derecha se rellenan con NULL; es una fila extendida con NULL. Úsalo cuando la pregunta debe incluir cosas sin filas relacionadas, como los clientes que nunca hicieron un pedido.

Dónde va una condición importa. Una condición en ON decide qué filas derechas coinciden y nunca elimina filas izquierdas. La misma condición en WHERE se ejecuta después del join y elimina las filas extendidas con NULL, lo que convierte el LEFT JOIN otra vez en un inner join. Para encontrar filas sin coincidencia, prueba con IS NULL una columna derecha que no puede ser NULL en una coincidencia real, como su clave primaria.

## Ejemplos

Todos los clientes con sus pedidos, el producto que nadie pidió y la misma condición en ON y en WHERE:

```sql
SELECT c.customer_id, c.name, o.order_id FROM customers AS c LEFT JOIN orders AS o ON o.customer_id = c.customer_id ORDER BY c.customer_id, o.order_id;
SELECT p.sku, oi.order_id FROM products AS p LEFT JOIN order_items AS oi ON oi.product_id = p.product_id WHERE oi.order_id IS NULL;
SELECT c.customer_id, o.order_id FROM customers AS c LEFT JOIN orders AS o ON o.customer_id = c.customer_id AND o.status = 'pending' ORDER BY c.customer_id;
SELECT c.customer_id, o.order_id FROM customers AS c LEFT JOIN orders AS o ON o.customer_id = c.customer_id WHERE o.status = 'pending' ORDER BY c.customer_id;
```

## Resultados esperados

La primera consulta devuelve siete filas: dos pedidos para cada uno de los clientes 1 y 2, uno para cada uno de los clientes 3 y 4, y Elena Mock con order_id NULL. El único producto sin líneas de pedido es TOL-003. Con la condición de estado en ON, los cinco clientes se mantienen, y solo los clientes 1 y 2 muestran sus pedidos pendientes 3 y 6. Con la misma condición en WHERE, solo quedan esas dos filas.

## Errores comunes

Poner en WHERE una condición sobre la tabla derecha y perder las filas sin coincidencia. Probar IS NULL en una columna derecha que puede ser NULL en una coincidencia real. Esperar que las filas extendidas con NULL sean iguales a algo.

## Seguridad

Los joins solo leen datos. Cuando un informe debe listar todos los clientes o productos, comprueba que el número de claves distintas de la izquierda, como COUNT(DISTINCT c.customer_id), coincida con el número de filas de la tabla izquierda; el número de filas del join puede ser mayor, porque una fila izquierda aparece una vez por cada coincidencia.

## Actividad guiada

Lista todos los almacenes con el número de movimientos de ajuste que tuvieron, incluidos los almacenes sin ninguno. Decide si la condición de reason va en ON o en WHERE y comprueba ambas versiones.

## Resumen

LEFT JOIN conserva todas las filas izquierdas y rellena las coincidencias ausentes con NULL; pon las condiciones de la derecha en ON y encuentra filas sin coincidencia con IS NULL en una clave.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: INNER JOIN](../inner-join/README.es.md) · [Siguiente: RIGHT y FULL OUTER JOIN](../right-full-join/README.es.md)
