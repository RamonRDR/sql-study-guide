# Sprint 12 · Seguridad e integración con aplicaciones

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: ocho lecciones del M10 (24 documentos Markdown) sobre inyección SQL, consultas parametrizadas, el módulo sqlite3 de Python, scripts con psql, roles y privilegios, configuración de conexión y secretos, copia de seguridad y restauración, y datos sensibles y privacidad. El contrato 0.2.0 y el dataset v1.0.0 no cambian; se preservan los IDs, los prerrequisitos, el inventario Extended y las 84 rutas reservadas restantes. Los payloads de inyección se ejecutan solo contra los datos locales de práctica, todo ejemplo Python usa solo la biblioteca estándar, ningún ejemplo contiene credenciales reales y el dataset es ficticio, con dominios de ejemplo reservados. El cierre del Sprint 11 se registra aquí. Sin cambios en release, catálogo de referencia, banco de evaluaciones ni integración.

Secuencia: especificación → casos fijos → contenido → validación y pruebas → CI/Codex → auditoría → squash autorizado → cierre post-merge. No se declara ningún gate antes de su evidencia.

## Alcance de la evidencia

`scripts/m10_smoke.py` ejecuta todas las sentencias SQL, scripts de psql y programas Python publicados en el M10. Los resultados SQL pasan por el ejecutor de casos compartido, cada uno sobre una copia nueva del dataset: 13 casos, 8 en SQLite y 11 en PostgreSQL, incluidas las búsquedas inyectada y escapada, las sentencias preparadas, el enmascaramiento con las funciones de texto de cada motor y una copia seudonimizada con comprobación de fugas. Las 12 comprobaciones Python ejecutan cada programa con el intérprete actual en modo aislado, en una carpeta temporal con un inventory-practice.db nuevo, y comparan la salida exactamente; las variables de configuración y de secretos se eliminan del entorno. VACUUM INTO y la comprobación de integridad se ejecutan sobre archivos desechables. Siete scripts de psql se ejecutan en sesiones propias desde una carpeta temporal, comprobando la salida, los mensajes de error y el estado de salida, incluida la exportación CSV. La sesión de roles crea un rol dentro de una transacción que se deshace; es obligatoria en el contenedor fijado de PostgreSQL 16 y se informa como SKIP donde el rol actual no puede crear roles. pg_dump y pg_restore están documentados, no se ejecutan. Una prueba verifica cada sentencia, script, programa y salida esperada en los tres idiomas. Otros drivers, los permisos de archivo del sistema operativo y los gestores de secretos reales siguen sin verificarse.

## Criterios de aceptación

- [x] AC-12.01 · Cierre del Sprint 11 registrado
- [x] AC-12.02 · Especificación trilingüe y alcance de la evidencia
- [x] AC-12.03 · Exactamente ocho lecciones del M10, 24 archivos localizados
- [x] AC-12.04 · Estructura controlada, objetivos y navegación validados
- [x] AC-12.05 · 122 IDs, rutas y dependencias preservados; 28 entradas planificadas
- [x] AC-12.06 · Inyección, parámetros, enmascaramiento y seudonimización verificados en ambos motores
- [x] AC-12.07 · Programas Python, scripts de psql y copias SQLite ejecutados con salida exacta
- [x] AC-12.08 · Sesión de roles obligatoria en el contenedor PostgreSQL fijado, SKIP explícito en los demás
- [x] AC-12.09 · Todo ejemplo publicado presente en los tres idiomas; ninguna credencial real
- [x] AC-12.10 · Codex Review en el HEAD exacto y auditoría independiente
- [x] AC-12.11 · Squash autorizado y cierre post-merge

Sprint 12 cerrado, 11/11 aceptados. 2026-12-15 · main `dc6a78c0dcab7e64bc2f1e2f784523ca7cf057f8` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/13#issuecomment-7722899910) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49459255825).
