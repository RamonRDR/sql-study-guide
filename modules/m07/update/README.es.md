# UPDATE

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Actualizar filas de forma segura con WHERE y verificar las filas afectadas

## Prerrequisitos

[INSERT](../insert/README.es.md) y [Filtrar con WHERE](../../m02/where-filters/README.es.md).

## Conceptos

UPDATE cambia columnas en las filas que cumplen su WHERE. Sin WHERE, cambia todas las filas de la tabla, lo que rara vez es lo deseado. Antes de un UPDATE, ejecuta un SELECT con el mismo WHERE para ver exactamente qué filas van a cambiar y, después, comprueba el número de filas cambiadas: psql lo muestra como UPDATE n, y la función changes() de SQLite lo devuelve.

El nuevo valor puede usar el anterior, como en unit_price_cents + 50, y el WHERE puede usar una subconsulta para elegir filas según datos de otra tabla. Las restricciones se aplican como en INSERT: un update que viola un CHECK o una clave foránea se rechaza por completo.

## Ejemplos

Previsualiza primero las filas:

```sql
SELECT sku, unit_price_cents FROM products WHERE category_id = 3 ORDER BY sku;
```

Sube el precio del material de oficina y comprueba el resultado:

```sql
BEGIN;
UPDATE products SET unit_price_cents = unit_price_cents + 50 WHERE category_id = 3;
SELECT sku, unit_price_cents FROM products WHERE category_id = 3 ORDER BY sku;
ROLLBACK;
```

Solo en SQLite, cuenta las filas cambiadas:

```sql
BEGIN;
UPDATE products SET unit_price_cents = unit_price_cents + 50 WHERE category_id = 3;
SELECT changes() AS changed_rows;
ROLLBACK;
```

Qué pasa sin WHERE:

```sql
BEGIN;
UPDATE products SET active = 0;
SELECT COUNT(*) AS active_products FROM products WHERE active = 1;
ROLLBACK;
```

Envía los pedidos pendientes de Ana Example, elegidos con una subconsulta:

```sql
BEGIN;
UPDATE orders SET status = 'shipped' WHERE status = 'pending' AND customer_id IN (SELECT customer_id FROM customers WHERE name = 'Ana Example');
SELECT order_id, status FROM orders WHERE status = 'pending' ORDER BY order_id;
ROLLBACK;
```

Un valor que viola una restricción CHECK:

```sql
UPDATE orders SET status = 'lost' WHERE order_id = 3;
```

## Resultados esperados

La vista previa muestra OFF-001 450, OFF-002 790 y OFF-003 2490; después del update son 500, 840 y 2540, y changes() devuelve 3. Sin WHERE todos los productos quedan inactivos, así que el conteo de activos es 0. Después del update con subconsulta, solo el pedido 6 sigue pendiente. El estado lost falla con CHECK constraint failed o violates check constraint. Cada ROLLBACK restaura los datos originales.

## Errores comunes

Olvidar el WHERE. Escribir un WHERE que abarca más filas de las previstas, por ejemplo por un nombre que no es único. No comprobar el número de filas cambiadas. Actualizar una clave que otras tablas referencian.

## Seguridad

Previsualiza con SELECT, ejecuta el UPDATE dentro de una transacción, comprueba el conteo y las filas y solo entonces decide entre COMMIT y ROLLBACK. Estos ejemplos siempre deshacen.

## Actividad guiada

Dentro de una transacción, marca el producto TOL-003 como activo otra vez y reduce su precio un 10 por ciento con aritmética entera. Previsualiza, actualiza, comprueba el número de filas cambiadas y deshaz.

## Resumen

UPDATE cambia las filas que selecciona su WHERE; previsualízalas, comprueba el conteo y mantén el cambio dentro de una transacción hasta verificarlo.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: INSERT](../insert/README.es.md) · [Siguiente: DELETE](../delete/README.es.md)
