# Índices y rendimiento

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

Lecciones relacionadas: [Índices B-tree](../../modules/m09/btree-indexes/README.es.md) · [Restricciones UNIQUE y CHECK](../../modules/m06/unique-and-check/README.es.md) · [Índices compuestos y de cobertura](../../modules/m09/composite-indexes/README.es.md) · [Predicados compatibles con índices](../../modules/m09/index-friendly-predicates/README.es.md) · [Leer planes de ejecución](../../modules/m09/execution-plans/README.es.md) · [Estadísticas y mantenimiento](../../modules/m09/statistics-maintenance/README.es.md)

[Catálogo canónico](../../curriculum/reference-catalog.json) · [Especificación técnica](../../docs/specs/sql-reference/README.es.md)

## Operaciones

### Crear un índice · `m12.indexes-performance.create-index`

Acelerar búsquedas en una columna; los resultados siguen iguales, solo cambia el camino de acceso.

Efecto: Modifica el esquema; practique sobre una base desechable. · Lecciones relacionadas: [Índices B-tree](../../modules/m09/btree-indexes/README.es.md)

**SQL estándar** · `extension`. No se afirma una forma estándar; cada motor usa su propia sintaxis.

**SQLite · PostgreSQL** · `verified`

```sql
CREATE INDEX ref_idx_orders_customer ON orders (customer_id);
SELECT count(*) FROM orders WHERE customer_id = 1;
```

Resultado:

```text
2
```

Nota: El estándar SQL no define índices; ambos motores usan CREATE INDEX. Los planes se comprueban en el M09, no aquí.

### Índice único · `m12.indexes-performance.unique-index`

Indexar una columna y rechazar valores duplicados al mismo tiempo.

Efecto: Modifica el esquema; practique sobre una base desechable. · Lecciones relacionadas: [Índices B-tree](../../modules/m09/btree-indexes/README.es.md) · [Restricciones UNIQUE y CHECK](../../modules/m06/unique-and-check/README.es.md)

**SQL estándar** · `extension`. No se afirma una forma estándar; cada motor usa su propia sintaxis.

**SQLite** · `verified`

```sql
CREATE UNIQUE INDEX ref_idx_warehouse_name ON warehouses (name);
INSERT INTO warehouses (warehouse_id, code, name) VALUES (3, 'WH-X', 'North Hub');
```

Error esperado que contiene: `UNIQUE constraint failed: warehouses.name`

**PostgreSQL** · `verified`

```sql
CREATE UNIQUE INDEX ref_idx_warehouse_name ON warehouses (name);
INSERT INTO warehouses (warehouse_id, code, name) VALUES (3, 'WH-X', 'North Hub');
```

Error esperado que contiene: `duplicate key value violates unique constraint`

### Índice compuesto · `m12.indexes-performance.composite-index`

Indexar varias columnas en un orden elegido; la primera columna es la más importante.

Efecto: Modifica el esquema; practique sobre una base desechable. · Lecciones relacionadas: [Índices compuestos y de cobertura](../../modules/m09/composite-indexes/README.es.md)

**SQL estándar** · `extension`. No se afirma una forma estándar; cada motor usa su propia sintaxis.

**SQLite · PostgreSQL** · `verified`

```sql
CREATE INDEX ref_idx_movements_product_day ON stock_movements (product_id, moved_on);
SELECT count(*) FROM stock_movements WHERE product_id = 1 AND moved_on >= '2026-01-03';
```

Resultado:

```text
1
```

### Índice parcial · `m12.indexes-performance.partial-index`

Indexar solo las filas que cumplen una condición WHERE.

Efecto: Modifica el esquema; practique sobre una base desechable. · Lecciones relacionadas: [Predicados compatibles con índices](../../modules/m09/index-friendly-predicates/README.es.md)

**SQL estándar** · `extension`. No se afirma una forma estándar; cada motor usa su propia sintaxis.

**SQLite · PostgreSQL** · `verified`

```sql
CREATE INDEX ref_idx_pending_orders ON orders (ordered_on) WHERE status = 'pending';
SELECT order_id FROM orders WHERE status = 'pending' ORDER BY ordered_on;
```

Resultado:

```text
3
6
```

Nota: Una consulta solo puede usar un índice parcial cuando su WHERE implica la condición del índice.

### Mostrar el plan de la consulta · `m12.indexes-performance.explain-plan`

Preguntar al motor cómo va a ejecutar una consulta, sin cambiar datos.

Efecto: Lee o actualiza información del planificador; los resultados de las consultas no cambian. · Lecciones relacionadas: [Leer planes de ejecución](../../modules/m09/execution-plans/README.es.md)

**SQL estándar** · `extension`. No se afirma una forma estándar; cada motor usa su propia sintaxis.

**SQLite** · `documentary`

```sql
EXPLAIN QUERY PLAN SELECT * FROM orders WHERE customer_id = 1;
```

Evidencia: [Leer planes de ejecución](../../modules/m09/execution-plans/README.es.md)

**PostgreSQL** · `documentary`

```sql
EXPLAIN SELECT * FROM orders WHERE customer_id = 1;
```

Evidencia: [Leer planes de ejecución](../../modules/m09/execution-plans/README.es.md)

Nota: El texto del plan, los costes y los tiempos cambian entre versiones, por eso las comprobaciones del M09 verifican solo fragmentos estables. EXPLAIN ANALYZE de PostgreSQL ejecuta la consulta.

### Actualizar estadísticas del planificador · `m12.indexes-performance.update-statistics`

Actualizar las estadísticas que el planificador usa para elegir planes.

Efecto: Lee o actualiza información del planificador; los resultados de las consultas no cambian. · Lecciones relacionadas: [Estadísticas y mantenimiento](../../modules/m09/statistics-maintenance/README.es.md)

**SQL estándar** · `extension`. No se afirma una forma estándar; cada motor usa su propia sintaxis.

**SQLite** · `documentary`

```sql
ANALYZE;
```

Evidencia: [Estadísticas y mantenimiento](../../modules/m09/statistics-maintenance/README.es.md)

**PostgreSQL** · `documentary`

```sql
ANALYZE products;
```

Evidencia: [Estadísticas y mantenimiento](../../modules/m09/statistics-maintenance/README.es.md)

Nota: SQLite guarda estadísticas en sqlite_stat1; PostgreSQL también las actualiza en segundo plano mediante autovacuum.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Modificación y transacciones](../modification-transactions/README.es.md) · [Siguiente: Seguridad y administración](../security-administration/README.es.md)
