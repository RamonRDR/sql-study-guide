# UPSERT con ON CONFLICT

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Insertar o actualizar filas con ON CONFLICT

## Prerrequisitos

[INSERT](../insert/README.es.md) y [Restricciones UNIQUE y CHECK](../../m06/unique-and-check/README.es.md).

## Conceptos

Un upsert inserta una fila o actualiza la fila existente cuando el insert violaría una restricción de unicidad. Ambos motores lo escriben como INSERT ... ON CONFLICT (objetivo) DO UPDATE SET ...; SQLite lo admite desde la versión 3.24. El objetivo nombra las columnas únicas que deciden el conflicto. En el SET, la fila existente usa el nombre de la tabla, y la fila propuesta usa el nombre especial excluded. DO NOTHING conserva la fila existente, y un WHERE después de DO UPDATE solo actualiza cuando se cumple una condición.

Los motores difieren cuando una sentencia propone la misma clave dos veces. PostgreSQL la rechaza, porque una fila no puede verse afectada dos veces por una orden; SQLite procesa las filas una tras otra y actualiza la misma fila dos veces. Esta lección usa una tabla temporal stock_levels, recreada antes de cada ejemplo.

## Ejemplos

Crea la tabla; ejecuta este bloque otra vez antes de cada ejemplo:

```sql
DROP TABLE IF EXISTS stock_levels;
CREATE TEMP TABLE stock_levels (product_id INTEGER PRIMARY KEY, on_hand INTEGER NOT NULL);
INSERT INTO stock_levels (product_id, on_hand) VALUES (1, 40), (2, 15);
```

Se inserta una clave nueva:

```sql
INSERT INTO stock_levels (product_id, on_hand) VALUES (3, 10) ON CONFLICT (product_id) DO UPDATE SET on_hand = stock_levels.on_hand + excluded.on_hand;
SELECT product_id, on_hand FROM stock_levels ORDER BY product_id;
```

Una clave existente suma al stock:

```sql
INSERT INTO stock_levels (product_id, on_hand) VALUES (1, 10) ON CONFLICT (product_id) DO UPDATE SET on_hand = stock_levels.on_hand + excluded.on_hand;
SELECT product_id, on_hand FROM stock_levels ORDER BY product_id;
```

DO NOTHING conserva la fila existente:

```sql
INSERT INTO stock_levels (product_id, on_hand) VALUES (2, 99) ON CONFLICT (product_id) DO NOTHING;
SELECT product_id, on_hand FROM stock_levels ORDER BY product_id;
```

Actualiza solo cuando el valor nuevo sea mayor:

```sql
INSERT INTO stock_levels (product_id, on_hand) VALUES (1, 30), (2, 25) ON CONFLICT (product_id) DO UPDATE SET on_hand = excluded.on_hand WHERE excluded.on_hand > stock_levels.on_hand;
SELECT product_id, on_hand FROM stock_levels ORDER BY product_id;
```

Un INSERT simple sobre una clave existente:

```sql
INSERT INTO stock_levels (product_id, on_hand) VALUES (1, 5);
```

La misma clave dos veces en una sentencia y, en SQLite, el resultado:

```sql
INSERT INTO stock_levels (product_id, on_hand) VALUES (1, 5), (1, 5) ON CONFLICT (product_id) DO UPDATE SET on_hand = stock_levels.on_hand + excluded.on_hand;
```

```sql
SELECT product_id, on_hand FROM stock_levels ORDER BY product_id;
```

## Resultados esperados

La clave nueva añade el producto 3 con 10. La clave existente convierte 40 en 50. DO NOTHING conserva 40 y 15. El update condicional mantiene el producto 1 en 40, porque 30 es menor, y sube el producto 2 a 25. El INSERT simple falla con UNIQUE constraint failed: stock_levels.product_id o duplicate key value violates unique constraint. Con la clave dos veces, PostgreSQL informa ON CONFLICT DO UPDATE command cannot affect row a second time, mientras que SQLite aplica ambas filas y el producto 1 llega a 50.

## Errores comunes

Escribir ON CONFLICT sobre columnas sin restricción de unicidad. Confundir la fila existente con excluded. Usar un upsert donde un duplicado debería ser un error. Enviar la misma clave dos veces en una sentencia de PostgreSQL.

## Seguridad

Un upsert puede sobrescribir datos en silencio. Úsalo solo cuando reemplazar o sumar sea la regla deseada, y pruébalo antes en una tabla temporal, como aquí.

## Actividad guiada

Escribe un upsert que registre un cambio de precio en una tabla temporal price_list con clave sku, conservando el menor entre el precio existente y el propuesto. Prueba un sku nuevo, un precio mayor y un precio menor.

## Resumen

INSERT ... ON CONFLICT inserta o actualiza en una sola sentencia; excluded es la fila propuesta, y ambos motores lo admiten con pequeñas diferencias.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: DELETE](../delete/README.es.md) · [Siguiente: RETURNING](../returning/README.es.md)
