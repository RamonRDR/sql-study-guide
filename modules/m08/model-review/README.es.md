# Revisar un modelo de datos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Revisar un esquema en cuanto a integridad, nomenclatura y riesgos de evolución

## Prerrequisitos

[Compromisos de la desnormalización](../denormalization/README.es.md).

## Conceptos

Una revisión de modelo comprueba un esquema antes de que reciba datos reales, cuando los cambios todavía son baratos. Revisa la integridad: claves primarias, claves foráneas, NOT NULL en los hechos obligatorios y restricciones CHECK para dominios como el estado. Revisa los nombres: un único estilo para tablas y columnas, singular o plural usado de forma coherente y ningún nombre que necesite comillas. Revisa la evolución: cómo encajarán los requisitos nuevos, qué cambios exigirían una migración y qué dependencias deja el esquema a la aplicación.

Las consultas al catálogo hacen repetible parte de la revisión. Difieren según el motor: SQLite expone funciones pragma como pragma_table_info, y PostgreSQL expone las vistas de information_schema. Los nombres con mayúsculas y minúsculas muestran por qué importan las reglas de nombres. PostgreSQL convierte a minúsculas los identificadores sin comillas, así que una columna escrita OrderRef se guarda como orderref, mientras que SQLite conserva la grafía.

## Ejemplos

Una tabla borrador con varios problemas acepta casi cualquier cosa:

```sql
DROP TABLE IF EXISTS draft_shipments;
CREATE TEMP TABLE draft_shipments (shipment_id INTEGER PRIMARY KEY, OrderRef TEXT, shipped TEXT, status TEXT);
INSERT INTO draft_shipments (shipment_id, OrderRef, shipped, status) VALUES (1, NULL, 'yesterday', 'sent?');
SELECT shipment_id, OrderRef, shipped, status FROM draft_shipments ORDER BY shipment_id;
```

Solo en SQLite, enumera las columnas que admiten nulos y no forman parte de la clave:

```sql
SELECT name FROM pragma_table_info('draft_shipments', 'temp') WHERE "notnull" = 0 AND pk = 0 ORDER BY cid;
```

Solo en PostgreSQL, la misma lista:

```sql
SELECT column_name FROM information_schema.columns WHERE table_name = 'draft_shipments' AND is_nullable = 'YES' ORDER BY ordinal_position;
```

## Resultados esperados

El borrador acepta un envío sin referencia de pedido, con shipped igual a yesterday y estado sent?. SQLite enumera OrderRef, shipped y status como columnas que admiten nulos; PostgreSQL enumera las mismas columnas como orderref, shipped y status, porque el nombre sin comillas se convirtió a minúsculas.

## Errores comunes

Revisar solo los nombres de las tablas y no las restricciones. Aceptar texto libre donde corresponde un CHECK o una tabla de referencia. Mezclar estilos de nombres. Dejar las revisiones para cuando los datos ya dependen del diseño.

## Seguridad

Revisa borradores en tablas temporales o bases de datos desechables y convierte los hallazgos en migraciones antes de compartir el esquema.

## Actividad guiada

Revisa draft_shipments y escribe una versión corregida: una referencia obligatoria a una tabla temporal de pedidos, un DATE para shipped, un CHECK para status y nombres coherentes en minúsculas. Ejecuta otra vez la consulta de columnas que admiten nulos y explica cada resultado restante.

## Resumen

Una revisión de modelo comprueba integridad, nombres y evolución antes de que lleguen los datos; las consultas al catálogo la hacen repetible, y difieren según el motor.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Compromisos de la desnormalización](../denormalization/README.es.md)
