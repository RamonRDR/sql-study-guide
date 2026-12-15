# Window functions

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

Lecciones relacionadas: [Fundamentos de window functions](../../modules/m05/window-basics/README.es.md) · [Funciones de ranking](../../modules/m05/ranking-functions/README.es.md) · [Totales acumulados y frames](../../modules/m05/running-totals/README.es.md) · [LAG, LEAD y comparaciones entre períodos](../../modules/m05/lag-lead/README.es.md)

[Catálogo canónico](../../curriculum/reference-catalog.json) · [Especificación técnica](../../docs/specs/sql-reference/README.es.md)

## Operaciones

### Numerar filas · `m12.window-functions.row-number`

Asignar 1, 2, 3 ... en el orden de la ventana con row_number.

Efecto: Solo lee datos. · Lecciones relacionadas: [Fundamentos de window functions](../../modules/m05/window-basics/README.es.md) · [Funciones de ranking](../../modules/m05/ranking-functions/README.es.md)

**SQL estándar** · `standard`: `ROW_NUMBER() OVER (ORDER BY column_a)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT sku, row_number() OVER (ORDER BY unit_price_cents DESC) AS position FROM products WHERE category_id = 1 ORDER BY position;
```

Resultado:

```text
CAB-003 | 1
CAB-002 | 2
CAB-001 | 3
```

### Ranking con huecos · `m12.window-functions.rank`

Dar el mismo puesto a los empates y saltar las posiciones siguientes con rank.

Efecto: Solo lee datos. · Lecciones relacionadas: [Funciones de ranking](../../modules/m05/ranking-functions/README.es.md)

**SQL estándar** · `standard`: `RANK() OVER (ORDER BY column_a DESC)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT order_id, product_id, rank() OVER (ORDER BY quantity DESC) AS position FROM order_items WHERE order_id IN (1, 2, 5) ORDER BY position, order_id, product_id;
```

Resultado:

```text
1 | 7 | 1
5 | 8 | 2
1 | 1 | 3
2 | 9 | 3
5 | 5 | 3
2 | 4 | 6
5 | 3 | 6
```

### Ranking sin huecos · `m12.window-functions.dense-rank`

Dar el mismo puesto a los empates y continuar con el número siguiente con dense_rank.

Efecto: Solo lee datos. · Lecciones relacionadas: [Funciones de ranking](../../modules/m05/ranking-functions/README.es.md)

**SQL estándar** · `standard`: `DENSE_RANK() OVER (ORDER BY column_a DESC)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT order_id, product_id, dense_rank() OVER (ORDER BY quantity DESC) AS position FROM order_items WHERE order_id IN (1, 2, 5) ORDER BY position, order_id, product_id;
```

Resultado:

```text
1 | 7 | 1
5 | 8 | 2
1 | 1 | 3
2 | 9 | 3
5 | 5 | 3
2 | 4 | 4
5 | 3 | 4
```

### Agregado por partición · `m12.window-functions.partition-aggregate`

Mostrar un agregado del grupo en cada fila con PARTITION BY, sin colapsar las filas.

Efecto: Solo lee datos. · Lecciones relacionadas: [Fundamentos de window functions](../../modules/m05/window-basics/README.es.md)

**SQL estándar** · `standard`: `MAX(column_a) OVER (PARTITION BY column_b)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT sku, unit_price_cents, max(unit_price_cents) OVER (PARTITION BY category_id) FROM products WHERE category_id IN (1, 4) ORDER BY sku;
```

Resultado:

```text
CAB-001 | 1290 | 2190
CAB-002 | 1690 | 2190
CAB-003 | 2190 | 2190
STO-001 | 1990 | 1990
STO-002 | 690 | 1990
STO-003 | 540 | 1990
```

### Total acumulado · `m12.window-functions.running-total`

Acumular una suma en el orden de la ventana.

Efecto: Solo lee datos. · Lecciones relacionadas: [Totales acumulados y frames](../../modules/m05/running-totals/README.es.md)

**SQL estándar** · `standard`: `SUM(column_a) OVER (ORDER BY column_b)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT movement_id, quantity, sum(quantity) OVER (ORDER BY movement_id) FROM stock_movements WHERE product_id = 1 ORDER BY movement_id;
```

Resultado:

```text
1 | 50 | 50
12 | -2 | 48
```

### Marco deslizante · `m12.window-functions.sliding-frame`

Agregar sobre un número fijo de filas vecinas con ROWS BETWEEN.

Efecto: Solo lee datos. · Lecciones relacionadas: [Totales acumulados y frames](../../modules/m05/running-totals/README.es.md)

**SQL estándar** · `standard`: `SUM(column_a) OVER (ORDER BY column_b ROWS BETWEEN 1 PRECEDING AND CURRENT ROW)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT movement_id, sum(quantity) OVER (ORDER BY movement_id ROWS BETWEEN 1 PRECEDING AND CURRENT ROW) FROM stock_movements WHERE product_id IN (1, 7) ORDER BY movement_id;
```

Resultado:

```text
1 | 50
6 | 150
12 | 98
13 | -7
```

### Valor de la fila anterior · `m12.window-functions.previous-row`

Leer un valor de la fila anterior en el orden de la ventana con lag.

Efecto: Solo lee datos. · Lecciones relacionadas: [LAG, LEAD y comparaciones entre períodos](../../modules/m05/lag-lead/README.es.md)

**SQL estándar** · `standard`: `LAG(column_a) OVER (ORDER BY column_b)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT order_id, ordered_on, lag(ordered_on) OVER (ORDER BY ordered_on) FROM orders WHERE customer_id = 1 ORDER BY ordered_on;
```

Resultado:

```text
1 | 2026-01-05 | NULL
3 | 2026-01-12 | 2026-01-05
```

### Valor de la fila siguiente · `m12.window-functions.next-row`

Leer un valor de la fila siguiente en el orden de la ventana con lead.

Efecto: Solo lee datos. · Lecciones relacionadas: [LAG, LEAD y comparaciones entre períodos](../../modules/m05/lag-lead/README.es.md)

**SQL estándar** · `standard`: `LEAD(column_a) OVER (ORDER BY column_b)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT order_id, lead(order_id) OVER (ORDER BY order_id) FROM orders WHERE status = 'shipped' ORDER BY order_id;
```

Resultado:

```text
1 | 2
2 | 5
5 | NULL
```

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Subconsultas y CTEs](../subqueries-ctes/README.es.md) · [Siguiente: Definición de datos](../data-definition/README.es.md)
