# CTEs recursivas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Recorrer jerarquías como árboles de categorías con CTEs recursivas

## Prerrequisitos

[Common table expressions](../common-table-expressions/README.es.md) y [Self joins](../../m04/self-join/README.es.md).

## Conceptos

Una CTE recursiva, declarada con WITH RECURSIVE, tiene dos partes unidas por UNION ALL. El miembro ancla produce las filas iniciales; el miembro recursivo se refiere a la propia CTE y produce las filas siguientes a partir de las anteriores. El motor repite el miembro recursivo hasta que no añade filas nuevas.

Así se recorren jerarquías de cualquier profundidad, algo que los self joins solo hacen nivel a nivel. El miembro recursivo necesita una condición que lo detenga, como un valor máximo o el final de la jerarquía; si no, la consulta se ejecuta para siempre. Llevar una columna de profundidad o de ruta documenta cómo se alcanzó cada fila. Esta lección reutiliza la tabla temporal locations de la lección de self joins.

## Ejemplos

Una secuencia de números; después crea la tabla temporal:

```sql
WITH RECURSIVE numbers (n) AS (SELECT 1 UNION ALL SELECT n + 1 FROM numbers WHERE n < 5) SELECT n FROM numbers;
```

```sql
DROP TABLE IF EXISTS locations;
CREATE TEMP TABLE locations (location_id INTEGER PRIMARY KEY, name TEXT NOT NULL, parent_id INTEGER REFERENCES locations (location_id));
INSERT INTO locations (location_id, name, parent_id) VALUES (1, 'Main site', NULL), (2, 'North Hub', 1), (3, 'South Hub', 1), (4, 'Aisle N1', 2), (5, 'Aisle N2', 2), (6, 'Aisle S1', 3);
```

La jerarquía completa con profundidades y la ruta de un pasillo hasta la raíz:

```sql
WITH RECURSIVE tree (location_id, name, depth) AS (SELECT location_id, name, 0 FROM locations WHERE parent_id IS NULL UNION ALL SELECT l.location_id, l.name, t.depth + 1 FROM locations AS l JOIN tree AS t ON l.parent_id = t.location_id) SELECT name, depth FROM tree ORDER BY depth, name;
WITH RECURSIVE path (location_id, parent_id, trail) AS (SELECT location_id, parent_id, name FROM locations WHERE location_id = 5 UNION ALL SELECT l.location_id, l.parent_id, l.name || ' > ' || p.trail FROM locations AS l JOIN path AS p ON l.location_id = p.parent_id) SELECT trail FROM path WHERE parent_id IS NULL;
```

## Resultados esperados

La secuencia devuelve de 1 a 5. El árbol devuelve Main site en la profundidad 0, North Hub y South Hub en la profundidad 1, y Aisle N1, Aisle N2 y Aisle S1 en la profundidad 2. La consulta de ruta devuelve Main site > North Hub > Aisle N2.

## Errores comunes

Omitir la condición de parada y crear un bucle infinito. Usar UNION en lugar de UNION ALL sin saber que cambia cómo los duplicados detienen la recursión. Hacer el join en la dirección equivocada y bajar en lugar de subir.

## Seguridad

Una CTE recursiva sin condición de parada puede consumir memoria y tiempo hasta que el motor o un timeout la detenga. Con datos con ciclos, lleva una ruta visitada y detente cuando una fila se repita.

## Actividad guiada

Lista todas las ubicaciones bajo North Hub con su profundidad relativa a North Hub. Después genera las fechas del 2026-01-01 al 2026-01-07 con una CTE recursiva, una vez con la función date de SQLite y otra con aritmética de fechas de PostgreSQL.

## Resumen

WITH RECURSIVE combina un miembro ancla y uno recursivo con UNION ALL para recorrer jerarquías de cualquier profundidad; incluye siempre una condición de parada.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Common table expressions](../common-table-expressions/README.es.md) · [Siguiente: Fundamentos de window functions](../window-basics/README.es.md)
