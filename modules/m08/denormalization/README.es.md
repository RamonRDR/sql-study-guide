# Compromisos de la desnormalización

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Justificar una desnormalización controlada con evidencia

## Prerrequisitos

[BCNF y cuándo detenerse](../bcnf-and-limits/README.es.md).

## Conceptos

Desnormalizar es guardar un hecho más de una vez a propósito, normalmente para abaratar lecturas frecuentes: el total de un pedido guardado junto al pedido en lugar de sumarlo cada vez desde sus líneas. Cada copia es una promesa de mantener las copias sincronizadas, y la promesa se rompe cuando un lado cambia y el otro no.

Desnormaliza solo con evidencias: una consulta lenta medida, un patrón de lectura dominante y un plan para mantener correcta la copia. Prefiere opciones que mantienen la consistencia automática: una vista, que no guarda nada; una columna generada, que acompaña a su fila; o una tabla de resumen reconstruida en la misma transacción que el cambio. Elijas lo que elijas, mantén una consulta de conciliación que compare la copia guardada con el valor calculado, y ejecútala con regularidad. Compara las claves de ambos lados, además de los valores: un inner join oculta un pedido cuyas líneas se borraron todas y un pedido que tiene líneas pero no tiene resumen.

## Ejemplos

Copia las líneas de pedido en una tabla temporal, guarda un resumen de totales y concilia:

```sql
DROP TABLE IF EXISTS line_copy;
DROP TABLE IF EXISTS order_summaries;
CREATE TEMP TABLE line_copy AS SELECT order_id, product_id, quantity, unit_price_cents FROM order_items;
CREATE TEMP TABLE order_summaries AS SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM line_copy GROUP BY order_id;
SELECT k.order_id, s.total_cents AS stored_cents, t.total_cents AS computed_cents FROM (SELECT order_id FROM order_summaries UNION SELECT order_id FROM line_copy) AS k LEFT JOIN order_summaries AS s ON s.order_id = k.order_id LEFT JOIN (SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM line_copy GROUP BY order_id) AS t ON t.order_id = k.order_id WHERE s.total_cents IS NULL OR t.total_cents IS NULL OR s.total_cents <> t.total_cents ORDER BY k.order_id;
```

Cambia una línea sin actualizar el resumen y concilia de nuevo:

```sql
UPDATE line_copy SET quantity = quantity + 1 WHERE order_id = 2 AND product_id = 4;
SELECT k.order_id, s.total_cents AS stored_cents, t.total_cents AS computed_cents FROM (SELECT order_id FROM order_summaries UNION SELECT order_id FROM line_copy) AS k LEFT JOIN order_summaries AS s ON s.order_id = k.order_id LEFT JOIN (SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM line_copy GROUP BY order_id) AS t ON t.order_id = k.order_id WHERE s.total_cents IS NULL OR t.total_cents IS NULL OR s.total_cents <> t.total_cents ORDER BY k.order_id;
```

Borra todas las líneas del pedido 2, añade una línea para un nuevo pedido 7 y concilia de nuevo:

```sql
DELETE FROM line_copy WHERE order_id = 2;
INSERT INTO line_copy (order_id, product_id, quantity, unit_price_cents) VALUES (7, 1, 1, 1290);
SELECT k.order_id, s.total_cents AS stored_cents, t.total_cents AS computed_cents FROM (SELECT order_id FROM order_summaries UNION SELECT order_id FROM line_copy) AS k LEFT JOIN order_summaries AS s ON s.order_id = k.order_id LEFT JOIN (SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM line_copy GROUP BY order_id) AS t ON t.order_id = k.order_id WHERE s.total_cents IS NULL OR t.total_cents IS NULL OR s.total_cents <> t.total_cents ORDER BY k.order_id;
```

## Resultados esperados

Justo después de construir el resumen, la conciliación no devuelve filas. Después del cambio en la línea, el pedido 2 muestra un total guardado de 8470 y un total calculado de 11960: el resumen se desvió en una unidad de TOL-001. Después del último paso, la comprobación devuelve el pedido 2 con 8470 guardado y NULL calculado, y el pedido 7 con NULL guardado y 1290 calculado: ninguno de los dos aparecería con un inner join.

## Errores comunes

Desnormalizar antes de medir. Actualizar una copia en el código de la aplicación, que algunos caminos olvidan. No tener consulta de conciliación. Tratar una caché o un resumen como fuente de verdad.

## Seguridad

Las líneas y los resúmenes son copias temporales, así que el cambio no toca el dataset.

## Actividad guiada

Reconstruye el resumen como una vista y repite el cambio en la línea. Explica por qué desaparece el desvío y nombra una situación en la que un resumen guardado seguiría estando justificado.

## Resumen

La desnormalización cambia trabajo de consistencia por lecturas más rápidas; justifícala con evidencias, prefiere opciones automáticas y concilia las copias guardadas con regularidad.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: BCNF y cuándo detenerse](../bcnf-and-limits/README.es.md) · [Siguiente: Revisar un modelo de datos](../model-review/README.es.md)
