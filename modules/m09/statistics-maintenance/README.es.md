# Estadísticas y mantenimiento

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar ANALYZE, VACUUM y su efecto en los planes

## Prerrequisitos

[Leer planes de ejecución](../execution-plans/README.es.md).

## Conceptos

El planificador estima cuántas filas devolverá cada paso y elige el plan más barato para esas estimaciones. Las estimaciones vienen de estadísticas: el número de filas, los valores distintos y los valores más comunes con sus frecuencias. ANALYZE las recoge. En PostgreSQL, el demonio autovacuum analiza las tablas después de suficientes cambios, pero no las tablas temporales, y una tabla que nunca se analizó tiene reltuples igual a -1. En SQLite, ANALYZE guarda un resumen por índice en sqlite_stat1, y PRAGMA optimize lo ejecuta cuando parece útil.

Las estadísticas desactualizadas o ausentes llevan a malos planes: el planificador puede usar un índice para un valor que cumplen casi todas las filas, o recorrer una tabla por un valor que cumplen pocas. Ejecuta ANALYZE después de cargas masivas y de grandes cambios, y antes de leer planes que importan.

VACUUM es otra tarea. PostgreSQL conserva versiones antiguas de las filas después de updates y deletes; VACUUM hace reutilizable ese espacio y actualiza la información de visibilidad que necesitan los index-only scans, y autovacuum lo ejecuta automáticamente. El VACUUM de SQLite reconstruye el archivo de la base de datos para recuperar espacio. Ninguno de los dos puede ejecutarse dentro de una transacción, así que esta lección explica VACUUM pero no lo ejecuta.

## Ejemplos

Reconstruye la tabla de laboratorio con un índice sobre status y mira el plan antes de que exista ninguna estadística:

```sql
DROP TABLE IF EXISTS event_lab;
CREATE TEMP TABLE event_lab AS WITH RECURSIVE n (i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n WHERE i < 20000) SELECT i AS event_id, i % 1000 AS customer_no, (i * 37) % 5000 AS amount_cents, CASE WHEN i % 10 = 0 THEN 'error' ELSE 'ok' END AS status, 'C' || (1000 + i % 1000) AS customer_code FROM n;
CREATE INDEX idx_event_lab_status ON event_lab (status);
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE status = 'ok';
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id FROM event_lab WHERE status = 'ok';
SELECT reltuples FROM pg_class WHERE oid = 'event_lab'::regclass;
```

Recoge estadísticas y mira de nuevo:

```sql
ANALYZE event_lab;
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE status = 'ok';
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id FROM event_lab WHERE status = 'ok';
SELECT reltuples FROM pg_class WHERE oid = 'event_lab'::regclass;
```

Lee las estadísticas que guardó cada motor:

```sql
-- SQLite
SELECT tbl, idx, stat FROM temp.sqlite_stat1 WHERE tbl = 'event_lab';
-- PostgreSQL
SELECT n_distinct, most_common_vals::text, most_common_freqs::text FROM pg_stats WHERE tablename = 'event_lab' AND attname = 'status';
```

## Resultados esperados

Antes de ANALYZE, PostgreSQL no tiene estadísticas, reltuples es -1, y su plan para status = 'ok' usa idx_event_lab_status como si cumplieran pocas filas. Después de ANALYZE, reltuples es 20000 y el plan pasa a ser Seq Scan on event_lab, porque las estadísticas muestran que ok cubre el 90% de las filas: pg_stats informa n_distinct 2, los valores ok y error y las frecuencias 0.9 y 0.1. SQLite guarda event_lab, idx_event_lab_status, 20000 10000 en sqlite_stat1, es decir, 20000 filas y unas 10000 filas por valor de status, y sigue usando el índice en ambas ocasiones.

## Errores comunes

Leer planes de una tabla que nunca se analizó. Olvidar ANALYZE después de una carga masiva. Ejecutar VACUUM dentro de una transacción. Esperar que autovacuum analice las tablas temporales.

## Seguridad

ANALYZE solo lee la tabla temporal de laboratorio y escribe estadísticas sobre ella.

## Actividad guiada

Antes de ANALYZE, compara los planes de PostgreSQL para status = 'ok' y status = 'error'. Ejecuta ANALYZE event_lab, compáralos de nuevo y explica qué plan cambió y por qué.

## Resumen

ANALYZE da al planificador las estadísticas que necesita; mantenlas al día después de grandes cambios y deja la recuperación de espacio a VACUUM y autovacuum.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Paginación por clave](../keyset-pagination/README.es.md)
