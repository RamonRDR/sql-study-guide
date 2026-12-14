# RETURNING

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Devolver filas modificadas con RETURNING

## Prerrequisitos

[UPSERT con ON CONFLICT](../upsert/README.es.md).

## Conceptos

RETURNING hace que INSERT, UPDATE y DELETE devuelvan las filas que cambiaron, como lo haría una consulta. Muestra claves generadas y defaults justo después de un insert, los nuevos valores después de un update y las filas eliminadas después de un delete, sin una segunda consulta y sin adivinar qué filas se vieron afectadas. SQLite lo admite desde la versión 3.35.

Dos límites importan. El orden de las filas devueltas no está garantizado, así que no dependas de él cuando cambian varias filas. En PostgreSQL, una sentencia que modifica datos con RETURNING puede ser una common table expression cuyas filas lee la consulta principal; SQLite no permite DELETE, INSERT ni UPDATE dentro de una CTE.

## Ejemplos

Insert, update y delete con RETURNING, después ROLLBACK:

```sql
BEGIN;
INSERT INTO products (product_id, sku, name, category_id, supplier_id, unit_price_cents) VALUES (13, 'CAB-004', 'USB-C cable 3 m', 1, 2, 1990) RETURNING product_id, sku, active;
UPDATE products SET unit_price_cents = unit_price_cents + 50 WHERE sku = 'OFF-001' RETURNING sku, unit_price_cents;
DELETE FROM stock_movements WHERE movement_id = 20 RETURNING movement_id, product_id, quantity;
ROLLBACK;
```

Un upsert que devuelve la fila final:

```sql
DROP TABLE IF EXISTS stock_levels;
CREATE TEMP TABLE stock_levels (product_id INTEGER PRIMARY KEY, on_hand INTEGER NOT NULL);
INSERT INTO stock_levels (product_id, on_hand) VALUES (1, 40), (2, 15);
INSERT INTO stock_levels (product_id, on_hand) VALUES (1, 10) ON CONFLICT (product_id) DO UPDATE SET on_hand = stock_levels.on_hand + excluded.on_hand RETURNING product_id, on_hand;
```

Solo en PostgreSQL, cuenta con una CTE las filas que eliminó un DELETE. SQLite informa un error de sintaxis:

```sql
BEGIN;
WITH removed AS (DELETE FROM stock_movements WHERE reason = 'adjustment' RETURNING product_id) SELECT COUNT(*) AS removed_rows FROM removed;
ROLLBACK;
```

## Resultados esperados

El insert devuelve 13, CAB-004 y active 1. El update devuelve OFF-001 con 500. El delete devuelve el movimiento 20 del producto 6 con cantidad 8. El upsert devuelve el producto 1 con 50. PostgreSQL cuenta 1 ajuste eliminado; SQLite informa un error de sintaxis.

## Errores comunes

Esperar las filas de RETURNING en un orden concreto. Ejecutar un segundo SELECT para encontrar una clave generada en lugar de devolverla. Usar una CTE que modifica datos en SQLite.

## Seguridad

RETURNING no cambia lo que hace la sentencia; el cambio ocurre igual. Mantén estos ejemplos dentro de transacciones que se deshacen.

## Actividad guiada

Dentro de una transacción, borra todos los movimientos de venta del almacén 2 con RETURNING y usa las filas devueltas para decir qué productos se vieron afectados. Después deshaz.

## Resumen

RETURNING muestra las filas que cambió una modificación; su orden no está garantizado, y solo PostgreSQL permite que una modificación alimente una CTE.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: UPSERT con ON CONFLICT](../upsert/README.es.md) · [Siguiente: Transacciones y ACID](../transactions/README.es.md)
