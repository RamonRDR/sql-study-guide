# Configuración opcional de PostgreSQL

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Instalar PostgreSQL localmente, conectarse con psql y usar una base desechable sin credenciales reales

## Prerrequisitos

[SQLite y PostgreSQL](../sqlite-and-postgresql/README.es.md). Esta lección es opcional: la ruta principal usa SQLite.

## Conceptos

PostgreSQL se ejecuta como un servidor local. Instálalo con el instalador oficial para Windows o macOS, o con los paquetes de tu distribución Linux; los instaladores pueden requerir permisos de administrador. psql es el cliente de línea de comandos que se conecta al servidor.

Cada conexión usa un rol (un usuario de la base). Crea una base separada y desechable para practicar, de modo que puedas eliminarla sin afectar nada más. Nunca uses contraseñas reales ni credenciales de producción para practicar; prefiere la autenticación local que configura tu instalación.

## Ejemplos

Comprueba el cliente, crea una base de práctica, conéctate y elimínala cuando termines:

```sh
psql --version
createdb sql_guide_practice
psql -d sql_guide_practice
```

Dentro de psql:

```sql
SHOW server_version;
SELECT 'hello, SQL' AS greeting;
```

Escribe `\q` para salir de psql y después ejecuta `dropdb sql_guide_practice` para borrar la base de práctica.

## Resultados esperados

psql informa la versión 16 o superior, la versión del servidor es 16 o superior y la consulta de saludo devuelve hello, SQL. Después de dropdb, la base de práctica ya no existe.

## Errores comunes

Conexión rechazada: el servidor no está en ejecución. El rol no existe: tu usuario del sistema operativo no tiene un rol correspondiente; crea uno o conéctate con el rol que creó el instalador. Ejecutar SQL en la terminal del sistema operativo en lugar de dentro de psql.

## Seguridad

Trabaja solo en sql_guide_practice o en otra base creada para practicar. Nunca guardes contraseñas en lecciones, scripts o repositorios, y no versiones archivos de contraseñas.

## Actividad guiada

Instala PostgreSQL, crea sql_guide_practice, conéctate con psql y ejecuta las dos sentencias. Después elimina la base y confirma que la conexión a ella falla.

## Resumen

PostgreSQL es un servidor local al que accedes con psql; practica en una base desechable que puedas eliminar en cualquier momento.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Instalar y abrir SQLite](../installing-sqlite/README.es.md) · [Siguiente: Clientes y herramientas SQL](../sql-clients/README.es.md)
