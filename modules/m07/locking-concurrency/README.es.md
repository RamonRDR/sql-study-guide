# Bloqueos y concurrencia

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar la contención de escritura en SQLite y el bloqueo por fila en PostgreSQL

## Prerrequisitos

[Niveles de aislamiento y anomalías](../isolation-levels/README.es.md).

## Conceptos

Los bloqueos impiden que las escrituras concurrentes se corrompan entre sí. SQLite bloquea todo el archivo de la base de datos para escribir: muchas conexiones pueden leer, pero solo una transacción puede escribir a la vez. BEGIN inicia una transacción diferida, que toma el bloqueo de escritura solo en su primer cambio; BEGIN IMMEDIATE lo toma al instante. Un segundo escritor recibe database is locked (SQLITE_BUSY) o espera hasta el busy timeout que fije su conexión. En el modo de journal WAL, los lectores siguen leyendo una instantánea coherente mientras un escritor trabaja, y ven el cambio después del COMMIT.

PostgreSQL bloquea filas individuales. UPDATE, DELETE y SELECT ... FOR UPDATE bloquean las filas que tocan hasta que termina la transacción; otra transacción que quiere cambiar las mismas filas espera, mientras que las lecturas simples nunca esperan, porque cada una ve una instantánea. NOWAIT falla al instante en lugar de esperar, y SKIP LOCKED salta las filas bloqueadas, que es como las colas de trabajos reparten tareas. Cuando dos transacciones se esperan mutuamente, PostgreSQL detecta el interbloqueo y aborta una de ellas.

Los ejemplos de SQLite usan dos conexiones al mismo archivo de base de datos de práctica. Las pruebas de humo los ejecutan con dos conexiones reales; las sentencias de bloqueo de PostgreSQL se verifican en una sola sesión.

## Ejemplos

SQLite, la conexión A toma el bloqueo de escritura:

```sql
BEGIN IMMEDIATE;
```

SQLite, la conexión B intenta escribir y después lee:

```sql
BEGIN IMMEDIATE;
SELECT unit_price_cents FROM products WHERE sku = 'CAB-001';
```

SQLite, la conexión A termina su transacción:

```sql
ROLLBACK;
```

SQLite en modo WAL, la conexión A cambia un precio sin confirmar:

```sql
PRAGMA journal_mode = WAL;
BEGIN;
UPDATE products SET unit_price_cents = 1390 WHERE sku = 'CAB-001';
```

La conexión B lee:

```sql
SELECT unit_price_cents FROM products WHERE sku = 'CAB-001';
```

La conexión A confirma:

```sql
COMMIT;
```

La conexión B lee otra vez:

```sql
SELECT unit_price_cents FROM products WHERE sku = 'CAB-001';
```

Solo en PostgreSQL, bloquea filas para actualizar, salta filas bloqueadas o falla en lugar de esperar:

```sql
BEGIN;
SELECT sku, unit_price_cents FROM products WHERE sku = 'CAB-001' FOR UPDATE;
SELECT order_id FROM orders WHERE status = 'pending' ORDER BY order_id LIMIT 1 FOR UPDATE SKIP LOCKED;
SELECT order_id FROM orders WHERE order_id = 6 FOR UPDATE NOWAIT;
ROLLBACK;
```

## Resultados esperados

El BEGIN IMMEDIATE de la conexión B falla con database is locked, pero su SELECT todavía devuelve 1290. En modo WAL, PRAGMA journal_mode devuelve wal; B lee 1290 mientras el cambio de A no está confirmado y 1390 después de que A confirma. En una sola sesión de PostgreSQL, FOR UPDATE devuelve CAB-001 con 1290, SKIP LOCKED devuelve el pedido pendiente 3 y NOWAIT devuelve el pedido 6; una segunda sesión esperaría, saltaría o fallaría en esas filas.

## Errores comunes

Mantener abierta una transacción de escritura de SQLite mientras se espera una acción del usuario. No fijar un busy timeout en las aplicaciones. Bloquear más filas de las necesarias con FOR UPDATE. Tomar bloqueos en órdenes distintos en transacciones distintas, lo que favorece los interbloqueos.

## Seguridad

Usa un archivo de base de datos desechable para los pasos de SQLite: journal_mode = WAL queda guardado en el archivo y persiste después de cerrar la conexión. Mantén cortas las transacciones que retienen bloqueos y termina toda transacción que inicies.

## Actividad guiada

Con dos conexiones de SQLite a un archivo de práctica, fija un busy timeout de 5000 milisegundos en la conexión B con PRAGMA busy_timeout, repite el conflicto de escritura y confirma A en menos de cinco segundos. Describe lo que percibe B. Después explica cómo SKIP LOCKED permitiría que dos workers de PostgreSQL tomen pedidos pendientes distintos.

## Resumen

SQLite permite un escritor para toda la base de datos, y WAL deja que los lectores continúen; PostgreSQL bloquea filas y ofrece FOR UPDATE, NOWAIT y SKIP LOCKED para controlar la espera.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Niveles de aislamiento y anomalías](../isolation-levels/README.es.md)
