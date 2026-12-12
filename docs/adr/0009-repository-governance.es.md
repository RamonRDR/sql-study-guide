# Gobernanza del repositorio y CI

[English](0009-repository-governance.md) · [Português](0009-repository-governance.pt-BR.md) · [Español](0009-repository-governance.es.md)

Estado: propuesto para aceptación en el PR; sin afirmación de implementación.

Cada PR: aprobación de alcance, verificación de la base, rama autorizada, implementación/pruebas, PR, logs de Actions, Codex Review en el HEAD exacto, corrección y revalidación de hallazgos, Final Pre-Merge Audit separada, autorización explícita de squash, squash, verificación post-merge de CI/commit/tree/parent/rama/protección de main, cierre. Sin push directo a main, auto-merge, bypass, force push ni hilos de revisión abiertos. Conventional Commits en inglés; autoría noreply del mantenedor; verificar metadatos reales. Señal verde no es autorización. PR de bootstrap antes de los checks obligatorios; el administrador autoriza por separado ruleset activo, checks reales estrictos, historial lineal, conversaciones resueltas, PR obligatorio, solo squash, sin bypass, sin force/eliminación de main, eliminación automática de ramas; readback antes de continuar. Nunca desactivar checks para hacer merge.

Revisar mediante un ADR revisado; preservar revisiones anteriores.
