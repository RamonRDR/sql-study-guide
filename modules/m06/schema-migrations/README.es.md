# Fundamentos de migración de esquema

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Escribir scripts de migración ordenados y reversibles y registrar versiones del esquema

## Prerrequisitos

[ALTER TABLE](../alter-table/README.es.md) y [Eliminar objetos de forma segura](../dropping-safely/README.es.md).

## Conceptos

Una migración es un script numerado que lleva un esquema de una versión a la siguiente. Aplicar los scripts en orden reconstruye el mismo esquema en cualquier base de datos: el portátil de quien desarrolla, un servidor de pruebas o producción. Cada migración tiene una parte up, que hace el cambio, y, cuando es posible, una parte down, que lo revierte.

Registra lo aplicado en una tabla de versiones, como schema_migrations con clave primaria en version. Inserta la versión en la misma transacción que el cambio; ambos motores admiten DDL transaccional, así que ROLLBACK deshace el cambio y el registro juntos. Detente en el primer error y ejecuta ROLLBACK tú mismo. PostgreSQL se niega a confirmar una transacción después de un error, y su COMMIT entonces la deshace; SQLite deshace solo la sentencia que falló y mantiene la transacción abierta, así que un COMMIT conservaría las sentencias que tuvieron éxito, por ejemplo una columna nueva sin su registro de versión. La clave primaria hace que una segunda aplicación de la misma versión falle en lugar de cambiar el esquema dos veces en silencio.

Mantén las migraciones pequeñas, nunca edites una que ya se aplicó en otro lugar y crea una nueva en su lugar. Algunos cambios no son reversibles: una migración down no recupera los datos de una columna eliminada.

## Ejemplos

La migración 1 crea la tabla de versiones y una tabla supplier_notes. Las dos primeras sentencias solo reinician esta práctica; una migración real nunca borra la tabla de versiones:

```sql
BEGIN;
DROP TABLE IF EXISTS schema_migrations;
DROP TABLE IF EXISTS supplier_notes;
CREATE TEMP TABLE schema_migrations (version INTEGER PRIMARY KEY, description TEXT NOT NULL);
CREATE TEMP TABLE supplier_notes (note_id INTEGER PRIMARY KEY, supplier_id INTEGER NOT NULL, note TEXT NOT NULL);
INSERT INTO schema_migrations (version, description) VALUES (1, 'create supplier_notes');
COMMIT;
```

Migración 2, up: añade una columna y registra la versión:

```sql
BEGIN;
ALTER TABLE supplier_notes ADD COLUMN reviewed INTEGER NOT NULL DEFAULT 0;
INSERT INTO schema_migrations (version, description) VALUES (2, 'add supplier_notes.reviewed');
COMMIT;
```

Comprueba las versiones registradas:

```sql
SELECT version, description FROM schema_migrations ORDER BY version;
SELECT MAX(version) AS current_version FROM schema_migrations;
```

En SQLite, enumera las columnas de la tabla temporal:

```sql
SELECT name FROM pragma_table_info('supplier_notes', 'temp') ORDER BY cid;
```

En PostgreSQL, enumera las mismas columnas:

```sql
SELECT column_name FROM information_schema.columns WHERE table_name = 'supplier_notes' ORDER BY ordinal_position;
```

Registrar otra vez la migración 2:

```sql
INSERT INTO schema_migrations (version, description) VALUES (2, 'add supplier_notes.reviewed');
```

Migración 2, down: elimina la columna y el registro, y comprueba de nuevo con las consultas de columnas de arriba:

```sql
BEGIN;
ALTER TABLE supplier_notes DROP COLUMN reviewed;
DELETE FROM schema_migrations WHERE version = 2;
COMMIT;
SELECT version, description FROM schema_migrations ORDER BY version;
```

## Resultados esperados

Después de la migración 2, schema_migrations enumera 1 create supplier_notes y 2 add supplier_notes.reviewed, y la versión actual es 2. Las listas de columnas son note_id, supplier_id, note y reviewed en ambos motores. Registrar otra vez la versión 2 falla: SQLite informa UNIQUE constraint failed: schema_migrations.version y PostgreSQL informa duplicate key value violates unique constraint. Después de la migración down solo queda la versión 1, y las columnas son note_id, supplier_id y note.

## Errores comunes

Aplicar migraciones a mano en un orden distinto en cada base de datos. Editar una migración que ya se ejecutó. Registrar la versión fuera de la transacción que hace el cambio. Ejecutar COMMIT en SQLite después de que una sentencia de la migración falló. Escribir una migración down que promete restaurar datos que no puede recuperar.

## Seguridad

Aplica las migraciones a una copia desechable antes de cualquier base de datos compartida y mantén una copia de seguridad. Estos ejemplos usan solo tablas temporales; la tabla de versiones y supplier_notes desaparecen con la conexión.

## Actividad guiada

Escribe la migración 3, que añade a supplier_notes una columna obligatoria priority con default 3 y un CHECK entre 1 y 5. Escribe sus partes up y down, aplícala y reviértela, y comprueba schema_migrations y las columnas después de cada paso.

## Resumen

Las migraciones son scripts pequeños y ordenados, registrados en una tabla de versiones y aplicados en transacciones; escribe una parte down cuando el cambio se pueda revertir.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Columnas generadas](../generated-columns/README.es.md)
