# Predicados compatibles con índices

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Reescribir predicados que impiden el uso de índices

## Prerrequisitos

[Índices B-tree](../btree-indexes/README.es.md).

## Conceptos

Un predicado es compatible con índices, a veces llamado sargable, cuando el motor puede convertirlo en una búsqueda en el índice: la columna indexada queda sola en un lado de la comparación. Envolver la columna en aritmética o en una función la oculta, porque el índice guarda customer_no, no customer_no + 1, y guarda customer_code, no substr(customer_code, 1, 4). El motor tiene entonces que calcular la expresión para cada fila.

La solución es reescribir la condición para que la columna quede sola: lleva la aritmética al lado de la constante y sustituye un prefijo extraído con una función por un rango sobre la propia columna. Cuando una función es inevitable, un índice sobre la expresión es otra opción, pero solo sirve a esa expresión exacta. Compara también tipos compatibles, para que el motor no tenga que convertir la columna.

La condición reescrita debe devolver las mismas filas, así que comprueba los resultados además de los planes.

## Ejemplos

Reconstruye la tabla de laboratorio con índices sobre customer_no y customer_code:

```sql
DROP TABLE IF EXISTS event_lab;
CREATE TEMP TABLE event_lab AS WITH RECURSIVE n (i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n WHERE i < 20000) SELECT i AS event_id, i % 1000 AS customer_no, (i * 37) % 5000 AS amount_cents, CASE WHEN i % 10 = 0 THEN 'error' ELSE 'ok' END AS status, 'C' || (1000 + i % 1000) AS customer_code FROM n;
CREATE INDEX idx_event_lab_customer ON event_lab (customer_no);
CREATE INDEX idx_event_lab_code ON event_lab (customer_code);
```

Aritmética sobre la columna y luego la misma condición reescrita:

```sql
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE customer_no + 1 = 8;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id FROM event_lab WHERE customer_no + 1 = 8;
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE customer_no = 7;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id FROM event_lab WHERE customer_no = 7;
-- SQLite and PostgreSQL
SELECT COUNT(*) AS events FROM event_lab WHERE customer_no + 1 = 8;
SELECT COUNT(*) AS events FROM event_lab WHERE customer_no = 7;
```

Una función sobre la columna y luego el mismo prefijo como rango:

```sql
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE substr(customer_code, 1, 4) = 'C100';
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id FROM event_lab WHERE substr(customer_code, 1, 4) = 'C100';
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE customer_code >= 'C100' AND customer_code < 'C101';
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id FROM event_lab WHERE customer_code >= 'C100' AND customer_code < 'C101';
-- SQLite and PostgreSQL
SELECT COUNT(*) AS events FROM event_lab WHERE substr(customer_code, 1, 4) = 'C100';
SELECT COUNT(*) AS events FROM event_lab WHERE customer_code >= 'C100' AND customer_code < 'C101';
```

## Resultados esperados

customer_no + 1 = 8 recorre toda la tabla en ambos motores, mientras que customer_no = 7 busca en idx_event_lab_customer; ambos conteos son 20. substr(customer_code, 1, 4) = 'C100' recorre la tabla, mientras que el rango de C100 hasta C101 busca en idx_event_lab_code; ambos conteos son 200, los eventos de los clientes C1000 a C1009.

## Errores comunes

Aplicar funciones como lower o substr a una columna indexada en el WHERE. Escribir condiciones de fecha o de aritmética en el lado de la columna. Reescribir un predicado sin comprobar que devuelve las mismas filas. Crear un índice de expresión para una forma de consulta que luego cambia.

## Seguridad

Los índices se crean sobre la tabla temporal de laboratorio y desaparecen con ella.

## Actividad guiada

Reescribe amount_cents / 100 = 25 de modo que pueda usar un índice sobre amount_cents, demuestra que ambas formas devuelven el mismo conteo y compara sus planes después de crear ese índice.

## Resumen

Deja la columna indexada sola en las comparaciones; lleva los cálculos al lado de la constante y convierte los prefijos en rangos.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Índices compuestos y de cobertura](../composite-indexes/README.es.md) · [Siguiente: Consultas N+1 y procesamiento por lotes](../n-plus-one/README.es.md)
