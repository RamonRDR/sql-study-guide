# Joins y operaciones de conjunto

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

Lecciones relacionadas: [INNER JOIN](../../modules/m04/inner-join/README.es.md) · [LEFT JOIN y coincidencias ausentes](../../modules/m04/left-join/README.es.md) · [RIGHT y FULL OUTER JOIN](../../modules/m04/right-full-join/README.es.md) · [CROSS JOIN y productos cartesianos accidentales](../../modules/m04/cross-join/README.es.md) · [Self joins](../../modules/m04/self-join/README.es.md) · [UNION, INTERSECT y EXCEPT](../../modules/m04/set-operations/README.es.md) · [Semi-joins y anti-joins](../../modules/m04/semi-anti-joins/README.es.md)

[Catálogo canónico](../../curriculum/reference-catalog.json) · [Especificación técnica](../../docs/specs/sql-reference/README.es.md)

## Operaciones

### Inner join · `m12.joins-set-operations.inner-join`

Combinar filas de dos tablas cuando la condición de unión coincide.

Efecto: Solo lee datos. · Lecciones relacionadas: [INNER JOIN](../../modules/m04/inner-join/README.es.md)

**SQL estándar** · `standard`: `SELECT ... FROM a JOIN b ON b.key = a.key`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT p.sku, c.name FROM products p JOIN categories c ON c.category_id = p.category_id WHERE p.product_id IN (1, 4) ORDER BY p.sku;
```

Resultado:

```text
CAB-001 | Cables
TOL-001 | Hand Tools
```

### Left join · `m12.joins-set-operations.left-join`

Conservar todas las filas de la tabla izquierda y rellenar las coincidencias ausentes con NULLs.

Efecto: Solo lee datos. · Lecciones relacionadas: [LEFT JOIN y coincidencias ausentes](../../modules/m04/left-join/README.es.md)

**SQL estándar** · `standard`: `SELECT ... FROM a LEFT JOIN b ON b.key = a.key`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT c.name, count(o.order_id) FROM customers c LEFT JOIN orders o ON o.customer_id = c.customer_id GROUP BY c.customer_id, c.name ORDER BY c.customer_id;
```

Resultado:

```text
Ana Example | 2
Bruno Sample | 2
Carla Demo | 1
Diego Test | 1
Elena Mock | 0
```

### Right join · `m12.joins-set-operations.right-join`

Conservar todas las filas de la tabla derecha; normalmente se reescribe como left join con las tablas intercambiadas.

Efecto: Solo lee datos. · Lecciones relacionadas: [RIGHT y FULL OUTER JOIN](../../modules/m04/right-full-join/README.es.md)

**SQL estándar** · `standard`: `SELECT ... FROM a RIGHT JOIN b ON b.key = a.key`

**SQLite · PostgreSQL** · `verified` · SQLite 3.39.0+

```sql
SELECT c.name, o.order_id FROM orders o RIGHT JOIN customers c ON c.customer_id = o.customer_id WHERE o.order_id IS NULL;
```

Resultado:

```text
Elena Mock | NULL
```

Nota: SQLite admite RIGHT JOIN desde la 3.39; en versiones anteriores, intercambie las tablas y use LEFT JOIN.

### Full outer join · `m12.joins-set-operations.full-join`

Conservar las filas sin coincidencia de ambos lados, con NULLs donde falta el otro lado.

Efecto: Solo lee datos. · Lecciones relacionadas: [RIGHT y FULL OUTER JOIN](../../modules/m04/right-full-join/README.es.md)

**SQL estándar** · `standard`: `SELECT ... FROM a FULL JOIN b ON b.key = a.key`

**SQLite · PostgreSQL** · `verified` · SQLite 3.39.0+

```sql
SELECT c.name, p.sku FROM (SELECT * FROM categories WHERE category_id <= 2) c FULL JOIN (SELECT * FROM products WHERE unit_price_cents > 2400) p ON p.category_id = c.category_id ORDER BY coalesce(p.sku, ''), coalesce(c.name, '');
```

Resultado:

