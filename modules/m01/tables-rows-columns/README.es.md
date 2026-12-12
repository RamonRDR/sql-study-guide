# Tablas, filas y columnas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Relacionar relaciones, tuplas y atributos con tablas, filas y columnas

## Prerrequisitos

[Tus primeras consultas](../../m00/first-queries/README.es.md), con el dataset de inventario cargado en una base de práctica.

## Conceptos

El modelo relacional, propuesto por E. F. Codd, describe los datos como relaciones. Una relación es un conjunto de tuplas que comparten los mismos atributos; cada atributo tiene un dominio, el conjunto de valores que puede tomar. SQL usa nombres más amigables: una relación es una tabla, una tupla es una fila y un atributo es una columna con un tipo de dato.

Dos ideas del modelo importan a diario. Primero, una relación es un conjunto, así que las filas no tienen orden propio y no deberían repetirse. Segundo, cada columna guarda un único valor de su tipo por fila. Las tablas SQL relajan algunas reglas, por ejemplo permiten filas duplicadas cuando ninguna clave lo impide, y por eso importan las claves y las restricciones.

## Ejemplos

Lee una fila de la tabla products. Cada columna del resultado es un atributo y la fila es una tupla:

```sql
SELECT product_id, sku, name FROM products WHERE product_id = 4;
```

Usa `.schema products` en sqlite3 o `\d products` en psql para ver las columnas y sus tipos.

## Resultados esperados

Una fila: 4, TOL-001, Screwdriver set. El schema lista siete columnas, de product_id a active, cada una con un tipo declarado.

## Errores comunes

Tratar la posición de la fila como significativa, por ejemplo la cuarta fila, en lugar de identificar filas por valores. Guardar varios valores en una columna, como una lista de etiquetas separadas por comas, lo que rompe la regla de un valor por columna.

## Seguridad

Esta lección solo lee datos. Sigue usando la base de práctica o :memory: en todos los ejemplos.

## Actividad guiada

Describe la tabla orders en términos relacionales: nombra la relación, lista sus atributos con sus dominios y escribe una tupla del dataset como una lista de valores entre paréntesis.

## Resumen

Tablas, filas y columnas son los nombres SQL de relaciones, tuplas y atributos; las filas forman un conjunto sin orden identificado por valores.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Claves primarias](../primary-keys/README.es.md)
