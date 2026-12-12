# Clientes y herramientas SQL

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar el shell sqlite3, psql y un cliente gráfico, distinguiendo cliente de servidor

## Prerrequisitos

[Instalar y abrir SQLite](../installing-sqlite/README.es.md).

## Conceptos

Un cliente envía SQL y muestra los resultados; el motor lo ejecuta. En SQLite, el shell sqlite3 incorpora el motor y abre el archivo directamente. En PostgreSQL, psql es un programa separado que se conecta al servidor, así que el mismo servidor atiende a muchos clientes a la vez.

Ambos shells entienden dos tipos de entrada: sentencias SQL, que terminan en punto y coma y las ejecuta el motor, y comandos del cliente, que controlan el propio shell. Los de sqlite3 empiezan con punto, como `.tables`; los de psql empiezan con barra invertida, como `\dt`. Los clientes gráficos, como DB Browser for SQLite o pgAdmin, muestran los mismos datos en ventanas; son opcionales.

## Ejemplos

Comandos del cliente en sqlite3:

```text
.tables
.schema products
.headers on
.mode column
```

Comandos del cliente en psql:

```text
\dt
\d products
\q
```

Son comandos del cliente, no SQL, por lo que no funcionan en otras herramientas.

## Resultados esperados

Después de cargar el dataset en la próxima lección, `.tables` y `\dt` listan las ocho tablas de inventario, y `.schema products` o `\d products` describen la tabla products. Antes de la carga, la lista está vacía.

## Errores comunes

Terminar un comando del cliente con punto y coma, o enviarlo desde un cliente gráfico que solo acepta SQL. Confundir cliente y servidor: cerrar psql no detiene el servidor PostgreSQL.

## Seguridad

Los clientes gráficos permiten editar datos con un clic. Abre con ellos solo bases de práctica y prefiere leer antes que editar hasta las lecciones de modificación.

## Actividad guiada

Abre una sesión sqlite3 en memoria, ejecuta `.help` y encuentra los comandos que cambian el modo de salida. Si instalaste PostgreSQL, ejecuta `\?` en psql y compara ambas listas.

## Resumen

El cliente envía SQL y muestra resultados; el motor lo ejecuta. Los comandos con punto o barra invertida controlan los shells, no los datos.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Configuración opcional de PostgreSQL](../installing-postgresql/README.es.md) · [Siguiente: El dataset de práctica de inventario](../inventory-dataset/README.es.md)
