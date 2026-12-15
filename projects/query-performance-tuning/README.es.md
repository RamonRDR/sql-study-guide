# Optimización del rendimiento de consultas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Mejorar consultas lentas con planes, índices y evidencia de antes y después

## Prerrequisitos

[Índices compuestos y de cobertura](../../modules/m09/composite-indexes/README.es.md) · [Paginación por clave](../../modules/m09/keyset-pagination/README.es.md).

## Escenario

Se han reportado como lentas tres consultas sobre una tabla de 20000 eventos: los eventos grandes de un cliente, un recuento por prefijo del código de cliente y una página profunda de un listado. Recogerás evidencia antes de cambiar nada, aplicarás correcciones específicas y demostrarás que los resultados se mantienen mientras los planes mejoran.

## Tareas

1. Construye la tabla event_lab del módulo de rendimiento.
2. Ejecuta las tres consultas lentas, guarda sus resultados y lee sus planes.
3. Añade un índice compuesto para el filtro de cliente e importe, un índice sobre customer_code y un índice único sobre event_id, y luego ejecuta ANALYZE.
4. Reescribe el filtro de prefijo como un rango y la página profunda con OFFSET como una página por clave.
5. Compara resultados y planes antes y después, y escribe un breve resumen de antes y después.

## Resultados esperados

Construye la tabla de laboratorio:

```sql
DROP TABLE IF EXISTS event_lab;
CREATE TEMP TABLE event_lab AS WITH RECURSIVE n (i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n WHERE i < 20000) SELECT i AS event_id, i % 1000 AS customer_no, (i * 37) % 5000 AS amount_cents, CASE WHEN i % 10 = 0 THEN 'error' ELSE 'ok' END AS status, 'C' || (1000 + i % 1000) AS customer_code FROM n;
```

Las consultas lentas y sus resultados:

```sql
SELECT event_id, amount_cents FROM event_lab WHERE customer_no = 42 AND amount_cents >= 4500 ORDER BY amount_cents, event_id;
SELECT COUNT(*) AS events FROM event_lab WHERE substr(customer_code, 1, 4) = 'C104';
SELECT event_id, amount_cents FROM event_lab ORDER BY event_id LIMIT 3 OFFSET 19000;
```

```text
4042 | 4554
9042 | 4554
14042 | 4554
19042 | 4554

200

19001 | 3037
19002 | 3074
19003 | 3111
```

Planes antes de los cambios:

```sql
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id, amount_cents FROM event_lab WHERE customer_no = 42 AND amount_cents >= 4500 ORDER BY amount_cents, event_id;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id, amount_cents FROM event_lab WHERE customer_no = 42 AND amount_cents >= 4500 ORDER BY amount_cents, event_id;
```

Planes después de los cambios:

```sql
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id, amount_cents FROM event_lab WHERE customer_no = 42 AND amount_cents >= 4500 ORDER BY amount_cents, event_id;
EXPLAIN QUERY PLAN SELECT COUNT(*) AS events FROM event_lab WHERE substr(customer_code, 1, 4) = 'C104';
EXPLAIN QUERY PLAN SELECT COUNT(*) AS events FROM event_lab WHERE customer_code >= 'C104' AND customer_code < 'C105';
EXPLAIN QUERY PLAN SELECT event_id, amount_cents FROM event_lab WHERE event_id > 19000 ORDER BY event_id LIMIT 3;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id, amount_cents FROM event_lab WHERE customer_no = 42 AND amount_cents >= 4500 ORDER BY amount_cents, event_id;
EXPLAIN (COSTS OFF) SELECT COUNT(*) AS events FROM event_lab WHERE substr(customer_code, 1, 4) = 'C104';
EXPLAIN (COSTS OFF) SELECT COUNT(*) AS events FROM event_lab WHERE customer_code >= 'C104' AND customer_code < 'C105';
EXPLAIN (COSTS OFF) SELECT event_id, amount_cents FROM event_lab WHERE event_id > 19000 ORDER BY event_id LIMIT 3;
```

```text
query          before                      after
range filter   SCAN / Seq Scan             idx_event_lab_customer_amount
code prefix    SCAN / Seq Scan             idx_event_lab_code, after the range rewrite
deep page      skips 19000 rows            idx_event_lab_id, event_id > 19000
```

## Validación

La optimización supera la validación cuando cada consulta reescrita devuelve exactamente las filas guardadas en la tarea 2 y los planes cambian como en el resumen: antes de los índices, ambos motores recorren toda la tabla; después, el filtro de rango usa idx_event_lab_customer_amount, el recuento por prefijo solo busca en idx_event_lab_code después de reescribirlo como rango, porque con la función hay que leer todas las entradas, así que SQLite como mucho recorre el índice entero y PostgreSQL recorre la tabla, y la página por clave busca en idx_event_lab_id a partir del event_id 19000. Compara la forma de los planes, nunca costes ni tiempos.

## Solución de referencia

Intenta las tareas antes de leer esto:

```sql
CREATE INDEX idx_event_lab_customer_amount ON event_lab (customer_no, amount_cents);
CREATE INDEX idx_event_lab_code ON event_lab (customer_code);
CREATE UNIQUE INDEX idx_event_lab_id ON event_lab (event_id);
ANALYZE event_lab;
SELECT COUNT(*) AS events FROM event_lab WHERE customer_code >= 'C104' AND customer_code < 'C105';
SELECT event_id, amount_cents FROM event_lab WHERE event_id > 19000 ORDER BY event_id LIMIT 3;
```

## Rúbrica

- Evidencia, 35%: los resultados y los planes se registran antes y después de cada cambio.
- Corrección, 30%: las consultas reescritas devuelven las mismas filas.
- Correcciones específicas, 25%: cada índice sirve a una consulta concreta, y la función sobre la columna se elimina en lugar de indexarse a ciegas.
- Comunicación, 10%: el resumen dice qué cambió y por qué.

## Seguridad

Trabaja solo en tu base de práctica desechable. La tabla de laboratorio y sus índices son temporales y desaparecen al cerrar la conexión.

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Migración y refactorización de esquema](../schema-migration-refactoring/README.es.md) · [Siguiente: Capa segura de acceso a datos](../secure-data-access-layer/README.es.md)
