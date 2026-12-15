# Restricciones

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

Lecciones relacionadas: [Claves primarias](../../modules/m01/primary-keys/README.es.md) · [Declarar claves primarias y foráneas](../../modules/m06/key-constraints/README.es.md) · [Claves foráneas y relaciones](../../modules/m01/foreign-keys/README.es.md) · [Restricciones UNIQUE y CHECK](../../modules/m06/unique-and-check/README.es.md) · [NOT NULL y DEFAULT](../../modules/m06/not-null-default/README.es.md)

[Catálogo canónico](../../curriculum/reference-catalog.json) · [Especificación técnica](../../docs/specs/sql-reference/README.es.md)

## Operaciones

### Clave primaria · `m12.constraints.primary-key`

Identificar cada fila de forma única; una clave duplicada se rechaza.

Efecto: Modifica filas; practique sobre una copia desechable del dataset. · Lecciones relacionadas: [Claves primarias](../../modules/m01/primary-keys/README.es.md) · [Declarar claves primarias y foráneas](../../modules/m06/key-constraints/README.es.md)

**SQL estándar** · `standard`: `id INTEGER PRIMARY KEY`

**SQLite** · `verified`

```sql
INSERT INTO categories (category_id, name) VALUES (1, 'Duplicate');
```

Error esperado que contiene: `UNIQUE constraint failed: categories.category_id`

**PostgreSQL** · `verified`

```sql
INSERT INTO categories (category_id, name) VALUES (1, 'Duplicate');
```

Error esperado que contiene: `duplicate key value violates unique constraint`

Nota: En SQLite, una columna de clave primaria que no sea INTEGER PRIMARY KEY acepta NULL, salvo que también se declare NOT NULL.

### Clave foránea · `m12.constraints.foreign-key`

Exigir que la fila referenciada exista; una referencia huérfana se rechaza.

Efecto: Modifica filas; practique sobre una copia desechable del dataset. · Lecciones relacionadas: [Claves foráneas y relaciones](../../modules/m01/foreign-keys/README.es.md) · [Declarar claves primarias y foráneas](../../modules/m06/key-constraints/README.es.md)

**SQL estándar** · `standard`: `category_id INTEGER REFERENCES categories (category_id)`

**SQLite** · `verified`

```sql
INSERT INTO products (product_id, sku, name, category_id, supplier_id, unit_price_cents) VALUES (99, 'BAD-001', 'Orphan', 99, 1, 100);
```

Error esperado que contiene: `FOREIGN KEY constraint failed`

**PostgreSQL** · `verified`

```sql
INSERT INTO products (product_id, sku, name, category_id, supplier_id, unit_price_cents) VALUES (99, 'BAD-001', 'Orphan', 99, 1, 100);
```

Error esperado que contiene: `violates foreign key constraint`

Nota: SQLite solo aplica claves foráneas después de PRAGMA foreign_keys = ON en cada conexión; las comprobaciones aquí activan esa opción.

### Restricción UNIQUE · `m12.constraints.unique`

Rechazar una segunda fila con el mismo valor en una columna única.

Efecto: Modifica filas; practique sobre una copia desechable del dataset. · Lecciones relacionadas: [Restricciones UNIQUE y CHECK](../../modules/m06/unique-and-check/README.es.md)

**SQL estándar** · `standard`: `email VARCHAR(200) NOT NULL UNIQUE`

**SQLite** · `verified`

```sql
INSERT INTO customers (customer_id, name, email) VALUES (9, 'Copy', 'ana@example.com');
```

Error esperado que contiene: `UNIQUE constraint failed: customers.email`

**PostgreSQL** · `verified`

```sql
INSERT INTO customers (customer_id, name, email) VALUES (9, 'Copy', 'ana@example.com');
```

Error esperado que contiene: `duplicate key value violates unique constraint`

### Restricción CHECK · `m12.constraints.check`

Rechazar una fila para la que una condición es falsa.

Efecto: Modifica filas; practique sobre una copia desechable del dataset. · Lecciones relacionadas: [Restricciones UNIQUE y CHECK](../../modules/m06/unique-and-check/README.es.md)

**SQL estándar** · `standard`: `price INTEGER CHECK (price >= 0)`

**SQLite** · `verified`

```sql
UPDATE products SET unit_price_cents = -1 WHERE product_id = 1;
```

Error esperado que contiene: `CHECK constraint failed`

**PostgreSQL** · `verified`

```sql
UPDATE products SET unit_price_cents = -1 WHERE product_id = 1;
```

Error esperado que contiene: `violates check constraint`

Nota: Un CHECK cuya condición resulta en NULL pasa en ambos motores.

### NOT NULL · `m12.constraints.not-null`

Rechazar un valor ausente en una columna obligatoria.

Efecto: Modifica filas; practique sobre una copia desechable del dataset. · Lecciones relacionadas: [NOT NULL y DEFAULT](../../modules/m06/not-null-default/README.es.md)

**SQL estándar** · `standard`: `name VARCHAR(100) NOT NULL`

**SQLite** · `verified`

```sql
INSERT INTO categories (category_id, name) VALUES (9, NULL);
```

Error esperado que contiene: `NOT NULL constraint failed: categories.name`

**PostgreSQL** · `verified`

```sql
INSERT INTO categories (category_id, name) VALUES (9, NULL);
```

Error esperado que contiene: `violates not-null constraint`

### Valor por defecto · `m12.constraints.default-value`

Rellenar una columna omitida con su valor por defecto declarado.

Efecto: Modifica filas; practique sobre una copia desechable del dataset. · Lecciones relacionadas: [NOT NULL y DEFAULT](../../modules/m06/not-null-default/README.es.md)

**SQL estándar** · `standard`: `active INTEGER DEFAULT 1 NOT NULL`

**SQLite · PostgreSQL** · `verified`

```sql
INSERT INTO products (product_id, sku, name, category_id, supplier_id, unit_price_cents) VALUES (13, 'STO-004', 'Bin lid', 4, 1, 390);
SELECT active FROM products WHERE product_id = 13;
```

Resultado:

```text
1
```

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Definición de datos](../data-definition/README.es.md) · [Siguiente: Modificación y transacciones](../modification-transactions/README.es.md)
