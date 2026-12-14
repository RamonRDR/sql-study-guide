# CREATE TABLE

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Crear tablas con columnas, tipos y valores por defecto

## Prerrequisitos

[Tipos de datos esenciales](../../m01/data-types/README.es.md) y [Afinidad de tipos y tablas STRICT en SQLite](../../m01/sqlite-type-affinity/README.es.md).

## Conceptos

CREATE TABLE da nombre a una tabla y enumera sus columnas. Cada columna tiene un nombre, un tipo y restricciones opcionales como NOT NULL, DEFAULT, PRIMARY KEY o CHECK. Un DEFAULT aporta un valor cuando un INSERT omite la columna. CREATE TABLE ... AS SELECT copia el resultado de una consulta en una tabla nueva, pero solo copia nombres de columnas y valores: ninguna clave, restricción ni default.

Toda tabla que crea este módulo es temporal (CREATE TEMP TABLE). Solo existe en la conexión actual, desaparece al cerrar la conexión y nunca toca las tablas del dataset. Cada preparación empieza con DROP TABLE IF EXISTS para que puedas ejecutarla otra vez.

Los tipos difieren entre los motores. PostgreSQL comprueba cada valor contra el tipo declarado. Las tablas comunes de SQLite usan afinidad de tipo: una columna declarada INTEGER intenta convertir el valor y guarda el texto que no se puede convertir. Desde SQLite 3.37, una tabla STRICT rechaza esos valores. Las claves generadas también difieren: en SQLite, una columna INTEGER PRIMARY KEY recibe el siguiente número cuando la omites; PostgreSQL usa GENERATED ALWAYS AS IDENTITY.

## Ejemplos

Una tabla con default y una fila que omite status:

```sql
DROP TABLE IF EXISTS draft_products;
CREATE TEMP TABLE draft_products (draft_id INTEGER PRIMARY KEY, sku TEXT NOT NULL, name TEXT NOT NULL, unit_price_cents INTEGER NOT NULL, status TEXT NOT NULL DEFAULT 'draft');
INSERT INTO draft_products (draft_id, sku, name, unit_price_cents) VALUES (1, 'NEW-001', 'Desk Lamp', 2590);
SELECT draft_id, sku, name, unit_price_cents, status FROM draft_products;
```

Una instantánea copiada de una consulta:

```sql
DROP TABLE IF EXISTS storage_snapshot;
CREATE TEMP TABLE storage_snapshot AS SELECT sku, unit_price_cents FROM products WHERE category_id = 4;
SELECT sku, unit_price_cents FROM storage_snapshot ORDER BY sku;
```

Un valor de texto en una columna INTEGER. PostgreSQL rechaza el INSERT; SQLite guarda el texto, y typeof lo muestra:

```sql
DROP TABLE IF EXISTS draft_products;
CREATE TEMP TABLE draft_products (draft_id INTEGER PRIMARY KEY, sku TEXT NOT NULL, name TEXT NOT NULL, unit_price_cents INTEGER NOT NULL, status TEXT NOT NULL DEFAULT 'draft');
INSERT INTO draft_products (draft_id, sku, name, unit_price_cents) VALUES (2, 'NEW-002', 'Shelf Label', 'cheap');
SELECT unit_price_cents, typeof(unit_price_cents) FROM draft_products;
```

Solo en SQLite, una tabla STRICT:

```sql
DROP TABLE IF EXISTS strict_drafts;
CREATE TEMP TABLE strict_drafts (draft_id INTEGER PRIMARY KEY, unit_price_cents INTEGER NOT NULL) STRICT;
INSERT INTO strict_drafts (draft_id, unit_price_cents) VALUES (1, 'cheap');
```

Solo en SQLite, una clave asignada por INTEGER PRIMARY KEY:

```sql
DROP TABLE IF EXISTS draft_products;
CREATE TEMP TABLE draft_products (draft_id INTEGER PRIMARY KEY, sku TEXT NOT NULL, name TEXT NOT NULL, unit_price_cents INTEGER NOT NULL, status TEXT NOT NULL DEFAULT 'draft');
INSERT INTO draft_products (sku, name, unit_price_cents) VALUES ('NEW-003', 'Cable Clip', 120);
SELECT draft_id, sku FROM draft_products;
```

Solo en PostgreSQL, una columna identity:

```sql
DROP TABLE IF EXISTS draft_tags;
CREATE TEMP TABLE draft_tags (tag_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY, label TEXT NOT NULL);
INSERT INTO draft_tags (label) VALUES ('seasonal'), ('fragile');
SELECT tag_id, label FROM draft_tags ORDER BY tag_id;
```

## Resultados esperados

La primera consulta devuelve 1, NEW-001, Desk Lamp, 2590 y draft: status vino del default. La instantánea contiene STO-001 (1990), STO-002 (690) y STO-003 (540). PostgreSQL detiene el insert de texto con invalid input syntax for type integer; SQLite lo acepta, y typeof devuelve cheap y text. La tabla STRICT falla con cannot store TEXT value in INTEGER column. SQLite asigna draft_id 1 a NEW-003. PostgreSQL numera las etiquetas como 1 (seasonal) y 2 (fragile).

## Errores comunes

Esperar que CREATE TABLE AS copie claves y restricciones. Confiar en que SQLite rechace un valor del tipo equivocado en una tabla común. Escribir INTEGER PRIMARY KEY y esperar que PostgreSQL rellene el valor. Crear tablas de práctica sin TEMP en una base de datos que importa.

## Seguridad

Ejecuta estos ejemplos solo en una base de datos desechable. TEMP mantiene cada objeto en la conexión actual, y las líneas DROP TABLE IF EXISTS afectan solo a las tablas de práctica nombradas en esta lección.

## Actividad guiada

Crea una tabla temporal draft_suppliers con un id, un nombre y un country_code con default 'BR'. Inserta una fila sin country_code y léela de nuevo. Después copia los productos de Cables en una tabla de instantánea con CREATE TABLE AS y enumera sus columnas.

## Resumen

CREATE TABLE declara columnas, tipos y defaults; CREATE TABLE AS copia datos sin restricciones; PostgreSQL aplica los tipos con rigor, mientras que SQLite necesita tablas STRICT para ello.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: NOT NULL y DEFAULT](../not-null-default/README.es.md)
