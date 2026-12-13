# NOT NULL y DEFAULT

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Garantizar valores obligatorios y valores por defecto adecuados

## Prerrequisitos

[CREATE TABLE](../create-table/README.es.md) y [NULL y lógica de tres valores](../../m01/null-semantics/README.es.md).

## Conceptos

NOT NULL hace obligatoria una columna: todo INSERT o UPDATE que la dejaría vacía falla. Decláralo en cada columna cuya ausencia dejaría la fila sin sentido, como el nombre o el precio de un producto.

DEFAULT rellena una columna solo cuando el INSERT no la menciona. Un NULL explícito sigue siendo un valor que la sentencia pidió, así que el default no se aplica: en una columna NOT NULL la sentencia falla, y en una columna que admite nulos se guarda NULL. PostgreSQL también acepta la palabra clave DEFAULT dentro de VALUES para pedir el default explícitamente; SQLite no, así que allí omite la columna.

Combina ambos en columnas como status: NOT NULL DEFAULT 'draft' hace obligatorio el valor y aun así permite que la mayoría de los inserts lo omitan.

## Ejemplos

Un nombre ausente y un NULL explícito para una columna que tiene default:

```sql
DROP TABLE IF EXISTS draft_products;
CREATE TEMP TABLE draft_products (draft_id INTEGER PRIMARY KEY, sku TEXT NOT NULL, name TEXT NOT NULL, unit_price_cents INTEGER NOT NULL, status TEXT NOT NULL DEFAULT 'draft');
INSERT INTO draft_products (draft_id, sku, unit_price_cents) VALUES (4, 'NEW-004', 990);
INSERT INTO draft_products (draft_id, sku, name, unit_price_cents, status) VALUES (5, 'NEW-005', 'Tape Dispenser', 1490, NULL);
```

La palabra clave DEFAULT funciona en PostgreSQL y es un error de sintaxis en SQLite:

```sql
INSERT INTO draft_products (draft_id, sku, name, unit_price_cents, status) VALUES (5, 'NEW-005', 'Tape Dispenser', 1490, DEFAULT);
```

Una columna que admite nulos y tiene default:

```sql
DROP TABLE IF EXISTS draft_notes;
CREATE TEMP TABLE draft_notes (note_id INTEGER PRIMARY KEY, note TEXT DEFAULT 'none');
INSERT INTO draft_notes (note_id) VALUES (1);
INSERT INTO draft_notes (note_id, note) VALUES (2, NULL);
SELECT note_id, note FROM draft_notes ORDER BY note_id;
```

## Resultados esperados

El primer INSERT falla: SQLite informa NOT NULL constraint failed: draft_products.name y PostgreSQL informa null value in column "name". El segundo falla igual para status, aunque status tiene default. La palabra clave DEFAULT inserta una fila con status draft en PostgreSQL; SQLite informa near "DEFAULT": syntax error. En draft_notes, la fila 1 recibió el default none y la fila 2 conservó el NULL explícito.

## Errores comunes

Esperar que un default reemplace un NULL explícito. Añadir DEFAULT sin NOT NULL y luego encontrar valores NULL de todos modos. Usar la palabra clave DEFAULT en un script que también debe ejecutarse en SQLite. Usar una cadena vacía como marcador en lugar de declarar la regla.

## Seguridad

Los fallos de restricción dejan la tabla sin cambios, así que los ejemplos que fallan se pueden repetir con seguridad. Todo ocurre en tablas temporales.

## Actividad guiada

Añade una tabla temporal draft_reviews con una puntuación obligatoria y un comentario opcional con default 'no comment'. Inserta una fila que omite el comentario y otra que lo define como NULL, y explica los dos resultados.

## Resumen

NOT NULL hace obligatorio un valor; DEFAULT solo se aplica cuando la columna se omite, nunca a un NULL explícito.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: CREATE TABLE](../create-table/README.es.md) · [Siguiente: Restricciones UNIQUE y CHECK](../unique-and-check/README.es.md)
