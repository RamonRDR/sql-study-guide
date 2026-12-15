# Modificación y transacciones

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

Lecciones relacionadas: [INSERT](../../modules/m07/insert/README.es.md) · [UPDATE](../../modules/m07/update/README.es.md) · [DELETE](../../modules/m07/delete/README.es.md) · [UPSERT con ON CONFLICT](../../modules/m07/upsert/README.es.md) · [RETURNING](../../modules/m07/returning/README.es.md) · [Transacciones y ACID](../../modules/m07/transactions/README.es.md) · [Savepoints y recuperación de errores](../../modules/m07/savepoints/README.es.md) · [Niveles de aislamiento y anomalías](../../modules/m07/isolation-levels/README.es.md) · [Bloqueos y concurrencia](../../modules/m07/locking-concurrency/README.es.md)

[Catálogo canónico](../../curriculum/reference-catalog.json) · [Especificación técnica](../../docs/specs/sql-reference/README.es.md)

## Operaciones

### Insertar filas · `m12.modification-transactions.insert-values`

Añadir filas con columnas y valores explícitos.

Efecto: Modifica filas; practique sobre una copia desechable del dataset. · Lecciones relacionadas: [INSERT](../../modules/m07/insert/README.es.md)

**SQL estándar** · `standard`: `INSERT INTO name (column_a, column_b) VALUES (1, 'x')`

**SQLite · PostgreSQL** · `verified`

```sql
INSERT INTO warehouses (warehouse_id, code, name) VALUES (3, 'WH-E', 'East Hub');
SELECT count(*) FROM warehouses;
```

Resultado:

```text
3
```

### Insertar desde una consulta · `m12.modification-transactions.insert-select`

Copiar en una tabla las filas devueltas por una consulta.

Efecto: Modifica filas; practique sobre una copia desechable del dataset. · Lecciones relacionadas: [INSERT](../../modules/m07/insert/README.es.md)

**SQL estándar** · `standard`: `INSERT INTO target (column_a) SELECT column_a FROM source WHERE ...`

**SQLite · PostgreSQL** · `verified`

```sql
CREATE TABLE ref_archive (order_id INTEGER PRIMARY KEY, status TEXT NOT NULL);
INSERT INTO ref_archive (order_id, status) SELECT order_id, status FROM orders WHERE status = 'cancelled';
SELECT order_id, status FROM ref_archive;
```

Resultado:

```text
4 | cancelled
```

### Actualizar filas · `m12.modification-transactions.update-rows`

Cambiar valores de columnas en las filas que cumplen el WHERE; sin WHERE, cambian todas las filas.

Efecto: Modifica filas; practique sobre una copia desechable del dataset. · Lecciones relacionadas: [UPDATE](../../modules/m07/update/README.es.md)

**SQL estándar** · `standard`: `UPDATE name SET column_a = column_a + 100 WHERE ...`

**SQLite · PostgreSQL** · `verified`

```sql
UPDATE products SET unit_price_cents = unit_price_cents + 100 WHERE category_id = 4;
SELECT sum(unit_price_cents) FROM products WHERE category_id = 4;
```

Resultado:

```text
3520
```

### Eliminar filas · `m12.modification-transactions.delete-rows`

Eliminar las filas que cumplen el WHERE; compruebe la condición con un SELECT antes.

Efecto: Modifica filas; practique sobre una copia desechable del dataset. · Lecciones relacionadas: [DELETE](../../modules/m07/delete/README.es.md)

**SQL estándar** · `standard`: `DELETE FROM name WHERE ...`

**SQLite · PostgreSQL** · `verified`

```sql
DELETE FROM stock_movements WHERE reason = 'adjustment';
SELECT count(*) FROM stock_movements;
```

Resultado:

```text
19
```

### Insertar o actualizar · `m12.modification-transactions.upsert`

Insertar una fila o actualizar la existente cuando la clave entra en conflicto.

Efecto: Modifica filas; practique sobre una copia desechable del dataset. · Lecciones relacionadas: [UPSERT con ON CONFLICT](../../modules/m07/upsert/README.es.md)

**SQL estándar** · `standard`: `MERGE INTO target USING source ON ... WHEN MATCHED THEN UPDATE ... WHEN NOT MATCHED THEN INSERT ...`

**SQLite · PostgreSQL** · `verified`

```sql
INSERT INTO categories (category_id, name) VALUES (4, 'Bins') ON CONFLICT (category_id) DO UPDATE SET name = excluded.name;
SELECT name FROM categories WHERE category_id = 4;
```

