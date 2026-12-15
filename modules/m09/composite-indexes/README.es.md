# Índices compuestos y de cobertura

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Diseñar índices compuestos y de cobertura según el orden de las columnas

## Prerrequisitos

[Índices B-tree](../btree-indexes/README.es.md).

## Conceptos

Un índice compuesto cubre varias columnas en un orden fijo: ordenado por la primera columna, luego por la segunda dentro de cada valor de la primera, y así sucesivamente, como una guía telefónica ordenada por apellido y luego por nombre. Sirve a condiciones sobre un prefijo inicial de sus columnas: un índice sobre (customer_no, amount_cents) ayuda a customer_no = 7 y a customer_no = 7 AND amount_cents >= 2500, pero no a amount_cents sola, igual que una guía telefónica no ayuda a encontrar a todas las personas llamadas Ana. PostgreSQL 18 añade los skip scans, que pueden usar ese índice sin la primera columna cuando esta tiene pocos valores distintos, pero el plan debe mostrarlo.

Ordena las columnas según tus consultas: pon primero las columnas comparadas por igualdad y después una columna de rango o de ordenación. Un índice de cobertura contiene todas las columnas que necesita una consulta, así que el motor puede responder solo con el índice. SQLite lo muestra como USING COVERING INDEX; PostgreSQL puede mostrar un Index Only Scan, que también depende de cuándo se aplicó VACUUM a la tabla.

Cada columna adicional hace el índice más grande y su mantenimiento más caro, así que cubre solo las consultas que importan.

## Ejemplos

Reconstruye la tabla de laboratorio, crea un índice compuesto y filtra por ambas columnas:

```sql
DROP TABLE IF EXISTS event_lab;
CREATE TEMP TABLE event_lab AS WITH RECURSIVE n (i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n WHERE i < 20000) SELECT i AS event_id, i % 1000 AS customer_no, (i * 37) % 5000 AS amount_cents, CASE WHEN i % 10 = 0 THEN 'error' ELSE 'ok' END AS status, 'C' || (1000 + i % 1000) AS customer_code FROM n;
CREATE INDEX idx_event_lab_customer_amount ON event_lab (customer_no, amount_cents);
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE customer_no = 7 AND amount_cents >= 2500;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id FROM event_lab WHERE customer_no = 7 AND amount_cents >= 2500;
-- SQLite and PostgreSQL
SELECT COUNT(*) AS events FROM event_lab WHERE customer_no = 7 AND amount_cents >= 2500;
```

```text
SEARCH event_lab USING INDEX idx_event_lab_customer_amount (customer_no=? AND amount_cents>?)
```

Filtra solo por la segunda columna:

```sql
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE amount_cents = 37;
-- SQLite and PostgreSQL
SELECT COUNT(*) AS events FROM event_lab WHERE amount_cents = 37;
```

Pide solo columnas que el índice contiene:

```sql
-- SQLite
EXPLAIN QUERY PLAN SELECT amount_cents FROM event_lab WHERE customer_no = 7;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT amount_cents FROM event_lab WHERE customer_no = 7;
```

```text
SEARCH event_lab USING COVERING INDEX idx_event_lab_customer_amount (customer_no=?)
```

## Resultados esperados

Con ambas columnas, SQLite busca con customer_no=? AND amount_cents>? y el plan de PostgreSQL nombra idx_event_lab_customer_amount; el cliente 7 tiene 8 de esos eventos. Solo con amount_cents, SQLite recorre la tabla y el conteo es 4; PostgreSQL 16 normalmente también la recorre, mientras que PostgreSQL 18 puede elegir un skip scan. Pedir solo amount_cents permite a SQLite usar el índice de cobertura sin tocar la tabla.

## Errores comunes

Poner una columna de rango antes de una columna de igualdad. Esperar que un índice compuesto sirva sola a su segunda columna. Crear índices superpuestos, como (a) y (a, b), sin necesidad. Añadir columnas para cubrir consultas que se ejecutan rara vez.

## Seguridad

Los índices se crean sobre la tabla temporal de laboratorio y desaparecen con ella.

## Actividad guiada

Crea un índice sobre (amount_cents, customer_no) y compara los planes de las tres consultas anteriores. Decide qué orden de columnas sirve a un informe que lista los eventos de un cliente por importe.

## Resumen

Un índice compuesto sirve a un prefijo inicial de sus columnas; ordena las columnas por igualdad y luego rango, y cubre solo consultas frecuentes.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Índices B-tree](../btree-indexes/README.es.md) · [Siguiente: Predicados compatibles con índices](../index-friendly-predicates/README.es.md)
