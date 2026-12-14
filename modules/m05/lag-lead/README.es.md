# LAG, LEAD y comparaciones entre períodos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar filas con valores anteriores y siguientes

## Prerrequisitos

[Fundamentos de window functions](../window-basics/README.es.md).

## Conceptos

LAG devuelve un valor de una fila anterior de la ventana y LEAD de una fila siguiente, por defecto a una fila de distancia. Con PARTITION BY la búsqueda queda dentro de cada partición, así que el siguiente pedido de un cliente nunca viene de otro cliente. La primera fila no tiene fila anterior y recibe NULL, salvo que se pase un valor por defecto como tercer argumento.

Comparar una fila con su vecina responde a preguntas de periodo: el cambio desde el pedido anterior, los días entre pedidos, el próximo evento previsto. La aritmética de fechas cambia según el motor: SQLite resta valores de julianday y devuelve un número de días en coma flotante, mientras que PostgreSQL resta valores DATE y devuelve un entero.

## Ejemplos

La fecha del pedido anterior, el siguiente pedido de cada cliente y el cambio desde el total anterior con un valor por defecto:

```sql
SELECT order_id, ordered_on, LAG(ordered_on) OVER (ORDER BY ordered_on, order_id) AS previous_order FROM orders ORDER BY order_id;
SELECT customer_id, order_id, LEAD(order_id) OVER (PARTITION BY customer_id ORDER BY ordered_on) AS next_order FROM orders ORDER BY customer_id, order_id;
SELECT order_id, total_cents, total_cents - LAG(total_cents, 1, 0) OVER (ORDER BY order_id) AS change_cents FROM (SELECT order_id, SUM(quantity * unit_price_cents) AS total_cents FROM order_items GROUP BY order_id) AS t ORDER BY order_id;
```

Días desde el pedido anterior, en SQLite y en PostgreSQL:

```sql
SELECT order_id, julianday(ordered_on) - julianday(LAG(ordered_on) OVER (ORDER BY ordered_on, order_id)) AS days_since_previous FROM orders ORDER BY order_id;
SELECT order_id, ordered_on - LAG(ordered_on) OVER (ORDER BY ordered_on, order_id) AS days_since_previous FROM orders ORDER BY order_id;
```

## Resultados esperados

El pedido 1 no tiene pedido anterior, así que LAG devuelve NULL; cada pedido siguiente muestra la fecha del anterior. El pedido 1 del cliente 1 va seguido del pedido 3, el pedido 2 del cliente 2 del pedido 6, y el último pedido de cada cliente tiene NULL. La columna de cambio es 4830, 3640, -5160, 4650, -1100 y -1430; el valor por defecto 0 hace que el primer cambio sea igual al primer total. Los intervalos son NULL, 2, 5, 3, 5 y 8 días: 2.0, 5.0 y así sucesivamente en SQLite, y 2, 5 y así sucesivamente en PostgreSQL.

## Errores comunes

Olvidar PARTITION BY y comparar filas de clientes distintos. Ordenar la ventana de forma distinta al resultado y malinterpretar la fila anterior. Tratar el NULL de la primera fila como cero sin indicarlo.

## Seguridad

Estas funciones solo leen datos. Indica en cualquier informe el orden usado para anterior y siguiente, porque define la comparación.

## Actividad guiada

Para cada movimiento de stock del producto 1, devuelve la cantidad y la cantidad del movimiento anterior del mismo producto. Después calcula los días entre movimientos consecutivos en el motor que uses.

## Resumen

LAG y LEAD leen filas anteriores y siguientes dentro de la ventana; particiónalas por entidad, elige los valores por defecto explícitamente y cuida la aritmética de fechas de cada motor.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Totales acumulados y frames](../running-totals/README.es.md)
