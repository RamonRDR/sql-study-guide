# Filtros y operadores

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar intención, sintaxis, efecto y soporte por dialecto de 8 operaciones lógicas

## Alcance

Una entrada por operación lógica, con una forma en SQL estándar y variantes para SQLite y PostgreSQL. Los ejemplos se ejecutan sobre el dataset ficticio de práctica; una sintaxis parecida nunca se toma como prueba de un comportamiento equivalente, y cada diferencia se indica en una nota.

Estados:

- `standard`: Forma definida por el estándar SQL, mostrada como base conceptual; no se ejecuta.
- `extension`: No se afirma una forma estándar; cada motor usa su propia sintaxis.
- `verified`: Ejemplo ejecutado por scripts/m12_smoke.py sobre una copia nueva del dataset de práctica, con el resultado mostrado.
- `documentary`: Sintaxis mostrada, pero no ejecutada por las comprobaciones de la referencia; la línea de evidencia indica la lección cuyas comprobaciones la cubren, o ninguna.
- `unsupported`: El motor no tiene equivalente directo; vea la nota.

Lecciones relacionadas: [Filtrar con WHERE](../../modules/m02/where-filters/README.es.md) · [IN, BETWEEN y LIKE](../../modules/m02/in-between-like/README.es.md) · [Funciones de texto](../../modules/m02/text-functions/README.es.md) · [Filtrar valores NULL](../../modules/m02/null-filters/README.es.md) · [NULL y lógica de tres valores](../../modules/m01/null-semantics/README.es.md)

[Catálogo canónico](../../curriculum/reference-catalog.json) · [Especificación técnica](../../docs/specs/sql-reference/README.es.md)

## Operaciones

### Comparar valores · `m12.filtering-operators.compare-values`

Conservar las filas en que una comparación con =, <>, <, <=, > o >= es verdadera.

Efecto: Solo lee datos. · Lecciones relacionadas: [Filtrar con WHERE](../../modules/m02/where-filters/README.es.md)

**SQL estándar** · `standard`: `SELECT ... WHERE column_a < 600`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT sku FROM products WHERE unit_price_cents < 600 ORDER BY sku;
```

Resultado:

```text
OFF-001
STO-003
```

### Combinar condiciones · `m12.filtering-operators.combine-conditions`

Combinar condiciones con AND, OR y NOT; use paréntesis para hacer explícita la precedencia.

Efecto: Solo lee datos. · Lecciones relacionadas: [Filtrar con WHERE](../../modules/m02/where-filters/README.es.md)

**SQL estándar** · `standard`: `SELECT ... WHERE a AND (b OR NOT c)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT sku FROM products WHERE active = 1 AND (category_id = 2 OR unit_price_cents < 500) ORDER BY sku;
```

Resultado:

```text
OFF-001
TOL-001
TOL-002
```

### Coincidir con una lista · `m12.filtering-operators.match-list`

Conservar las filas cuyo valor es igual a un elemento de una lista con IN.

Efecto: Solo lee datos. · Lecciones relacionadas: [IN, BETWEEN y LIKE](../../modules/m02/in-between-like/README.es.md)

**SQL estándar** · `standard`: `SELECT ... WHERE column_a IN (value_1, value_2)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT order_id FROM orders WHERE status IN ('pending', 'cancelled') ORDER BY order_id;
```

Resultado:

```text
3
4
6
```

### Coincidir con un rango · `m12.filtering-operators.match-range`

Conservar las filas dentro de un rango inclusivo con BETWEEN.

Efecto: Solo lee datos. · Lecciones relacionadas: [IN, BETWEEN y LIKE](../../modules/m02/in-between-like/README.es.md)

**SQL estándar** · `standard`: `SELECT ... WHERE column_a BETWEEN low AND high`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT order_id FROM orders WHERE ordered_on BETWEEN '2026-01-10' AND '2026-01-20' ORDER BY order_id;
```

