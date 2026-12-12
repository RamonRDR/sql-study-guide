# Nomenclatura e identificadores

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Aplicar nomenclatura consistente, reglas de comillas y sensibilidad a mayúsculas por dialecto

## Prerrequisitos

[Tablas, filas y columnas](../tables-rows-columns/README.es.md).

## Conceptos

Los identificadores nombran tablas, columnas y otros objetos. Una convención coherente, como snake_case en minúsculas con nombres de tabla en plural, hace que los schemas sean fáciles de leer; este dataset la sigue. Evita las palabras reservadas y los espacios en los nombres.

Los identificadores sin comillas no distinguen mayúsculas en ambos motores, pero de formas distintas: PostgreSQL los convierte a minúsculas, mientras que SQLite los compara sin tener en cuenta las mayúsculas. Las comillas dobles crean un identificador entre comillas: PostgreSQL pasa a exigir las mayúsculas exactas, así que "SKU" no es lo mismo que sku. SQLite sigue comparándolo sin distinguir mayúsculas. Los identificadores entre comillas admiten espacios, lo que es útil para alias de presentación.

## Ejemplos

Nombres sin comillas en mayúsculas, un nombre entre comillas en mayúsculas y un alias entre comillas:

```sql
SELECT SKU FROM PRODUCTS WHERE PRODUCT_ID = 1;
SELECT "SKU" FROM products WHERE product_id = 1;
SELECT sku AS "Product Code" FROM products WHERE product_id = 1;
```

## Resultados esperados

La primera y la tercera consultas devuelven CAB-001 en ambos motores; la tercera etiqueta la columna como Product Code. La segunda devuelve CAB-001 en SQLite, pero falla en PostgreSQL con column "SKU" does not exist, porque el nombre entre comillas conserva sus mayúsculas.

## Errores comunes

Crear objetos con nombres entre comillas que mezclan mayúsculas y minúsculas, que luego deben ir entre comillas para siempre en PostgreSQL. Usar comillas dobles para valores de texto. Llamar a una columna con una palabra reservada, como order o user.

## Seguridad

Estas consultas solo leen datos. Acuerda una convención de nombres antes de crear tablas, porque renombrar después afecta a todas las consultas.

## Actividad guiada

Reescribe tres nombres inventados, como Order Date, customerEmail y USER, según la convención de esta guía. Después explica cuáles necesitarían comillas en PostgreSQL y por qué.

## Resumen

Usa snake_case en minúsculas sin comillas; los identificadores entre comillas conservan sus mayúsculas exactas en PostgreSQL y conviene reservarlos para alias de presentación.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: NULL y lógica de tres valores](../null-semantics/README.es.md)
