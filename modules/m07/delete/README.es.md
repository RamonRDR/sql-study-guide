# DELETE

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Eliminar filas de forma segura y distinguir DELETE, TRUNCATE y DROP

## Prerrequisitos

[UPDATE](../update/README.es.md) y [Eliminar objetos de forma segura](../../m06/dropping-safely/README.es.md).

## Conceptos

DELETE elimina las filas que cumplen su WHERE; sin WHERE, elimina todas las filas pero conserva la tabla. Las claves foráneas protegen las referencias: borrar un padre que filas hijas todavía referencian falla, salvo que la clave se haya declarado con una acción como ON DELETE CASCADE. Para eliminar ese padre, borra antes las hijas, en la misma transacción.

DELETE, TRUNCATE y DROP son distintos. DELETE elimina filas una a una y se puede filtrar. TRUNCATE, en PostgreSQL, vacía tablas enteras de una vez, mucho más rápido en tablas grandes; rechaza una tabla que otras referencian salvo que añadas CASCADE, y es transaccional en PostgreSQL. SQLite no tiene TRUNCATE, pero optimiza un DELETE sin WHERE. DROP elimina la tabla misma.

## Ejemplos

Borra los ajustes y cuenta lo que queda:

```sql
BEGIN;
DELETE FROM stock_movements WHERE reason = 'adjustment';
SELECT reason, COUNT(*) AS movements FROM stock_movements GROUP BY reason ORDER BY reason;
ROLLBACK;
```

Un cliente que todavía tiene pedidos:

```sql
DELETE FROM customers WHERE customer_id = 1;
```

Primero las hijas, después el padre:

```sql
BEGIN;
DELETE FROM order_items WHERE order_id = 4;
DELETE FROM orders WHERE order_id = 4;
SELECT COUNT(*) AS orders FROM orders;
ROLLBACK;
```

Vacía una tabla temporal de carga:

```sql
DROP TABLE IF EXISTS import_staging;
CREATE TEMP TABLE import_staging (line TEXT NOT NULL);
INSERT INTO import_staging (line) VALUES ('a'), ('b'), ('c');
DELETE FROM import_staging;
SELECT COUNT(*) AS staged FROM import_staging;
```

Solo en PostgreSQL, TRUNCATE sobre la tabla de carga. SQLite informa un error de sintaxis:

```sql
DROP TABLE IF EXISTS import_staging;
CREATE TEMP TABLE import_staging (line TEXT NOT NULL);
INSERT INTO import_staging (line) VALUES ('a'), ('b'), ('c');
TRUNCATE import_staging;
```

Solo en PostgreSQL, TRUNCATE sobre una tabla referenciada, dentro de una transacción:

```sql
BEGIN;
TRUNCATE customers;
ROLLBACK;
```

## Resultados esperados

Después de borrar los ajustes, quedan 12 entradas y 7 ventas. Borrar el cliente 1 falla con FOREIGN KEY constraint failed o violates foreign key constraint. Borrar los artículos del pedido 4 y después el pedido 4 deja 5 pedidos. La tabla de carga queda vacía después del DELETE. PostgreSQL la vacía con TRUNCATE, y SQLite informa near "TRUNCATE": syntax error. TRUNCATE customers falla con cannot truncate a table referenced in a foreign key constraint.

## Errores comunes

Ejecutar DELETE sin WHERE. Borrar padres antes que hijas. Usar CASCADE para hacer desaparecer un error. Esperar TRUNCATE en SQLite.

## Seguridad

DELETE es permanente tras el COMMIT. Previsualiza con SELECT, borra dentro de una transacción, comprueba lo que queda y mantén una copia de seguridad de cualquier base de datos que importe. Estos ejemplos deshacen o tocan solo una tabla temporal.

## Actividad guiada

Dentro de una transacción, borra los movimientos de stock del producto inactivo TOL-003 y después el propio producto. Explica por qué importa el orden, comprueba los conteos y deshaz.

## Resumen

DELETE elimina las filas seleccionadas y respeta las claves foráneas; TRUNCATE vacía tablas enteras en PostgreSQL, y DROP elimina la tabla.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: UPDATE](../update/README.es.md) · [Siguiente: UPSERT con ON CONFLICT](../upsert/README.es.md)
