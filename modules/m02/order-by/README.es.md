# Ordenar con ORDER BY

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Ordenar por una o más columnas y explicar el orden de NULL y los resultados deterministas

## Prerrequisitos

[SELECT y lista de columnas](../select-columns/README.es.md).

## Conceptos

ORDER BY es la única forma de garantizar el orden de un resultado. Ordena de forma ascendente por defecto; DESC invierte una clave. Varias claves ordenan por la primera y desempatan por la siguiente. Un resultado solo es determinista cuando las claves identifican cada fila de forma única; si no, las filas empatadas pueden llegar en cualquier orden.

La posición de NULL cambia: SQLite pone NULL primero en orden ascendente, mientras que PostgreSQL lo pone al final. NULLS FIRST y NULLS LAST hacen explícita la posición y funcionan en ambos motores. Esta lección reutiliza la tabla temporal supplier_contacts.

## Ejemplos

Ordena por precio con desempate y después por dos claves:

```sql
SELECT sku, unit_price_cents FROM products ORDER BY unit_price_cents DESC, sku LIMIT 3;
SELECT category_id, sku FROM products WHERE active = 1 ORDER BY category_id, unit_price_cents DESC LIMIT 4;
```

Crea la tabla temporal y ordena los NULL:

```sql
CREATE TEMP TABLE supplier_contacts (supplier_id INTEGER PRIMARY KEY, phone TEXT, notes TEXT);
INSERT INTO supplier_contacts (supplier_id, phone, notes) VALUES (1, '555-0101', NULL), (2, NULL, 'Email only'), (3, NULL, NULL);
```

```sql
SELECT supplier_id, phone FROM supplier_contacts ORDER BY phone, supplier_id;
SELECT supplier_id, phone FROM supplier_contacts ORDER BY phone NULLS LAST, supplier_id;
```

## Resultados esperados

La primera consulta devuelve TOL-001 (3490), OFF-003 (2490) y CAB-003 (2190). La segunda devuelve CAB-003, CAB-002 y CAB-001 de la categoría 1 y después TOL-001 de la categoría 2. Ordenar por phone devuelve los proveedores 2, 3, 1 en SQLite y 1, 2, 3 en PostgreSQL; con NULLS LAST ambos motores devuelven 1, 2, 3.

## Errores comunes

Confiar en el orden de inserción sin ORDER BY. Ordenar por una clave no única y esperar un orden estable. Olvidar que DESC se aplica solo a la clave que lo precede.

## Seguridad

Ordenar solo lee datos. Las ordenaciones grandes usan memoria y tiempo; el módulo de rendimiento muestra cómo ayudan los índices.

## Actividad guiada

Lista los pedidos por status y, dentro de cada status, de la fecha más reciente a la más antigua, con order_id como último criterio de desempate. Explica por qué hace falta ese desempate.

## Resumen

ORDER BY define el orden; añade desempates para obtener resultados deterministas y declara la posición de NULL cuando importe.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: IN, BETWEEN y LIKE](../in-between-like/README.es.md) · [Siguiente: LIMIT y OFFSET](../limit-offset/README.es.md)
