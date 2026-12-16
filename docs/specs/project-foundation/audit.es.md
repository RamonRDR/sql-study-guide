# Auditoría

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

Base verificada el 2026-12-12: pública, MIT, commit raíz de main con autoría noreply del mantenedor y verificado por GitHub, solo README y LICENSE, 20 topics planificados, descripción y sitio web definidos, cero PRs/ejecuciones/releases/tags/rulesets antes del bootstrap. Readback de la configuración de merge: solo squash, auto-merge desactivado, eliminación automática de ramas activada, sugerencia de actualización de rama activada, wiki y discussions desactivados. La configuración de permisos de Actions no es legible por la ruta de API de esta sesión; confirmación del mantenedor pendiente. Gobernanza inicial sin protección, como se esperaba. Los topics se reconciliarán antes de la publicación. Discovery del Sprint 00 aprobado el 2026-12-12 con perfil Extended; alcance de los sprints 00–22 aprobado en bloque, squash autorizado por PR. Este documento no autoriza administración, merge, release, activación de consumidor ni cambios en otros repositorios. Resultados de CI, revisión, auditoría pre-merge y evidencias post-merge siguen pendientes; sin afirmación de escaneo exhaustivo de secretos ni de compatibilidad de motores.

- Base: `5bd6d9d71bbbba753b3e3973adc1185cdc07e061`
- Tree: `23799d59d93dc657cf15d1a8ad530c59a3749d66`
- Repository: `RamonRDR/sql-study-guide`
- Profile: Extended

El bootstrap usa la biblioteca estándar de Python solo para mantenedores. Las sentencias de smoke en CI son fijas y se ejecutan en bases desechables: SQLite en memoria en Ubuntu, Windows y macOS; PostgreSQL dentro de una transacción revertida con tabla temporal solo en Ubuntu. PostgreSQL en Windows y macOS, otras versiones de los motores y los entornos de los estudiantes no están certificados.

## Cierre de 01B

PR #1 integrado por squash autorizado: main `d3459f1cc7ae2e2d2f43b85e461c7a043e867dc2`, tree `c50bf908add6d3d490bebd4b013085500da68dd5`, parent `5bd6d9d`, autoría noreply del mantenedor, firma verificada. Codex Review sin hallazgos en el HEAD final exacto; CI-01B.01 (aserción de ruta en Windows) corregido y cerrado antes del merge. CI post-merge con 4/4 jobs aprobados. [Auditoría final pre-merge](https://github.com/RamonRDR/sql-study-guide/pull/1#issuecomment-7641759744) · [Cierre](https://github.com/RamonRDR/sql-study-guide/pull/1#issuecomment-7641839065) · [CI post-merge](https://github.com/RamonRDR/sql-study-guide/actions/runs/48916240695).

OBS-01B.01: el PostgreSQL preinstalado en el runner Ubuntu es 18.7, por lo que 01B no demostró el mínimo 16. Resolución propuesta en 01D: contenedor de servicio `postgres:16.16` fijado por digest, con verificación exacta de la versión major, manteniendo el servidor preinstalado como dato adicional. Cerrado: el CI del PR #2 registró `server_version_num=160016 (expected major 16)` en el contenedor fijado.

## Readback del ruleset (01C)

Ruleset `main protection` (id 29338509), leído el 2026-12-12: activo, objetivo rama por defecto, lista de bypass vacía; bloquea eliminación y actualizaciones non-fast-forward; exige historial lineal y pull requests (0 aprobaciones, resolución de conversaciones, solo squash); checks obligatorios estrictos `Repository Quality (ubuntu-latest)`, `Repository Quality (windows-latest)`, `Repository Quality (macos-latest)` y `PostgreSQL Smoke (ubuntu-latest)` de GitHub Actions. La configuración de permisos de Actions sigue sin poder leerse por la ruta de API de esta sesión; confirmación del mantenedor pendiente.

## Cierre de 01D

