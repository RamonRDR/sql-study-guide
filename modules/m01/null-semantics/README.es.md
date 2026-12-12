# NULL y lógica de tres valores

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Razonar sobre NULL, resultados desconocidos y lógica de tres valores

## Prerrequisitos

[Tipos de datos esenciales](../data-types/README.es.md).

## Conceptos

NULL marca un valor ausente o desconocido; no es cero ni un texto vacío. Cualquier comparación con NULL, incluso NULL = NULL, da desconocido en lugar de verdadero o falso. Por eso SQL usa lógica de tres valores: verdadero, falso y desconocido.

WHERE conserva solo las filas cuya condición es verdadera, así que las filas con condición desconocida desaparecen. Para comprobar NULL, usa IS NULL o IS NOT NULL. COALESCE devuelve su primer argumento no NULL y es útil para valores por defecto al mostrar datos. Las restricciones NOT NULL, usadas en todo este dataset, impiden valores ausentes donde no tienen sentido.

## Ejemplos

Compara NULL de distintas formas:

```sql
SELECT NULL = NULL AS equals_null, NULL IS NULL AS is_null;
SELECT COUNT(*) AS matches FROM products WHERE NULL = NULL;
SELECT COALESCE(NULL, 'unknown') AS label;
```

## Resultados esperados

La primera consulta devuelve NULL en equals_null y verdadero en is_null: SQLite muestra verdadero como 1, PostgreSQL como t, y los clientes pueden mostrar NULL como una celda vacía. La segunda devuelve 0, porque una condición desconocida nunca conserva una fila. La tercera devuelve unknown.

## Errores comunes

Escribir columna = NULL en lugar de columna IS NULL, que nunca encuentra nada. Esperar que NOT (condición) devuelva las filas que la condición excluyó: las filas con resultado desconocido siguen excluidas. Confundir NULL con un texto vacío o con cero.

## Seguridad

Estas consultas solo leen datos. Cuando añadas columnas que admitan NULL, decide explícitamente qué significa NULL en cada una.

## Actividad guiada

Predice el resultado de NULL + 1, NULL OR TRUE y NULL AND FALSE, después ejecútalos en tu motor y compara. Explica cada resultado con la lógica de tres valores.

## Resumen

NULL significa desconocido; las comparaciones con él son desconocidas, WHERE descarta las filas desconocidas e IS NULL es la prueba correcta.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Tipos de PostgreSQL](../postgresql-types/README.es.md) · [Siguiente: Nomenclatura e identificadores](../naming-and-identifiers/README.es.md)
