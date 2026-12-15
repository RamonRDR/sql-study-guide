# Leer planes de ejecución

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Leer EXPLAIN QUERY PLAN en SQLite y EXPLAIN ANALYZE en PostgreSQL

## Prerrequisitos

[Cómo se ejecuta una consulta](../query-execution/README.es.md).

## Conceptos

Un plan de ejecución es la receta que el planificador eligió para una consulta. SQLite lo muestra con EXPLAIN QUERY PLAN, una línea por paso: SCAN significa leer todas las filas de una tabla, y SEARCH significa usar un índice o una clave primaria para llegar solo a las filas que cumplen la condición. SQLite 3.35 escribe SCAN TABLE y SEARCH TABLE; desde la 3.36 se omite la palabra TABLE. PostgreSQL muestra los planes con EXPLAIN como un árbol de nodos, como Seq Scan, Index Scan, Bitmap Heap Scan, Nested Loop o Hash Join, y el nodo más sangrado se ejecuta primero.

El EXPLAIN de PostgreSQL muestra estimaciones; EXPLAIN ANALYZE también ejecuta la consulta e informa lo que ocurrió realmente, como las filas reales de cada nodo. Las opciones COSTS OFF, TIMING OFF y SUMMARY OFF quitan números que cambian entre ejecuciones, lo que hace los planes legibles y comparables. Como EXPLAIN ANALYZE ejecuta la sentencia, envuelve las sentencias que cambian datos en una transacción que deshaces.

Para tener algo que valga la pena planificar, este módulo construye una tabla temporal, event_lab, con 20000 filas generadas: un event_id, un customer_no de 0 a 999, un importe en céntimos, un status que es error en una de cada diez filas y un customer_code como C1007. Los planes dependen del tamaño de las tablas, de las estadísticas y de la versión del motor, así que lee la forma del plan en lugar de memorizarlo.

## Ejemplos

Construye la tabla de laboratorio y comprueba su tamaño y los eventos de un cliente:

```sql
DROP TABLE IF EXISTS event_lab;
CREATE TEMP TABLE event_lab AS WITH RECURSIVE n (i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n WHERE i < 20000) SELECT i AS event_id, i % 1000 AS customer_no, (i * 37) % 5000 AS amount_cents, CASE WHEN i % 10 = 0 THEN 'error' ELSE 'ok' END AS status, 'C' || (1000 + i % 1000) AS customer_code FROM n;
SELECT COUNT(*) AS events, COUNT(DISTINCT customer_no) AS customers FROM event_lab;
SELECT COUNT(*) AS events FROM event_lab WHERE customer_no = 7;
```

Pregunta a cada motor cómo encuentra los eventos del cliente 7:

```sql
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE customer_no = 7;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id FROM event_lab WHERE customer_no = 7;
```

```text
SQLite      SCAN event_lab
PostgreSQL  Seq Scan on event_lab
              Filter: (customer_no = 7)
```

En PostgreSQL, ejecuta la consulta y muestra los conteos reales de filas, sin tiempos:

```sql
-- PostgreSQL
EXPLAIN (ANALYZE, COSTS OFF, TIMING OFF, SUMMARY OFF) SELECT event_id FROM event_lab WHERE customer_no = 7;
```

Un plan para un join en el dataset:

```sql
-- SQLite
EXPLAIN QUERY PLAN SELECT p.sku, c.name FROM products AS p JOIN categories AS c ON c.category_id = p.category_id;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT p.sku, c.name FROM products AS p JOIN categories AS c ON c.category_id = p.category_id;
```

```text
SCAN p
SEARCH c USING INTEGER PRIMARY KEY (rowid=?)
```

## Resultados esperados

La tabla de laboratorio tiene 20000 eventos para 1000 clientes, y el cliente 7 tiene 20. Sin índice, SQLite muestra SCAN event_lab y PostgreSQL muestra Seq Scan on event_lab con un filtro: se leen todas las filas para encontrar 20. EXPLAIN ANALYZE muestra actual rows=20 en el recorrido, junto con el número de filas descartadas por el filtro. En el join, SQLite recorre products y encuentra cada categoría por su clave primaria entera; PostgreSQL puede elegir un nested loop o un hash join en tablas tan pequeñas, y su plan nombra ambas tablas.

## Errores comunes

Leer la primera línea de un plan de PostgreSQL como el primer paso. Comparar planes con costes y tiempos activados. Ejecutar EXPLAIN ANALYZE sobre un UPDATE o DELETE fuera de una transacción. Suponer que el plan en una tabla pequeña de desarrollo es igual al de producción.

## Seguridad

La tabla de laboratorio es temporal y desaparece al cerrar la conexión; EXPLAIN sin ANALYZE no ejecuta la consulta.

## Actividad guiada

Pide el plan de una consulta que filtra event_lab por status = 'error'. Luego pide a PostgreSQL el EXPLAIN ANALYZE de la misma consulta y compara las filas estimadas y las reales.

## Resumen

EXPLAIN QUERY PLAN y EXPLAIN muestran cómo se ejecutará una consulta; EXPLAIN ANALYZE muestra lo que ocurrió realmente, y las opciones estables hacen los planes comparables.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Cómo se ejecuta una consulta](../query-execution/README.es.md) · [Siguiente: Índices B-tree](../btree-indexes/README.es.md)
