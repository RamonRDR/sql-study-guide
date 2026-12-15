# Definición de datos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar intención, sintaxis, efecto y soporte por dialecto de 10 operaciones lógicas

## Alcance

Una entrada por operación lógica, con una forma en SQL estándar y variantes para SQLite y PostgreSQL. Los ejemplos se ejecutan sobre el dataset ficticio de práctica; una sintaxis parecida nunca se toma como prueba de un comportamiento equivalente, y cada diferencia se indica en una nota.

Estados:

- `standard`: Forma definida por el estándar SQL, mostrada como base conceptual; no se ejecuta.
- `extension`: No se afirma una forma estándar; cada motor usa su propia sintaxis.
- `verified`: Ejemplo ejecutado por scripts/m12_smoke.py sobre una copia nueva del dataset de práctica, con el resultado mostrado.
- `documentary`: Sintaxis mostrada, pero no ejecutada por las comprobaciones de la referencia; la línea de evidencia indica la lección cuyas comprobaciones la cubren, o ninguna.
- `unsupported`: El motor no tiene equivalente directo; vea la nota.

Lecciones relacionadas: [CREATE TABLE](../../modules/m06/create-table/README.es.md) · [Fundamentos de migración de esquema](../../modules/m06/schema-migrations/README.es.md) · [ALTER TABLE](../../modules/m06/alter-table/README.es.md) · [Eliminar objetos de forma segura](../../modules/m06/dropping-safely/README.es.md) · [Vistas](../../modules/m06/views/README.es.md) · [Columnas generadas](../../modules/m06/generated-columns/README.es.md)

[Catálogo canónico](../../curriculum/reference-catalog.json) · [Especificación técnica](../../docs/specs/sql-reference/README.es.md)

## Operaciones

### Crear una tabla · `m12.data-definition.create-table`

Definir una tabla con columnas tipadas y una clave primaria.

Efecto: Modifica el esquema; practique sobre una base desechable. · Lecciones relacionadas: [CREATE TABLE](../../modules/m06/create-table/README.es.md)

**SQL estándar** · `standard`: `CREATE TABLE name (id INTEGER PRIMARY KEY, body VARCHAR(200) NOT NULL)`

**SQLite · PostgreSQL** · `verified`

```sql
CREATE TABLE ref_notes (note_id INTEGER PRIMARY KEY, body TEXT NOT NULL);
INSERT INTO ref_notes (note_id, body) VALUES (1, 'first');
SELECT note_id, body FROM ref_notes;
```

Resultado:

```text
1 | first
```

Nota: SQLite aplica afinidad de tipo y acepta casi cualquier nombre de tipo; PostgreSQL impone los tipos declarados.

### Crear una tabla si no existe · `m12.data-definition.create-table-if-missing`

Omitir la creación sin error cuando la tabla ya existe; la definición existente se mantiene tal cual.

Efecto: Modifica el esquema; practique sobre una base desechable. · Lecciones relacionadas: [CREATE TABLE](../../modules/m06/create-table/README.es.md) · [Fundamentos de migración de esquema](../../modules/m06/schema-migrations/README.es.md)

**SQL estándar** · `extension`. No se afirma una forma estándar; cada motor usa su propia sintaxis.

**SQLite · PostgreSQL** · `verified`

```sql
CREATE TABLE IF NOT EXISTS categories (category_id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE);
SELECT count(*) FROM categories;
```

Resultado:

```text
4
```

Nota: IF NOT EXISTS comprueba solo el nombre: una definición existente diferente no se informa.

### Añadir una columna · `m12.data-definition.add-column`

Añadir una columna a una tabla existente; las filas existentes reciben el valor por defecto.

Efecto: Modifica el esquema; practique sobre una base desechable. · Lecciones relacionadas: [ALTER TABLE](../../modules/m06/alter-table/README.es.md)

**SQL estándar** · `standard`: `ALTER TABLE name ADD COLUMN label VARCHAR(40) DEFAULT 'unlabeled' NOT NULL`

**SQLite · PostgreSQL** · `verified`

```sql
CREATE TABLE ref_bins (bin_id INTEGER PRIMARY KEY);
INSERT INTO ref_bins (bin_id) VALUES (1);
ALTER TABLE ref_bins ADD COLUMN label TEXT NOT NULL DEFAULT 'unlabeled';
SELECT bin_id, label FROM ref_bins;
```

Resultado:

```text
1 | unlabeled
```

Nota: SQLite exige un valor por defecto no NULL al añadir una columna NOT NULL.

### Renombrar una columna · `m12.data-definition.rename-column`

Cambiar el nombre de una columna; las consultas y vistas que usan el nombre antiguo deben actualizarse.

Efecto: Modifica el esquema; practique sobre una base desechable. · Lecciones relacionadas: [ALTER TABLE](../../modules/m06/alter-table/README.es.md)

**SQL estándar** · `extension`. No se afirma una forma estándar; cada motor usa su propia sintaxis.

**SQLite · PostgreSQL** · `verified`

```sql
CREATE TABLE ref_bins (bin_id INTEGER PRIMARY KEY, label TEXT);
INSERT INTO ref_bins (bin_id, label) VALUES (1, 'A');
ALTER TABLE ref_bins RENAME COLUMN label TO tag;
SELECT tag FROM ref_bins;
```

Resultado:

```text
A
```

### Renombrar una tabla · `m12.data-definition.rename-table`

Cambiar el nombre de una tabla conservando sus filas.

