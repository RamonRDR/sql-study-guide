# Funciones de fecha y hora

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Filtrar y formatear fechas y horas, comparando SQLite y PostgreSQL

## Prerrequisitos

[Filtrar con WHERE](../where-filters/README.es.md) y [Tipos de datos esenciales](../../m01/data-types/README.es.md).

## Conceptos

Filtrar fechas funciona igual en ambos motores cuando se guardan en formato ISO: compara con literales ISO. Un rango semiabierto, con el inicio incluido y el fin excluido, evita huecos y solapamientos entre periodos consecutivos.

La aritmética y el formato de fechas cambian. SQLite trabaja con texto ISO mediante date, datetime, strftime y julianday. PostgreSQL tiene tipos de fecha y timestamp reales: sumar un entero a una fecha suma días, restar dos fechas devuelve días y to_char da formato a los valores. CURRENT_DATE existe en ambos, pero su resultado cambia cada día, así que los ejercicios lo evitan.

## Ejemplos

Un rango semiabierto que funciona en ambos motores:

```sql
SELECT order_id FROM orders WHERE ordered_on >= '2026-01-10' AND ordered_on < '2026-01-20' ORDER BY order_id;
```

Solo SQLite:

```sql
SELECT date('2026-01-28', '+7 days') AS due_on;
SELECT order_id, strftime('%Y-%m', ordered_on) AS order_month FROM orders WHERE order_id = 1;
SELECT julianday('2026-01-28') - julianday('2026-01-05') AS days;
```

Solo PostgreSQL:

```sql
SELECT DATE '2026-01-28' + 7 AS due_on;
SELECT order_id, to_char(ordered_on, 'YYYY-MM') AS order_month FROM orders WHERE order_id = 1;
SELECT DATE '2026-01-28' - DATE '2026-01-05' AS days;
```

## Resultados esperados

El rango devuelve los pedidos 3 y 4. Ambos motores calculan el vencimiento 2026-02-04 y el mes 2026-01 para el pedido 1. La diferencia en días es 23.0 en SQLite, un número real, y 23 en PostgreSQL, un entero.

## Errores comunes

Usar BETWEEN con timestamps y perder eventos del final del último día. Guardar fechas en un formato local que no ordena. Mezclar funciones específicas de un motor en código que debe funcionar en ambos.

## Seguridad

Estas consultas solo leen datos. Evita CURRENT_DATE en pruebas y ejercicios, porque los resultados cambian con el tiempo.

## Actividad guiada

Lista los pedidos realizados en la segunda quincena de enero de 2026 con un rango semiabierto. Después calcula, en tu motor, la fecha 30 días después de cada pedido.

## Resumen

Filtra con literales ISO y rangos semiabiertos en ambos motores; la aritmética y el formato de fechas usan funciones específicas de cada motor.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Funciones de texto](../text-functions/README.es.md)
