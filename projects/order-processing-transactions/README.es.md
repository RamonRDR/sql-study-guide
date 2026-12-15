# Procesamiento de pedidos con transacciones

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Procesar pedidos de forma atómica, descontando inventario y revirtiendo ante fallos

## Prerrequisitos

[Savepoints y recuperación de errores](../../modules/m07/savepoints/README.es.md) · [RETURNING](../../modules/m07/returning/README.es.md).

## Escenario

La tienda necesita aceptar pedidos sin vender nunca un stock que no tiene. Un pedido inserta una fila en orders, sus artículos, un movimiento de stock y un descuento en stock_levels, una tabla que guarda el stock actual con un CHECK que impide que baje de cero. O todo esto ocurre, o no ocurre nada.

## Tareas

1. Crea stock_levels a partir de los movimientos de stock, con un CHECK que impida que on_hand sea negativo.
2. En una transacción, crea el pedido 7 del cliente 5 con tres paquetes de notas adhesivas OFF-001, descuenta el stock con UPDATE ... RETURNING para ver el nuevo nivel, registra el movimiento de venta y confirma.
3. En otra transacción, intenta el pedido 8 con veinte cables HDMI CAB-003, más que los 19 en stock, y deshazlo cuando falle la actualización del stock.
4. Comprueba que el pedido 7 existe con su total, que el pedido 8 no dejó rastro y que stock_levels sigue de acuerdo con los movimientos.

## Resultados esperados

Script inicial:

```sql
DROP TABLE IF EXISTS stock_levels;
CREATE TABLE stock_levels (product_id INTEGER PRIMARY KEY REFERENCES products (product_id), on_hand INTEGER NOT NULL CHECK (on_hand >= 0));
INSERT INTO stock_levels (product_id, on_hand) SELECT p.product_id, COALESCE(SUM(m.quantity), 0) FROM products AS p LEFT JOIN stock_movements AS m ON m.product_id = p.product_id GROUP BY p.product_id;
```

El pedido correcto:

```sql
BEGIN;
INSERT INTO orders (order_id, customer_id, ordered_on, status) VALUES (7, 5, '2026-02-02', 'pending');
INSERT INTO order_items (order_id, product_id, quantity, unit_price_cents) SELECT 7, product_id, 3, unit_price_cents FROM products WHERE sku = 'OFF-001';
UPDATE stock_levels SET on_hand = on_hand - 3 WHERE product_id = (SELECT product_id FROM products WHERE sku = 'OFF-001') RETURNING product_id, on_hand;
INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason) VALUES (21, 7, 1, '2026-02-02', -3, 'sale');
COMMIT;
```

El pedido que debe fallar:

```sql
BEGIN;
INSERT INTO orders (order_id, customer_id, ordered_on, status) VALUES (8, 5, '2026-02-03', 'pending');
INSERT INTO order_items (order_id, product_id, quantity, unit_price_cents) SELECT 8, product_id, 20, unit_price_cents FROM products WHERE sku = 'CAB-003';
UPDATE stock_levels SET on_hand = on_hand - 20 WHERE product_id = (SELECT product_id FROM products WHERE sku = 'CAB-003') RETURNING product_id, on_hand;
ROLLBACK;
```

Las comprobaciones después de las dos transacciones:

```sql
SELECT o.order_id, o.status, SUM(oi.quantity * oi.unit_price_cents) AS total_cents FROM orders AS o JOIN order_items AS oi ON oi.order_id = o.order_id WHERE o.order_id IN (7, 8) GROUP BY o.order_id, o.status ORDER BY o.order_id;
SELECT s.product_id, s.on_hand, (SELECT SUM(m.quantity) FROM stock_movements AS m WHERE m.product_id = s.product_id) AS from_movements FROM stock_levels AS s WHERE s.product_id IN (3, 7) ORDER BY s.product_id;
```

```text
7 | pending | 1350

3 | 19 | 19
7 | 92 | 92
```

## Validación

El UPDATE del pedido 7 devuelve el producto 7 con 92 unidades restantes. El UPDATE del pedido 8 falla con CHECK constraint failed en SQLite y con violates check constraint stock_levels_on_hand_check en PostgreSQL, y tras el ROLLBACK desaparecen el pedido, su artículo y el cambio de stock. Las comprobaciones devuelven solo el pedido 7, con un total de 1350 céntimos, y stock_levels coincide con los movimientos de ambos productos. En psql, ejecuta la transacción que falla con ON_ERROR_STOP desactivado, para que el ROLLBACK se siga ejecutando.

## Solución de referencia

El script inicial y las dos transacciones de arriba son la solución de referencia. Como ampliación, reescribe el pedido para que la comprobación de stock ocurra antes de cualquier insert, y compara qué versión es más fácil de mantener correcta cuando llegan varios pedidos a la vez.

## Rúbrica

- Atomicidad, 40%: el pedido fallido no deja pedido, artículo ni cambio de stock.
- Corrección, 30%: el pedido 7 y ambos niveles de stock coinciden exactamente.
- Evidencia, 20%: RETURNING y las comprobaciones finales muestran el efecto de cada paso.
- Explicación, 10%: sabes explicar dónde SQLite y PostgreSQL se comportan distinto después del error.

## Seguridad

Trabaja solo en tu base de práctica desechable. El pedido correcto modifica orders, order_items y stock_movements. Para empezar de nuevo, elimina primero stock_levels, porque su clave foránea impediría que schema.sql elimine products, y luego vuelve a cargar schema.sql y seed.sql:

```sql
DROP TABLE IF EXISTS stock_levels;
```

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Limpieza y validación de datos](../data-cleanup-validation/README.es.md) · [Siguiente: Análisis con window functions](../window-analytics/README.es.md)
