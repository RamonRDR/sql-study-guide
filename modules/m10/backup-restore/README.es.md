# Copia de seguridad y restauración

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Respaldar y restaurar bases SQLite y PostgreSQL y verificar el resultado

## Prerrequisitos

[Scripts con psql](../psql-scripting/README.es.md).

## Conceptos

Una copia de seguridad solo sirve si puede restaurarse; por eso todo procedimiento de copia termina con una prueba de restauración: restaura en un lugar aparte, comprueba la integridad y compara recuentos de filas o totales con el origen.

Copiar un archivo SQLite mientras un programa escribe en él puede producir una copia dañada. Hay dos métodos seguros. VACUUM INTO escribe una copia compacta y coherente en un archivo nuevo y se niega a sobrescribir uno existente. El método backup del módulo sqlite3 de Python, y el comando .backup del shell, copian una base en uso página a página. PRAGMA integrity_check verifica el resultado y devuelve ok para un archivo sano.

En PostgreSQL, pg_dump exporta una base de datos de forma coherente mientras está en uso; el formato custom, -Fc, está comprimido y se restaura con pg_restore en una base vacía. pg_dump copia una base de datos; los roles y otros ajustes de todo el servidor necesitan pg_dumpall con la opción globals-only. Los sistemas grandes añaden archivado continuo para la recuperación a un punto en el tiempo. Las copias contienen todos los datos, también los personales; protégelas y caducalas como la propia base.

## Ejemplos

Escribir una copia coherente de la base de práctica SQLite:

```sql
-- SQLite
VACUUM INTO 'inventory-backup.db';
```

Abre inventory-backup.db y compruébala:

```sql
-- SQLite
PRAGMA integrity_check;
SELECT COUNT(*) AS products FROM products;
```

Lo mismo con el método backup de Python, seguido de una restauración en un tercer archivo:

```python
import sqlite3

source = sqlite3.connect("inventory-practice.db")
target = sqlite3.connect("inventory-backup.db")
source.backup(target)
for table in ("products", "customers", "orders"):
    query = "SELECT COUNT(*) FROM " + table
    print(table, source.execute(query).fetchone()[0], target.execute(query).fetchone()[0])
print(target.execute("PRAGMA integrity_check").fetchone()[0])
source.close()
target.close()
```

```python
import sqlite3

backup = sqlite3.connect("inventory-backup.db")
restored = sqlite3.connect("inventory-restored.db")
backup.backup(restored)
print(restored.execute("SELECT COUNT(*) FROM stock_movements").fetchone()[0])
print(restored.execute("PRAGMA integrity_check").fetchone()[0])
backup.close()
restored.close()
```

```text
products 12 12
customers 5 5
orders 6 6
ok
20
ok
```

Una copia de PostgreSQL y una prueba de restauración en una base aparte, desde una terminal:

```sh
pg_dump -Fc -d sql_guide_practice -f inventory.dump
createdb sql_guide_restore
pg_restore -d sql_guide_restore inventory.dump
psql -X -d sql_guide_restore -c "SELECT COUNT(*) FROM products"
dropdb sql_guide_restore
```

Una consulta de comparación para ejecutar en el origen y en la copia restaurada:

```sql
SELECT (SELECT COUNT(*) FROM products) AS products, (SELECT COUNT(*) FROM customers) AS customers, (SELECT COUNT(*) FROM orders) AS orders;
```

## Resultados esperados

VACUUM INTO crea inventory-backup.db; ejecutarlo de nuevo falla con output file already exists. La copia supera la comprobación de integridad y tiene 12 productos. Los programas Python imprimen recuentos iguales, 12, 5 y 6, y después ok; el archivo restaurado tiene 20 movimientos de stock y también está ok. La consulta de comparación devuelve 12, 5 y 6 en ambos motores; en PostgreSQL, ejecútala en sql_guide_practice y en sql_guide_restore y compara.

## Errores comunes

Copiar un archivo de base de datos en uso. No probar nunca una restauración. Restaurar en la base de producción en lugar de en una aparte. Guardar las copias en el mismo lugar que la base, o sin cifrar donde otros pueden leerlas.

## Seguridad

Restaura solo en bases y archivos nuevos y desechables, y bórralos después. Las comprobaciones de la guía ejecutan los ejemplos de SQLite; los comandos de PostgreSQL están documentados y no los ejecutan.

## Actividad guiada

Haz una copia, borra un movimiento de stock de la base de práctica, restaura la copia en un archivo nuevo y escribe una consulta que encuentre el movimiento presente en la copia y ausente en la base de práctica.

## Resumen

Haz copias con herramientas que producen copias coherentes y demuestra cada copia restaurándola y comparando el resultado.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Configuración de conexión y secretos](../connection-secrets/README.es.md) · [Siguiente: Datos sensibles y privacidad](../data-privacy/README.es.md)
