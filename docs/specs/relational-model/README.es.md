# Sprint 03 · Modelo relacional y tipos de datos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: ocho lecciones del M01 (24 documentos Markdown) sobre el modelo relacional, claves, relaciones, tipos de datos, afinidad y tablas STRICT en SQLite, tipos de PostgreSQL, NULL e identificadores. El contrato 0.2.0 y el dataset v1.0.0 no cambian; se preservan los IDs, los prerrequisitos, el inventario Extended y las 318 rutas reservadas restantes. El inglés es canónico; PT-BR y ES comparten objetivos, secuencia y ejemplos. Las sentencias específicas de un motor se indican en la lección. Sin cambios en release, catálogo de referencia, banco de evaluaciones ni integración.

Secuencia: especificación → casos fijos → contenido → validación y pruebas → CI/Codex → auditoría → squash autorizado → cierre post-merge. No se declara ningún gate antes de su evidencia.

## Alcance de la evidencia

`scripts/m01_smoke.py` ejecuta todas las sentencias SQL publicadas en el M01, mediante el ejecutor de casos compartido `scripts/sql_cases.py`, cada una sobre una copia nueva del dataset. Compara valores exactos y, para las sentencias que deben fallar, el mensaje de error: clave primaria duplicada, clave foránea huérfana, rechazo por tabla STRICT en SQLite y por tipo en PostgreSQL, e identificadores entre comillas. SQLite se ejecuta en memoria en Ubuntu, Windows y macOS; PostgreSQL se ejecuta en Ubuntu contra el contenedor 16.x fijado y el servidor preinstalado, dentro de savepoints o de transacciones abortadas en el schema temporal de la sesión. Una prueba verifica que cada sentencia aparezca literalmente en los tres idiomas. Las tablas STRICT requieren SQLite 3.37 o superior, por encima del mínimo 3.35 de la guía; la lección lo indica. El formato de presentación de los clientes, los metacomandos de psql y las versiones de SQLite inferiores a las de los runners siguen sin verificar.

## Criterios de aceptación

- [ ] AC-03.01 · Cierre del Sprint 02 y confirmación de la configuración de Actions registrados
- [ ] AC-03.02 · Especificación trilingüe y alcance de la evidencia
- [ ] AC-03.03 · Exactamente ocho lecciones del M01, 24 archivos localizados
- [ ] AC-03.04 · Estructura controlada, objetivos y navegación validados
- [ ] AC-03.05 · 122 IDs, rutas y dependencias preservados; 106 entradas planificadas
- [ ] AC-03.06 · Claves e integridad referencial demostradas con fallos esperados
- [ ] AC-03.07 · Diferencias de tipos entre SQLite y PostgreSQL explícitas
- [ ] AC-03.08 · Ejemplos de NULL y lógica de tres valores verificados en ambos motores
- [ ] AC-03.09 · Toda sentencia publicada verificada y presente en los tres idiomas
- [ ] AC-03.10 · Tres runners y job PostgreSQL aprobados con logs reales
- [ ] AC-03.11 · Codex Review en el HEAD exacto y auditoría independiente
- [ ] AC-03.12 · Squash autorizado y cierre post-merge
