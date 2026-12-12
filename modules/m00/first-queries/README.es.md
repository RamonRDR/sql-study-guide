# Tus primeras consultas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ejecutar, leer y repetir de forma segura sentencias SELECT simples sobre el dataset

## Prerrequisitos

[El dataset de práctica de inventario](../inventory-dataset/README.es.md), cargado en una base de práctica.

## Conceptos

SELECT lee datos sin modificarlos, por eso es seguro repetirlo. FROM indica la tabla, WHERE conserva solo las filas que cumplen la condición, ORDER BY define el orden del resultado y LIMIT limita la cantidad de filas. Sin ORDER BY, el motor puede devolver las filas en cualquier orden.

Los valores de texto usan comillas simples, como 'Cables'. Las comillas dobles son para identificadores, como nombres de columnas. Las palabras clave no distinguen mayúsculas de minúsculas, pero escribirlas en mayúsculas hace las consultas más legibles.

## Ejemplos

Tres consultas de solo lectura sobre el dataset:

```sql
SELECT sku, name, unit_price_cents FROM products ORDER BY sku LIMIT 3;
SELECT COUNT(*) AS active_products FROM products WHERE active = 1;
SELECT name FROM categories ORDER BY name;
```

## Resultados esperados

La primera consulta devuelve CAB-001 (USB-C cable 1 m, 1290), CAB-002 (USB-C cable 2 m, 1690) y CAB-003 (HDMI cable 2 m, 2190). La segunda devuelve 11. La tercera devuelve Cables, Hand Tools, Office Supplies y Storage, en ese orden. Ejecutarlas de nuevo da los mismos resultados, porque SELECT no modifica datos.

## Errores comunes

Usar comillas dobles para texto: PostgreSQL informa una columna inexistente, y SQLite puede tratarla en silencio como texto. Esperar un orden estable sin ORDER BY. Escribir mal el nombre de una tabla, lo que produce un error de tabla o relación inexistente.

## Seguridad

SELECT es de solo lectura, así que puedes repetir estas consultas libremente. Las sentencias que modifican datos llegan después, siempre en la base de práctica y dentro de transacciones.

## Actividad guiada

Escribe una consulta que liste el sku y el nombre de los productos inactivos, y otra que liste los cinco productos más baratos ordenados por precio. Comprueba que ambas den los mismos resultados en SQLite y, si lo instalaste, en PostgreSQL.

## Resumen

SELECT, FROM, WHERE, ORDER BY y LIMIT leen datos de forma segura; solo ORDER BY garantiza el orden del resultado.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: El dataset de práctica de inventario](../inventory-dataset/README.es.md)
