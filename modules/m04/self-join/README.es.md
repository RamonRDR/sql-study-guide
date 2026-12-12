# Self joins

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Combinar una tabla consigo misma para jerarquías y comparaciones

## Prerrequisitos

[INNER JOIN](../inner-join/README.es.md).

## Conceptos

Un self join une una tabla consigo misma con dos alias, de modo que cada alias cumple un papel: hijo y padre, más barato y más caro. Responde a preguntas sobre relaciones entre filas de la misma tabla.

Las jerarquías guardan en cada fila una clave del padre que apunta a otra fila de la misma tabla. El dataset no tiene jerarquía, así que esta lección crea una tabla temporal locations en la que los pasillos pertenecen a centros y los centros pertenecen al sitio principal. Un self join alcanza al padre; cada nivel adicional necesita otro join, y la lección de CTEs recursivas recorre cualquier profundidad. Un LEFT JOIN conserva la raíz, cuyo padre es NULL.

## Ejemplos

Crea la tabla temporal:

```sql
DROP TABLE IF EXISTS locations;
CREATE TEMP TABLE locations (location_id INTEGER PRIMARY KEY, name TEXT NOT NULL, parent_id INTEGER REFERENCES locations (location_id));
INSERT INTO locations (location_id, name, parent_id) VALUES (1, 'Main site', NULL), (2, 'North Hub', 1), (3, 'South Hub', 1), (4, 'Aisle N1', 2), (5, 'Aisle N2', 2), (6, 'Aisle S1', 3);
```

Cada ubicación con su padre, la raíz, dos niveles a la vez y una comparación entre productos de la misma categoría:

```sql
SELECT child.name AS location, parent.name AS parent FROM locations AS child JOIN locations AS parent ON parent.location_id = child.parent_id ORDER BY child.location_id;
SELECT child.name AS location, parent.name AS parent FROM locations AS child LEFT JOIN locations AS parent ON parent.location_id = child.parent_id WHERE child.parent_id IS NULL;
SELECT a.name AS aisle, h.name AS hub, s.name AS site FROM locations AS a JOIN locations AS h ON h.location_id = a.parent_id JOIN locations AS s ON s.location_id = h.parent_id ORDER BY a.location_id;
SELECT a.sku AS cheaper, b.sku AS pricier FROM products AS a JOIN products AS b ON b.category_id = a.category_id AND a.unit_price_cents < b.unit_price_cents WHERE a.category_id = 1 ORDER BY a.sku, b.sku;
```

## Resultados esperados

La consulta de padres devuelve North Hub y South Hub bajo Main site, Aisle N1 y Aisle N2 bajo North Hub, y Aisle S1 bajo South Hub. La consulta de la raíz devuelve Main site con padre NULL. La consulta de dos niveles devuelve cada pasillo con su centro y Main site. La comparación devuelve CAB-001 con CAB-002, CAB-001 con CAB-003 y CAB-002 con CAB-003.

## Errores comunes

Usar el mismo alias dos veces o ningún alias. Usar INNER JOIN y perder la raíz. Comparar con una condición de distinto y obtener cada par dos veces, una en cada orden.

## Seguridad

Los joins solo leen datos. La tabla temporal desaparece al cerrar la conexión y no modifica el dataset.

## Actividad guiada

Lista los pares de productos activos del mismo proveedor cuyos precios se diferencian en menos de 500 céntimos, cada par una sola vez. Después lista las ubicaciones que no tienen hijos, con un LEFT JOIN del padre al hijo.

## Resumen

Un self join usa dos alias de una tabla para relacionar sus filas; alcanza un nivel de una jerarquía por cada join y compara filas dentro de una tabla.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: RIGHT y FULL OUTER JOIN](../right-full-join/README.es.md) · [Siguiente: CROSS JOIN y productos cartesianos accidentales](../cross-join/README.es.md)
