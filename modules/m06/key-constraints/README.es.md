# Declarar claves primarias y foráneas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Declarar claves y acciones ON DELETE/ON UPDATE, habilitando la verificación de claves foráneas en SQLite

## Prerrequisitos

[Claves primarias](../../m01/primary-keys/README.es.md), [Claves foráneas y relaciones](../../m01/foreign-keys/README.es.md) y [Restricciones UNIQUE y CHECK](../unique-and-check/README.es.md).

## Conceptos

Una PRIMARY KEY identifica cada fila: sus columnas son únicas y, en la práctica, obligatorias. Una clave puede combinar varias columnas, como un pedido y un número de línea. Una FOREIGN KEY, escrita con REFERENCES, exige que cada valor exista en la clave referenciada de otra tabla.

ON DELETE y ON UPDATE eligen qué pasa con las filas hijas cuando cambia la fila padre. NO ACTION, el valor por defecto, y RESTRICT rechazan el cambio mientras existan hijas. CASCADE borra o actualiza también las hijas. SET NULL y SET DEFAULT restablecen la columna de la hija.

SQLite interpreta las claves foráneas, pero solo las aplica después de PRAGMA foreign_keys = ON, que vale para la conexión actual y debe ejecutarse en cada conexión. Las pruebas de humo se ejecutan con ella activada; comprueba la tuya con PRAGMA foreign_keys, que devuelve 1 cuando la aplicación está activa. En SQLite, una clave foránea debe referenciar una tabla de la misma base de datos, así que las tablas temporales de esta lección se referencian entre sí, nunca a las tablas del dataset. PostgreSQL siempre aplica las claves foráneas.

## Ejemplos

Solo en SQLite, activa la aplicación y compruébala:

```sql
PRAGMA foreign_keys = ON;
PRAGMA foreign_keys;
```

Una tabla padre y una tabla hija con clave compuesta y ON DELETE CASCADE:

```sql
DROP TABLE IF EXISTS draft_payments;
DROP TABLE IF EXISTS draft_lines;
DROP TABLE IF EXISTS draft_orders;
CREATE TEMP TABLE draft_orders (draft_order_id INTEGER PRIMARY KEY, customer_name TEXT NOT NULL);
CREATE TEMP TABLE draft_lines (draft_order_id INTEGER NOT NULL REFERENCES draft_orders (draft_order_id) ON DELETE CASCADE, line_no INTEGER NOT NULL, sku TEXT NOT NULL, PRIMARY KEY (draft_order_id, line_no));
INSERT INTO draft_orders (draft_order_id, customer_name) VALUES (1, 'Ana Example'), (2, 'Bruno Sample');
INSERT INTO draft_lines (draft_order_id, line_no, sku) VALUES (1, 1, 'CAB-001'), (1, 2, 'OFF-002'), (2, 1, 'STO-001');
```

Una clave compuesta duplicada y una línea para un pedido que no existe:

```sql
INSERT INTO draft_lines (draft_order_id, line_no, sku) VALUES (1, 2, 'TOL-001');
INSERT INTO draft_lines (draft_order_id, line_no, sku) VALUES (3, 1, 'CAB-002');
```

Borrar un padre se propaga a sus líneas:

```sql
DELETE FROM draft_orders WHERE draft_order_id = 1;
SELECT draft_order_id, line_no, sku FROM draft_lines ORDER BY draft_order_id, line_no;
```

Una tabla de pagos con la acción por defecto bloquea el borrado de su pedido (ejecuta antes la preparación otra vez):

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
DELETE FROM draft_orders WHERE draft_order_id = 2;
```

## Resultados esperados

PRAGMA foreign_keys devuelve 1. La línea duplicada (1, 2) falla: SQLite informa UNIQUE constraint failed: draft_lines.draft_order_id, draft_lines.line_no y PostgreSQL informa duplicate key value violates unique constraint. La línea del pedido 3 falla con FOREIGN KEY constraint failed en SQLite y violates foreign key constraint en PostgreSQL. Después de borrar el pedido 1, solo queda la línea (2, 1, STO-001). Borrar el pedido 2 mientras un pago lo referencia falla con los mismos errores de clave foránea.

## Errores comunes

Olvidar PRAGMA foreign_keys = ON en SQLite y creer que las claves se aplican. Usar CASCADE donde hay que conservar el historial. Referenciar una columna que no es clave primaria ni única. Borrar y recrear tablas en el orden equivocado, padres antes que hijas.

## Seguridad

CASCADE borra filas que no nombraste. Úsalo solo cuando las filas hijas no tienen sentido sin el padre, y pruébalo antes en una copia desechable. En esta lección solo toca tablas temporales.

## Actividad guiada

Cambia draft_lines para que borrar un pedido ponga draft_order_id en NULL en lugar de propagar, y explica por qué eso entra en conflicto con la clave primaria compuesta. Después diseña una tabla draft_shipments que referencia draft_orders con ON DELETE RESTRICT.

## Resumen

Las claves primarias identifican filas y las claves foráneas protegen referencias; ON DELETE elige entre bloquear y propagar cambios, y SQLite solo aplica las claves foráneas con PRAGMA foreign_keys = ON.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Restricciones UNIQUE y CHECK](../unique-and-check/README.es.md) · [Siguiente: ALTER TABLE](../alter-table/README.es.md)
