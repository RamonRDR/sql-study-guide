# BCNF y cuándo detenerse

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar la BCNF y los límites prácticos de la normalización

## Prerrequisitos

[Segunda y tercera formas normales](../second-third-normal-forms/README.es.md).

## Conceptos

La forma normal de Boyce-Codd (BCNF) es una 3FN más estricta: para toda dependencia funcional A → B, A debe ser una clave de la tabla. Una tabla puede estar en 3FN y aun así violar la BCNF cuando una columna no clave determina parte de una clave. En un plan de turnos con clave almacén y turno, si cada supervisor trabaja en exactamente un almacén, entonces supervisor → almacén, pero supervisor no es clave. Nada impide una fila que envía a un supervisor a un segundo almacén.

Descomponer en una tabla de supervisores con clave supervisor aplica la regla. Las descomposiciones en BCNF son sin pérdidas, pero pueden perder una dependencia que solo una comprobación entre tablas podría aplicar. Las formas normales superiores, como la 4FN y la 5FN, tratan dependencias multivaluadas y de unión y son raras en la práctica.

Sabe cuándo detenerte. Normaliza hasta que cada hecho esté guardado una vez y las reglas que importan al negocio las apliquen las claves. Detente cuando dividir más solo añade joins sin eliminar una anomalía real, y documenta las dependencias que decidiste no aplicar.

## Ejemplos

El plan de turnos y la comprobación de la dependencia:

```sql
DROP TABLE IF EXISTS shift_plan;
CREATE TEMP TABLE shift_plan (warehouse_code TEXT NOT NULL, shift TEXT NOT NULL, supervisor TEXT NOT NULL, PRIMARY KEY (warehouse_code, shift));
INSERT INTO shift_plan (warehouse_code, shift, supervisor) VALUES ('WH-N', 'morning', 'Rita'), ('WH-N', 'evening', 'Rita'), ('WH-S', 'morning', 'Omar');
SELECT supervisor, COUNT(DISTINCT warehouse_code) AS warehouses FROM shift_plan GROUP BY supervisor HAVING COUNT(DISTINCT warehouse_code) > 1;
```

Una fila que rompe la regla se acepta:

```sql
INSERT INTO shift_plan (warehouse_code, shift, supervisor) VALUES ('WH-S', 'evening', 'Rita');
SELECT supervisor, COUNT(DISTINCT warehouse_code) AS warehouses FROM shift_plan GROUP BY supervisor HAVING COUNT(DISTINCT warehouse_code) > 1;
```

Reconstruye el plan, descompón la regla del supervisor en su propia tabla e intenta la misma asignación:

```sql
DROP TABLE IF EXISTS shift_plan;
CREATE TEMP TABLE shift_plan (warehouse_code TEXT NOT NULL, shift TEXT NOT NULL, supervisor TEXT NOT NULL, PRIMARY KEY (warehouse_code, shift));
INSERT INTO shift_plan (warehouse_code, shift, supervisor) VALUES ('WH-N', 'morning', 'Rita'), ('WH-N', 'evening', 'Rita'), ('WH-S', 'morning', 'Omar');
DROP TABLE IF EXISTS supervisors;
CREATE TEMP TABLE supervisors (supervisor TEXT PRIMARY KEY, warehouse_code TEXT NOT NULL);
INSERT INTO supervisors (supervisor, warehouse_code) SELECT DISTINCT supervisor, warehouse_code FROM shift_plan;
INSERT INTO supervisors (supervisor, warehouse_code) VALUES ('Rita', 'WH-S');
```

## Resultados esperados

La comprobación no devuelve filas mientras cada supervisor trabaja en un almacén. Después de la nueva fila, Rita aparece en 2 almacenes y nada lo rechazó. Con la tabla supervisors, la misma asignación falla con UNIQUE constraint failed: supervisors.supervisor o duplicate key value violates unique constraint.

## Errores comunes

Suponer que la 3FN siempre significa ninguna anomalía. Descomponer hasta que preguntas simples necesiten muchos joins. Aplicar formas normales superiores sin una dependencia multivaluada real. No documentar las dependencias que el esquema deja sin aplicar.

## Seguridad

Todas las tablas de esta lección son temporales.

## Actividad guiada

Una tabla de sesiones de curso tiene clave sala y franja horaria, y cada instructor enseña en una sola sala. Nombra la dependencia que rompe la BCNF, descompón la tabla y explica qué pregunta necesita ahora un join.

## Resumen

La BCNF exige que todo determinante sea una clave; normaliza hasta que cada hecho esté guardado una vez y detente cuando dividir ya no elimine anomalías reales.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Segunda y tercera formas normales](../second-third-normal-forms/README.es.md) · [Siguiente: Compromisos de la desnormalización](../denormalization/README.es.md)
