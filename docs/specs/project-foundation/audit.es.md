# Auditoría

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

Base verificada el 2026-12-12: pública, MIT, commit raíz de main con autoría noreply del mantenedor y verificado por GitHub, solo README y LICENSE, 20 topics planificados, descripción y sitio web definidos, cero PRs/ejecuciones/releases/tags/rulesets antes del bootstrap. Readback de la configuración de merge: solo squash, auto-merge desactivado, eliminación automática de ramas activada, sugerencia de actualización de rama activada, wiki y discussions desactivados. La configuración de permisos de Actions no es legible por la ruta de API de esta sesión; confirmación del mantenedor pendiente. Gobernanza inicial sin protección, como se esperaba. Los topics se reconciliarán antes de la publicación. Discovery del Sprint 00 aprobado el 2026-12-12 con perfil Extended; alcance de los sprints 00–22 aprobado en bloque, squash autorizado por PR. Este documento no autoriza administración, merge, release, activación de consumidor ni cambios en otros repositorios. Resultados de CI, revisión, auditoría pre-merge y evidencias post-merge siguen pendientes; sin afirmación de escaneo exhaustivo de secretos ni de compatibilidad de motores.

- Base: `5bd6d9d71bbbba753b3e3973adc1185cdc07e061`
- Tree: `23799d59d93dc657cf15d1a8ad530c59a3749d66`
- Repository: `RamonRDR/sql-study-guide`
- Profile: Extended

El bootstrap usa la biblioteca estándar de Python solo para mantenedores. Las sentencias de smoke en CI son fijas y se ejecutan en bases desechables: SQLite en memoria en Ubuntu, Windows y macOS; PostgreSQL dentro de una transacción revertida con tabla temporal solo en Ubuntu. PostgreSQL en Windows y macOS, otras versiones de los motores y los entornos de los estudiantes no están certificados.
