# Bases de datos y SGBD

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar qué son una base de datos, un SGBD y SQL y cómo se relacionan

## Prerrequisitos

Ninguno. Solo necesitas una computadora en la que puedas leer estas lecciones; la instalación empieza en una lección posterior.

## Conceptos

Una base de datos es una colección organizada y persistente de datos, pensada para almacenarse, consultarse y modificarse de forma confiable. Un sistema gestor de bases de datos (SGBD) es el software que guarda esos datos, aplica sus reglas, controla el acceso simultáneo y responde a las solicitudes. SQL (Structured Query Language) es el lenguaje estándar con el que describes qué datos quieres o cómo deben cambiar; el SGBD decide cómo hacerlo.

Una hoja de cálculo o un archivo de texto también guardan datos, pero un SGBD añade reglas de integridad, transacciones, varios usuarios a la vez y búsquedas eficientes. SQLite y PostgreSQL son dos SGBD; ambos entienden SQL, con diferencias de dialecto que aprenderás a reconocer.

## Ejemplos

La misma sentencia pide un valor al SGBD. Funciona en SQLite y en PostgreSQL:

```sql
SELECT 'hello, SQL' AS greeting;
```

La ejecutarás en las lecciones de instalación. Los ejemplos son didácticos; consulta el [alcance de la evidencia](../../../docs/specs/getting-started/README.es.md) para saber qué se prueba realmente.

## Resultados esperados

El SGBD devuelve un resultado con una columna llamada greeting y una fila que contiene hello, SQL. La forma en que el resultado aparece en pantalla depende del cliente y de su configuración.

## Errores comunes

Llamar SQL al propio SGBD: SQL es el lenguaje, SQLite o PostgreSQL es el sistema. Creer que toda base de datos es un único archivo: SQLite guarda un archivo, mientras que PostgreSQL ejecuta un servidor que administra su propio almacenamiento.

## Seguridad

En esta lección no se modifica ningún dato. En toda la guía practicas solo en bases desechables con datos ficticios, nunca en una base con datos reales o de producción.

## Actividad guiada

Escribe una frase que defina base de datos, otra para SGBD y otra para SQL. Después nombra una aplicación que uses a diario e imagina qué datos debe guardar de forma persistente.

## Resumen

Una base de datos guarda datos, un SGBD los administra y SQL es el lenguaje con el que pides datos o cambios al SGBD.

## Navegación

[Guía](../../../docs/localized/README.es.md) · [Siguiente: Bases de datos relacionales de un vistazo](../relational-overview/README.es.md)
