# Configuración de conexión y secretos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Mantener las credenciales fuera del código y del control de versiones

## Prerrequisitos

[Consultas parametrizadas](../parameterized-queries/README.es.md).

## Conceptos

Una conexión necesita una configuración, como el archivo de la base, el host, el puerto, el nombre de la base y el usuario, y a menudo un secreto, como una contraseña. La configuración cambia entre tu equipo, un servidor de pruebas y producción; los secretos nunca deben escribirse en el código, subirse al control de versiones, imprimirse en logs ni compartirse en chats. Cuando un secreto llega a un repositorio, considéralo comprometido y cámbialo, porque el historial y los forks lo conservan.

El patrón habitual es leer la configuración de variables de entorno y fallar con claridad cuando falta una obligatoria. Archivos como .env, que guardan valores locales, se incluyen en .gitignore, igual que los archivos de base de datos. Los clientes PostgreSQL basados en libpq leen PGHOST, PGPORT, PGDATABASE y PGUSER, y leen las contraseñas de un archivo de contraseñas, ~/.pgpass, que solo debe poder leer su propietario. Los sistemas en producción usan un gestor de secretos en lugar de archivos.

Prefiere métodos de autenticación que eviten contraseñas en archivos cuando sea posible, y guarda las contraseñas en el servidor con hash SCRAM, el valor por defecto desde PostgreSQL 14.

## Ejemplos

Leer la ruta de la base de datos de una variable de entorno, con un valor por defecto para la práctica local:

```python
import os
import sqlite3

database_path = os.environ.get("INVENTORY_DB_PATH", "inventory-practice.db")
connection = sqlite3.connect(database_path)
count = connection.execute("SELECT COUNT(*) FROM products").fetchone()[0]
print(database_path, count)
connection.close()
```

```text
inventory-practice.db 12
```

```sh
INVENTORY_DB_PATH=other-practice.db python3 count_products.py
```

Fallar con claridad cuando falta un secreto obligatorio, sin imprimir ningún valor:

```python
import os

try:
    password = os.environ["INVENTORY_DB_PASSWORD"]
except KeyError:
    raise SystemExit("INVENTORY_DB_PASSWORD is not set")
```

```text
INVENTORY_DB_PASSWORD is not set
```

Líneas para .gitignore:

```text
.env
*.db
.pgpass
```

El formato de cada línea de ~/.pgpass y una sesión que toma la configuración del entorno:

```text
hostname:port:database:username:password
```

```sh
export PGHOST=localhost
export PGDATABASE=sql_guide_practice
chmod 600 ~/.pgpass
psql -X
```

Cómo guarda el servidor las contraseñas:

```sql
-- PostgreSQL
SHOW password_encryption;
```

## Resultados esperados

Sin INVENTORY_DB_PATH, el programa usa inventory-practice.db e imprime inventory-practice.db 12; con la variable definida, abre el archivo que indica. El segundo programa termina con estado 1 y el mensaje INVENTORY_DB_PASSWORD is not set, sin imprimir nunca el valor. SHOW password_encryption devuelve scram-sha-256 en una instalación por defecto de PostgreSQL 16.

## Errores comunes

Escribir contraseñas o cadenas de conexión con contraseña en el código. Subir archivos .env o archivos de base de datos. Imprimir la configuración, secretos incluidos, al depurar. Dar a ~/.pgpass permisos que otros usuarios pueden leer, lo que hace que libpq lo ignore.

## Seguridad

Usa valores inventados en la práctica y nunca pegues credenciales reales en lecciones, issues, chats o commits. Si se filtra un secreto, cámbialo primero y limpia después.

## Actividad guiada

Cambia el primer programa para que también lea una configuración obligatoria INVENTORY_DB_TIMEOUT, la convierta en número y la pase a sqlite3.connect como timeout, fallando con un mensaje claro cuando falte o no sea un número.

## Resumen

Mantén la configuración en el entorno, los secretos fuera del código y de los repositorios, y falla con claridad cuando falte algo obligatorio.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Roles y privilegios](../roles-privileges/README.es.md) · [Siguiente: Copia de seguridad y restauración](../backup-restore/README.es.md)
