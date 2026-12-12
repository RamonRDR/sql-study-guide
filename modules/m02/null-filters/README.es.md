# Filtrar valores NULL

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar IS NULL, IS NOT NULL y COALESCE correctamente

## Prerrequisitos

[Filtrar con WHERE](../where-filters/README.es.md) y [NULL y lógica de tres valores](../../m01/null-semantics/README.es.md).

## Conceptos

El dataset declara todas las columnas como NOT NULL, así que esta lección crea una pequeña tabla temporal, supplier_contacts, en la que faltan algunos teléfonos y notas. Las pruebas de valores ausentes deben usar IS NULL o IS NOT NULL; una igualdad con NULL es desconocida y nunca conserva una fila.

El operador de distinto también da desconocido cuando uno de los lados es NULL, así que un filtro como notes distinto de Email only descarta en silencio las filas con notes NULL. COALESCE devuelve su primer argumento no NULL y puede encadenar varias alternativas.

## Ejemplos

Crea la tabla temporal:

```sql
CREATE TEMP TABLE supplier_contacts (supplier_id INTEGER PRIMARY KEY, phone TEXT, notes TEXT);
INSERT INTO supplier_contacts (supplier_id, phone, notes) VALUES (1, '555-0101', NULL), (2, NULL, 'Email only'), (3, NULL, NULL);
```

Después fíltrala:

```sql
SELECT supplier_id FROM supplier_contacts WHERE phone IS NULL ORDER BY supplier_id;
SELECT supplier_id FROM supplier_contacts WHERE phone = NULL;
SELECT supplier_id FROM supplier_contacts WHERE phone IS NOT NULL;
SELECT supplier_id FROM supplier_contacts WHERE notes <> 'Email only' ORDER BY supplier_id;
SELECT supplier_id, COALESCE(phone, notes, 'no contact') AS contact FROM supplier_contacts ORDER BY supplier_id;
```

## Resultados esperados

IS NULL devuelve los proveedores 2 y 3; la igualdad con NULL no devuelve filas; IS NOT NULL devuelve el proveedor 1. El filtro de distinto no devuelve filas: el proveedor 2 queda fuera por su valor y los proveedores 1 y 3 por sus notes NULL. COALESCE devuelve 555-0101, Email only y no contact.

## Errores comunes

Escribir = NULL. Esperar que un filtro de distinto incluya las filas en las que la columna es NULL. Reemplazar NULL por un valor que oculta un problema real, como tratar un teléfono ausente como texto vacío en los informes.

## Seguridad

La tabla temporal desaparece al cerrar la conexión y no modifica el dataset.

## Actividad guiada

Escribe una consulta que devuelva los proveedores cuyas notes no son Email only, incluidos los que no tienen notes, combinando la prueba de distinto con IS NULL.

## Resumen

Usa IS NULL e IS NOT NULL para comprobar valores ausentes, recuerda que las comparaciones omiten las filas con NULL y usa COALESCE para alternativas.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Filtrar con WHERE](../where-filters/README.es.md) · [Siguiente: IN, BETWEEN y LIKE](../in-between-like/README.es.md)
