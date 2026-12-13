# Primera forma normal

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Detectar grupos repetidos y valores no atómicos

## Prerrequisitos

[Diagramas ER y cardinalidad](../er-diagrams/README.es.md).

## Conceptos

Las formas normales son reglas que eliminan la redundancia y las anomalías que causa. La primera forma normal (1FN) exige que cada columna guarde un único valor de su dominio y que la tabla no tenga grupos repetidos, como columnas item1, item2 e item3 o una lista separada por comas en una columna.

Las listas en una columna parecen cómodas, pero derrotan a la base de datos. Buscar exige coincidencia de patrones, que encuentra falsos positivos; contar, hacer join y restringir los elementos exige trucos con cadenas; y ninguna clave foránea puede comprobarlos. La corrección de la 1FN lleva cada elemento a su propia fila en una tabla separada, con clave formada por el padre y el elemento. La atomicidad depende del uso: una dirección completa puede ser un único valor si nadie consulta sus partes.

## Ejemplos

Una tabla heredada con una lista de SKUs por pedido, buscada con LIKE:

```sql
DROP TABLE IF EXISTS legacy_orders;
CREATE TEMP TABLE legacy_orders (order_ref TEXT PRIMARY KEY, customer TEXT NOT NULL, skus TEXT NOT NULL);
INSERT INTO legacy_orders (order_ref, customer, skus) VALUES ('A-1', 'Ana Example', 'CAB-001,OFF-002'), ('A-2', 'Bruno Sample', 'CAB-0015,STO-001'), ('A-3', 'Carla Demo', 'TOL-001');
SELECT order_ref FROM legacy_orders WHERE skus LIKE '%CAB-001%' ORDER BY order_ref;
```

Los mismos datos con una fila por línea de pedido:

```sql
DROP TABLE IF EXISTS legacy_order_lines;
CREATE TEMP TABLE legacy_order_lines (order_ref TEXT NOT NULL, sku TEXT NOT NULL, PRIMARY KEY (order_ref, sku));
INSERT INTO legacy_order_lines (order_ref, sku) VALUES ('A-1', 'CAB-001'), ('A-1', 'OFF-002'), ('A-2', 'CAB-0015'), ('A-2', 'STO-001'), ('A-3', 'TOL-001');
SELECT order_ref FROM legacy_order_lines WHERE sku = 'CAB-001' ORDER BY order_ref;
SELECT order_ref, COUNT(*) AS lines FROM legacy_order_lines GROUP BY order_ref ORDER BY order_ref;
```

## Resultados esperados

LIKE devuelve A-1 y A-2, porque el patrón también coincide con CAB-0015 dentro de la lista de A-2. La tabla atómica devuelve solo A-1 para CAB-001 y cuenta 2, 2 y 1 líneas por pedido con un GROUP BY simple.

## Errores comunes

Guardar valores separados por comas y separarlos en cada consulta. Añadir columnas numeradas para valores repetidos. Tratar un valor como no atómico solo porque tiene partes que nadie usa. Olvidar la clave primaria de la nueva tabla hija.

## Seguridad

Ambas tablas son temporales; nada cambia en el dataset.

## Actividad guiada

Una tabla de proveedores guarda teléfonos como phone1 y phone2. Diseña una alternativa en 1FN, créala como tablas temporales y escribe la consulta que enumera los proveedores sin ningún teléfono.

## Resumen

La 1FN guarda un valor por columna y lleva los grupos repetidos y las listas a filas de una tabla separada.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Relaciones muchos a muchos](../many-to-many/README.es.md) · [Siguiente: Segunda y tercera formas normales](../second-third-normal-forms/README.es.md)