```text
Cables | NULL
NULL | OFF-003
Hand Tools | TOL-001
```

Nota: SQLite admite FULL JOIN desde la 3.39. El ejemplo ordena con coalesce porque los motores colocan los NULLs de forma diferente.

### Cross join · `m12.joins-set-operations.cross-join`

Combinar cada fila de una tabla con cada fila de otra; el número de filas se multiplica.

Efecto: Solo lee datos. · Lecciones relacionadas: [CROSS JOIN y productos cartesianos accidentales](../../modules/m04/cross-join/README.es.md)

**SQL estándar** · `standard`: `SELECT ... FROM a CROSS JOIN b`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT w.code, s.name FROM warehouses w CROSS JOIN (SELECT name FROM suppliers WHERE supplier_id <= 2) s ORDER BY w.code, s.name;
```

Resultado:

```text
WH-N | Atlas Parts Co.
WH-N | Blue Harbor Supply
WH-S | Atlas Parts Co.
WH-S | Blue Harbor Supply
```

### Self join · `m12.joins-set-operations.self-join`

Unir una tabla consigo misma con dos alias para comparar filas de la misma tabla.

Efecto: Solo lee datos. · Lecciones relacionadas: [Self joins](../../modules/m04/self-join/README.es.md)

**SQL estándar** · `standard`: `SELECT ... FROM t AS a JOIN t AS b ON ...`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT a.sku, b.sku FROM products a JOIN products b ON b.category_id = a.category_id AND b.unit_price_cents < a.unit_price_cents WHERE a.category_id = 1 ORDER BY a.sku, b.sku;
```

Resultado:

```text
CAB-002 | CAB-001
CAB-003 | CAB-001
CAB-003 | CAB-002
```

### Union · `m12.joins-set-operations.union`

Apilar dos resultados compatibles y eliminar filas duplicadas.

Efecto: Solo lee datos. · Lecciones relacionadas: [UNION, INTERSECT y EXCEPT](../../modules/m04/set-operations/README.es.md)

**SQL estándar** · `standard`: `SELECT ... UNION SELECT ...`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT country_code FROM suppliers UNION SELECT 'BR' ORDER BY 1;
```

Resultado:

```text
BR
ES
US
```

### Union all · `m12.joins-set-operations.union-all`

Apilar dos resultados compatibles y conservar todas las filas, incluidas las duplicadas.

Efecto: Solo lee datos. · Lecciones relacionadas: [UNION, INTERSECT y EXCEPT](../../modules/m04/set-operations/README.es.md)

**SQL estándar** · `standard`: `SELECT ... UNION ALL SELECT ...`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT 'BR' UNION ALL SELECT country_code FROM suppliers ORDER BY 1;
```

Resultado:

```text
BR
BR
ES
US
```

### Intersect · `m12.joins-set-operations.intersect`

Devolver las filas distintas presentes en ambos resultados.

Efecto: Solo lee datos. · Lecciones relacionadas: [UNION, INTERSECT y EXCEPT](../../modules/m04/set-operations/README.es.md)

**SQL estándar** · `standard`: `SELECT ... INTERSECT SELECT ...`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT customer_id FROM orders WHERE status = 'shipped' INTERSECT SELECT customer_id FROM orders WHERE status = 'pending' ORDER BY 1;
```

Resultado:

```text
1
2
```

### Except · `m12.joins-set-operations.except`

Devolver las filas distintas del primer resultado que no aparecen en el segundo.

Efecto: Solo lee datos. · Lecciones relacionadas: [UNION, INTERSECT y EXCEPT](../../modules/m04/set-operations/README.es.md) · [Semi-joins y anti-joins](../../modules/m04/semi-anti-joins/README.es.md)

**SQL estándar** · `standard`: `SELECT ... EXCEPT SELECT ...`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT customer_id FROM customers EXCEPT SELECT customer_id FROM orders ORDER BY 1;
```

Resultado:

```text
5
```

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Agregación](../aggregation/README.es.md) · [Siguiente: Subconsultas y CTEs](../subqueries-ctes/README.es.md)
