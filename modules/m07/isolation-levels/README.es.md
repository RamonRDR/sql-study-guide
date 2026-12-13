# Niveles de aislamiento y anomalías

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar lecturas sucias, no repetibles y fantasma y los niveles de aislamiento por dialecto

## Prerrequisitos

[Savepoints y recuperación de errores](../savepoints/README.es.md).

## Conceptos

El aislamiento decide qué ve una transacción de otras transacciones que se ejecutan al mismo tiempo. El estándar SQL nombra anomalías que evitar. Una lectura sucia ve el cambio aún no confirmado de otra transacción. Una lectura no repetible lee la misma fila dos veces y obtiene valores confirmados distintos. Una lectura fantasma repite una consulta y encuentra filas nuevas. Los niveles de aislamiento cambian protección por concurrencia: READ UNCOMMITTED, READ COMMITTED, REPEATABLE READ y SERIALIZABLE.

PostgreSQL usa READ COMMITTED por defecto. Nunca muestra lecturas sucias, aunque se pida READ UNCOMMITTED. REPEATABLE READ da a la transacción una única instantánea, lo que en PostgreSQL también evita los fantasmas. SERIALIZABLE, además, aborta las transacciones cuyo efecto combinado no podría ocurrir en ningún orden serial, con un fallo de serialización que la aplicación debe reintentar. Elige el nivel al iniciar la transacción, con BEGIN ISOLATION LEVEL.

SQLite permite un escritor a la vez, así que sus transacciones son serializables. Un lector nunca ve cambios no confirmados de otra conexión; PRAGMA read_uncommitted solo importa en el modo de caché compartida, poco usado. La próxima lección muestra los bloqueos de SQLite en la práctica.

Las anomalías necesitan dos sesiones concurrentes. Las pruebas de humo verifican los niveles que informa cada motor y el comportamiento de SQLite con dos conexiones, pero no escenarios de PostgreSQL con dos sesiones; pruébalos con dos ventanas de psql sobre una base de datos desechable.

## Ejemplos

Solo en PostgreSQL, el nivel actual:

```sql
SELECT current_setting('transaction_isolation') AS isolation;
```

Solo en SQLite, la configuración read_uncommitted:

```sql
PRAGMA read_uncommitted;
```

Solo en PostgreSQL, inicia transacciones en niveles más estrictos:

```sql
BEGIN ISOLATION LEVEL REPEATABLE READ;
SELECT current_setting('transaction_isolation') AS isolation;
ROLLBACK;
BEGIN ISOLATION LEVEL SERIALIZABLE;
SELECT current_setting('transaction_isolation') AS isolation;
ROLLBACK;
```

Para ver una lectura no repetible en PostgreSQL, abre dos sesiones sobre una base de datos desechable. En la sesión A, ejecuta BEGIN y lee el precio de CAB-001. En la sesión B, actualiza ese precio y confirma. Lee de nuevo en A: en READ COMMITTED aparece el precio nuevo; en REPEATABLE READ el antiguo se mantiene hasta que A termina.

## Resultados esperados

PostgreSQL informa read committed por defecto y después repeatable read y serializable dentro de las transacciones explícitas. SQLite devuelve 0 para read_uncommitted.

## Errores comunes

Suponer que READ COMMITTED da una vista estable durante toda la transacción. Usar SERIALIZABLE sin reintentar los fallos de serialización. Esperar que PostgreSQL muestre lecturas sucias en READ UNCOMMITTED. Esperar que SQLite permita dos escritores a la vez.

## Seguridad

Experimenta con concurrencia solo en una base de datos desechable y termina toda transacción que abras, o mantendrá bloqueos e instantáneas.

## Actividad guiada

Con dos sesiones de PostgreSQL, reproduce la lectura no repetible en READ COMMITTED, repite el experimento en REPEATABLE READ y describe la diferencia. Anota qué sentencias ejecutaste en cada sesión y en qué orden.

## Resumen

Los niveles de aislamiento deciden qué anomalías puede ver una transacción; PostgreSQL usa READ COMMITTED por defecto y ofrece niveles más estrictos, mientras que SQLite serializa a los escritores.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Savepoints y recuperación de errores](../savepoints/README.es.md) · [Siguiente: Bloqueos y concurrencia](../locking-concurrency/README.es.md)
