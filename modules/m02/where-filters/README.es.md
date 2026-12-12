# Filtrar con WHERE

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Filtrar filas con operadores de comparación y lógicos

## Prerrequisitos

[SELECT y lista de columnas](../select-columns/README.es.md).

## Conceptos

WHERE conserva las filas cuya condición es verdadera. Los operadores de comparación son =, el operador de distinto, mayor que, menor que y sus formas con igual. Los operadores lógicos combinan condiciones: AND exige ambas, OR exige al menos una y NOT invierte una condición.

AND tiene precedencia sobre OR, así que a OR b AND c significa a OR (b AND c). Los paréntesis hacen explícita la agrupación deseada y conviene añadirlos siempre que AND y OR aparezcan juntos.

## Ejemplos

Combinar condiciones, invertir una y el efecto de los paréntesis:

```sql
SELECT sku FROM products WHERE unit_price_cents > 2000 AND active = 1 ORDER BY sku;
SELECT sku FROM products WHERE category_id = 2 OR supplier_id = 2 ORDER BY sku;
SELECT sku FROM products WHERE NOT (active = 1);
SELECT COUNT(*) AS matches FROM products WHERE category_id = 1 OR category_id = 2 AND active = 0;
SELECT COUNT(*) AS matches FROM products WHERE (category_id = 1 OR category_id = 2) AND active = 0;
```

## Resultados esperados

La primera consulta devuelve CAB-003, OFF-003 y TOL-001. La segunda devuelve siete productos: CAB-001, CAB-002, OFF-001, STO-003, TOL-001, TOL-002 y TOL-003. La tercera devuelve TOL-003. Las dos últimas devuelven 4 y 1: sin paréntesis, entran todos los productos de la categoría 1; con ellos, solo el producto inactivo de las categorías 1 y 2.

## Errores comunes

Mezclar AND y OR sin paréntesis y filtrar las filas equivocadas. Escribir un rango como una única comparación encadenada, que SQL no admite. Comparar texto y números de tipos distintos.

## Seguridad

Más adelante en la guía, la cláusula WHERE también limita UPDATE y DELETE; una condición errónea allí modifica las filas equivocadas. Prueba siempre la condición antes con SELECT.

## Actividad guiada

Escribe una consulta para los productos activos del proveedor 3 que cuestan 1000 céntimos o más. Después añade una segunda condición con OR y usa paréntesis para que el filtro de activos siga aplicándose a ambas ramas.

## Resumen

WHERE conserva las filas cuya condición es verdadera; combina condiciones con AND, OR y NOT y usa paréntesis para controlar la agrupación.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: SELECT y lista de columnas](../select-columns/README.es.md) · [Siguiente: Filtrar valores NULL](../null-filters/README.es.md)
