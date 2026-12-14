# Transacciones y ACID

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Agrupar sentencias con BEGIN, COMMIT y ROLLBACK y explicar ACID

## Prerrequisitos

[DELETE](../delete/README.es.md).

## Conceptos

Una transacción agrupa sentencias en una unidad. BEGIN la inicia, COMMIT hace permanentes todos sus cambios y ROLLBACK los descarta todos. Fuera de una transacción explícita, cada sentencia se ejecuta en la suya propia.

ACID nombra las garantías. Atomicidad: todos los cambios de una transacción ocurren o no ocurre ninguno. Consistencia: las restricciones se cumplen cuando confirma. Aislamiento: las transacciones concurrentes no ven el trabajo inacabado de las demás. Durabilidad: los cambios confirmados sobreviven a una caída.

Una transferencia de stock necesita dos filas, una que sale de un almacén y otra que llega a otro; con una transacción, nadie ve solo la mitad. Cuando una sentencia falla dentro de una transacción, los motores difieren. PostgreSQL marca toda la transacción como fallida y rechaza cada sentencia siguiente con current transaction is aborted hasta que ejecutes ROLLBACK. SQLite deshace solo la sentencia que falló, mantiene la transacción abierta con los cambios anteriores y deja la decisión en tus manos.

## Ejemplos

El stock del producto 1 por almacén:

```sql
SELECT warehouse_id, SUM(quantity) AS on_hand FROM stock_movements WHERE product_id = 1 GROUP BY warehouse_id ORDER BY warehouse_id;
```

Una transferencia dentro de una transacción, comprobada y después deshecha:

```sql
BEGIN;
INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason) VALUES (21, 1, 1, '2026-02-01', -5, 'adjustment');
INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason) VALUES (22, 1, 2, '2026-02-01', 5, 'adjustment');
SELECT warehouse_id, SUM(quantity) AS on_hand FROM stock_movements WHERE product_id = 1 GROUP BY warehouse_id ORDER BY warehouse_id;
ROLLBACK;
SELECT warehouse_id, SUM(quantity) AS on_hand FROM stock_movements WHERE product_id = 1 GROUP BY warehouse_id ORDER BY warehouse_id;
```

Una transferencia cuya segunda fila cita un almacén que no existe:

```sql
BEGIN;
INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason) VALUES (21, 1, 1, '2026-02-01', -5, 'adjustment');
INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason) VALUES (22, 1, 9, '2026-02-01', 5, 'adjustment');
SELECT warehouse_id, SUM(quantity) AS on_hand FROM stock_movements WHERE product_id = 1 GROUP BY warehouse_id ORDER BY warehouse_id;
ROLLBACK;
```

## Resultados esperados

El producto 1 tiene 48 unidades, todas en el almacén 1. Dentro de la transacción la transferencia muestra 43 en el almacén 1 y 5 en el almacén 2; después del ROLLBACK la consulta devuelve 48 otra vez. En la transferencia que falla, el segundo INSERT falla con un error de clave foránea. SQLite todavía muestra entonces 43 en el almacén 1, porque el primer INSERT sigue en la transacción abierta. PostgreSQL rechaza el SELECT con current transaction is aborted, commands ignored until end of transaction block. En ambos, ROLLBACK restaura 48.

## Errores comunes

Suponer que sentencias separadas forman una unidad sin BEGIN. Ejecutar COMMIT en SQLite después de un error sin comprobar lo que quedó. Seguir enviando sentencias a una transacción abortada de PostgreSQL. Dejar una transacción abierta.

## Seguridad

Mantén las transacciones cortas y termina cada una con COMMIT o ROLLBACK. Los ejemplos deshacen, así que el dataset no cambia.

## Actividad guiada

Escribe una transacción que cancele el pedido 6: cambia su estado y devuelve sus artículos como movimientos de entrada. Comprueba el resultado dentro de la transacción y deshaz. Explica qué quedaría en cada motor si una sentencia fallara.

## Resumen

BEGIN, COMMIT y ROLLBACK convierten varias sentencias en una unidad atómica; después de un error, PostgreSQL aborta la transacción mientras que SQLite la mantiene abierta.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: RETURNING](../returning/README.es.md) · [Siguiente: Savepoints y recuperación de errores](../savepoints/README.es.md)
