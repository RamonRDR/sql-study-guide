# ALTER TABLE

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Evolucionar tablas y reconocer los límites de ALTER TABLE por dialecto

## Prerrequisitos

[CREATE TABLE](../create-table/README.es.md) y [Declarar claves primarias y foráneas](../key-constraints/README.es.md).

## Conceptos

ALTER TABLE cambia una tabla existente. Ambos motores pueden añadir una columna, renombrar una columna o tabla y, desde SQLite 3.35, eliminar una columna. Una nueva columna NOT NULL necesita DEFAULT: SQLite siempre rechaza una sin él, y PostgreSQL la rechaza en cuanto la tabla tiene filas.

PostgreSQL puede cambiar mucho más en el sitio: ALTER COLUMN ... TYPE, SET o DROP NOT NULL y ADD CONSTRAINT para checks, claves y claves foráneas. SQLite no cambia el tipo de una columna, y añadir restricciones a una tabla existente no es portable entre versiones de SQLite. El camino portable es reconstruir la tabla: crear una tabla nueva con la definición deseada, copiar las filas, borrar la tabla antigua y renombrar la nueva. La documentación de SQLite describe el procedimiento completo, incluido desactivar las claves foráneas durante el cambio.

## Ejemplos

Todos los ejemplos de esta lección parten de esta tabla; ejecuta el bloque otra vez antes de cada uno:

```sql
DROP TABLE IF EXISTS draft_products;
CREATE TEMP TABLE draft_products (draft_id INTEGER PRIMARY KEY, sku TEXT NOT NULL, name TEXT NOT NULL, unit_price_cents INTEGER NOT NULL, status TEXT NOT NULL DEFAULT 'draft');
INSERT INTO draft_products (draft_id, sku, name, unit_price_cents) VALUES (1, 'NEW-001', 'Desk Lamp', 2590);
```

Añade una columna que admite nulos:

```sql
ALTER TABLE draft_products ADD COLUMN weight_grams INTEGER;
SELECT sku, weight_grams FROM draft_products;
```

Añade una columna NOT NULL sin default:

```sql
ALTER TABLE draft_products ADD COLUMN color TEXT NOT NULL;
```

Añádela con default:

```sql
ALTER TABLE draft_products ADD COLUMN color TEXT NOT NULL DEFAULT 'unspecified';
SELECT sku, color FROM draft_products;
```

Renombra una columna:

```sql
ALTER TABLE draft_products RENAME COLUMN name TO product_name;
SELECT sku, product_name FROM draft_products;
```

Elimina una columna:

```sql
ALTER TABLE draft_products DROP COLUMN status;
SELECT * FROM draft_products;
```

Solo en PostgreSQL: cambia un tipo y añade una restricción. SQLite rechaza la primera sentencia con un error de sintaxis:

```sql
ALTER TABLE draft_products ALTER COLUMN unit_price_cents TYPE BIGINT;
ALTER TABLE draft_products ADD CONSTRAINT positive_price CHECK (unit_price_cents > 0);
```

La reconstrucción portable, añadiendo un CHECK:

```sql
DROP TABLE IF EXISTS draft_products_new;
CREATE TEMP TABLE draft_products_new (draft_id INTEGER PRIMARY KEY, sku TEXT NOT NULL, name TEXT NOT NULL, unit_price_cents INTEGER NOT NULL CHECK (unit_price_cents > 0), status TEXT NOT NULL DEFAULT 'draft');
INSERT INTO draft_products_new (draft_id, sku, name, unit_price_cents, status) SELECT draft_id, sku, name, unit_price_cents, status FROM draft_products;
DROP TABLE draft_products;
ALTER TABLE draft_products_new RENAME TO draft_products;
SELECT draft_id, sku, status FROM draft_products;
```

## Resultados esperados

La nueva columna weight_grams es NULL para NEW-001. La columna NOT NULL sin default falla: SQLite informa Cannot add a NOT NULL column with default value NULL y PostgreSQL informa column "color" of relation "draft_products" contains null values. Con el default, color es unspecified. La columna renombrada devuelve Desk Lamp. Después de eliminar status, SELECT * devuelve 1, NEW-001, Desk Lamp y 2590. PostgreSQL cambia el tipo y añade el check; SQLite informa un error de sintaxis para ALTER COLUMN. La tabla reconstruida devuelve 1, NEW-001 y draft.

## Errores comunes

Añadir una columna NOT NULL sin default a una tabla con filas. Esperar que SQLite admita ALTER COLUMN. Reconstruir una tabla sin copiar todas las columnas, o en el orden equivocado. Renombrar una columna que vistas o el código de la aplicación todavía usan.

## Seguridad

ALTER TABLE cambia la estructura para todos los usuarios de la tabla. Practica en tablas temporales y ejecuta los cambios reales como migraciones revisadas, en una base de datos protegida por copia de seguridad.

## Actividad guiada

A partir de draft_products, añade una columna obligatoria currency con default 'BRL', renombra unit_price_cents a price_cents y después reconstruye la tabla para que price_cents sea positivo. Comprueba las filas después de cada paso.

## Resumen

ALTER TABLE añade, renombra y elimina columnas en ambos motores; PostgreSQL también cambia tipos y restricciones en el sitio, mientras que SQLite necesita el patrón de reconstrucción.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Declarar claves primarias y foráneas](../key-constraints/README.es.md) · [Siguiente: Eliminar objetos de forma segura](../dropping-safely/README.es.md)