Resultado:

```text
Bins
```

Nota: INSERT ... ON CONFLICT es una extensión común a ambos motores. El MERGE estándar existe en PostgreSQL desde la 15 y no está disponible en SQLite.

### Devolver las filas modificadas · `m12.modification-transactions.returning`

Recibir de vuelta las filas insertadas, actualizadas o eliminadas con RETURNING.

Efecto: Modifica filas; practique sobre una copia desechable del dataset. · Lecciones relacionadas: [RETURNING](../../modules/m07/returning/README.es.md)

**SQL estándar** · `extension`. No se afirma una forma estándar; cada motor usa su propia sintaxis.

**SQLite · PostgreSQL** · `verified`

```sql
INSERT INTO warehouses (warehouse_id, code, name) VALUES (3, 'WH-E', 'East Hub') RETURNING warehouse_id, code;
```

Resultado:

```text
3 | WH-E
```

Nota: RETURNING es una extensión; SQLite la admite desde la 3.35.

### Confirmar una transacción · `m12.modification-transactions.commit-transaction`

Agrupar sentencias para que surtan efecto juntas cuando el COMMIT tiene éxito.

Efecto: Controla los límites de la transacción. · Lecciones relacionadas: [Transacciones y ACID](../../modules/m07/transactions/README.es.md)

**SQL estándar** · `standard`: `START TRANSACTION; ...; COMMIT`

**SQLite · PostgreSQL** · `documentary`

```sql
BEGIN; UPDATE products SET active = 0 WHERE product_id = 6; COMMIT;
```

Evidencia: [Transacciones y ACID](../../modules/m07/transactions/README.es.md)

Nota: Las comprobaciones de la referencia se ejecutan dentro de su propia transacción, así que el control de transacciones lo cubren las comprobaciones de sesión del M07.

### Deshacer una transacción · `m12.modification-transactions.rollback-transaction`

Descartar todos los cambios hechos desde el BEGIN.

Efecto: Controla los límites de la transacción. · Lecciones relacionadas: [Transacciones y ACID](../../modules/m07/transactions/README.es.md)

**SQL estándar** · `standard`: `START TRANSACTION; ...; ROLLBACK`

**SQLite · PostgreSQL** · `documentary`

```sql
BEGIN; DELETE FROM order_items WHERE order_id = 6; ROLLBACK;
```

Evidencia: [Transacciones y ACID](../../modules/m07/transactions/README.es.md)

### Savepoint · `m12.modification-transactions.savepoint`

Deshacer parte de una transacción volviendo a un savepoint con nombre.

Efecto: Controla los límites de la transacción. · Lecciones relacionadas: [Savepoints y recuperación de errores](../../modules/m07/savepoints/README.es.md)

**SQL estándar** · `standard`: `SAVEPOINT name; ...; ROLLBACK TO SAVEPOINT name`

**SQLite · PostgreSQL** · `verified`

```sql
SAVEPOINT ref_step;
UPDATE products SET active = 0 WHERE product_id = 1;
ROLLBACK TO SAVEPOINT ref_step;
RELEASE SAVEPOINT ref_step;
SELECT active FROM products WHERE product_id = 1;
```

Resultado:

```text
1
```

### Elegir un nivel de aislamiento · `m12.modification-transactions.isolation-level`

Elegir cuánto ve una transacción de los cambios concurrentes.

Efecto: Controla los límites de la transacción. · Lecciones relacionadas: [Niveles de aislamiento y anomalías](../../modules/m07/isolation-levels/README.es.md) · [Bloqueos y concurrencia](../../modules/m07/locking-concurrency/README.es.md)

**SQL estándar** · `standard`: `SET TRANSACTION ISOLATION LEVEL REPEATABLE READ`

**SQLite** · `unsupported`. El motor no tiene equivalente directo; vea la nota.

**PostgreSQL** · `documentary`

```sql
BEGIN ISOLATION LEVEL REPEATABLE READ; SELECT count(*) FROM orders; COMMIT;
```

Evidencia: [Niveles de aislamiento y anomalías](../../modules/m07/isolation-levels/README.es.md)

Nota: SQLite no tiene configuración de nivel de aislamiento: las transacciones son serializables, y BEGIN IMMEDIATE obtiene antes el bloqueo de escritura. PostgreSQL usa READ COMMITTED por defecto.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Restricciones](../constraints/README.es.md) · [Siguiente: Índices y rendimiento](../indexes-performance/README.es.md)
