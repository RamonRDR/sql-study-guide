# DISTINCT y duplicados

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Eliminar filas duplicadas y explicar el significado y el costo de DISTINCT

## Prerrequisitos

[SELECT y lista de columnas](../select-columns/README.es.md).

## Conceptos

DISTINCT elimina las filas duplicadas del resultado. Compara filas completas de la lista del SELECT, no una columna: con dos columnas, un par solo es duplicado cuando ambos valores se repiten. COUNT(DISTINCT columna) cuenta valores distintos.

Para eliminar duplicados, el motor debe ordenar o aplicar hash al resultado, lo que cuesta tiempo y memoria con datos grandes. DISTINCT es la herramienta adecuada para pedir valores únicos. Cuando se usa para ocultar duplicados causados por un error de consulta, como un join equivocado más adelante en la guía, enmascara el problema real.

## Ejemplos

Valores distintos de una columna, de un par de columnas y un conteo distinto:

```sql
SELECT DISTINCT customer_id FROM orders ORDER BY customer_id;
SELECT DISTINCT status FROM orders ORDER BY status;
SELECT DISTINCT customer_id, status FROM orders ORDER BY customer_id, status;
SELECT COUNT(DISTINCT customer_id) AS customers FROM orders;
```

## Resultados esperados

La primera consulta devuelve los clientes 1, 2, 3 y 4. La segunda devuelve cancelled, pending y shipped. La tercera devuelve seis pares: cliente 1 pending y shipped, cliente 2 pending y shipped, cliente 3 cancelled y cliente 4 shipped. La última devuelve 4.

## Errores comunes

Esperar que DISTINCT se aplique solo a la primera columna. Añadir DISTINCT para silenciar duplicados inesperados en lugar de buscar su causa. Escribir DISTINCT entre paréntesis como si fuera una función de una columna.

## Seguridad

DISTINCT solo lee datos. En tablas grandes, comprueba su costo antes de usarlo en consultas frecuentes.

## Actividad guiada

Lista los pares distintos de category_id y supplier_id en products y después cuenta cuántos proveedores distintos menciona cada resultado. Explica por qué la lista de pares es más larga que la de proveedores.

## Resumen

DISTINCT elimina filas duplicadas considerando todas las columnas seleccionadas; úsalo para pedir valores únicos, no para ocultar errores de consulta.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: LIMIT y OFFSET](../limit-offset/README.es.md) · [Siguiente: Expresiones CASE](../case-expressions/README.es.md)
