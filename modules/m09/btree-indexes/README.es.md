# Índices B-tree

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Crear índices y explicar cuándo ayudan o perjudican

## Prerrequisitos

[Leer planes de ejecución](../execution-plans/README.es.md) · [CREATE TABLE](../../m06/create-table/README.es.md).

## Conceptos

Un índice es una estructura separada y ordenada que relaciona valores de columna con filas. La mayoría de los índices son B-tree: árboles balanceados que encuentran un valor, o el inicio de un rango, en pocos pasos y luego leen los vecinos en orden. Un índice ayuda cuando una consulta selecciona una parte pequeña de la tabla por la columna indexada, ordena por ella o hace join por ella. Las claves primarias y las restricciones UNIQUE crean índices automáticamente, y un índice único también garantiza la regla.

Los índices no son gratis. Cada INSERT, UPDATE y DELETE también debe mantener cada índice, y los índices ocupan espacio. Un índice rara vez ayuda cuando una condición cumple en una gran parte de las filas: leer casi toda la tabla en orden cuesta menos que saltar por el índice para cada fila. PostgreSQL usa estadísticas sobre la frecuencia de los valores para decidirlo; las estadísticas por defecto de SQLite son más simples, y tiende a seguir usando un índice disponible.

Crea un índice para una necesidad medida, como una consulta frecuente con una condición selectiva, y comprueba el plan antes y después. Elimina los índices que ninguna consulta usa.

## Ejemplos

Reconstruye la tabla de laboratorio:

```sql
DROP TABLE IF EXISTS event_lab;
CREATE TEMP TABLE event_lab AS WITH RECURSIVE n (i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n WHERE i < 20000) SELECT i AS event_id, i % 1000 AS customer_no, (i * 37) % 5000 AS amount_cents, CASE WHEN i % 10 = 0 THEN 'error' ELSE 'ok' END AS status, 'C' || (1000 + i % 1000) AS customer_code FROM n;
```

Crea un índice sobre customer_no, compara el plan con el de la lección anterior y comprueba que el resultado no cambia:

```sql
CREATE INDEX idx_event_lab_customer ON event_lab (customer_no);
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE customer_no = 7;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id FROM event_lab WHERE customer_no = 7;
-- SQLite and PostgreSQL
SELECT COUNT(*) AS events FROM event_lab WHERE customer_no = 7;
```

```text
SEARCH event_lab USING INDEX idx_event_lab_customer (customer_no=?)
```

No se puede crear un índice único sobre una columna con valores repetidos:

```sql
CREATE UNIQUE INDEX idx_event_lab_customer_unique ON event_lab (customer_no);
```

Un índice sobre status, una columna en la que el 90% de las filas son ok, después de actualizar las estadísticas:

```sql
CREATE INDEX idx_event_lab_status ON event_lab (status);
ANALYZE event_lab;
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE status = 'ok';
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id FROM event_lab WHERE status = 'ok';
```

Elimina el índice de cliente y mira el plan de nuevo:

```sql
DROP INDEX idx_event_lab_customer;
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE customer_no = 7;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id FROM event_lab WHERE customer_no = 7;
```

## Resultados esperados

Con el índice, SQLite muestra SEARCH event_lab USING INDEX idx_event_lab_customer (customer_no=?), y el plan de PostgreSQL nombra idx_event_lab_customer en un Index Scan o un Bitmap Index Scan en lugar de un Seq Scan. El conteo sigue siendo 20. El índice único falla con UNIQUE constraint failed: event_lab.customer_no en SQLite y could not create unique index en PostgreSQL. Para status = 'ok', PostgreSQL elige Seq Scan on event_lab aunque exista el índice, mientras que SQLite sigue usando idx_event_lab_status. Después del DROP INDEX, ambos motores vuelven a recorrer toda la tabla.

## Errores comunes

Indexar todas las columnas por si acaso. Esperar que un índice ayude a una condición que cumplen la mayoría de las filas. Olvidar que los índices hacen más lentas las escrituras. Crear un índice sin comprobar que el plan lo usa.

## Seguridad

Los índices se crean sobre la tabla temporal de laboratorio y desaparecen con ella.

## Actividad guiada

Indexa status y compara los planes de PostgreSQL para status = 'ok' y status = 'error' después de ANALYZE event_lab. Explica por qué el planificador los trata de forma distinta.

## Resumen

Un índice B-tree encuentra filas selectivas rápidamente y puede garantizar la unicidad, pero cuesta escrituras y espacio y solo ayuda cuando el plan realmente lo usa.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Leer planes de ejecución](../execution-plans/README.es.md) · [Siguiente: Índices compuestos y de cobertura](../composite-indexes/README.es.md)
