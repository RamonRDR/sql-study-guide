# Subconsultas y CTEs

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

Lecciones relacionadas: [Subconsultas escalares](../../modules/m05/scalar-subqueries/README.es.md) · [Subconsultas con IN y EXISTS](../../modules/m05/in-exists-subqueries/README.es.md) · [Subconsultas correlacionadas](../../modules/m05/correlated-subqueries/README.es.md) · [Tablas derivadas](../../modules/m05/derived-tables/README.es.md) · [Common table expressions](../../modules/m05/common-table-expressions/README.es.md) · [CTEs recursivas](../../modules/m05/recursive-ctes/README.es.md)

[Catálogo canónico](../../curriculum/reference-catalog.json) · [Especificación técnica](../../docs/specs/sql-reference/README.es.md)

## Operaciones

### Subconsulta escalar · `m12.subqueries-ctes.scalar-subquery`

Usar una subconsulta que devuelve un valor dentro de una expresión.

Efecto: Solo lee datos. · Lecciones relacionadas: [Subconsultas escalares](../../modules/m05/scalar-subqueries/README.es.md)

**SQL estándar** · `standard`: `SELECT ... WHERE column_a = (SELECT MAX(column_a) FROM t)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT sku FROM products WHERE unit_price_cents = (SELECT max(unit_price_cents) FROM products);
```

Resultado:

```text
TOL-001
```

Nota: Si una subconsulta escalar devuelve más de una fila, PostgreSQL genera un error y SQLite usa la primera fila en silencio.

### Subconsulta con IN · `m12.subqueries-ctes.in-subquery`

Conservar las filas cuyo valor aparece en el resultado de una subconsulta.

Efecto: Solo lee datos. · Lecciones relacionadas: [Subconsultas con IN y EXISTS](../../modules/m05/in-exists-subqueries/README.es.md)

**SQL estándar** · `standard`: `SELECT ... WHERE key IN (SELECT key FROM t)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT name FROM customers WHERE customer_id IN (SELECT customer_id FROM orders WHERE status = 'pending') ORDER BY name;
```

Resultado:

```text
Ana Example
Bruno Sample
```

Nota: NOT IN no devuelve filas cuando la subconsulta produce un NULL; prefiera NOT EXISTS para anti-joins.

### EXISTS y NOT EXISTS · `m12.subqueries-ctes.exists-subquery`

Comprobar si una subconsulta correlacionada encuentra al menos una fila.

Efecto: Solo lee datos. · Lecciones relacionadas: [Subconsultas con IN y EXISTS](../../modules/m05/in-exists-subqueries/README.es.md) · [Subconsultas correlacionadas](../../modules/m05/correlated-subqueries/README.es.md)

**SQL estándar** · `standard`: `SELECT ... WHERE NOT EXISTS (SELECT 1 FROM t WHERE t.key = outer.key)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT name FROM customers c WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.customer_id);
```

Resultado:

```text
Elena Mock
```

### Tabla derivada · `m12.subqueries-ctes.derived-table`

Consultar el resultado de una subconsulta en FROM como si fuera una tabla.

Efecto: Solo lee datos. · Lecciones relacionadas: [Tablas derivadas](../../modules/m05/derived-tables/README.es.md)

**SQL estándar** · `standard`: `SELECT ... FROM (SELECT ...) AS alias`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT max(total) FROM (SELECT order_id, sum(quantity * unit_price_cents) AS total FROM order_items GROUP BY order_id) AS t;
```

Resultado:

```text
8470
```

Nota: PostgreSQL anterior a la versión 16 exige alias en una tabla derivada; SQLite no.

### Common table expression · `m12.subqueries-ctes.common-table-expression`

Nombrar un resultado intermedio con WITH y consultarlo debajo.

Efecto: Solo lee datos. · Lecciones relacionadas: [Common table expressions](../../modules/m05/common-table-expressions/README.es.md)

**SQL estándar** · `standard`: `WITH name AS (SELECT ...) SELECT ... FROM name`

**SQLite · PostgreSQL** · `verified`

```sql
WITH totals AS (SELECT order_id, sum(quantity * unit_price_cents) AS total FROM order_items GROUP BY order_id) SELECT order_id, total FROM totals WHERE total > 7000 ORDER BY order_id;
```

Resultado:

```text
2 | 8470
4 | 7960
```

### CTE recursiva · `m12.subqueries-ctes.recursive-cte`

Generar filas paso a paso con WITH RECURSIVE y una condición de parada.

Efecto: Solo lee datos. · Lecciones relacionadas: [CTEs recursivas](../../modules/m05/recursive-ctes/README.es.md)

**SQL estándar** · `standard`: `WITH RECURSIVE name (n) AS (SELECT 1 UNION ALL SELECT n + 1 FROM name WHERE n < 3) SELECT n FROM name`

**SQLite · PostgreSQL** · `verified`

```sql
WITH RECURSIVE days(n) AS (SELECT 1 UNION ALL SELECT n + 1 FROM days WHERE n < 3) SELECT n FROM days;
```

Resultado:

```text
1
2
3
```

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Joins y operaciones de conjunto](../joins-set-operations/README.es.md) · [Siguiente: Window functions](../window-functions/README.es.md)
