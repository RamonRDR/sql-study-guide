# Columnas generadas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Definir columnas calculadas y comparar el soporte por dialecto

## Prerrequisitos

[CREATE TABLE](../create-table/README.es.md) y [Funciones de texto](../../m02/text-functions/README.es.md).

## Conceptos

Una columna generada calcula su valor a partir de otras columnas de la misma fila, con una expresión declarada una vez en la tabla: GENERATED ALWAYS AS (expresión). El valor acompaña cada insert y update, así que no puede alejarse de sus entradas, y no puedes escribirlo directamente.

STORED calcula el valor cuando se escribe la fila y lo guarda en disco. VIRTUAL lo calcula cuando se lee la fila. SQLite (3.31 y posteriores) admite ambos y usa VIRTUAL por defecto. PostgreSQL 16 solo admite STORED; PostgreSQL 18 añade VIRTUAL. Escribe STORED en los scripts que deben ejecutarse en ambos.

La expresión solo puede usar columnas de la misma fila y funciones deterministas; no puede llamar a subconsultas ni referenciar otra tabla. En PostgreSQL tampoco puede referenciar otra columna generada. El ALTER TABLE de SQLite puede añadir una columna generada VIRTUAL, pero no una STORED; PostgreSQL añade columnas STORED y las rellena para las filas existentes.

## Ejemplos

Un total de línea calculado a partir de cantidad y precio:

```sql
DROP TABLE IF EXISTS draft_order_lines;
CREATE TEMP TABLE draft_order_lines (line_id INTEGER PRIMARY KEY, quantity INTEGER NOT NULL, unit_price_cents INTEGER NOT NULL, line_total_cents INTEGER GENERATED ALWAYS AS (quantity * unit_price_cents) STORED);
INSERT INTO draft_order_lines (line_id, quantity, unit_price_cents) VALUES (1, 3, 450), (2, 2, 1290);
SELECT line_id, quantity, unit_price_cents, line_total_cents FROM draft_order_lines ORDER BY line_id;
```

El valor acompaña un update:

```sql
UPDATE draft_order_lines SET quantity = 5 WHERE line_id = 1;
SELECT line_total_cents FROM draft_order_lines WHERE line_id = 1;
```

Escribir la columna generada directamente:

```sql
INSERT INTO draft_order_lines (line_id, quantity, unit_price_cents, line_total_cents) VALUES (3, 1, 100, 999);
```

Solo en SQLite, una columna VIRTUAL:

```sql
DROP TABLE IF EXISTS draft_labels;
CREATE TEMP TABLE draft_labels (sku TEXT NOT NULL, label TEXT GENERATED ALWAYS AS (lower(sku)) VIRTUAL);
INSERT INTO draft_labels (sku) VALUES ('NEW-001');
SELECT sku, label FROM draft_labels;
```

Añadir una columna generada STORED a una tabla existente:

```sql
ALTER TABLE draft_order_lines ADD COLUMN doubled_cents INTEGER GENERATED ALWAYS AS (quantity * unit_price_cents * 2) STORED;
```

## Resultados esperados

Las líneas muestran totales 1350 (3 × 450) y 2580 (2 × 1290). Después del update, la línea 1 suma 2250. Escribir line_total_cents falla: SQLite informa cannot INSERT into generated column y PostgreSQL informa cannot insert a non-DEFAULT value into column "line_total_cents". La etiqueta virtual en SQLite es new-001. PostgreSQL añade doubled_cents; SQLite informa cannot add a STORED column.

## Errores comunes

Intentar insertar o actualizar una columna generada. Usar VIRTUAL en un script que debe ejecutarse en PostgreSQL 16. Poner una función no determinista, como la hora actual, en la expresión. Añadir una columna STORED con ALTER TABLE en SQLite.

## Seguridad

Las columnas generadas solo calculan valores; estas tablas son temporales. En una tabla real, añadir una columna STORED reescribe todas las filas, así que planifícalo como cualquier otra migración.

## Actividad guiada

Añade a draft_order_lines una columna STORED discounted_cents que aplique un descuento del 10 por ciento con aritmética entera. Actualiza una cantidad y confirma que ambas columnas generadas la acompañan.

## Resumen

Las columnas generadas mantienen los valores derivados coherentes con sus entradas; usa STORED por portabilidad y recuerda que solo la expresión puede escribirlas.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Vistas](../views/README.es.md) · [Siguiente: Fundamentos de migración de esquema](../schema-migrations/README.es.md)
