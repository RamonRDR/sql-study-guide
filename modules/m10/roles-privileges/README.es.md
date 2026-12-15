# Roles y privilegios

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Aplicar menor privilegio con roles, GRANT y REVOKE en PostgreSQL

## Prerrequisitos

[Scripts con psql](../psql-scripting/README.es.md).

## Conceptos

PostgreSQL controla el acceso con roles. Un rol puede iniciar sesión, ser propietario de objetos y tener privilegios, y los roles pueden ser miembros de otros roles, lo que permite roles de grupo: concede los privilegios una vez a un rol como inventory_reader y luego concede ese rol a las personas y aplicaciones que lo necesitan. GRANT concede privilegios como SELECT, INSERT, UPDATE y DELETE sobre tablas, e incluso sobre columnas concretas; REVOKE los retira. SET ROLE cambia la sesión actual a un rol del que eres miembro, una forma práctica de probar privilegios, y RESET ROLE vuelve atrás.

Menor privilegio significa dar a cada rol solo lo que necesita: una herramienta de informes lee, una aplicación escribe en unas pocas tablas y solo las migraciones cambian el esquema. Si una aplicación con privilegios de solo lectura sufre una inyección, el atacante puede leer lo que ese rol puede leer, pero no modificar ni borrar datos. Los privilegios de columna pueden ocultar datos sensibles, como los emails, a los roles que no los necesitan.

Crear roles exige el atributo CREATEROLE o un superusuario. Los roles pertenecen a todo el servidor, no a una base de datos, pero CREATE ROLE es transaccional; por eso el ejemplo de abajo crea el rol dentro de una transacción y lo deshace todo al final. SQLite no tiene roles: el acceso se controla con los permisos del archivo, y una aplicación que solo lee puede abrir el archivo en modo de solo lectura.

## Ejemplos

Un rol de solo lectura con privilegios de columna sobre customers, probado con SET ROLE dentro de una transacción que se deshace. Ejecútalo en psql, que por defecto continúa tras los errores:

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

En SQLite, abre el archivo en modo de solo lectura:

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

## Resultados esperados

Tras SET ROLE, current_user es inventory_reader. El rol cuenta 12 productos y lee el id y el nombre del cliente 1, pero seleccionar email falla con permission denied for table customers, y el UPDATE falla con permission denied for table products. Tras el REVOKE, incluso contar productos falla con permission denied for table products. El ROLLBACK final elimina el rol y todas las concesiones. En SQLite, la conexión de solo lectura cuenta 12 productos y el UPDATE se rechaza con attempt to write a readonly database.

## Errores comunes

Ejecutar aplicaciones como superusuario o como propietario de las tablas. Conceder privilegios a usuarios individuales en lugar de a roles de grupo. Olvidar que un error dentro de una transacción la aborta hasta un ROLLBACK TO SAVEPOINT. Suponer que los privilegios protegen los archivos SQLite, algo que solo puede hacer el sistema operativo.

## Seguridad

Ejecuta el ejemplo de roles solo en un servidor de práctica donde puedas crear roles; mantén el BEGIN y el ROLLBACK para que no quede nada. Nunca debilites los privilegios de un servidor compartido para que un ejemplo funcione.

## Actividad guiada

Amplía el ejemplo con un segundo rol, inventory_writer, que pueda hacer INSERT en stock_movements pero no modificar products. Prueba ambos privilegios con SET ROLE y deshazlo todo al final.

## Resumen

Los roles de grupo con solo los privilegios necesarios limitan el daño de errores y ataques; SQLite depende de los permisos de archivo y de las conexiones de solo lectura.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Scripts con psql](../psql-scripting/README.es.md) · [Siguiente: Configuración de conexión y secretos](../connection-secrets/README.es.md)
