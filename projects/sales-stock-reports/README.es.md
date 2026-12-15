# Informes de ventas e inventario

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Producir informes verificados de ventas e inventario con joins y agregación

## Prerrequisitos

[LEFT JOIN y coincidencias ausentes](../../modules/m04/left-join/README.es.md) · [Construir informes de resumen](../../modules/m03/summary-reports/README.es.md).

## Escenario

El equipo de operaciones quiere tres informes periódicos a partir del dataset de inventario: ventas por categoría, ingresos por cliente y productos con poco stock. Los informes que se contradicen destruyen la confianza, así que el proyecto termina con una conciliación que demuestra que los totales coinciden.

## Tareas

1. Crea la vista report_category_sales con unidades e ingresos por categoría, contando todos los pedidos que no están cancelados.
2. Crea la vista report_customer_revenue con el número de pedidos y los ingresos de cada cliente, incluidos los clientes sin pedidos, que deben aparecer con 0.
3. Crea la vista report_stock_on_hand con el stock de cada producto, calculado a partir de los movimientos, con 0 para los productos sin movimientos.
4. Lista los productos con menos de 20 unidades en stock.
5. Concilia: los ingresos totales por categoría, por cliente y directamente desde los pedidos deben ser el mismo número.

## Resultados esperados

Ejecuta los informes y la conciliación:

```sql
SELECT category, units, revenue_cents FROM report_category_sales ORDER BY revenue_cents DESC, category;
SELECT customer_id, name, orders, revenue_cents FROM report_customer_revenue ORDER BY revenue_cents DESC, customer_id;
SELECT sku, on_hand FROM report_stock_on_hand WHERE on_hand < 20 ORDER BY on_hand, sku;
SELECT (SELECT SUM(revenue_cents) FROM report_category_sales) AS by_category, (SELECT SUM(revenue_cents) FROM report_customer_revenue) AS by_customer, (SELECT SUM(oi.quantity * oi.unit_price_cents) FROM order_items AS oi JOIN orders AS o ON o.order_id = oi.order_id WHERE o.status <> 'cancelled') AS from_orders;
```

```text
Office Supplies | 10 | 9600
Cables | 5 | 7750
Hand Tools | 3 | 5790
Storage | 9 | 5760

2 | Bruno Sample | 2 | 13900
1 | Ana Example | 2 | 8140
4 | Diego Test | 1 | 6860
3 | Carla Demo | 0 | 0
5 | Elena Mock | 0 | 0

TOL-003 | 8
STO-001 | 11
TOL-001 | 14
CAB-003 | 19

28900 | 28900 | 28900
```

## Validación

Los informes superan la validación cuando devuelven exactamente las filas de arriba. La conciliación es la comprobación clave: tres caminos independientes hacia los ingresos totales devuelven 28900 céntimos. El único pedido de Carla está cancelado y Elena no tiene pedidos; ambas aparecen con 0, lo que solo funciona si el filtro de estado está en la condición del join y no en el WHERE.

## Solución de referencia

Intenta las tareas antes de leer esto:

```sql
DROP VIEW IF EXISTS report_category_sales;
DROP VIEW IF EXISTS report_customer_revenue;
DROP VIEW IF EXISTS report_stock_on_hand;
CREATE VIEW report_category_sales AS SELECT c.name AS category, SUM(oi.quantity) AS units, SUM(oi.quantity * oi.unit_price_cents) AS revenue_cents FROM order_items AS oi JOIN orders AS o ON o.order_id = oi.order_id JOIN products AS p ON p.product_id = oi.product_id JOIN categories AS c ON c.category_id = p.category_id WHERE o.status <> 'cancelled' GROUP BY c.category_id, c.name;
CREATE VIEW report_customer_revenue AS SELECT cu.customer_id, cu.name, COUNT(DISTINCT o.order_id) AS orders, COALESCE(SUM(oi.quantity * oi.unit_price_cents), 0) AS revenue_cents FROM customers AS cu LEFT JOIN orders AS o ON o.customer_id = cu.customer_id AND o.status <> 'cancelled' LEFT JOIN order_items AS oi ON oi.order_id = o.order_id GROUP BY cu.customer_id, cu.name;
CREATE VIEW report_stock_on_hand AS SELECT p.sku, p.name, COALESCE(SUM(m.quantity), 0) AS on_hand FROM products AS p LEFT JOIN stock_movements AS m ON m.product_id = p.product_id GROUP BY p.product_id, p.sku, p.name;
```

## Rúbrica

- Corrección, 40%: todos los informes coinciden, incluidos los clientes con 0 ingresos.
- Conciliación, 25%: los tres totales coinciden y sabes explicar por qué un filtro en el WHERE eliminaría a Carla y a Elena.
- Claridad, 20%: las vistas tienen nombres de columna significativos, las unidades son explícitas y cada informe tiene un ORDER BY determinista.
- Reutilización, 15%: los informes leen de las vistas en lugar de repetir los joins.

## Seguridad

Trabaja solo en tu base de práctica desechable. El proyecto solo lee el dataset y crea tres vistas, eliminadas primero. Las vistas dependen de tablas del dataset, así que elimínalas antes de volver a cargar schema.sql y seed.sql:

```sql
DROP VIEW IF EXISTS report_category_sales;
DROP VIEW IF EXISTS report_customer_revenue;
DROP VIEW IF EXISTS report_stock_on_hand;
```

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Base de catálogo de inventario](../inventory-catalog-database/README.es.md) · [Siguiente: Limpieza y validación de datos](../data-cleanup-validation/README.es.md)
