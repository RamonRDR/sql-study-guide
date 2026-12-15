# Roles and privileges

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Apply least privilege with roles, GRANT and REVOKE in PostgreSQL

## Prerequisites

[Scripting with psql](../psql-scripting/README.md).

## Concepts

PostgreSQL controls access with roles. A role can log in, own objects and hold privileges, and roles can be members of other roles, which makes group roles possible: grant privileges once to a role such as inventory_reader, then grant that role to the people and applications that need it. GRANT gives privileges such as SELECT, INSERT, UPDATE and DELETE on tables, and even on individual columns; REVOKE takes them away. SET ROLE switches the current session to a role you are a member of, which is a convenient way to test privileges, and RESET ROLE switches back.

Least privilege means giving each role only what it needs: a reporting tool reads, an application writes to a few tables, and only migrations change the schema. If an application with read-only privileges is injected, the attacker can read what that role may read, but not change or delete data. Column privileges can hide sensitive data, such as emails, from roles that do not need it.

Creating roles requires the CREATEROLE attribute or a superuser. Roles belong to the whole server, not to one database, but CREATE ROLE is transactional, so the example below creates the role inside a transaction and rolls everything back. SQLite has no roles: access is controlled by file permissions, and an application that only reads can open the file in read-only mode.

## Examples

A read-only role with column privileges on customers, tested with SET ROLE inside a transaction that is rolled back. Run it in psql, which continues after errors by default:

```sql
-- PostgreSQL
BEGIN;
CREATE ROLE inventory_reader NOLOGIN;
GRANT SELECT ON products TO inventory_reader;
GRANT SELECT (customer_id, name) ON customers TO inventory_reader;
GRANT inventory_reader TO CURRENT_USER;
SET ROLE inventory_reader;
SELECT current_user;
SELECT COUNT(*) AS products FROM products;
SELECT customer_id, name FROM customers WHERE customer_id = 1;
SAVEPOINT before_denied;
SELECT email FROM customers WHERE customer_id = 1;
ROLLBACK TO SAVEPOINT before_denied;
UPDATE products SET unit_price_cents = 0 WHERE sku = 'CAB-001';
ROLLBACK TO SAVEPOINT before_denied;
RESET ROLE;
REVOKE SELECT ON products FROM inventory_reader;
SET ROLE inventory_reader;
SELECT COUNT(*) AS products FROM products;
ROLLBACK TO SAVEPOINT before_denied;
RESET ROLE;
ROLLBACK;
```

In SQLite, open the file read-only:

```python
import sqlite3

connection = sqlite3.connect("file:inventory-practice.db?mode=ro", uri=True)
print(connection.execute("SELECT COUNT(*) FROM products").fetchone()[0])
try:
    connection.execute("UPDATE products SET unit_price_cents = 0 WHERE sku = 'CAB-001'")
except sqlite3.OperationalError as error:
    print("refused:", error)
connection.close()
```

```text
12
refused: attempt to write a readonly database
```

## Expected results

After SET ROLE, current_user is inventory_reader. The role counts 12 products and reads customer 1's id and name, but selecting email fails with permission denied for table customers, and the UPDATE fails with permission denied for table products. After REVOKE, even counting products fails with permission denied for table products. The final ROLLBACK removes the role and every grant. In SQLite, the read-only connection counts 12 products and the UPDATE is refused with attempt to write a readonly database.

## Common errors

Running applications as a superuser or as the owner of the tables. Granting privileges to individual users instead of group roles. Forgetting that an error inside a transaction aborts it until ROLLBACK TO SAVEPOINT. Assuming privileges protect SQLite files, which only the operating system can do.

## Safety

Run the role example only on a practice server where you may create roles; keep the BEGIN and ROLLBACK so that nothing remains. Never weaken privileges on a shared server to make an example work.

## Guided activity

Extend the example with a second role, inventory_writer, that may INSERT into stock_movements but not change products. Test both privileges with SET ROLE and roll everything back.

## Summary

Group roles with only the privileges they need limit the damage of mistakes and attacks; SQLite relies on file permissions and read-only connections instead.

## Navigation

[Guide](../../../README.md) · [Previous: Scripting with psql](../psql-scripting/README.md) · [Next: Connection settings and secrets](../connection-secrets/README.md)
