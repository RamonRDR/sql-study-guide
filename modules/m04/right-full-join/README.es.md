# RIGHT y FULL OUTER JOIN

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar RIGHT y FULL joins y verificar el soporte del dialecto por versión

## Prerrequisitos

[LEFT JOIN y coincidencias ausentes](../left-join/README.es.md).

## Conceptos

RIGHT JOIN conserva todas las filas de la tabla derecha; es un LEFT JOIN con las tablas intercambiadas, y la mayoría de los equipos escribe LEFT JOIN por coherencia. FULL OUTER JOIN conserva las filas sin coincidencia de ambos lados y rellena con NULL el lado ausente. Sirve para conciliaciones, como comparar el recuento de la estantería con el del sistema, donde un artículo puede faltar en cualquiera de las dos listas.

PostgreSQL admite ambos desde hace mucho. SQLite añadió RIGHT y FULL OUTER JOIN en la versión 3.39.0; las versiones anteriores, que esta guía todavía acepta desde la 3.35, fallan con RIGHT and FULL OUTER JOINs are not currently supported. Comprueba la versión con SELECT sqlite_version() antes de depender de ellos, o reescribe un RIGHT JOIN como LEFT JOIN. Esta lección crea dos pequeñas tablas temporales para la conciliación.

## Ejemplos

Un RIGHT JOIN equivalente al LEFT JOIN anterior; después crea los dos recuentos:

```sql
SELECT c.customer_id, c.name, o.order_id FROM orders AS o RIGHT JOIN customers AS c ON c.customer_id = o.customer_id ORDER BY c.customer_id, o.order_id;
```

```sql
DROP TABLE IF EXISTS shelf_count;
DROP TABLE IF EXISTS system_count;
CREATE TEMP TABLE shelf_count (sku TEXT PRIMARY KEY, counted INTEGER NOT NULL);
CREATE TEMP TABLE system_count (sku TEXT PRIMARY KEY, expected INTEGER NOT NULL);
INSERT INTO shelf_count (sku, counted) VALUES ('CAB-001', 48), ('CAB-002', 30), ('OFF-009', 5);
INSERT INTO system_count (sku, expected) VALUES ('CAB-001', 48), ('CAB-002', 29), ('TOL-001', 14);
```

Concilia ambas listas y después conserva solo las diferencias:

```sql
SELECT COALESCE(s.sku, y.sku) AS item, s.counted, y.expected FROM shelf_count AS s FULL OUTER JOIN system_count AS y ON y.sku = s.sku ORDER BY item;
SELECT COALESCE(s.sku, y.sku) AS item, s.counted, y.expected FROM shelf_count AS s FULL OUTER JOIN system_count AS y ON y.sku = s.sku WHERE s.sku IS NULL OR y.sku IS NULL OR s.counted <> y.expected ORDER BY item;
```

## Resultados esperados

El RIGHT JOIN devuelve las mismas siete filas que el LEFT JOIN de clientes y pedidos, incluida Elena Mock con order_id NULL. El FULL OUTER JOIN devuelve CAB-001 con 48 y 48, CAB-002 con 30 y 29, OFF-009 con 5 y NULL, y TOL-001 con NULL y 14. La consulta de diferencias devuelve las tres últimas. En SQLite anterior a la 3.39.0, estas consultas fallan con el error anterior.

## Errores comunes

Mezclar LEFT y RIGHT JOIN en una consulta y perder de vista qué lado se conserva. Ordenar o agrupar un FULL OUTER JOIN por una columna de un solo lado, que es NULL en las filas sin coincidencia del otro lado; usa COALESCE en la clave. Suponer que toda compilación de SQLite admite estos joins.

## Seguridad

Los joins solo leen datos. Las tablas temporales desaparecen al cerrar la conexión; las sentencias DROP permiten ejecutar la preparación de nuevo.

## Actividad guiada

Reescribe el ejemplo de RIGHT JOIN como un LEFT JOIN que devuelva las mismas filas. Después añade a shelf_count una fila para TOL-001 con 14 y predice cómo cambia la consulta de diferencias antes de ejecutarla.

## Resumen

RIGHT JOIN refleja el LEFT JOIN y FULL OUTER JOIN conserva filas sin coincidencia de ambos lados; SQLite necesita la 3.39.0 o posterior para los dos.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: LEFT JOIN y coincidencias ausentes](../left-join/README.es.md) · [Siguiente: Self joins](../self-join/README.es.md)
