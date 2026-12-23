# Gobernanza del repositorio y CI

[English](0009-repository-governance.md) · [Português](0009-repository-governance.pt-BR.md) · [Español](0009-repository-governance.es.md)

Estado: aceptado en el PR #1 (squash `d3459f1`); solo decisiones, sin afirmación de implementación.

Cada PR: aprobación de alcance, verificación de la base, rama autorizada, implementación/pruebas, PR, logs de Actions, Codex Review en el HEAD exacto, corrección y revalidación de hallazgos, Final Pre-Merge Audit separada, autorización explícita de squash, squash, verificación post-merge de CI/commit/tree/parent/rama/protección de main, cierre. Sin push directo a main, auto-merge, bypass, force push ni hilos de revisión abiertos. Conventional Commits en inglés; autoría noreply del mantenedor; verificar metadatos reales. Señal verde no es autorización. PR de bootstrap antes de los checks obligatorios; el administrador autoriza por separado ruleset activo, checks reales estrictos, historial lineal, conversaciones resueltas, PR obligatorio, solo squash, sin bypass, sin force/eliminación de main, eliminación automática de ramas; readback antes de continuar. Nunca desactivar checks para hacer merge.

Revisión del 2026-12-23, aceptada solo después del squash autorizado: Repository Quality se verifica y es obligatorio en Ubuntu y Windows en cada pull request y en `main`. En macOS se ejecuta cada semana en `main` y manualmente antes de cada release, y no es un check obligatorio. La verificación de PostgreSQL en Ubuntu no cambia. Motivo: en los repositorios de las guías, muchas veces GitHub no tenía un runner de macOS disponible, y algunos jobs se cancelaron antes de empezar. Consecuencia: un error que solo ocurre en macOS puede encontrarse después de un merge. Una release necesita una ejecución manual del commit exacto aprobada en los tres sistemas.

Segunda revisión del 2026-12-23, aceptada solo después del squash autorizado: macOS sale del CI. Repository Quality se ejecuta en Ubuntu y Windows en cada pull request, en `main` y en ejecuciones manuales; no hay ejecución semanal. Esto reemplaza las reglas de macOS de la revisión anterior. Motivo: los jobs de macOS quedaban esperando un runner y retenían las releases. Consecuencia: un error que solo ocurre en macOS puede no encontrarse, y macOS queda sin verificar de ahora en adelante. Una release necesita que el commit exacto pase en Ubuntu y Windows. Los resultados anteriores en macOS quedan como evidencia histórica.

Revisar mediante un ADR revisado; preservar revisiones anteriores.
