# Funciones de texto

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Aplicar funciones de concatenación, longitud, mayúsculas, recorte y subcadena por dialecto

## Prerrequisitos

[SELECT y lista de columnas](../select-columns/README.es.md).

## Conceptos

El operador estándar de concatenación son dos barras verticales y funciona en SQLite y en PostgreSQL. upper y lower cambian mayúsculas y minúsculas, length cuenta caracteres, trim quita los espacios de los extremos, substr extrae parte de un texto desde una posición que empieza en 1 y replace sustituye texto.

Concatenar NULL da NULL en ambos motores. PostgreSQL también ofrece concat, que ignora NULL; SQLite solo añadió concat en la versión 3.44, por encima del mínimo de esta guía, así que las lecciones usan el operador con COALESCE cuando un valor puede faltar.

## Ejemplos

Concatenación, mayúsculas, longitud, recorte, subcadenas y reemplazo:

```sql
SELECT sku || ' - ' || name AS label FROM products WHERE product_id = 4;
SELECT upper(name) AS upper_name, lower(sku) AS lower_sku, length(name) AS name_length FROM products WHERE product_id = 5;
SELECT '[' || trim('  boxed  ') || ']' AS trimmed;
SELECT substr(sku, 1, 3) AS prefix FROM products WHERE product_id = 10;
SELECT replace(sku, '-', '') AS compact_sku FROM products WHERE product_id = 1;
SELECT 'A' || NULL || 'B' AS joined;
```

## Resultados esperados

Las consultas devuelven TOL-001 - Screwdriver set; TAPE MEASURE 5 M, tol-002 y 16; [boxed]; STO; CAB001; y NULL en la última, porque cualquier parte NULL hace NULL toda la concatenación.

## Errores comunes

Usar el signo más para unir textos, como hacen otros dialectos pero no estos motores. Olvidar que substr cuenta desde 1. Esperar que length cuente bytes: ambos motores cuentan caracteres para el texto.

## Seguridad

Las funciones de texto solo dan forma al resultado. Nunca construyas sentencias SQL concatenando entradas de usuario; usa parámetros.

## Actividad guiada

Construye una etiqueta como CAB-001 (Cables) para cada producto de la categoría 1 concatenando el sku y un nombre de categoría fijo. Después extrae la parte numérica de cada sku con substr.

## Resumen

Usa el operador de concatenación, upper, lower, length, trim, substr y replace; protégete de NULL con COALESCE.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Expresiones CASE](../case-expressions/README.es.md) · [Siguiente: Funciones de fecha y hora](../date-time-functions/README.es.md)
