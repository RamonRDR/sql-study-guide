# Afinidad de tipos y tablas STRICT en SQLite

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar la afinidad de tipos de SQLite, sus riesgos y las tablas STRICT

## Prerrequisitos

[Tipos de datos esenciales](../data-types/README.es.md).

## Conceptos

En las tablas comunes de SQLite, el tipo declarado es una preferencia llamada afinidad de tipo, no una regla. Una columna declarada INTEGER convierte el texto que parece un número en entero, pero guarda otros textos como texto. Cada valor conserva su propia clase de almacenamiento: NULL, INTEGER, REAL, TEXT o BLOB, que typeof revela.

Esta flexibilidad es cómoda pero arriesgada: los valores erróneos entran en silencio y las comparaciones se comportan de forma inesperada. Desde SQLite 3.37, una tabla STRICT aplica los tipos declarados y rechaza los valores que no se pueden guardar exactamente. Las tablas STRICT solo admiten los tipos INTEGER, INT, REAL, TEXT, BLOB y ANY. El mínimo de esta guía, 3.35, no admite STRICT, así que comprueba antes tu versión.

## Ejemplos

Crea dos tablas temporales. La primera usa afinidad, la segunda es STRICT:

```sql
CREATE TEMP TABLE loose_values (value INTEGER);
INSERT INTO loose_values (value) VALUES ('12'), ('twelve');
SELECT value, typeof(value) FROM loose_values ORDER BY rowid;
CREATE TEMP TABLE strict_values (value INTEGER) STRICT;
INSERT INTO strict_values (value) VALUES ('twelve');
```

Estas sentencias son específicas de SQLite.

## Resultados esperados

El SELECT devuelve 12 con clase de almacenamiento integer y twelve con clase text: ambas filas se aceptaron. La última inserción falla con cannot store TEXT value in INTEGER column, y la tabla STRICT sigue vacía.

## Errores comunes

Suponer que una columna declarada INTEGER solo contiene enteros. Usar STRICT en un SQLite anterior a 3.37, que informa un error de sintaxis. Declarar tipos como VARCHAR(20) en una tabla STRICT, que solo admite los seis tipos indicados.

## Seguridad

Las tablas temporales desaparecen al cerrar la conexión, así que estos ejemplos no dejan nada en el archivo de práctica.

## Actividad guiada

Inserta 3.5, '007' y un texto vacío en loose_values y predice sus clases de almacenamiento antes de comprobarlas con typeof. Después repite con una versión STRICT de la tabla y anota qué valores se rechazan.

## Resumen

La afinidad de SQLite convierte cuando puede y guarda tal cual cuando no; las tablas STRICT, desde 3.37, hacen obligatorios los tipos declarados.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Tipos de datos esenciales](../data-types/README.es.md) · [Siguiente: Tipos de PostgreSQL](../postgresql-types/README.es.md)
