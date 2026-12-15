# Agregación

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

Lecciones relacionadas: [Funciones de agregación](../../modules/m03/aggregate-functions/README.es.md) · [COUNT(*), COUNT(columna) y COUNT(DISTINCT)](../../modules/m03/count-variants/README.es.md) · [GROUP BY](../../modules/m03/group-by/README.es.md) · [Trampas del agrupamiento](../../modules/m03/grouping-pitfalls/README.es.md) · [Filtrar grupos con HAVING](../../modules/m03/having/README.es.md) · [Agregación condicional](../../modules/m03/conditional-aggregation/README.es.md) · [Construir informes de resumen](../../modules/m03/summary-reports/README.es.md)

[Catálogo canónico](../../curriculum/reference-catalog.json) · [Especificación técnica](../../docs/specs/sql-reference/README.es.md)

## Operaciones

### Contar filas · `m12.aggregation.count-rows`

Contar filas con count(*); count(columna) omite NULLs.

Efecto: Solo lee datos. · Lecciones relacionadas: [Funciones de agregación](../../modules/m03/aggregate-functions/README.es.md) · [COUNT(*), COUNT(columna) y COUNT(DISTINCT)](../../modules/m03/count-variants/README.es.md)

**SQL estándar** · `standard`: `SELECT COUNT(*) FROM table_name`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT count(*) FROM orders;
```

Resultado:

```text
6
```

### Contar valores distintos · `m12.aggregation.count-distinct`

Contar cuántos valores diferentes y no NULL tiene una columna.

Efecto: Solo lee datos. · Lecciones relacionadas: [COUNT(*), COUNT(columna) y COUNT(DISTINCT)](../../modules/m03/count-variants/README.es.md)

**SQL estándar** · `standard`: `SELECT COUNT(DISTINCT column_a) FROM table_name`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT count(DISTINCT customer_id) FROM orders;
```

Resultado:

```text
4
```

### Suma y promedio · `m12.aggregation.sum-average`

Sumar valores con sum y promediarlos con avg; ambos ignoran NULLs.

Efecto: Solo lee datos. · Lecciones relacionadas: [Funciones de agregación](../../modules/m03/aggregate-functions/README.es.md)

**SQL estándar** · `standard`: `SELECT SUM(column_a), AVG(column_a) FROM table_name`

**SQLite** · `verified`

```sql
SELECT sum(quantity), avg(quantity) FROM order_items WHERE order_id = 5;
```

Resultado:

```text
6 | 2.0
```

**PostgreSQL** · `verified`

```sql
SELECT sum(quantity), avg(quantity) FROM order_items WHERE order_id = 5;
```

Resultado:

```text
6 | 2.0000000000000000
```

Nota: Los tipos del resultado difieren: avg de SQLite devuelve coma flotante y avg de enteros en PostgreSQL devuelve numeric con muchos decimales. Redondee o convierta antes de comparar.

### Mínimo y máximo · `m12.aggregation.min-max`

Encontrar el menor y el mayor valor de una columna.

Efecto: Solo lee datos. · Lecciones relacionadas: [Funciones de agregación](../../modules/m03/aggregate-functions/README.es.md)

**SQL estándar** · `standard`: `SELECT MIN(column_a), MAX(column_a) FROM table_name`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT min(unit_price_cents), max(unit_price_cents) FROM products;
```

Resultado:

```text
450 | 3490
```

### Agrupar filas · `m12.aggregation.group-rows`

Agregar por grupo con GROUP BY; toda columna seleccionada se agrupa o se agrega.

Efecto: Solo lee datos. · Lecciones relacionadas: [GROUP BY](../../modules/m03/group-by/README.es.md) · [Trampas del agrupamiento](../../modules/m03/grouping-pitfalls/README.es.md)

**SQL estándar** · `standard`: `SELECT column_a, COUNT(*) FROM table_name GROUP BY column_a`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT status, count(*) FROM orders GROUP BY status ORDER BY status;
```

Resultado:

```text
cancelled | 1
pending | 2
shipped | 3
```

Nota: SQLite acepta columnas sueltas que no se agrupan ni se agregan y devuelve el valor de alguna fila; PostgreSQL las rechaza. Escriba consultas que PostgreSQL acepte.

### Filtrar grupos · `m12.aggregation.filter-groups`

Conservar solo los grupos cuyo agregado cumple una condición con HAVING.

Efecto: Solo lee datos. · Lecciones relacionadas: [Filtrar grupos con HAVING](../../modules/m03/having/README.es.md)

**SQL estándar** · `standard`: `SELECT ... GROUP BY column_a HAVING COUNT(*) > 1`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT customer_id, count(*) FROM orders GROUP BY customer_id HAVING count(*) > 1 ORDER BY customer_id;
```

Resultado:

```text
1 | 2
2 | 2
```

### Agregado condicional · `m12.aggregation.conditional-aggregate`

Agregar solo las filas que cumplen una condición con FILTER (WHERE ...).

Efecto: Solo lee datos. · Lecciones relacionadas: [Agregación condicional](../../modules/m03/conditional-aggregation/README.es.md)

**SQL estándar** · `standard`: `COUNT(*) FILTER (WHERE condition)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT count(*) FILTER (WHERE status = 'shipped'), count(*) FROM orders;
```

Resultado:

```text
3 | 6
```

Nota: SQLite acepta FILTER en agregados desde la 3.30. La alternativa portable es sum(CASE WHEN condición THEN 1 ELSE 0 END).

### Concatenar un grupo · `m12.aggregation.concatenate-group`

Unir los valores de un grupo en un único texto.

Efecto: Solo lee datos. · Lecciones relacionadas: [Construir informes de resumen](../../modules/m03/summary-reports/README.es.md)

**SQL estándar** · `standard`: `LISTAGG(column_a, ',') WITHIN GROUP (ORDER BY column_a)`

**SQLite** · `verified`

```sql
SELECT group_concat(code, ',') IN ('WH-N,WH-S', 'WH-S,WH-N') FROM warehouses;
```

Resultado:

```text
1
```

**PostgreSQL** · `verified`

```sql
SELECT string_agg(code, ',' ORDER BY code) FROM warehouses;
```

Resultado:

```text
WH-N,WH-S
```

Nota: Antes de la 3.44, group_concat de SQLite no garantiza el orden de los valores, por eso el ejemplo solo comprueba que aparecen ambos códigos. string_agg de PostgreSQL acepta ORDER BY dentro de la llamada.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Funciones de texto y fecha](../text-date-functions/README.es.md) · [Siguiente: Joins y operaciones de conjunto](../joins-set-operations/README.es.md)
