# Instalar y abrir SQLite

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Instalar o localizar SQLite y abrir una base en memoria o un archivo desechable

## Prerrequisitos

[SQLite y PostgreSQL](../sqlite-and-postgresql/README.es.md).

## Conceptos

El shell de línea de comandos sqlite3 te permite escribir SQL y ver los resultados. macOS y muchas distribuciones Linux ya lo incluyen. En Windows, usa las herramientas de línea de comandos precompiladas oficiales del sitio de SQLite o un gestor de paquetes; en Linux, usa el paquete de tu distribución. Los gestores de paquetes pueden pedir permisos de administrador para instalar; practicar SQL nunca los requiere.

Abrir sqlite3 sin nombre de archivo, o con :memory:, crea una base temporal en memoria que desaparece al salir. Indicar un nombre de archivo crea o abre ese archivo. Usa un archivo de práctica dedicado que puedas borrar en cualquier momento.

## Ejemplos

Comprueba la versión y abre una base en memoria:

```sh
sqlite3 --version
sqlite3 :memory:
```

En el prompt de sqlite, ejecuta:

```sql
SELECT sqlite_version();
SELECT 1 + 1 AS two;
SELECT 'hello, SQL' AS greeting;
```

Escribe `.quit` para salir del shell.

## Resultados esperados

La versión es 3.35 o superior. La segunda sentencia devuelve 2 y la tercera devuelve hello, SQL. Si abriste un nombre de archivo en lugar de :memory:, ahora existe un archivo nuevo en la carpeta actual.

## Errores comunes

Escribir sentencias SQL en la terminal del sistema operativo en lugar de en el prompt de sqlite. Olvidar el punto y coma final: el shell espera más entrada y muestra un prompt de continuación. Una versión antigua, inferior a 3.35, sin funciones que se usan después, como RETURNING.

## Seguridad

Usa :memory: o un archivo de práctica como inventory-practice.db en una carpeta dedicada. No abras archivos de base de datos que pertenezcan a otras aplicaciones; podrías dañarlos.

## Actividad guiada

Instala o localiza sqlite3, anota su versión, abre una base en memoria y ejecuta las tres sentencias. Sal y confirma que no quedó nada guardado en disco.

## Resumen

sqlite3 es el shell de SQLite; :memory: da una base desechable y un nombre de archivo da una base de práctica persistente.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: SQLite y PostgreSQL](../sqlite-and-postgresql/README.es.md) · [Siguiente: Configuración opcional de PostgreSQL](../installing-postgresql/README.es.md)