PR #2 integrado por squash autorizado: main `820134ecc2272993a36a13c54e76065f7b77dfeb`, tree `ecb9e621334c1af78e258c965507f67c51ca02be` (idéntica al HEAD auditado `32e0792`), parent `d3459f1`, firma verificada. Codex Review sin hallazgos en el HEAD exacto; ningún hallazgo abierto. CI post-merge 4/4 aprobado. [Auditoría final pre-merge](https://github.com/RamonRDR/sql-study-guide/pull/2#issuecomment-7642332097) · [Cierre](https://github.com/RamonRDR/sql-study-guide/pull/2#issuecomment-7642349682) · [CI post-merge](https://github.com/RamonRDR/sql-study-guide/actions/runs/48919185631).

## Confirmación de la configuración de Actions

Capturas de pantalla del mantenedor, 2026-12-12: permisos de workflow en lectura de contenido y paquetes del repositorio; GitHub Actions no puede crear ni aprobar pull requests; las actions deben estar fijadas por el SHA completo del commit (activado tras la revisión; la [nueva ejecución del CI de main](https://github.com/RamonRDR/sql-study-guide/actions/runs/48920653759) pasó 4/4 con la regla activa). Los workflows de pull requests desde forks requieren aprobación para quienes contribuyen por primera vez. La confirmación pendiente anterior queda cerrada.

## Cierre del Sprint 02

Sprint 02 cerrado, 13/13 aceptados. 2026-12-12 · main `07494f7ece75eca1f5b977294f9d609eae897fbb` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/3#issuecomment-7642603523) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/48920653759). Squash del HEAD auditado `b7d04ed`; tree `9858d10cc6f03eab2b4cc036204d509d926f048b`, parent `820134e`, firma verificada; Codex Review sin hallazgos. [Auditoría final pre-merge](https://github.com/RamonRDR/sql-study-guide/pull/3#issuecomment-7642568651).

## Cierre del Sprint 03

Sprint 03 cerrado, 12/12 aceptados. 2026-12-12 · main `9046da590d974b096e08003ec998842742449cfe` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/4#issuecomment-7643516019) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/48925752483). Squash del HEAD auditado `9224761`; tree `a693a9ce5899d2e420f5f8dedec518b248ed06ce`, parent `07494f7`, firma verificada; Codex Review sin hallazgos. [Auditoría final pre-merge](https://github.com/RamonRDR/sql-study-guide/pull/4#issuecomment-7643492437).

## Cierre del Sprint 04

Sprint 04 cerrado, 11/11 aceptados. 2026-12-12 · main `1ee039f48b013bc989117585d2083bebee88820b` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/5#issuecomment-7644032623) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/48928652303). Squash del HEAD auditado `afda9bc`; tree `328049b189b7c7ea8860f2c7e2b2b25f142f04ad`, parent `9046da5`, firma verificada; dos hallazgos P2 de Codex (fórmula de OFFSET con páginas desde uno, comparación con lower solo para ASCII) corregidos y resueltos antes de la revisión final sin hallazgos. [Auditoría final pre-merge](https://github.com/RamonRDR/sql-study-guide/pull/5#issuecomment-7643960254).

## Cierre del Sprint 05

Sprint 05 cerrado, 11/11 aceptados. 2026-12-12 · main `27f802b53ee5ed5be210033eb7c4340c8db34d4a` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/6#issuecomment-7644302114) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/48930209471). Squash del HEAD auditado `a207db4`; tree `99e9af29675887bafd3c5cbe7ce1ed5bfd97d2aa`, parent `1ee039f`, firma verificada; un hallazgo P2 de Codex (preparación de la tabla temporal no reejecutable después del M02 en la misma conexión) corregido y resuelto antes de la revisión final sin hallazgos. [Auditoría final pre-merge](https://github.com/RamonRDR/sql-study-guide/pull/6#issuecomment-7644276536).

## Cierre del Sprint 06

Sprint 06 cerrado, 11/11 aceptados. 2026-12-13 · main `ca1d3ac728ce85738b603cc7df89b55e891c447b` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/7#issuecomment-7677447308) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49143911401). Squash del HEAD auditado `5336c71`; tree `50ecc010891f98bd447af0d208292ba22a0bf9cb`, parent `27f802b`, firma verificada; dos hallazgos P2 de Codex (la comprobación de conteo del left join y los pedidos cancelados en los ingresos por categoría) corregidos y resueltos antes de la revisión final sin hallazgos. [Auditoría final pre-merge](https://github.com/RamonRDR/sql-study-guide/pull/7#issuecomment-7644603855).

## Cierre del Sprint 07

Sprint 07 cerrado, 11/11 aceptados. 2026-12-14 · main `27e5d773e3e9eba9633c0fc4e8b462e4fbc53794` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/8#issuecomment-7717807558) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49420864972). Squash del HEAD auditado `af30d99`; tree `386d77fe91b16e1c4f32e6002d7646168b625dfc`, parent `ca1d3ac`, firma verificada; ningún hallazgo de Codex en el HEAD apilado ni en el HEAD actualizado. [Auditoría final pre-merge](https://github.com/RamonRDR/sql-study-guide/pull/8#issuecomment-7677640386).

## Cierre del Sprint 08

Sprint 08 cerrado, 11/11 aceptados. 2026-12-14 · main `a265c00746c122c7802932546d85e1360c0f0304` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/9#issuecomment-7717920297) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49423300608). Squash del HEAD auditado `b311e84`; tree `786aea64c6d46356ceb8b33b72235890363b935d`, parent `27e5d77`, firma verificada; dos hallazgos P2 de Codex (la vista rota de SQLite que se filtraba a lecciones posteriores y el rollback explícito tras un paso de migración fallido) corregidos y resueltos antes de la revisión final sin hallazgos. [Auditoría final pre-merge](https://github.com/RamonRDR/sql-study-guide/pull/9#issuecomment-7717853907).

## Cierre del Sprint 09

Sprint 09 cerrado, 11/11 aceptados. 2026-12-14 · main `e74be7edc28286c5e889cdb4862fc94b48144901` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/10#issuecomment-7718084019) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49424500359). Squash del HEAD auditado `811887c`; tree `cafcb5641945a6ccf2c6e431eafe4f93507292e3`, parent `a265c00`, firma verificada; un hallazgo P2 de Codex (el ejemplo de savepoint inexistente se ejecutaba fuera de una transacción) corregido y resuelto antes de la revisión final sin hallazgos. [Auditoría final pre-merge](https://github.com/RamonRDR/sql-study-guide/pull/10#issuecomment-7718050042).

## Cierre del Sprint 10

Sprint 10 cerrado, 11/11 aceptados. 2026-12-15 · main `064745fca179f835933e2260aeb4f7134084bb38` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/11#issuecomment-7718870287) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49429489305). Squash del HEAD auditado `db97705`; tree `3b1adbf55cb88b7b54026b5485554b0efcf3ff54`, parent `e74be7e`, firma verificada; tres hallazgos P2 de Codex (la descomposición en BCNF incompleta, la división de la 2FN incompleta y la conciliación que ocultaba grupos ausentes) corregidos y resueltos antes de la revisión final sin hallazgos. [Auditoría final pre-merge](https://github.com/RamonRDR/sql-study-guide/pull/11#issuecomment-7718243434).

## Cierre del Sprint 11

Sprint 11 cerrado, 11/11 aceptados. 2026-12-15 · main `05cc49e1489f3a7fb66c6eeac0744463eb55a6a3` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/12#issuecomment-7719933825) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49438178902). Squash del HEAD auditado `95859d3`; tree `7f4d4d34bbdb2c4dcd57db498580692a8a3ed94d`, parent `064745f`, firma verificada; la revisión de Codex terminó sin hallazgos después de dos intentos que no se completaron. [Auditoría final pre-merge](https://github.com/RamonRDR/sql-study-guide/pull/12#issuecomment-7719147018).

## Cierre del Sprint 12

Sprint 12 cerrado, 11/11 aceptados. 2026-12-15 · main `dc6a78c0dcab7e64bc2f1e2f784523ca7cf057f8` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/13#issuecomment-7722899910) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49459255825). Squash del HEAD auditado `ab53a3a`; tree `94d8588b34c146cabdae2fe79e214645476d88b5`, parent `05cc49e`, firma verificada; ningún hallazgo de Codex en el trabajo del M10; un P1 que citaba un commit inexistente en el repositorio se respondió con evidencias y se resolvió antes de la revisión final sin hallazgos. [Auditoría final pre-merge](https://github.com/RamonRDR/sql-study-guide/pull/13#issuecomment-7720133735).

## Cierre del Sprint 13

Sprint 13 cerrado, 11/11 aceptados. 2026-12-15 · main `0dffddb83579a6ba0b04f922dedf7d47773fee31` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/14#issuecomment-7723121576) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49460809656). Squash del HEAD auditado `e178e58`; tree `665cf5da0423cadc1d40119110bbeedf327e44f5`, parent `dc6a78c`, firma verificada; dos hallazgos P2 de Codex (protección contra correo vacío, limpieza antes de recargar) se corrigieron, respondieron y resolvieron, y las revisiones finales terminaron sin hallazgos; [Auditoría final pre-merge](https://github.com/RamonRDR/sql-study-guide/pull/14#issuecomment-7723076570).

## Cierre del Sprint 14

Sprint 14 cerrado, 11/11 aceptados. 2026-12-15 · main `3a68c3aaf03aead5812203bd43449e4abc3e372d` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/15#issuecomment-7723727120) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49464624681). Squash del HEAD auditado `180c927`; tree `4e81db6483eca4bd987444e96479d2e72a679384`, parent `0dffddb`, firma verificada; un hallazgo P2 de Codex (outer joins en SQLite antes de la 3.39) se corrigió, respondió y resolvió, y la revisión final terminó sin hallazgos; [Auditoría final pre-merge](https://github.com/RamonRDR/sql-study-guide/pull/15#issuecomment-7723686139).

## Cierre del Sprint 15

Sprint 15 cerrado, 11/11 aceptados. 2026-12-15 · main `560bb6bf46ac1c56fda0823edfaa98680c955bfe` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/16#issuecomment-7735055364) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49539881355). Squash del HEAD auditado `91bdb9f`; tree `414afc23295dac4a63b520367dbbafcf29a28465`, parent `3a68c3a`, firma verificada; un hallazgo P2 de Codex sobre barras invertidas en psql era un falso positivo de escape JSON, respondido con evidencia y una prueba de regresión, y un hallazgo P2 válido sobre la ordenación por clave del QS12 se corrigió; ambos se resolvieron y la revisión final terminó sin hallazgos; [Auditoría final pre-merge](https://github.com/RamonRDR/sql-study-guide/pull/16#issuecomment-7724209794).

## Cierre del Sprint 16

Sprint 16 cerrado, 11/11 aceptados. 2026-12-15 · main `497f09937a209e6aa256cd860d6b4d6af043e3ee` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/17#issuecomment-7737756939) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49557206529). Squash del HEAD auditado `db5f1cf`; tree `94b0b4733e32031beb54441ebc50d003643b1f12`, parent `560bb6b`, firma verificada; ocho hallazgos P2 válidos de contenido de Codex en cinco rondas de revisión se corrigieron, respondieron y resolvieron, una autorrevisión de las 60 respuestas añadió tres correcciones y la revisión final terminó sin hallazgos; [Auditoría final pre-merge](https://github.com/RamonRDR/sql-study-guide/pull/17#issuecomment-7737306657).

## Cierre del Sprint 17

Sprint 17 cerrado, 11/11 aceptados. 2026-12-15 · main `711f4c9cb4dfdfb12d079996c107b9077f29d63d` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/18#issuecomment-7738637271) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49563300611). Squash del HEAD auditado `9cbae12`; tree `59cdbbd926af25fa16da4581543dece2d8ff3567`, parent `497f099`, firma verificada; la revisión de Codex terminó sin hallazgos en la primera ronda; [Auditoría final pre-merge](https://github.com/RamonRDR/sql-study-guide/pull/18#issuecomment-7738149630).

## Cierre del Sprint 18

Sprint 18 cerrado, 11/11 aceptados. 2026-12-15 · main `4d83a4988cc883602226e7c4afc22adcc441784d` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/19#issuecomment-7740197646) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49574316155). Squash del HEAD auditado `b14172e`; tree `a32a760b0bc66a924b984891f19a378933f338f6`, parent `711f4c9`, firma verificada; seis hallazgos P2 válidos de Codex en cinco rondas de revisión y un fallo de fixture solo en Windows se corrigieron, respondieron y resolvieron, y la revisión final terminó sin hallazgos; [Auditoría final pre-merge](https://github.com/RamonRDR/sql-study-guide/pull/19#issuecomment-7739700345).

## Cierre del Sprint 19

Sprint 19 cerrado, 11/11 aceptados. 2026-12-15 · main `f702ae62602e56c8871efad20053881a78816104` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/20#issuecomment-7741606235) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49583060310). Squash del HEAD auditado `0584926`; tree `6ec84b1261ad0c435c68396e724c057ec8ee5563`, parent `4d83a49`, firma verificada; seis hallazgos P2 válidos de Codex en cinco rondas de revisión y un fallo de revisión del lado de Codex se corrigieron, respondieron, resolvieron o se solicitaron de nuevo, y la revisión final terminó sin hallazgos; [Auditoría final pre-merge](https://github.com/RamonRDR/sql-study-guide/pull/20#issuecomment-7740900084).

## Cierre del Sprint 20

Sprint 20 cerrado, 11/11 aceptados. 2026-12-15 · main `a850d0cb41a10117ed8d00bbe05f93196db20892` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/21#issuecomment-7745063407) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49607403756). Squash del HEAD auditado `36c3214`; tree `fd0cc4f3f31530b0cc78f2a47cea2f2023b01100`, parent `f702ae6`, firma verificada; la Codex Review en el HEAD exacto terminó sin hallazgos, y el mantenedor eligió el símbolo y el color y aprobó el arte; [Auditoría final pre-merge](https://github.com/RamonRDR/sql-study-guide/pull/21#issuecomment-7744210386).

## Cierre del Sprint 21

Sprint 21 cerrado, 11/11 aceptados. 2026-12-15 · main `8ed72d164dbbbb44e26b0f0943d4c7becd8f77f2` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/22#issuecomment-7747617812) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49626656479). Squash del HEAD auditado `609aa4a`; tree `10950d5c0f5c19a029f431c6145143902e5b0967`, parent `a850d0c`, firma verificada; dos hallazgos P1 de Codex que citaban commits del entorno de revisión ausentes de este repositorio se respondieron con evidencias y se resolvieron sin cambios de código, la revisión final terminó sin hallazgos, y el mantenedor confirmó la subida de la vista previa social; [Auditoría final pre-merge](https://github.com/RamonRDR/sql-study-guide/pull/22#issuecomment-7746539791).

## Cierre del Sprint 22

Sprint 22 cerrado, 11/11 aceptados. 2026-12-16 · main `522f7b6f446b78f61dfd81a26ea3bab5880f6bab` · [Cierre oficial](https://github.com/RamonRDR/sql-study-guide/pull/23#issuecomment-7756230655) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49642239592). Squash del HEAD auditado `b1853f3`; tree `7dcbdce5b3121f99cc8fa2955975ba98774f9666`, parent `8ed72d1`, firma verificada; la Codex Review en el HEAD exacto terminó sin hallazgos, y el mantenedor publicó la release v1.0.0 con la tag v1.0.0 en 522f7b6, sin ser borrador ni pre-release; [Auditoría final pre-merge](https://github.com/RamonRDR/sql-study-guide/pull/23#issuecomment-7748943853).
