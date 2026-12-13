# Restricciones UNIQUE y CHECK

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Expresar reglas de negocio con restricciones UNIQUE y CHECK

## Prerrequisitos

[NOT NULL y DEFAULT](../not-null-default/README.es.md).

## Conceptos

UNIQUE prohíbe dos filas con el mismo valor en una columna, o con la misma combinación en una lista de columnas. NULL no es igual a nada, así que ambos motores aceptan varios NULL en una columna UNIQUE. PostgreSQL 15 y posteriores pueden declarar UNIQUE NULLS NOT DISTINCT para permitir un solo NULL; SQLite no tiene esa opción.

CHECK declara una condición que toda fila debe cumplir. Un check de columna como quantity > 0 protege un valor; un check de tabla que mantiene starts_on no posterior a ends_on relaciona varias columnas. Un CHECK solo falla cuando su condición es falsa. Cuando la condición es desconocida porque un valor es NULL, la fila se acepta, así que combina CHECK con NOT NULL cuando el valor sea obligatorio.

Pon nombre a tus restricciones con CONSTRAINT nombre. El nombre aparece en los mensajes de error y facilita encontrar y cambiar la regla más adelante.

## Ejemplos

Un SKU duplicado:

```sql
DROP TABLE IF EXISTS draft_skus;
CREATE TEMP TABLE draft_skus (draft_id INTEGER PRIMARY KEY, sku TEXT NOT NULL UNIQUE, barcode TEXT UNIQUE, quantity INTEGER CONSTRAINT positive_quantity CHECK (quantity > 0));
INSERT INTO draft_skus (draft_id, sku, quantity) VALUES (1, 'NEW-001', 5);
INSERT INTO draft_skus (draft_id, sku, quantity) VALUES (2, 'NEW-001', 3);
```

Dos filas sin código de barras:

```sql
DROP TABLE IF EXISTS draft_skus;
CREATE TEMP TABLE draft_skus (draft_id INTEGER PRIMARY KEY, sku TEXT NOT NULL UNIQUE, barcode TEXT UNIQUE, quantity INTEGER CONSTRAINT positive_quantity CHECK (quantity > 0));
INSERT INTO draft_skus (draft_id, sku, barcode) VALUES (1, 'NEW-001', NULL), (2, 'NEW-002', NULL);
SELECT COUNT(*) AS without_barcode FROM draft_skus WHERE barcode IS NULL;
```

Solo en PostgreSQL, como máximo un NULL:

```sql
DROP TABLE IF EXISTS draft_barcodes;
CREATE TEMP TABLE draft_barcodes (barcode TEXT UNIQUE NULLS NOT DISTINCT);
INSERT INTO draft_barcodes (barcode) VALUES (NULL);
INSERT INTO draft_barcodes (barcode) VALUES (NULL);
```

Un check que falla y un NULL que lo supera:

```sql
DROP TABLE IF EXISTS draft_skus;
CREATE TEMP TABLE draft_skus (draft_id INTEGER PRIMARY KEY, sku TEXT NOT NULL UNIQUE, barcode TEXT UNIQUE, quantity INTEGER CONSTRAINT positive_quantity CHECK (quantity > 0));
INSERT INTO draft_skus (draft_id, sku, quantity) VALUES (1, 'NEW-001', 0);
INSERT INTO draft_skus (draft_id, sku, quantity) VALUES (1, 'NEW-001', NULL);
SELECT draft_id, quantity FROM draft_skus;
```

Un check de tabla entre dos columnas:

```sql
DROP TABLE IF EXISTS price_windows;
CREATE TEMP TABLE price_windows (window_id INTEGER PRIMARY KEY, starts_on DATE NOT NULL, ends_on DATE NOT NULL, CONSTRAINT ordered_dates CHECK (starts_on <= ends_on));
INSERT INTO price_windows (window_id, starts_on, ends_on) VALUES (1, '2026-02-10', '2026-02-01');
```

## Resultados esperados

El segundo NEW-001 falla: SQLite informa UNIQUE constraint failed: draft_skus.sku y PostgreSQL informa duplicate key value violates unique constraint. Las dos filas sin código de barras se aceptan, así que el conteo es 2. Con NULLS NOT DISTINCT, PostgreSQL rechaza el segundo NULL. La cantidad 0 viola positive_quantity en ambos motores, mientras que la cantidad NULL se acepta y devuelve 1 y NULL. La ventana con fechas invertidas viola ordered_dates.

## Errores comunes

Suponer que UNIQUE también bloquea NULL repetidos. Confiar en CHECK para exigir un valor. Escribir checks que llaman a funciones cuyo resultado cambia con el tiempo, como la fecha actual. Dejar restricciones sin nombre y luego tener dificultades para leer el error.

## Seguridad

Una restricción violada rechaza la sentencia entera y deja la tabla sin cambios. Estas tablas son temporales.

## Actividad guiada

Crea una tabla temporal draft_discounts con un código único, un porcentaje que debe estar entre 1 y 90 y una fecha valid_until obligatoria. Prueba un código duplicado, un porcentaje de 95 y un porcentaje NULL, y predice cada resultado antes de ejecutarlo.

## Resumen

UNIQUE bloquea valores duplicados pero permite NULL repetidos; CHECK rechaza condiciones falsas pero acepta las desconocidas, así que combínalo con NOT NULL.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: NOT NULL y DEFAULT](../not-null-default/README.es.md) · [Siguiente: Declarar claves primarias y foráneas](../key-constraints/README.es.md)
