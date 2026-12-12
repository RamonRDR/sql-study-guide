# SQLite y PostgreSQL

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar SQLite y PostgreSQL por arquitectura, casos de uso y límites

## Prerrequisitos

[Bases de datos relacionales de un vistazo](../relational-overview/README.es.md).

## Conceptos

SQLite es un SGBD embebido: una biblioteca que lee y escribe un único archivo de base de datos directamente desde tu aplicación, sin proceso servidor. Sirve para herramientas locales, pruebas, apps móviles y de escritorio, y para aprender. Permite un escritor a la vez y tiene tipado flexible.

PostgreSQL es un SGBD cliente-servidor: un proceso servidor administra los datos y muchos clientes se conectan a él. Sirve para aplicaciones con muchos usuarios y ofrece tipos estrictos, roles y permisos, y muchas funciones avanzadas. Esta guía usa SQLite 3.35 o superior como motor principal y PostgreSQL 16 o superior como secundario, y marca dónde difiere su comportamiento.

## Ejemplos

Cada motor informa su versión con una sentencia distinta:

```sql
-- SQLite
SELECT sqlite_version();
-- PostgreSQL
SHOW server_version;
```

A veces es necesario escribir SQL específico de un motor; las lecciones lo indican de forma explícita.

## Resultados esperados

SQLite devuelve una versión como 3.45.1; PostgreSQL, una como 16.4. Los números exactos dependen de lo que instales.

## Errores comunes

Esperar que todas las sentencias se comporten igual en ambos motores: las funciones, los tipos y parte de la sintaxis cambian. Creer que SQLite es solo un juguete: se usa mucho en producción para cargas embebidas.

## Seguridad

Elegir un motor todavía no exige instalar nada. Puedes completar toda la ruta principal solo con SQLite.

## Actividad guiada

Para tres escenarios (una app de notas en el móvil, una tienda en línea con muchos usuarios simultáneos, una batería de pruebas), elige SQLite o PostgreSQL y justifica cada elección en una frase.

## Resumen

SQLite es un motor embebido de un solo archivo; PostgreSQL es un motor cliente-servidor. Ambos hablan SQL, con diferencias que esta guía hace explícitas.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Anterior: Bases de datos relacionales de un vistazo](../relational-overview/README.es.md) · [Siguiente: Instalar y abrir SQLite](../installing-sqlite/README.es.md)