Resultado:

```text
3
4
5
```

### Coincidir con un patrón · `m12.filtering-operators.match-pattern`

Comparar texto con LIKE, donde % representa cualquier secuencia y _ un carácter.

Efecto: Solo lee datos. · Lecciones relacionadas: [IN, BETWEEN y LIKE](../../modules/m02/in-between-like/README.es.md)

**SQL estándar** · `standard`: `SELECT ... WHERE column_a LIKE '%part%'`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT sku FROM products WHERE name LIKE '%cable%' ORDER BY sku;
```

Resultado:

```text
CAB-001
CAB-002
CAB-003
```

### Coincidencia sin distinguir mayúsculas · `m12.filtering-operators.case-insensitive-match`

Comparar texto sin considerar mayúsculas y minúsculas; la forma portable compara valores en minúsculas.

Efecto: Solo lee datos. · Lecciones relacionadas: [IN, BETWEEN y LIKE](../../modules/m02/in-between-like/README.es.md) · [Funciones de texto](../../modules/m02/text-functions/README.es.md)

**SQL estándar** · `standard`: `SELECT ... WHERE LOWER(column_a) LIKE 'part%'`

**SQLite** · `verified`

```sql
SELECT sku FROM products WHERE name LIKE 'usb%' ORDER BY sku;
```

Resultado:

```text
CAB-001
CAB-002
```

**PostgreSQL** · `verified`

```sql
SELECT sku FROM products WHERE name ILIKE 'usb%' ORDER BY sku;
```

Resultado:

```text
CAB-001
CAB-002
```

Nota: El LIKE de SQLite ignora mayúsculas en letras ASCII por defecto; el LIKE de PostgreSQL distingue mayúsculas e ILIKE es una extensión de PostgreSQL. lower(name) LIKE 'usb%' funciona en ambos.

### Comprobar NULL · `m12.filtering-operators.test-null`

Encontrar valores ausentes con IS NULL; una comparación como = NULL nunca es verdadera.

Efecto: Solo lee datos. · Lecciones relacionadas: [Filtrar valores NULL](../../modules/m02/null-filters/README.es.md) · [NULL y lógica de tres valores](../../modules/m01/null-semantics/README.es.md)

**SQL estándar** · `standard`: `SELECT ... WHERE column_a IS NULL`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT c.name FROM customers c LEFT JOIN orders o ON o.customer_id = c.customer_id WHERE o.order_id IS NULL;
```

Resultado:

```text
Elena Mock
```

### Comparación segura con NULL · `m12.filtering-operators.null-safe-comparison`

Tratar dos NULLs como iguales y un NULL y un valor como diferentes.

Efecto: Solo lee datos. · Lecciones relacionadas: [NULL y lógica de tres valores](../../modules/m01/null-semantics/README.es.md)

**SQL estándar** · `standard`: `SELECT ... WHERE column_a IS DISTINCT FROM column_b`

**SQLite** · `verified`

```sql
SELECT count(*) FROM (SELECT 1 AS a, CAST(NULL AS INTEGER) AS b UNION ALL SELECT NULL, NULL UNION ALL SELECT 1, 1) AS t WHERE a IS NOT b;
```

Resultado:

```text
1
```

**PostgreSQL** · `verified`

```sql
SELECT count(*) FROM (SELECT 1 AS a, CAST(NULL AS INTEGER) AS b UNION ALL SELECT NULL, NULL UNION ALL SELECT 1, 1) AS t WHERE a IS DISTINCT FROM b;
```

Resultado:

```text
1
```

Nota: SQLite usa IS e IS NOT para esta comparación desde hace mucho y acepta IS DISTINCT FROM solo desde la 3.39; PostgreSQL usa IS DISTINCT FROM.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Consultas](../querying/README.es.md) · [Siguiente: Funciones de texto y fecha](../text-date-functions/README.es.md)
