# Tipos de datos esenciales

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Seleccionar tipos numéricos, de texto, booleanos y de fecha/hora adecuados

## Prerrequisitos

[Tablas, filas y columnas](../tables-rows-columns/README.es.md).

## Conceptos

Un tipo de dato define qué valores acepta una columna y cómo se comparan, ordenan y calculan. Las familias esenciales son enteros, decimales exactos, números aproximados de coma flotante, texto, booleanos y fechas o timestamps.

El dinero y las cantidades necesitan aritmética exacta. Los tipos de coma flotante guardan aproximaciones binarias, así que 0.1 + 0.2 no es exactamente 0.3. Este dataset guarda los precios en céntimos enteros para ser exacto en cualquier motor. Las fechas usan texto ISO 8601, como 2026-01-20, que ordena correctamente como texto y que ambos motores entienden. Guarda los booleanos en un tipo booleano real cuando exista, o como valores 0 y 1 con restricción.

## Ejemplos

Céntimos enteros exactos, una comparación de literales decimales y un filtro de fecha:

```sql
SELECT sku, unit_price_cents FROM products WHERE unit_price_cents BETWEEN 1000 AND 1500 ORDER BY unit_price_cents;
SELECT 0.1 + 0.2 = 0.3 AS exact;
SELECT order_id, ordered_on FROM orders WHERE ordered_on >= '2026-01-20' ORDER BY ordered_on;
```

## Resultados esperados

La primera consulta devuelve TOL-002 con 1150 y CAB-001 con 1290. La segunda devuelve 0 en SQLite, que usa coma flotante, y t (verdadero) en PostgreSQL, que trata estos literales como numeric exacto. La tercera devuelve los pedidos 5 (2026-01-20) y 6 (2026-01-28).

## Errores comunes

Guardar dinero en columnas de coma flotante. Guardar fechas en un formato local como 20/01/2026, que no ordena ni compara correctamente. Guardar números como texto y obtener orden de texto, en el que 10 va antes que 9.

## Seguridad

Estas consultas solo leen datos. Cuando diseñes tablas más adelante, elige primero los tipos en la base de práctica y prueba valores límite.

## Actividad guiada

Para cada columna de orders y order_items, nombra la familia del tipo y explica por qué encaja. Después calcula mentalmente el precio de cada producto en unidades de moneda dividiendo unit_price_cents entre 100, y comprueba dos de ellos en el dataset.

## Resumen

Elige tipos exactos para el dinero, fechas ISO para el tiempo y booleanos reales o flags con restricción; los tipos definen valores válidos y comparaciones correctas.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Claves foráneas y relaciones](../foreign-keys/README.es.md) · [Siguiente: Afinidad de tipos y tablas STRICT en SQLite](../sqlite-type-affinity/README.es.md)
