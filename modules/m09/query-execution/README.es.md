# Cómo se ejecuta una consulta

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Describir el análisis, la planificación y la ejecución a alto nivel

## Prerrequisitos

[Common table expressions](../../m05/common-table-expressions/README.es.md).

## Conceptos

Una sentencia SQL pasa por cuatro etapas generales. El análisis sintáctico (parsing) comprueba el texto contra la gramática y construye un árbol. La vinculación, también llamada análisis semántico, resuelve cada nombre: tablas, columnas, funciones y alias. La planificación elige cómo obtener las filas, por ejemplo qué tabla leer primero y si conviene usar un índice. La ejecución corre ese plan y produce las filas. Un error indica qué etapa falló: una palabra clave mal escrita falla en el análisis sintáctico, una columna desconocida falla en la vinculación, y una división por cero solo puede fallar en la ejecución, porque depende de los datos.

SQL es declarativo: describes el resultado y el planificador decide los pasos. Las cláusulas se evalúan en un orden lógico distinto del orden en que las escribes: FROM y joins, WHERE, GROUP BY, HAVING, SELECT, ORDER BY y luego LIMIT. Por eso un alias definido en el SELECT es visible en el ORDER BY, pero, según el estándar, no en el WHERE. SQLite es tolerante y resuelve el alias también en el WHERE; PostgreSQL sigue el estándar y lo rechaza.

Los motores también difieren en la ejecución. PostgreSQL genera un error para una división entera por cero; SQLite devuelve NULL. Conocer las etapas ayuda a leer mensajes de error y explica por qué la misma consulta puede ser rápida o lenta según el plan que elige el planificador.

## Ejemplos

Dos sentencias que fallan antes de leer ninguna fila, la primera en el análisis sintáctico y la segunda en la vinculación:

```sql
SELEC sku FROM products;
SELECT nme FROM products;
```

Un alias usado en el WHERE, que solo SQLite acepta:

```sql
SELECT sku, unit_price_cents / 100 AS price_units FROM products WHERE price_units >= 20 ORDER BY sku;
```

El mismo alias en el ORDER BY, que ambos motores aceptan:

```sql
SELECT sku, unit_price_cents / 100 AS price_units FROM products ORDER BY price_units DESC, sku LIMIT 3;
```

Un fallo que depende de los datos, porque CAB-001 está activo y 1 - active vale 0:

```sql
SELECT sku, unit_price_cents / (1 - active) AS per_inactive FROM products WHERE sku = 'CAB-001';
```

## Resultados esperados

La primera sentencia falla con un error de sintaxis cerca de SELEC en ambos motores. La segunda falla con no such column: nme en SQLite y column "nme" does not exist en PostgreSQL. El alias en el WHERE devuelve CAB-003 21, OFF-003 24 y TOL-001 34 en SQLite y falla en PostgreSQL con column "price_units" does not exist. El alias en el ORDER BY devuelve TOL-001 34, OFF-003 24 y CAB-003 21 en ambos. La división devuelve CAB-001 con NULL en SQLite y falla con division by zero en PostgreSQL.

## Errores comunes

Esperar que las cláusulas se ejecuten en el orden en que se escriben. Depender de alias en el WHERE, lo que se rompe al llevar la consulta a PostgreSQL. Tratar el NULL de una división por cero en SQLite como un valor real. Culpar a la base de datos por la lentitud antes de leer el plan que eligió.

## Seguridad

Los ejemplos solo leen el dataset; las sentencias que fallan no cambian nada.

## Actividad guiada

Escribe una sentencia que falle en el análisis sintáctico, una que falle en la vinculación y una que falle solo para algunas filas. Para cada una, predice la etapa antes de ejecutarla y compara el mensaje en SQLite y, si lo tienes, en PostgreSQL.

## Resumen

Una sentencia se analiza, se vincula, se planifica y se ejecuta; el orden lógico de las cláusulas explica las reglas de alias, y cada mensaje de error señala la etapa que falló.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Leer planes de ejecución](../execution-plans/README.es.md)
