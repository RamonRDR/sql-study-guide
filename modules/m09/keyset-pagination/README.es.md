# Paginación por clave

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Reemplazar recorridos con OFFSET grande por paginación por clave

## Prerrequisitos

[Índices compuestos y de cobertura](../composite-indexes/README.es.md) · [LIMIT y OFFSET](../../m02/limit-offset/README.es.md).

## Conceptos

La paginación con OFFSET pide una página saltando filas: la página 5001 de 3 filas significa producir y descartar 15000 filas antes. Cuanto más profunda la página, más trabajo, incluso con un índice. Las páginas también se desplazan cuando se insertan o borran filas antes de ellas, así que quien lee puede ver una fila dos veces o perder una.

La paginación por clave, también llamada seek pagination, recuerda la última clave de la página anterior y pide las filas posteriores: WHERE event_id mayor que el último id, ORDER BY event_id, LIMIT 3. Con un índice sobre la clave de ordenación, el motor salta directamente al inicio de la página, y las inserciones anteriores no la desplazan. La clave de ordenación debe ser única; cuando no lo es, añade una columna única como criterio de desempate y compara ambas, algo que los valores de fila como (amount_cents, event_id) hacen conciso.

La paginación por clave no puede saltar a un número de página cualquiera, así que sirve para la navegación de siguiente y anterior y para exportaciones de datos, mientras que OFFSET sigue siendo aceptable en tablas pequeñas.

## Ejemplos

Reconstruye la tabla de laboratorio con índices para ambas ordenaciones:

```sql
DROP TABLE IF EXISTS event_lab;
CREATE TEMP TABLE event_lab AS WITH RECURSIVE n (i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n WHERE i < 20000) SELECT i AS event_id, i % 1000 AS customer_no, (i * 37) % 5000 AS amount_cents, CASE WHEN i % 10 = 0 THEN 'error' ELSE 'ok' END AS status, 'C' || (1000 + i % 1000) AS customer_code FROM n;
CREATE UNIQUE INDEX idx_event_lab_id ON event_lab (event_id);
CREATE INDEX idx_event_lab_amount_id ON event_lab (amount_cents, event_id);
```

La misma página con OFFSET y con clave:

```sql
SELECT event_id, amount_cents FROM event_lab ORDER BY event_id LIMIT 3 OFFSET 15000;
SELECT event_id, amount_cents FROM event_lab WHERE event_id > 15000 ORDER BY event_id LIMIT 3;
```

Cómo usa el índice cada versión:

```sql
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id, amount_cents FROM event_lab ORDER BY event_id LIMIT 3 OFFSET 15000;
EXPLAIN QUERY PLAN SELECT event_id, amount_cents FROM event_lab WHERE event_id > 15000 ORDER BY event_id LIMIT 3;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id, amount_cents FROM event_lab WHERE event_id > 15000 ORDER BY event_id LIMIT 3;
```

```text
OFFSET   SCAN event_lab USING INDEX idx_event_lab_id
keyset   SEARCH event_lab USING INDEX idx_event_lab_id (event_id>?)
```

Inserta un evento antes de la página y pregunta de nuevo:

```sql
INSERT INTO event_lab (event_id, customer_no, amount_cents, status, customer_code) VALUES (0, 0, 0, 'ok', 'C1000');
SELECT event_id, amount_cents FROM event_lab ORDER BY event_id LIMIT 3 OFFSET 15000;
SELECT event_id, amount_cents FROM event_lab WHERE event_id > 15000 ORDER BY event_id LIMIT 3;
```

Una página ordenada por importe, con event_id como desempate:

```sql
SELECT event_id, amount_cents FROM event_lab WHERE (amount_cents, event_id) > (0, 10000) ORDER BY amount_cents, event_id LIMIT 3;
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id, amount_cents FROM event_lab WHERE (amount_cents, event_id) > (0, 10000) ORDER BY amount_cents, event_id LIMIT 3;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id, amount_cents FROM event_lab WHERE (amount_cents, event_id) > (0, 10000) ORDER BY amount_cents, event_id LIMIT 3;
```

## Resultados esperados

Ambas consultas de página devuelven los eventos 15001, 15002 y 15003 con importes 37, 74 y 111. Para el OFFSET, SQLite recorre el índice desde el principio y descarta 15000 entradas, pero para la clave busca directamente en el índice; el plan por clave de PostgreSQL muestra Index Cond: (event_id > 15000). Después de insertar el evento 0, la página con OFFSET se desplaza a 15000, 15001 y 15002, mientras que la página por clave no cambia. La página posterior a (0, 10000) devuelve 15000 y 20000 con importe 0 y luego 2973 con importe 1, y ambos motores buscan en idx_event_lab_amount_id con la condición de valor de fila.

## Errores comunes

Paginar por una clave de ordenación no única sin desempate. Usar OFFSET para páginas profundas de tablas grandes. Mezclar direcciones de ordenación sin un índice compatible. Recordar el número de página en lugar de la última clave.

## Seguridad

El evento insertado solo va a la tabla temporal de laboratorio.

## Actividad guiada

Escribe la consulta de la página posterior a (37, 15001) en el orden por importe y la consulta de la página anterior al evento 15001 en el orden por event_id, usando ORDER BY event_id DESC e invirtiendo el resultado.

## Resumen

La paginación por clave busca después de la última clave en lugar de saltar filas, lo que mantiene las páginas profundas rápidas y estables cuando se insertan filas.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Consultas N+1 y procesamiento por lotes](../n-plus-one/README.es.md) · [Siguiente: Estadísticas y mantenimiento](../statistics-maintenance/README.es.md)
