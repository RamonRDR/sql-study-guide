# Consultas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar intención, sintaxis, efecto y soporte por dialecto de 12 operaciones lógicas

## Alcance

Una entrada por operación lógica, con una forma en SQL estándar y variantes para SQLite y PostgreSQL. Los ejemplos se ejecutan sobre el dataset ficticio de práctica; una sintaxis parecida nunca se toma como prueba de un comportamiento equivalente, y cada diferencia se indica en una nota.

Estados:

- `standard`: Forma definida por el estándar SQL, mostrada como base conceptual; no se ejecuta.
- `extension`: No se afirma una forma estándar; cada motor usa su propia sintaxis.
- `verified`: Ejemplo ejecutado por scripts/m12_smoke.py sobre una copia nueva del dataset de práctica, con el resultado mostrado.
- `documentary`: Sintaxis mostrada, pero no ejecutada por las comprobaciones de la referencia; la línea de evidencia indica la lección cuyas comprobaciones la cubren, o ninguna.
- `unsupported`: El motor no tiene equivalente directo; vea la nota.

Lecciones relacionadas: [SELECT y lista de columnas](../../modules/m02/select-columns/README.es.md) · [Ordenar con ORDER BY](../../modules/m02/order-by/README.es.md) · [NULL y lógica de tres valores](../../modules/m01/null-semantics/README.es.md) · [LIMIT y OFFSET](../../modules/m02/limit-offset/README.es.md) · [Paginación por clave](../../modules/m09/keyset-pagination/README.es.md) · [DISTINCT y duplicados](../../modules/m02/distinct/README.es.md) · [Expresiones CASE](../../modules/m02/case-expressions/README.es.md)

[Catálogo canónico](../../curriculum/reference-catalog.json) · [Especificación técnica](../../docs/specs/sql-reference/README.es.md)

## Operaciones

### Seleccionar columnas · `m12.querying.select-columns`

Devolver solo las columnas indicadas, en el orden listado.

Efecto: Solo lee datos. · Lecciones relacionadas: [SELECT y lista de columnas](../../modules/m02/select-columns/README.es.md)

**SQL estándar** · `standard`: `SELECT column_a, column_b FROM table_name`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT code, name FROM warehouses ORDER BY code;
```

Resultado:

```text
WH-N | North Hub
WH-S | South Hub
```

### Seleccionar todas las columnas · `m12.querying.select-all-columns`

Devolver todas las columnas con *, útil para explorar pero frágil en código de aplicación.

Efecto: Solo lee datos. · Lecciones relacionadas: [SELECT y lista de columnas](../../modules/m02/select-columns/README.es.md)

**SQL estándar** · `standard`: `SELECT * FROM table_name`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT * FROM warehouses ORDER BY warehouse_id;
```

Resultado:

```text
1 | WH-N | North Hub
2 | WH-S | South Hub
```

### Alias de columna · `m12.querying.column-alias`

Renombrar una columna de salida con AS; el alias nombra el resultado, no la columna almacenada.

Efecto: Solo lee datos. · Lecciones relacionadas: [SELECT y lista de columnas](../../modules/m02/select-columns/README.es.md)

**SQL estándar** · `standard`: `SELECT column_a AS alias_name FROM table_name`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT name AS category_name FROM categories ORDER BY category_name;
```

Resultado:

```text
Cables
Hand Tools
Office Supplies
Storage
```

### Columna calculada · `m12.querying.computed-column`

Calcular un valor por fila a partir de otras columnas en la lista del SELECT.

Efecto: Solo lee datos. · Lecciones relacionadas: [SELECT y lista de columnas](../../modules/m02/select-columns/README.es.md)

**SQL estándar** · `standard`: `SELECT column_a * column_b AS result FROM table_name`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT product_id, quantity * unit_price_cents AS line_total_cents FROM order_items WHERE order_id = 1 ORDER BY product_id;
```

Resultado:

```text
1 | 2580
7 | 2250
```

### Ordenar de forma descendente · `m12.querying.order-descending`

Ordenar filas de mayor a menor con DESC; sin ORDER BY, el orden de las filas no está garantizado.

Efecto: Solo lee datos. · Lecciones relacionadas: [Ordenar con ORDER BY](../../modules/m02/order-by/README.es.md)

**SQL estándar** · `standard`: `SELECT column_a FROM table_name ORDER BY column_a DESC`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT code FROM warehouses ORDER BY code DESC;
```

Resultado:

```text
WH-S
WH-N
```

### Ordenar por varias columnas · `m12.querying.order-multiple-columns`

Desempatar con claves de ordenación adicionales, cada una con su dirección.

Efecto: Solo lee datos. · Lecciones relacionadas: [Ordenar con ORDER BY](../../modules/m02/order-by/README.es.md)

**SQL estándar** · `standard`: `SELECT ... ORDER BY column_a ASC, column_b DESC`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT category_id, sku FROM products WHERE category_id <= 2 ORDER BY category_id, unit_price_cents DESC;
```

