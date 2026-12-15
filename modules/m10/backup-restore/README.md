# Backup and restore

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Back up and restore SQLite and PostgreSQL databases and verify the result

## Prerequisites

[Scripting with psql](../psql-scripting/README.md).

## Concepts

A backup is only useful if it can be restored, so every backup procedure ends with a restore test: restore into a separate place, check integrity and compare row counts or totals with the source.

Copying an SQLite file while a program writes to it can produce a damaged copy. Two safe methods are available. VACUUM INTO writes a compact, consistent copy to a new file and refuses to overwrite an existing one. The backup method of Python's sqlite3 module, and the shell's .backup command, copy a live database page by page. PRAGMA integrity_check verifies the result and returns ok for a healthy file.

For PostgreSQL, pg_dump exports a database consistently while it is in use; the custom format, -Fc, is compressed and is restored with pg_restore into an empty database. pg_dump copies one database; roles and other server-wide settings need pg_dumpall with the globals-only option. Large systems add continuous archiving for point-in-time recovery. Backups contain all the data, personal data included, so protect and expire them like the database itself.

## Examples

Write a consistent copy of the SQLite practice database:

```sql
-- SQLite
VACUUM INTO 'inventory-backup.db';
```

Open inventory-backup.db and check it:

```sql
-- SQLite
PRAGMA integrity_check;
SELECT COUNT(*) AS products FROM products;
```

The same with Python's backup method, followed by a restore into a third file:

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

A PostgreSQL backup and a restore test in a separate database, from a terminal:

```sh
pg_dump -Fc -d sql_guide_practice -f inventory.dump
createdb sql_guide_restore
pg_restore -d sql_guide_restore inventory.dump
psql -X -d sql_guide_restore -c "SELECT COUNT(*) FROM products"
dropdb sql_guide_restore
```

A comparison query to run on the source and on the restored copy:

```sql
SELECT (SELECT COUNT(*) FROM products) AS products, (SELECT COUNT(*) FROM customers) AS customers, (SELECT COUNT(*) FROM orders) AS orders;
```

## Expected results

VACUUM INTO creates inventory-backup.db; running it again fails with output file already exists. The copy passes the integrity check and has 12 products. The Python programs print matching counts, 12, 5 and 6, then ok; the restored file has 20 stock movements and is also ok. The comparison query returns 12, 5 and 6 on both engines; on PostgreSQL, run it on sql_guide_practice and on sql_guide_restore and compare.

## Common errors

Copying a database file that is in use. Never testing a restore. Restoring into the production database instead of a separate one. Keeping backups in the same place as the database, or unencrypted where others can read them.

## Safety

Restore only into new, disposable databases and files, and drop them afterwards. The guide's checks run the SQLite examples; the PostgreSQL commands are documented and not run by them.

## Guided activity

Make a backup, delete one stock movement from the practice database, restore the backup into a new file, and write a query that finds the movement present in the backup but missing from the practice database.

## Summary

Back up with tools that produce consistent copies, and prove every backup by restoring it and comparing the result.

## Navigation

[Guide](../../../README.md) · [Previous: Connection settings and secrets](../connection-secrets/README.md) · [Next: Sensitive data and privacy](../data-privacy/README.md)
