# Consultas N+1 y procesamiento por lotes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Detectar patrones de acceso N+1 y reemplazarlos por consultas basadas en conjuntos

## Prerrequisitos

[Leer planes de ejecución](../execution-plans/README.es.md) · [INNER JOIN](../../m04/inner-join/README.es.md).

## Conceptos

El patrón N+1 aparece cuando el código de la aplicación ejecuta una consulta para obtener una lista y luego una consulta más por cada elemento: una consulta para los pedidos y luego N consultas para el total o el cliente de cada pedido. Cada consulta es rápida por sí sola, pero cada ida y vuelta a la base de datos añade latencia y trabajo, así que el tiempo total crece con la longitud de la lista. El patrón suele esconderse en bucles y en mapeadores objeto-relacionales, y aparece en los logs como muchas sentencias casi idénticas.

Las bases de datos funcionan mejor con conjuntos. Sustituye el bucle por una consulta que calcule todos los totales con GROUP BY, o que traiga los datos relacionados con un join. Cuando la lista de claves viene de la aplicación, agrúpalas en lotes: pide un grupo de claves con IN, o haz join con una lista temporal, en lugar de pedirlas una por una.

Mide antes y después contando las sentencias que envía la aplicación, no solo cronometrando una consulta.

## Ejemplos

El bucle: una sentencia por pedido, repetida para cada pedido:

```sql
SELECT SUM(quantity * unit_price_cents) AS total_cents FROM order_items WHERE order_id = 1;
SELECT SUM(quantity * unit_price_cents) AS total_cents FROM order_items WHERE order_id = 2;
```

Los mismos totales en una sola sentencia basada en conjuntos:

```sql
SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM order_items GROUP BY order_id ORDER BY order_id;
```

Un lote para una lista conocida de pedidos:

```sql
SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM order_items WHERE order_id IN (1, 2, 3) GROUP BY order_id ORDER BY order_id;
```

Datos relacionados en un join en lugar de una búsqueda por pedido:

```sql
SELECT o.order_id, c.name FROM orders AS o JOIN customers AS c ON c.customer_id = o.customer_id ORDER BY o.order_id;
```

## Resultados esperados

El pedido 1 suma 4830 y el pedido 2 suma 8470. La consulta basada en conjuntos devuelve los seis pedidos en una sentencia: 4830, 8470, 3310, 7960, 6860 y 5430. El lote devuelve los pedidos 1, 2 y 3. El join devuelve cada pedido con el nombre del cliente, desde Ana Example en el pedido 1 hasta Bruno Sample en el pedido 6.

## Errores comunes

Cronometrar una consulta del bucle y decir que es rápida. Resolver el N+1 con una caché en lugar de una consulta basada en conjuntos. Construir listas IN concatenando texto en lugar de usar parámetros. Traer tablas enteras para evitar el N+1 cuando solo hace falta un lote.

## Seguridad

Los ejemplos solo leen el dataset.

## Actividad guiada

Escribe la versión N+1 de un informe que muestra cada producto con la cantidad total vendida y luego sustitúyela por una consulta con LEFT JOIN y GROUP BY. Cuenta cuántas sentencias necesita cada versión para los 12 productos.

## Resumen

Sustituye los bucles de una consulta por elemento por consultas basadas en conjuntos, joins o lotes, y mide el número de sentencias enviadas.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Predicados compatibles con índices](../index-friendly-predicates/README.es.md) · [Siguiente: Paginación por clave](../keyset-pagination/README.es.md)
