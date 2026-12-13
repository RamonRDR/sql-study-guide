# Eliminar objetos de forma segura

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar DROP con IF EXISTS en bases desechables y explicar los efectos irreversibles

## Prerrequisitos

[ALTER TABLE](../alter-table/README.es.md) y [Declarar claves primarias y foráneas](../key-constraints/README.es.md).

## Conceptos

DROP TABLE y DROP VIEW eliminan un objeto y, en el caso de una tabla, todas sus filas. No hay forma de deshacerlo fuera de una transacción o de una copia de seguridad. IF EXISTS convierte un objeto ausente en una operación sin efecto en lugar de un error, lo que hace que los scripts de preparación se puedan volver a ejecutar; sin él, la sentencia falla.

Las dependencias se tratan de formas distintas. PostgreSQL se niega a borrar una tabla de la que depende una vista o una clave foránea, salvo que añadas CASCADE, que también borra las vistas y restricciones dependientes. SQLite borra la tabla y deja atrás las vistas dependientes; fallan la próxima vez que las consultas. Con las claves foráneas activadas, SQLite primero borra todas las filas de la tabla eliminada, así que una fila hija que todavía la referencia con la acción por defecto hace fallar el DROP.

Ambos motores admiten DDL transaccional: un DROP dentro de BEGIN todavía se puede deshacer con ROLLBACK. Aprovéchalo y enumera exactamente lo que borras.

## Ejemplos

IF EXISTS contra una tabla ausente y después el mismo DROP sin él:

```sql
DROP TABLE IF EXISTS ghost_table;
DROP TABLE ghost_table;
```

Una vista sobre una tabla de práctica. SQLite borra la tabla y rompe la vista; PostgreSQL rechaza el DROP:

```sql
DROP VIEW IF EXISTS draft_prices;
DROP TABLE IF EXISTS draft_products;
CREATE TEMP TABLE draft_products (draft_id INTEGER PRIMARY KEY, sku TEXT NOT NULL, name TEXT NOT NULL, unit_price_cents INTEGER NOT NULL, status TEXT NOT NULL DEFAULT 'draft');
INSERT INTO draft_products (draft_id, sku, name, unit_price_cents) VALUES (1, 'NEW-001', 'Desk Lamp', 2590);
CREATE TEMP VIEW draft_prices AS SELECT sku, unit_price_cents FROM draft_products;
DROP TABLE draft_products;
SELECT sku FROM draft_prices;
```

Elimina la vista rota antes de continuar, para que las lecciones siguientes sigan funcionando en la misma conexión. En PostgreSQL la vista todavía existe y también se elimina:

```sql
DROP VIEW IF EXISTS draft_prices;
```

Solo en PostgreSQL, CASCADE elimina también la vista (ejecuta antes la preparación de la vista otra vez):

```sql
DROP TABLE draft_products CASCADE;
SELECT COUNT(*) AS remaining_views FROM pg_views WHERE viewname = 'draft_prices';
```

Borrar un padre que los pagos todavía referencian:

```sql
DROP TABLE IF EXISTS draft_payments;
DROP TABLE IF EXISTS draft_lines;
DROP TABLE IF EXISTS draft_orders;
CREATE TEMP TABLE draft_orders (draft_order_id INTEGER PRIMARY KEY, customer_name TEXT NOT NULL);
CREATE TEMP TABLE draft_lines (draft_order_id INTEGER NOT NULL REFERENCES draft_orders (draft_order_id) ON DELETE CASCADE, line_no INTEGER NOT NULL, sku TEXT NOT NULL, PRIMARY KEY (draft_order_id, line_no));
INSERT INTO draft_orders (draft_order_id, customer_name) VALUES (1, 'Ana Example'), (2, 'Bruno Sample');
INSERT INTO draft_lines (draft_order_id, line_no, sku) VALUES (1, 1, 'CAB-001'), (1, 2, 'OFF-002'), (2, 1, 'STO-001');
CREATE TEMP TABLE draft_payments (payment_id INTEGER PRIMARY KEY, draft_order_id INTEGER NOT NULL REFERENCES draft_orders (draft_order_id), amount_cents INTEGER NOT NULL);
INSERT INTO draft_payments (payment_id, draft_order_id, amount_cents) VALUES (1, 2, 5000);
DROP TABLE draft_orders;
```

## Resultados esperados

DROP TABLE IF EXISTS ghost_table termina sin salida. Sin IF EXISTS, SQLite informa no such table: ghost_table y PostgreSQL informa table "ghost_table" does not exist. SQLite borra draft_products y el SELECT siguiente sobre draft_prices falla con no such table; PostgreSQL se detiene en el DROP con cannot drop table draft_products because other objects depend on it. Después de DROP ... CASCADE, PostgreSQL cuenta 0 vistas llamadas draft_prices. Borrar draft_orders falla en ambos motores: en SQLite con FOREIGN KEY constraint failed y en PostgreSQL con because other objects depend on it.

## Errores comunes

Ejecutar DROP en la conexión o la base de datos equivocada. Usar CASCADE sin enumerar lo que elimina. Suponer que SQLite protege las vistas dependientes. Confiar en IF EXISTS para ocultar una errata en el nombre de la tabla.

## Seguridad

Nunca practiques DROP en una base de datos que importa. Ejecuta estos ejemplos solo en una base de datos desechable, mantén una copia de seguridad antes de cualquier borrado real y prefiere BEGIN ... ROLLBACK mientras compruebas el efecto.

## Actividad guiada

Dentro de BEGIN, borra draft_lines, confirma que la tabla desapareció y después ejecuta ROLLBACK y confirma que volvió. Explica por qué esto funciona en PostgreSQL y SQLite, pero no funcionaría en todos los sistemas de bases de datos.

## Resumen

DROP elimina objetos y datos de forma irreversible fuera de una transacción; IF EXISTS hace que los scripts se puedan volver a ejecutar, y los motores tratan de forma distinta las vistas dependientes y las claves foráneas.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: ALTER TABLE](../alter-table/README.es.md) · [Siguiente: Vistas](../views/README.es.md)
