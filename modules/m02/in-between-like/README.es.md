# IN, BETWEEN y LIKE

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Filtrar con IN, BETWEEN, LIKE y comparación sin distinguir mayúsculas por dialecto

## Prerrequisitos

[Filtrar con WHERE](../where-filters/README.es.md).

## Conceptos

IN comprueba si un valor pertenece a una lista y reemplaza una cadena de igualdades con OR. BETWEEN comprueba un rango inclusivo: ambos límites forman parte del resultado. LIKE compara patrones de texto: el signo de porcentaje representa cualquier secuencia de caracteres y el guion bajo exactamente un carácter.

La distinción de mayúsculas cambia según el dialecto. En SQLite, LIKE ignora las mayúsculas en letras ASCII por defecto; en PostgreSQL, LIKE distingue mayúsculas e ILIKE las ignora. Para una comparación portable sin distinguir mayúsculas en texto ASCII, aplica lower a la columna y compara con un patrón en minúsculas. En SQLite estándar, lower y LIKE solo convierten letras ASCII, así que lower('ÁRVORE') LIKE 'árvore' es falso; la comparación con Unicode depende del motor: SQLite necesita una extensión como ICU, mientras que lower e ILIKE de PostgreSQL siguen la codificación y el locale de la base.

## Ejemplos

Pertenencia, un rango de fechas inclusivo y tres formas de buscar un prefijo:

```sql
SELECT sku FROM products WHERE category_id IN (1, 4) AND unit_price_cents < 1000 ORDER BY sku;
SELECT order_id FROM orders WHERE ordered_on BETWEEN '2026-01-07' AND '2026-01-15' ORDER BY order_id;
SELECT sku FROM products WHERE name LIKE 'USB%' ORDER BY sku;
SELECT sku FROM products WHERE name LIKE 'usb%' ORDER BY sku;
SELECT sku FROM products WHERE lower(name) LIKE 'usb%' ORDER BY sku;
```

Solo PostgreSQL:

```sql
SELECT sku FROM products WHERE name ILIKE 'usb%' ORDER BY sku;
```

## Resultados esperados

IN devuelve STO-002 y STO-003. BETWEEN devuelve los pedidos 2, 3 y 4, incluidas ambas fechas límite. LIKE 'USB%' devuelve CAB-001 y CAB-002 en ambos motores. LIKE 'usb%' devuelve los mismos dos en SQLite, pero ninguna fila en PostgreSQL. La versión con lower e ILIKE devuelven CAB-001 y CAB-002.

## Errores comunes

Olvidar que BETWEEN incluye ambos límites. Suponer que LIKE se comporta igual en todos los motores. Usar un porcentaje al inicio del patrón en tablas grandes sin saber que impide el uso habitual de índices, tema del módulo de rendimiento.

## Seguridad

Estas consultas solo leen datos. Los patrones que vienen de usuarios deben pasarse como parámetros, nunca concatenarse en el SQL; el módulo de seguridad lo trata.

## Actividad guiada

Encuentra los productos cuyo sku tiene exactamente tres letras, un guion y los dígitos 00 seguidos de un único dígito cualquiera, usando el comodín guion bajo. Después encuentra los pedidos de los clientes 1 o 2 realizados entre 2026-01-01 y 2026-01-10.

## Resumen

IN comprueba listas, BETWEEN rangos inclusivos y LIKE patrones; la comparación sin distinguir mayúsculas cambia según el dialecto, y lower la hace portable solo para texto ASCII.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Filtrar valores NULL](../null-filters/README.es.md) · [Siguiente: Ordenar con ORDER BY](../order-by/README.es.md)
