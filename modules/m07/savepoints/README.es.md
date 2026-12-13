# Savepoints y recuperación de errores

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar savepoints para rollback parcial

## Prerrequisitos

[Transacciones y ACID](../transactions/README.es.md).

## Conceptos

Un savepoint marca un punto dentro de una transacción. ROLLBACK TO SAVEPOINT nombre deshace el trabajo hecho después de ese punto y conserva la transacción y el trabajo anterior. RELEASE SAVEPOINT nombre elimina la marca y conserva el trabajo. Ambos motores admiten savepoints con la misma sintaxis; en SQLite, un SAVEPOINT fuera de una transacción también inicia una.

Los savepoints son la forma de recuperarse de un error sin perder toda la transacción. En PostgreSQL, volver a un savepoint creado antes de la sentencia que falló limpia el estado abortado, y la transacción puede continuar. En SQLite la transacción no se aborta, pero el mismo patrón deshace limpiamente cualquier trabajo parcial. Volver a un savepoint que no existe es un error.

## Ejemplos

Deshaz solo el producto y conserva la categoría:

```sql
BEGIN;
INSERT INTO categories (category_id, name) VALUES (5, 'Lighting');
SAVEPOINT before_products;
INSERT INTO products (product_id, sku, name, category_id, supplier_id, unit_price_cents) VALUES (13, 'LGT-001', 'Desk lamp', 5, 1, 2590);
ROLLBACK TO SAVEPOINT before_products;
SELECT (SELECT COUNT(*) FROM categories) AS categories, (SELECT COUNT(*) FROM products) AS products;
ROLLBACK;
```

Conserva ambos liberando el savepoint:

```sql
BEGIN;
INSERT INTO categories (category_id, name) VALUES (5, 'Lighting');
SAVEPOINT before_products;
INSERT INTO products (product_id, sku, name, category_id, supplier_id, unit_price_cents) VALUES (13, 'LGT-001', 'Desk lamp', 5, 1, 2590);
RELEASE SAVEPOINT before_products;
SELECT (SELECT COUNT(*) FROM categories) AS categories, (SELECT COUNT(*) FROM products) AS products;
ROLLBACK;
```

Recupérate de una sentencia que falló y continúa:

```sql
BEGIN;
INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason) VALUES (21, 1, 1, '2026-02-01', -5, 'adjustment');
SAVEPOINT before_move_in;
INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason) VALUES (22, 1, 9, '2026-02-01', 5, 'adjustment');
ROLLBACK TO SAVEPOINT before_move_in;
INSERT INTO stock_movements (movement_id, product_id, warehouse_id, moved_on, quantity, reason) VALUES (22, 1, 2, '2026-02-01', 5, 'adjustment');
SELECT warehouse_id, SUM(quantity) AS on_hand FROM stock_movements WHERE product_id = 1 GROUP BY warehouse_id ORDER BY warehouse_id;
ROLLBACK;
```

Un savepoint que nunca se creó:

```sql
BEGIN;
ROLLBACK TO SAVEPOINT never_created;
ROLLBACK;
```

## Resultados esperados

Después de ROLLBACK TO SAVEPOINT hay 5 categorías y 12 productos; después de RELEASE hay 5 categorías y 13 productos. En el ejemplo de recuperación, el INSERT erróneo falla, la vuelta a before_move_in lo limpia y el INSERT corregido funciona: el stock muestra 43 en el almacén 1 y 5 en el almacén 2 antes del ROLLBACK final. El savepoint inexistente falla con no such savepoint: never_created o savepoint "never_created" does not exist.

## Errores comunes

Esperar que ROLLBACK TO SAVEPOINT termine la transacción. Olvidar que RELEASE no confirma nada. Reutilizar un mismo nombre de savepoint para propósitos distintos. Intentar continuar en PostgreSQL después de un error sin volver a un savepoint.

## Seguridad

Los savepoints no sustituyen a COMMIT ni a ROLLBACK; la transacción externa sigue decidiendo. Estos ejemplos terminan con ROLLBACK.

## Actividad guiada

Dentro de una transacción, inserta tres clientes nuevos, cada uno después de su propio savepoint, donde el segundo reutiliza un correo existente. Recupérate de ese error con el savepoint y comprueba que el primero y el tercero siguen ahí antes de deshacer.

## Resumen

Los savepoints marcan puntos dentro de una transacción; ROLLBACK TO deshace el trabajo posterior, RELEASE lo conserva, y ambos permiten recuperarse de errores.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Transacciones y ACID](../transactions/README.es.md) · [Siguiente: Niveles de aislamiento y anomalías](../isolation-levels/README.es.md)