Resultado:

```text
1 | CAB-003
1 | CAB-002
1 | CAB-001
2 | TOL-001
2 | TOL-002
2 | TOL-003
```

### Colocar NULLs al inicio o al final · `m12.querying.nulls-ordering`

Elegir dónde quedan los NULLs con NULLS FIRST o NULLS LAST, en lugar de depender del valor por defecto del motor.

Efecto: Solo lee datos. · Lecciones relacionadas: [Ordenar con ORDER BY](../../modules/m02/order-by/README.es.md) · [NULL y lógica de tres valores](../../modules/m01/null-semantics/README.es.md)

**SQL estándar** · `standard`: `SELECT ... ORDER BY column_a NULLS FIRST`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT c.name, o.order_id FROM customers c LEFT JOIN orders o ON o.customer_id = c.customer_id AND o.status = 'pending' ORDER BY o.order_id NULLS FIRST, c.name;
```

Resultado:

```text
Carla Demo | NULL
Diego Test | NULL
Elena Mock | NULL
Ana Example | 3
Bruno Sample | 6
```

Nota: Los valores por defecto difieren: en orden ascendente SQLite pone los NULLs primero y PostgreSQL al final. SQLite acepta NULLS FIRST y NULLS LAST desde la versión 3.30.

### Limitar filas · `m12.querying.limit-rows`

Devolver como máximo N filas; combínelo con ORDER BY para que la selección sea determinista.

Efecto: Solo lee datos. · Lecciones relacionadas: [LIMIT y OFFSET](../../modules/m02/limit-offset/README.es.md)

**SQL estándar** · `extension`. No se afirma una forma estándar; cada motor usa su propia sintaxis.

**SQLite · PostgreSQL** · `verified`

```sql
SELECT sku FROM products ORDER BY unit_price_cents DESC LIMIT 3;
```

Resultado:

```text
TOL-001
OFF-003
CAB-003
```

Nota: LIMIT es una extensión común; la forma estándar es FETCH FIRST, mostrada en la siguiente operación.

### Obtener las primeras filas · `m12.querying.fetch-first`

Limitar filas con la cláusula estándar FETCH FIRST.

Efecto: Solo lee datos. · Lecciones relacionadas: [LIMIT y OFFSET](../../modules/m02/limit-offset/README.es.md)

**SQL estándar** · `standard`: `SELECT ... ORDER BY column_a FETCH FIRST 3 ROWS ONLY`

**SQLite** · `unsupported`. El motor no tiene equivalente directo; vea la nota.

**PostgreSQL** · `verified`

```sql
SELECT sku FROM products ORDER BY unit_price_cents DESC FETCH FIRST 3 ROWS ONLY;
```

Resultado:

```text
TOL-001
OFF-003
CAB-003
```

Nota: SQLite no acepta FETCH FIRST; use LIMIT allí.

### Saltar filas · `m12.querying.skip-rows`

Saltar las primeras filas con OFFSET para leer una página; los offsets grandes siguen recorriendo las filas saltadas.

Efecto: Solo lee datos. · Lecciones relacionadas: [LIMIT y OFFSET](../../modules/m02/limit-offset/README.es.md) · [Paginación por clave](../../modules/m09/keyset-pagination/README.es.md)

**SQL estándar** · `standard`: `SELECT ... ORDER BY column_a OFFSET 3 ROWS FETCH NEXT 3 ROWS ONLY`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT sku FROM products ORDER BY unit_price_cents DESC LIMIT 3 OFFSET 3;
```

Resultado:

```text
STO-001
CAB-002
CAB-001
```

### Eliminar filas duplicadas · `m12.querying.distinct-rows`

Devolver una vez cada combinación distinta de las columnas seleccionadas.

Efecto: Solo lee datos. · Lecciones relacionadas: [DISTINCT y duplicados](../../modules/m02/distinct/README.es.md)

**SQL estándar** · `standard`: `SELECT DISTINCT column_a FROM table_name`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT DISTINCT status FROM orders ORDER BY status;
```

Resultado:

```text
cancelled
pending
shipped
```

### Expresión condicional · `m12.querying.case-expression`

Elegir un valor por fila con CASE WHEN ... THEN ... ELSE ... END.

Efecto: Solo lee datos. · Lecciones relacionadas: [Expresiones CASE](../../modules/m02/case-expressions/README.es.md)

**SQL estándar** · `standard`: `CASE WHEN condition THEN value_a ELSE value_b END`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT sku, CASE WHEN unit_price_cents >= 2000 THEN 'high' ELSE 'standard' END AS price_band FROM products WHERE category_id = 1 ORDER BY sku;
```

Resultado:

```text
CAB-001 | standard
CAB-002 | standard
CAB-003 | high
```

## Navegación

[Guía](../../docs/localized/README.es.md) · [Siguiente: Filtros y operadores](../filtering-operators/README.es.md)
