# LIMIT y OFFSET

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Paginar resultados y explicar por qué se requiere un orden estable

## Prerrequisitos

[Ordenar con ORDER BY](../order-by/README.es.md).

## Conceptos

LIMIT limita la cantidad de filas y OFFSET salta filas antes de devolverlas; juntos paginan un resultado. La paginación solo es correcta con un ORDER BY que identifique las filas de forma única; si no, una fila puede aparecer en dos páginas o en ninguna.

OFFSET sigue leyendo y descartando las filas saltadas, así que las páginas profundas se vuelven más lentas. La paginación por clave (keyset) pide las filas posteriores a la última clave vista, por ejemplo un sku mayor que el último sku de la página anterior, y sigue siendo rápida. El estándar SQL también define FETCH FIRST n ROWS ONLY, que PostgreSQL admite; LIMIT funciona en ambos motores.

## Ejemplos

Páginas de cuatro productos por sku, una página por clave y un desempate en un valor repetido:

```sql
SELECT sku FROM products ORDER BY sku LIMIT 4 OFFSET 4;
SELECT sku FROM products ORDER BY sku LIMIT 4 OFFSET 8;
SELECT sku FROM products WHERE sku > 'OFF-003' ORDER BY sku LIMIT 3;
SELECT order_id, product_id, quantity FROM order_items ORDER BY quantity DESC, order_id, product_id LIMIT 3;
```

## Resultados esperados

La página dos devuelve OFF-002, OFF-003, STO-001 y STO-002. La página tres devuelve STO-003, TOL-001, TOL-002 y TOL-003. La consulta por clave devuelve STO-001, STO-002 y STO-003. La última devuelve el pedido 6 producto 11 (6), el pedido 1 producto 7 (5) y el pedido 4 producto 10 (4).

## Errores comunes

Paginar sin ORDER BY. Ordenar solo por una columna con valores repetidos, como quantity, y obtener páginas inestables. Calcular OFFSET como el número de página por el tamaño de página; con páginas numeradas desde uno, OFFSET es (número de página - 1) por el tamaño de página, así que la página dos de cuatro filas usa OFFSET 4.

## Seguridad

LIMIT no es una red de seguridad para UPDATE o DELETE; esas sentencias necesitan una cláusula WHERE correcta.

## Actividad guiada

Escribe la consulta de la página tres de pedidos, dos por página, ordenados por ordered_on y order_id. Después reescríbela como consulta por clave usando la última fila de la página dos.

## Resumen

LIMIT y OFFSET solo paginan con un orden único y estable; prefiere la paginación por clave para páginas profundas.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Ordenar con ORDER BY](../order-by/README.es.md) · [Siguiente: DISTINCT y duplicados](../distinct/README.es.md)
