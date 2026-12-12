# Expresiones CASE

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Derivar categorías y etiquetas con expresiones CASE

## Prerrequisitos

[Filtrar con WHERE](../where-filters/README.es.md).

## Conceptos

Una expresión CASE devuelve un valor elegido por condiciones y puede aparecer en cualquier lugar donde quepa un valor. Un CASE buscado prueba condiciones en orden y usa la primera verdadera. Un CASE simple compara una expresión con varios valores. ELSE da el valor cuando nada coincide; sin ELSE el resultado es NULL.

CASE deriva categorías y etiquetas sin cambiar los datos guardados, por ejemplo rangos de precio para un informe o nombres legibles para códigos de estado.

## Ejemplos

Un CASE buscado, un CASE simple y un CASE sin ELSE:

```sql
SELECT sku, CASE WHEN unit_price_cents >= 2000 THEN 'premium' WHEN unit_price_cents >= 1000 THEN 'standard' ELSE 'budget' END AS price_band FROM products WHERE category_id = 1 OR category_id = 3 ORDER BY sku;
SELECT order_id, CASE status WHEN 'shipped' THEN 'done' WHEN 'pending' THEN 'open' ELSE 'closed' END AS stage FROM orders ORDER BY order_id;
SELECT sku, CASE WHEN active = 0 THEN 'inactive' END AS flag FROM products WHERE category_id = 2 ORDER BY sku;
```

## Resultados esperados

La primera consulta etiqueta CAB-001 y CAB-002 como standard, CAB-003 como premium, OFF-001 y OFF-002 como budget y OFF-003 como premium. La segunda devuelve done, done, open, closed, done y open para los pedidos 1 a 6. La tercera devuelve NULL para TOL-001 y TOL-002 e inactive para TOL-003.

## Errores comunes

Ordenar las condiciones de la más amplia a la más estrecha, de modo que las ramas siguientes nunca coinciden. Olvidar ELSE y recibir NULL inesperados. Devolver valores de tipos distintos en ramas distintas.

## Seguridad

CASE solo calcula valores en el resultado; los datos guardados no cambian.

## Actividad guiada

Etiqueta cada movimiento de stock como entrada cuando quantity es positiva y salida en caso contrario, y añade una tercera etiqueta para los ajustes según la columna reason. Comprueba que cada fila reciba una etiqueta.

## Resumen

CASE devuelve el valor de la primera rama que coincide, o de ELSE, o NULL; úsalo para derivar etiquetas sin cambiar datos.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: DISTINCT y duplicados](../distinct/README.es.md) · [Siguiente: Funciones de texto](../text-functions/README.es.md)