Efecto: Modifica el esquema; practique sobre una base desechable. · Lecciones relacionadas: [ALTER TABLE](../../modules/m06/alter-table/README.es.md)

**SQL estándar** · `extension`. No se afirma una forma estándar; cada motor usa su propia sintaxis.

**SQLite · PostgreSQL** · `verified`

```sql
CREATE TABLE ref_bins (bin_id INTEGER PRIMARY KEY);
INSERT INTO ref_bins (bin_id) VALUES (1);
ALTER TABLE ref_bins RENAME TO ref_boxes;
SELECT count(*) FROM ref_boxes;
```

Resultado:

```text
1
```

### Eliminar una columna · `m12.data-definition.drop-column`

Eliminar una columna y sus datos de una tabla.

Efecto: Modifica el esquema; practique sobre una base desechable. · Lecciones relacionadas: [ALTER TABLE](../../modules/m06/alter-table/README.es.md) · [Eliminar objetos de forma segura](../../modules/m06/dropping-safely/README.es.md)

**SQL estándar** · `standard`: `ALTER TABLE name DROP COLUMN legacy RESTRICT`

**SQLite · PostgreSQL** · `verified`

```sql
CREATE TABLE ref_bins (bin_id INTEGER PRIMARY KEY, legacy TEXT, label TEXT);
INSERT INTO ref_bins (bin_id, legacy, label) VALUES (1, 'old', 'A');
ALTER TABLE ref_bins DROP COLUMN legacy;
SELECT * FROM ref_bins;
```

Resultado:

```text
1 | A
```

Nota: SQLite admite DROP COLUMN desde la 3.35 y lo rechaza para columnas usadas por claves, índices o restricciones.

### Eliminar una tabla si existe · `m12.data-definition.drop-table-if-exists`

Eliminar una tabla sin error cuando ya no existe; esto borra sus datos.

Efecto: Modifica el esquema; practique sobre una base desechable. · Lecciones relacionadas: [Eliminar objetos de forma segura](../../modules/m06/dropping-safely/README.es.md)

**SQL estándar** · `extension`. No se afirma una forma estándar; cada motor usa su propia sintaxis.

**SQLite** · `verified`

```sql
CREATE TABLE ref_tmp (x INTEGER);
DROP TABLE IF EXISTS ref_tmp;
DROP TABLE IF EXISTS ref_tmp;
SELECT count(*) FROM sqlite_schema WHERE name = 'ref_tmp';
```

Resultado:

```text
0
```

**PostgreSQL** · `verified`

```sql
CREATE TABLE ref_tmp (x INTEGER);
DROP TABLE IF EXISTS ref_tmp;
DROP TABLE IF EXISTS ref_tmp;
SELECT to_regclass('ref_tmp') IS NULL;
```

Resultado:

```text
t
```

Nota: La comprobación difiere: SQLite lista objetos en sqlite_schema y PostgreSQL resuelve nombres con to_regclass.

### Crear una vista · `m12.data-definition.create-view`

Guardar una consulta con un nombre y consultarla como una tabla.

Efecto: Modifica el esquema; practique sobre una base desechable. · Lecciones relacionadas: [Vistas](../../modules/m06/views/README.es.md)

**SQL estándar** · `standard`: `CREATE VIEW name AS SELECT ...`

**SQLite · PostgreSQL** · `verified`

```sql
CREATE VIEW ref_active_products AS SELECT sku FROM products WHERE active = 1;
SELECT count(*) FROM ref_active_products;
```

Resultado:

```text
11
```

### Eliminar una vista · `m12.data-definition.drop-view`

Eliminar una vista; las tablas y filas subyacentes no se modifican.

Efecto: Modifica el esquema; practique sobre una base desechable. · Lecciones relacionadas: [Vistas](../../modules/m06/views/README.es.md) · [Eliminar objetos de forma segura](../../modules/m06/dropping-safely/README.es.md)

**SQL estándar** · `standard`: `DROP VIEW name RESTRICT`

**SQLite** · `verified`

```sql
CREATE VIEW ref_view AS SELECT sku FROM products;
DROP VIEW ref_view;
SELECT * FROM ref_view;
```

Error esperado que contiene: `no such table: ref_view`

**PostgreSQL** · `verified`

```sql
CREATE VIEW ref_view AS SELECT sku FROM products;
DROP VIEW ref_view;
SELECT * FROM ref_view;
```

Error esperado que contiene: `relation "ref_view" does not exist`

### Columna generada · `m12.data-definition.generated-column`

Derivar una columna de otras columnas de la misma fila; no se puede escribir directamente.

Efecto: Modifica el esquema; practique sobre una base desechable. · Lecciones relacionadas: [Columnas generadas](../../modules/m06/generated-columns/README.es.md)

**SQL estándar** · `standard`: `total INTEGER GENERATED ALWAYS AS (qty * price)`

**SQLite · PostgreSQL** · `verified`

```sql
CREATE TABLE ref_lines (qty INTEGER NOT NULL, price INTEGER NOT NULL, total INTEGER GENERATED ALWAYS AS (qty * price) STORED);
INSERT INTO ref_lines (qty, price) VALUES (3, 250);
SELECT total FROM ref_lines;
```

Resultado:

```text
750
```

Nota: SQLite admite columnas generadas desde la 3.31, VIRTUAL por defecto. PostgreSQL 16 exige STORED, por eso el ejemplo usa STORED en ambos.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Window functions](../window-functions/README.es.md) · [Siguiente: Restricciones](../constraints/README.es.md)
