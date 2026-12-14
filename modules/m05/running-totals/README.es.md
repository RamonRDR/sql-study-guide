# Totales acumulados y frames

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Calcular agregaciones acumuladas y móviles con frames de ventana

## Prerrequisitos

[Fundamentos de window functions](../window-basics/README.es.md).

## Conceptos

Una agregación con ORDER BY dentro de OVER se vuelve acumulativa: SUM sobre las filas desde el inicio de la partición hasta la fila actual es un total acumulado. PARTITION BY lo reinicia para cada grupo, como el stock de cada producto.

Las filas que cuentan las define el marco de la ventana. Con ORDER BY y sin marco explícito, el valor por defecto es RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW, que incluye todas las filas empatadas con la actual en el orden. Las filas con la misma fecha reciben por tanto el mismo total acumulado. ROWS BETWEEN cuenta filas físicas; con un orden único da un total fila a fila real, y ROWS BETWEEN 1 PRECEDING AND CURRENT ROW da una suma móvil de dos filas.

## Ejemplos

Un total acumulado de los totales de pedido, el stock por producto a lo largo del tiempo, el marco por defecto frente a un marco ROWS y una suma móvil:

```sql
SELECT order_id, total_cents, SUM(total_cents) OVER (ORDER BY order_id) AS running_cents FROM (SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM order_items GROUP BY order_id) AS t ORDER BY order_id;
SELECT product_id, movement_id, quantity, SUM(quantity) OVER (PARTITION BY product_id ORDER BY moved_on, movement_id) AS on_hand FROM stock_movements WHERE product_id IN (1, 4) ORDER BY product_id, movement_id;
SELECT movement_id, moved_on, quantity, SUM(quantity) OVER (ORDER BY moved_on) AS range_total, SUM(quantity) OVER (ORDER BY moved_on, movement_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS rows_total FROM stock_movements WHERE warehouse_id = 1 AND moved_on <= '2026-01-03' ORDER BY movement_id;
SELECT order_id, total_cents, SUM(total_cents) OVER (ORDER BY order_id ROWS BETWEEN 1 PRECEDING AND CURRENT ROW) AS last_two_cents FROM (SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM order_items GROUP BY order_id) AS t ORDER BY order_id;
```

## Resultados esperados

El total acumulado crece 4830, 13300, 16610, 24570, 31430 y 36860. El producto 1 pasa de 50 a 48 unidades y el producto 4 de 15 a 14. En el almacén 1, el marco por defecto da 80 a los dos movimientos del 2026-01-02 y 195 a los dos del 2026-01-03, mientras que el marco ROWS da 50, 80, 95 y 195. La suma móvil de dos pedidos es 4830, 13300, 11780, 11270, 14820 y 12290.

## Errores comunes

Depender del marco RANGE por defecto cuando el orden tiene empates. Ordenar la ventana por una columna no única con ROWS y obtener un total no determinista. Olvidar PARTITION BY y acumular un único total para todos los productos.

## Seguridad

Los totales acumulados solo leen datos. Concilia el último valor acumulado con un SUM simple antes de usarlo en un informe.

## Actividad guiada

Calcula el stock acumulado de cada almacén ordenado por moved_on y movement_id, con un marco ROWS explícito. Después calcula una suma móvil de tres pedidos sobre los totales de pedido.

## Resumen

ORDER BY dentro de OVER vuelve acumulativas las agregaciones; el marco RANGE por defecto agrupa los empates, y un marco ROWS explícito cuenta fila a fila.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Funciones de ranking](../ranking-functions/README.es.md) · [Siguiente: LAG, LEAD y comparaciones entre períodos](../lag-lead/README.es.md)
