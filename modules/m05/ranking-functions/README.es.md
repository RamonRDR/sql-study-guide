# Funciones de ranking

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar ROW_NUMBER, RANK y DENSE_RANK para top-N por grupo

## Prerrequisitos

[Fundamentos de window functions](../window-basics/README.es.md).

## Conceptos

ROW_NUMBER numera las filas de cada partición 1, 2, 3 según el ORDER BY de la ventana. RANK da el mismo puesto a las filas empatadas y luego salta números, así que dos filas empatadas en el cuarto puesto van seguidas del sexto. DENSE_RANK también comparte puestos pero no salta: el siguiente es el quinto.

El uso clásico es el top N por grupo: clasifica las filas en una tabla derivada o una CTE y conserva en la consulta externa los puestos que quieras. Con ROW_NUMBER, añade un criterio de desempate al ORDER BY de la ventana para que la fila elegida sea determinista. Esta es la respuesta portable al problema de las columnas sueltas de la lección de trampas del agrupamiento: devuelve la fila completa detrás de cada máximo.

## Ejemplos

El puesto por precio en dos categorías, RANK y DENSE_RANK lado a lado y el producto más caro por categoría:

```sql
SELECT category_id, sku, unit_price_cents, ROW_NUMBER() OVER (PARTITION BY category_id ORDER BY unit_price_cents DESC) AS price_rank FROM products WHERE category_id IN (2, 3) ORDER BY category_id, price_rank;
SELECT order_id, product_id, quantity, RANK() OVER (ORDER BY quantity DESC) AS rnk, DENSE_RANK() OVER (ORDER BY quantity DESC) AS dense_rnk FROM order_items ORDER BY quantity DESC, order_id, product_id;
SELECT category_id, sku, unit_price_cents FROM (SELECT category_id, sku, unit_price_cents, ROW_NUMBER() OVER (PARTITION BY category_id ORDER BY unit_price_cents DESC, sku) AS rn FROM products) AS ranked WHERE rn = 1 ORDER BY category_id;
```

## Resultados esperados

La categoría 2 clasifica TOL-001, TOL-002 y TOL-003 y la categoría 3 clasifica OFF-003, OFF-002 y OFF-001 como 1, 2 y 3. Por cantidad, las dos líneas con 3 unidades comparten el puesto 4 con ambas funciones; la cantidad siguiente, 2, recibe el 6 con RANK y el 5 con DENSE_RANK, y la cantidad 1 recibe 9 y 6. El producto más caro por categoría es CAB-003, TOL-001, OFF-003 y STO-001.

## Errores comunes

Usar ROW_NUMBER sin criterio de desempate y obtener una fila distinta entre ejecuciones. Elegir RANK cuando los huecos confunden el informe, o DENSE_RANK cuando la posición debería contar las filas empatadas. Filtrar por el puesto en el mismo nivel de la consulta.

## Seguridad

Los rankings solo leen datos. Cuando un ranking orienta una decisión, como qué producto reponer primero, indica el criterio de desempate en el informe.

## Actividad guiada

Devuelve los dos productos activos más caros de cada proveedor con ROW_NUMBER. Después clasifica a los clientes por número de pedidos con DENSE_RANK y explica los puestos de los clientes empatados.

## Resumen

ROW_NUMBER numera filas, RANK comparte puestos y salta, DENSE_RANK comparte sin saltar; clasifica en una subconsulta y filtra fuera para el top N por grupo.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Fundamentos de window functions](../window-basics/README.es.md) · [Siguiente: Totales acumulados y frames](../running-totals/README.es.md)
