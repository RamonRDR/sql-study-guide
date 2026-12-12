# Construir informes de resumen

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Combinar filtrado, agrupamiento y orden en informes de inventario

## Prerrequisitos

[Filtrar grupos con HAVING](../having/README.es.md) y [Agregación condicional](../conditional-aggregation/README.es.md).

## Conceptos

Un informe de resumen responde a una pregunta con una granularidad declarada: una fila por almacén, por producto o por cliente. Decide primero la granularidad; se convierte en el GROUP BY. Después decide qué filas cuentan, que se convierte en WHERE; qué grupos se quedan, que se convierte en HAVING; y cómo recorre el lector el resultado, que se convierte en un ORDER BY con criterio de desempate.

Pon nombre a cada columna calculada, guarda el dinero en céntimos enteros y ordena de forma determinista. Un informe que necesita nombres de otra tabla, como los nombres de producto, usa joins, tema del próximo módulo; estos informes se quedan en una tabla.

## Ejemplos

Movimientos por almacén, productos con poco stock, actividad de clientes sin pedidos cancelados y pedidos grandes:

```sql
SELECT warehouse_id, COUNT(*) FILTER (WHERE reason = 'receipt') AS receipts, COUNT(*) FILTER (WHERE reason = 'sale') AS sales, COUNT(*) FILTER (WHERE reason = 'adjustment') AS adjustments, SUM(quantity) AS net_units FROM stock_movements GROUP BY warehouse_id ORDER BY warehouse_id;
SELECT product_id, SUM(quantity) AS on_hand, COUNT(*) AS movements FROM stock_movements GROUP BY product_id HAVING SUM(quantity) < 20 ORDER BY on_hand, product_id;
SELECT customer_id, COUNT(*) AS orders, MIN(ordered_on) AS first_order, MAX(ordered_on) AS last_order FROM orders WHERE status <> 'cancelled' GROUP BY customer_id ORDER BY orders DESC, customer_id;
SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents, SUM(quantity) AS units FROM order_items GROUP BY order_id HAVING SUM(quantity * unit_price_cents) >= 5000 ORDER BY total_cents DESC;
```

## Resultados esperados

El almacén 1 tiene 6 entradas, 4 ventas, ningún ajuste y 270 unidades netas; el almacén 2 tiene 6 entradas, 3 ventas, 1 ajuste y 148 unidades netas. El informe de poco stock lista el producto 6 con 8 unidades y 1 movimiento, el 10 con 11 y 2, el 4 con 14 y 2, y el 3 con 19 y 2. Los clientes 1 y 2 tienen dos pedidos cada uno, del 2026-01-05 al 2026-01-12 y del 2026-01-07 al 2026-01-28; el cliente 4 tiene uno, el 2026-01-20. Los pedidos 2, 4, 5 y 6 alcanzan 5000 céntimos, con 8470, 7960, 6860 y 5430 céntimos y 3, 4, 6 y 7 unidades.

## Errores comunes

Empezar por las columnas en lugar de la pregunta y la granularidad. Ordenar sin criterio de desempate, de modo que los valores iguales cambian de lugar entre ejecuciones. Dejar un estado o un motivo fuera de una tabla dinámica. Mezclar filtros de fila y filtros de grupo.

## Seguridad

Los informes solo leen datos, pero las personas actúan a partir de ellos. Indica la granularidad, los filtros y la fecha de los datos junto a cada informe compartido.

## Actividad guiada

Construye un informe con una fila por estado de pedido: el número de pedidos, el número de clientes y la primera y la última fecha de pedido, ordenado por número de pedidos de mayor a menor y luego por estado. Escribe la granularidad y los filtros como comentario encima de la consulta.

## Resumen

Elige la granularidad, luego los filtros de fila, los filtros de grupo y el orden; pon nombre a cada columna y mantén el informe determinista.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Trampas del agrupamiento](../grouping-pitfalls/README.es.md)
