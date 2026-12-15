# Análisis con window functions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Construir rankings, totales acumulados y comparaciones entre períodos para datos de inventario

## Prerrequisitos

[Funciones de ranking](../../modules/m05/ranking-functions/README.es.md) · [Totales acumulados y frames](../../modules/m05/running-totals/README.es.md) · [LAG, LEAD y comparaciones entre períodos](../../modules/m05/lag-lead/README.es.md).

## Escenario

El responsable de ventas quiere ver qué productos lideran cada categoría, cómo se acumulan los ingresos día a día, cómo evolucionó el stock de un producto y la cuota de ingresos de cada cliente, todo sin perder las filas de detalle. Las window functions responden cada pregunta con una sola consulta.

## Tareas

1. Clasifica los productos de cada categoría por los ingresos de los pedidos no cancelados.
2. Para cada fecha de pedido, muestra los ingresos del día, el total acumulado y la variación respecto a la fecha de pedido anterior.
3. Muestra el saldo de stock de CAB-001 después de cada movimiento.
4. Muestra los ingresos de cada cliente y su porcentaje del total, redondeado a un decimal.

## Resultados esperados

Ranking de productos:

```sql
WITH product_sales AS (SELECT p.category_id, p.sku, SUM(oi.quantity * oi.unit_price_cents) AS revenue_cents FROM order_items AS oi JOIN orders AS o ON o.order_id = oi.order_id JOIN products AS p ON p.product_id = oi.product_id WHERE o.status <> 'cancelled' GROUP BY p.category_id, p.sku) SELECT category_id, sku, revenue_cents, RANK() OVER (PARTITION BY category_id ORDER BY revenue_cents DESC) AS category_rank FROM product_sales ORDER BY category_id, category_rank, sku;
```

```text
1 | CAB-001 | 3870 | 1
1 | CAB-003 | 2190 | 2
1 | CAB-002 | 1690 | 3
2 | TOL-001 | 3490 | 1
2 | TOL-002 | 2300 | 2
3 | OFF-003 | 4980 | 1
3 | OFF-002 | 2370 | 2
3 | OFF-001 | 2250 | 3
4 | STO-002 | 4140 | 1
4 | STO-003 | 1620 | 2
```

Ingresos diarios, total acumulado y variación:

```sql
WITH daily AS (SELECT o.ordered_on, SUM(oi.quantity * oi.unit_price_cents) AS revenue_cents FROM orders AS o JOIN order_items AS oi ON oi.order_id = o.order_id WHERE o.status <> 'cancelled' GROUP BY o.ordered_on) SELECT ordered_on, revenue_cents, SUM(revenue_cents) OVER (ORDER BY ordered_on ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_cents, revenue_cents - LAG(revenue_cents) OVER (ORDER BY ordered_on) AS change_cents FROM daily ORDER BY ordered_on;
```

```text
2026-01-05 | 4830 | 4830 | NULL
2026-01-07 | 8470 | 13300 | 3640
2026-01-12 | 3310 | 16610 | -5160
2026-01-20 | 6860 | 23470 | 3550
2026-01-28 | 5430 | 28900 | -1430
```

Saldo de stock del producto 1:

```sql
SELECT movement_id, moved_on, quantity, SUM(quantity) OVER (ORDER BY moved_on, movement_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS balance FROM stock_movements WHERE product_id = 1 ORDER BY moved_on, movement_id;
```

```text
1 | 2026-01-02 | 50 | 50
12 | 2026-01-05 | -2 | 48
```

Cuota de ingresos por cliente:

```sql
WITH customer_revenue AS (SELECT o.customer_id, SUM(oi.quantity * oi.unit_price_cents) AS revenue_cents FROM orders AS o JOIN order_items AS oi ON oi.order_id = o.order_id WHERE o.status <> 'cancelled' GROUP BY o.customer_id) SELECT customer_id, revenue_cents, ROUND(100.0 * revenue_cents / SUM(revenue_cents) OVER (), 1) AS share_percent FROM customer_revenue ORDER BY revenue_cents DESC, customer_id;
```

```text
2 | 13900 | 48.1
1 | 8140 | 28.2
4 | 6860 | 23.7
```

## Validación

Tus consultas superan la validación cuando devuelven exactamente estas filas. La primera variación es NULL, mostrada como valor vacío en psql, porque la primera fecha no tiene fila anterior. El total acumulado termina en 28900, el mismo total de la conciliación del proyecto de informes, y las cuotas suman 100.

## Solución de referencia

Las consultas de arriba son una solución de referencia. Intenta escribir las tuyas primero y compáralas en los detalles que cambian los resultados: el frame del total acumulado, los empates del ranking y el uso de 100.0 para evitar la división entera.

## Rúbrica

- Corrección, 40%: todos los resultados coinciden, incluida la variación NULL y el orden de los empates.
- Diseño de ventanas, 30%: particiones, orden y frames son explícitos y corresponden a la pregunta.
- Legibilidad, 20%: las common table expressions separan la agregación de las ventanas.
- Comprobaciones cruzadas, 10%: los totales se comparan con una consulta independiente.

## Seguridad

Trabaja solo en tu base de práctica desechable. El proyecto solo lee el dataset.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Procesamiento de pedidos con transacciones](../order-processing-transactions/README.es.md) · [Siguiente: Migración y refactorización de esquema](../schema-migration-refactoring/README.es.md)
