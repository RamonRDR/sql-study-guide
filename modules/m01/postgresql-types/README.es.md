# Tipos de PostgreSQL

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar tipos de PostgreSQL como numeric, text, timestamptz, boolean y columnas identity

## Prerrequisitos

[Tipos de datos esenciales](../data-types/README.es.md) y la [configuración de PostgreSQL](../../m00/installing-postgresql/README.es.md), que es opcional.

## Conceptos

PostgreSQL aplica los tipos de las columnas con rigor y rechaza los valores que no se pueden convertir. Tipos principales: integer y bigint para números enteros; numeric(p, s) para decimales exactos con precisión y escala; text para textos de cualquier longitud; boolean para verdadero y falso; date para días del calendario; y timestamptz para instantes en el tiempo, guardados en UTC y mostrados en la zona horaria de la sesión.

Una columna identity genera claves sustitutas automáticamente: GENERATED ALWAYS AS IDENTITY crea números que la aplicación no puede sobrescribir por error. Las columnas identity siguen el estándar SQL y reemplazan la antigua notación serial.

## Ejemplos

Crea una tabla temporal con varios tipos y lee los datos:

```sql
CREATE TEMP TABLE price_check (
  id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  amount numeric(10, 2) NOT NULL,
  in_stock boolean NOT NULL,
  checked_at timestamptz NOT NULL);
INSERT INTO price_check (amount, in_stock, checked_at) VALUES (12.9, true, '2026-01-05 10:00:00+00');
SELECT id, amount, in_stock, checked_at AT TIME ZONE 'UTC' FROM price_check;
```

Después prueba un valor inválido:

```sql
CREATE TEMP TABLE typed_values (value integer);
INSERT INTO typed_values (value) VALUES ('twelve');
```

Estas sentencias son específicas de PostgreSQL.

## Resultados esperados

El SELECT devuelve 1, 12.90, t y 2026-01-05 10:00:00: la identity generó 1, numeric conservó dos decimales y el timestamp se muestra en UTC. La última inserción falla con invalid input syntax for type integer.

## Errores comunes

Usar timestamp sin zona horaria para eventos reales y perder el desfase. Esperar que numeric(10, 2) guarde más de dos decimales: los valores se redondean a la escala. Insertar valores explícitos en una columna GENERATED ALWAYS AS IDENTITY, lo que se rechaza.

## Seguridad

Las tablas temporales desaparecen al terminar la sesión. Ejecuta estos ejemplos en sql_guide_practice, nunca en una base que quieras conservar.

## Actividad guiada

Añade a price_check una fila con amount 7.456 y predice el valor guardado. Después ejecuta SET TIME ZONE con una zona de tu elección y selecciona checked_at sin AT TIME ZONE para ver cómo cambia la presentación.

## Resumen

Los tipos de PostgreSQL se aplican: numeric para valores exactos, timestamptz para instantes, boolean para flags y columnas identity para claves sustitutas.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Afinidad de tipos y tablas STRICT en SQLite](../sqlite-type-affinity/README.es.md) · [Siguiente: NULL y lógica de tres valores](../null-semantics/README.es.md)
