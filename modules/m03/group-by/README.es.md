# GROUP BY

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Agrupar filas y calcular agregaciones por grupo

## Prerrequisitos

[Funciones de agregación](../aggregate-functions/README.es.md).

## Conceptos

GROUP BY divide las filas filtradas en grupos que comparten los mismos valores en las columnas de agrupamiento y calcula las agregaciones una vez por grupo. El resultado tiene una fila por grupo. Varias columnas de agrupamiento forman una sola clave: GROUP BY warehouse_id, reason crea un grupo por cada combinación que existe en los datos.

Toda columna de la lista del SELECT debe ser una columna de agrupamiento o aparecer dentro de una agregación, porque un grupo tiene muchas filas pero devuelve solo una. Las filas cuya columna de agrupamiento es NULL forman un único grupo propio. GROUP BY no promete ningún orden; añade ORDER BY para que el resultado sea determinista.

## Ejemplos

Productos por categoría, el total de cada pedido, movimientos por almacén y motivo, y pedidos por estado:

```sql
SELECT category_id, COUNT(*) AS products, MIN(unit_price_cents) AS cheapest FROM products GROUP BY category_id ORDER BY category_id;
SELECT order_id, SUM(quantity * unit_price_cents) AS order_total_cents FROM order_items GROUP BY order_id ORDER BY order_id;
SELECT warehouse_id, reason, SUM(quantity) AS units FROM stock_movements GROUP BY warehouse_id, reason ORDER BY warehouse_id, reason;
SELECT status, COUNT(*) AS orders FROM orders GROUP BY status ORDER BY status;
```

## Resultados esperados

Cada una de las cuatro categorías tiene 3 productos; los más baratos cuestan 1290, 890, 450 y 540. Los totales de los pedidos 1 a 6 son 4830, 8470, 3310, 7960, 6860 y 5430 céntimos. El almacén 1 tiene entradas de 280 unidades y ventas de -10; el almacén 2 tiene un ajuste de -1, entradas de 155 y ventas de -6. Hay 1 pedido cancelado, 2 pendientes y 3 enviados.

## Errores comunes

Seleccionar una columna que no está agrupada ni agregada; la lección de trampas del agrupamiento muestra cómo reacciona cada motor. Confiar en el orden en que vuelven los grupos. Agrupar por demasiadas columnas y obtener una fila por detalle en lugar de una por resumen.

## Seguridad

Estas consultas solo leen datos. Una clave de agrupamiento equivocada produce totales plausibles pero erróneos, así que comprueba un grupo a mano antes de confiar en un informe.

## Actividad guiada

Escribe una consulta que devuelva las unidades vendidas por producto a partir de order_items, ordenadas de mayor a menor cantidad y luego por product_id. Después agrupa los productos por category_id y active y explica por qué la categoría 2 aparece dos veces.

## Resumen

GROUP BY devuelve una fila por combinación de valores de agrupamiento, con agregaciones calculadas por grupo; selecciona solo columnas agrupadas o agregadas y ordena con ORDER BY.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Funciones de agregación](../aggregate-functions/README.es.md) · [Siguiente: Filtrar grupos con HAVING](../having/README.es.md)
