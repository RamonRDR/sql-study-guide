# Seguridad y administración

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar intención, sintaxis, efecto y soporte por dialecto de 6 operaciones lógicas

## Alcance

Una entrada por operación lógica, con una forma en SQL estándar y variantes para SQLite y PostgreSQL. Los ejemplos se ejecutan sobre el dataset ficticio de práctica; una sintaxis parecida nunca se toma como prueba de un comportamiento equivalente, y cada diferencia se indica en una nota.

Estados:

- `standard`: Forma definida por el estándar SQL, mostrada como base conceptual; no se ejecuta.
- `extension`: No se afirma una forma estándar; cada motor usa su propia sintaxis.
- `verified`: Ejemplo ejecutado por scripts/m12_smoke.py sobre una copia nueva del dataset de práctica, con el resultado mostrado.
- `documentary`: Sintaxis mostrada, pero no ejecutada por las comprobaciones de la referencia; la línea de evidencia indica la lección cuyas comprobaciones la cubren, o ninguna.
- `unsupported`: El motor no tiene equivalente directo; vea la nota.

Lecciones relacionadas: [Roles y privilegios](../../modules/m10/roles-privileges/README.es.md) · [Consultas parametrizadas](../../modules/m10/parameterized-queries/README.es.md) · [Inyección SQL](../../modules/m10/sql-injection/README.es.md) · [Copia de seguridad y restauración](../../modules/m10/backup-restore/README.es.md) · [Tablas, filas y columnas](../../modules/m01/tables-rows-columns/README.es.md) · [Clientes y herramientas SQL](../../modules/m00/sql-clients/README.es.md)

[Catálogo canónico](../../curriculum/reference-catalog.json) · [Especificación técnica](../../docs/specs/sql-reference/README.es.md)

## Operaciones

### Crear un rol · `m12.security-administration.create-role`

Crear un rol de base de datos que puede ser dueño de objetos o recibir privilegios.

Efecto: Modifica roles o privilegios; use solo un servidor desechable. · Lecciones relacionadas: [Roles y privilegios](../../modules/m10/roles-privileges/README.es.md)

**SQL estándar** · `standard`: `CREATE ROLE inventory_reader`

**SQLite** · `unsupported`. El motor no tiene equivalente directo; vea la nota.

**PostgreSQL** · `documentary`

```sql
CREATE ROLE inventory_reader NOLOGIN;
```

Evidencia: [Roles y privilegios](../../modules/m10/roles-privileges/README.es.md)

Nota: SQLite no tiene usuarios ni roles: el acceso se controla con los permisos del archivo y la aplicación. La sesión de roles del M10 se ejecuta en un servidor PostgreSQL desechable en la CI.

### Conceder un privilegio · `m12.security-administration.grant-privilege`

Permitir que un rol realice una acción sobre un objeto, y nada más.

Efecto: Modifica roles o privilegios; use solo un servidor desechable. · Lecciones relacionadas: [Roles y privilegios](../../modules/m10/roles-privileges/README.es.md)

**SQL estándar** · `standard`: `GRANT SELECT ON products TO inventory_reader`

**SQLite** · `unsupported`. El motor no tiene equivalente directo; vea la nota.

**PostgreSQL** · `documentary`

```sql
GRANT SELECT ON products TO inventory_reader;
```

Evidencia: [Roles y privilegios](../../modules/m10/roles-privileges/README.es.md)

Nota: SQLite no tiene GRANT: restrinja el acceso con permisos de archivo y una conexión de solo lectura. Conceda el menor privilegio que la aplicación necesita.

### Revocar un privilegio · `m12.security-administration.revoke-privilege`

Quitar a un rol un privilegio concedido antes.

Efecto: Modifica roles o privilegios; use solo un servidor desechable. · Lecciones relacionadas: [Roles y privilegios](../../modules/m10/roles-privileges/README.es.md)

**SQL estándar** · `standard`: `REVOKE SELECT ON products FROM inventory_reader`

**SQLite** · `unsupported`. El motor no tiene equivalente directo; vea la nota.

**PostgreSQL** · `documentary`

```sql
REVOKE SELECT ON products FROM inventory_reader;
```

Evidencia: [Roles y privilegios](../../modules/m10/roles-privileges/README.es.md)

Nota: SQLite no tiene REVOKE. En PostgreSQL, los privilegios concedidos a PUBLIC siguen vigentes después de revocarlos de un rol.

### Sentencia parametrizada · `m12.security-administration.parameterized-statement`

Enviar los valores separados del texto SQL para que la entrada nunca se interprete como SQL.

Efecto: Solo lee datos. · Lecciones relacionadas: [Consultas parametrizadas](../../modules/m10/parameterized-queries/README.es.md) · [Inyección SQL](../../modules/m10/sql-injection/README.es.md)

**SQL estándar** · `extension`. No se afirma una forma estándar; cada motor usa su propia sintaxis.

**SQLite** · `documentary`

```sql
SELECT sku FROM products WHERE category_id = ?;
```

Evidencia: [Módulo sqlite3 de Python (opcional)](../../modules/m10/python-sqlite3/README.es.md)

**PostgreSQL** · `verified`

```sql
PREPARE ref_by_category (integer) AS SELECT sku FROM products WHERE category_id = $1 ORDER BY sku;
EXECUTE ref_by_category(4);
```

Resultado:

```text
STO-001
STO-002
STO-003
```

Nota: Los marcadores dependen del driver: sqlite3 de Python usa ?, PostgreSQL usa $1 en PREPARE y drivers como psycopg usan %s. Nunca construya SQL concatenando entradas.

### Hacer copia de seguridad de una base · `m12.security-administration.backup-copy`

Escribir una copia consistente de una base en un archivo que pueda restaurarse después.

Efecto: Escribe un archivo fuera de la base; compruebe antes la ruta de destino. · Lecciones relacionadas: [Copia de seguridad y restauración](../../modules/m10/backup-restore/README.es.md)

**SQL estándar** · `extension`. No se afirma una forma estándar; cada motor usa su propia sintaxis.

**SQLite** · `documentary`

```sql
VACUUM INTO 'inventory-backup.db';
```

Evidencia: [Copia de seguridad y restauración](../../modules/m10/backup-restore/README.es.md)

**PostgreSQL** · `documentary`

```sql
pg_dump --format=custom --file=inventory.dump inventory_practice;
```

Evidencia: ninguna

Nota: VACUUM INTO es SQL y las comprobaciones del M10 lo ejecutan sobre un archivo de práctica. pg_dump es un programa cliente, no SQL, y se documenta sin ejecutarse. Guarde las copias fuera del repositorio.

### Inspeccionar columnas de una tabla · `m12.security-administration.inspect-columns`

Listar las columnas de una tabla desde el catálogo en lugar de adivinarlas.

Efecto: Solo lee datos. · Lecciones relacionadas: [Tablas, filas y columnas](../../modules/m01/tables-rows-columns/README.es.md) · [Clientes y herramientas SQL](../../modules/m00/sql-clients/README.es.md)

**SQL estándar** · `standard`: `SELECT column_name FROM information_schema.columns WHERE table_name = 'products'`

**SQLite** · `verified`

```sql
SELECT count(*) FROM pragma_table_info('products');
```

Resultado:

```text
7
```

**PostgreSQL** · `verified`

```sql
SELECT count(*) FROM information_schema.columns WHERE table_name = 'products' AND table_schema = current_schema();
```

Resultado:

```text
7
```

Nota: SQLite expone metadatos de tabla mediante PRAGMA table_info; PostgreSQL implementa el information_schema estándar.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Índices y rendimiento](../indexes-performance/README.es.md)
