# Audit

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

Baseline verified 2026-12-12: public MIT, main root commit authored with maintainer noreply and verified by GitHub, only README and LICENSE, 20 planned topics, description and website set, zero PRs/runs/releases/tags/rulesets before bootstrap. Merge settings readback: squash only, auto-merge off, automatic head-branch deletion on, update-branch suggestion on, wiki and discussions off. Actions permission settings not readable through this session's API path; maintainer confirmation pending. Initial governance unprotected as expected. Topic claims will be reconciled before publication. Sprint 00 discovery approved on 2026-12-12 with the Extended profile; scope of sprints 00–22 approved in batch, squash authorized per PR. No administration, merge, release, consumer activation or cross-repository changes authorized by this document. CI results, review, pre-merge audit and post-merge evidence remain pending; no claim of exhaustive secret scan or engine compatibility.

- Base: `5bd6d9d71bbbba753b3e3973adc1185cdc07e061`
- Tree: `23799d59d93dc657cf15d1a8ad530c59a3749d66`
- Repository: `RamonRDR/sql-study-guide`
- Profile: Extended

Bootstrap uses the Python standard library for maintainers only. CI smoke statements are fixed and run on disposable databases: SQLite in memory on Ubuntu, Windows and macOS; PostgreSQL inside a rolled-back transaction with a temporary table on Ubuntu only. PostgreSQL on Windows and macOS, other engine versions and learner environments are not certified.

## 01B closure

PR #1 merged by authorized squash: main `d3459f1cc7ae2e2d2f43b85e461c7a043e867dc2`, tree `c50bf908add6d3d490bebd4b013085500da68dd5`, parent `5bd6d9d`, maintainer noreply authorship, verified signature. Codex Review without findings on the exact final HEAD; CI-01B.01 (Windows path assertion) fixed and closed before merge. Post-merge CI 4/4 jobs passed. [Final Pre-Merge Audit](https://github.com/RamonRDR/sql-study-guide/pull/1#issuecomment-7641759744) · [Closure](https://github.com/RamonRDR/sql-study-guide/pull/1#issuecomment-7641839065) · [Post-merge CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/48916240695).

OBS-01B.01: the Ubuntu runner's preinstalled PostgreSQL is 18.7, so 01B did not prove the 16 minimum. Resolution proposed in 01D: a digest-pinned `postgres:16.16` service container with an exact-major check, keeping the preinstalled server as an extra data point. Closed: PR #2 CI reported `server_version_num=160016 (expected major 16)` from the pinned container.

## 01C ruleset readback

Ruleset `main protection` (id 29338509), read back 2026-12-12: active, target default branch, empty bypass list; blocks deletion and non-fast-forward updates; requires linear history and pull requests (0 approvals, conversation resolution, squash only); strict required checks `Repository Quality (ubuntu-latest)`, `Repository Quality (windows-latest)`, `Repository Quality (macos-latest)` and `PostgreSQL Smoke (ubuntu-latest)` from GitHub Actions. Actions permission settings remain unreadable through this session's API path; maintainer confirmation pending.

## 01D closure

PR #2 merged by authorized squash: main `820134ecc2272993a36a13c54e76065f7b77dfeb`, tree `ecb9e621334c1af78e258c965507f67c51ca02be` (identical to the audited HEAD `32e0792`), parent `d3459f1`, verified signature. Codex Review without findings on the exact HEAD; no open findings. Post-merge CI 4/4 passed. [Final Pre-Merge Audit](https://github.com/RamonRDR/sql-study-guide/pull/2#issuecomment-7642332097) · [Closure](https://github.com/RamonRDR/sql-study-guide/pull/2#issuecomment-7642349682) · [Post-merge CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/48919185631).

## Actions settings confirmation

Maintainer screenshots, 2026-12-12: workflow permissions set to read repository contents and packages; GitHub Actions cannot create or approve pull requests; actions must be pinned to a full-length commit SHA (enabled after review; [main CI re-run](https://github.com/RamonRDR/sql-study-guide/actions/runs/48920653759) passed 4/4 with the rule active). Fork pull request workflows require approval for first-time contributors. The earlier pending confirmation is closed.

## Sprint 02 closure

Sprint 02 closed, 13/13 accepted. 2026-12-12 · main `07494f7ece75eca1f5b977294f9d609eae897fbb` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/3#issuecomment-7642603523) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/48920653759). Squash of the audited HEAD `b7d04ed`; tree `9858d10cc6f03eab2b4cc036204d509d926f048b`, parent `820134e`, verified signature; Codex Review without findings. [Final Pre-Merge Audit](https://github.com/RamonRDR/sql-study-guide/pull/3#issuecomment-7642568651).

## Sprint 03 closure

Sprint 03 closed, 12/12 accepted. 2026-12-12 · main `9046da590d974b096e08003ec998842742449cfe` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/4#issuecomment-7643516019) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/48925752483). Squash of the audited HEAD `9224761`; tree `a693a9ce5899d2e420f5f8dedec518b248ed06ce`, parent `07494f7`, verified signature; Codex Review without findings. [Final Pre-Merge Audit](https://github.com/RamonRDR/sql-study-guide/pull/4#issuecomment-7643492437).

## Sprint 04 closure

Sprint 04 closed, 11/11 accepted. 2026-12-12 · main `1ee039f48b013bc989117585d2083bebee88820b` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/5#issuecomment-7644032623) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/48928652303). Squash of the audited HEAD `afda9bc`; tree `328049b189b7c7ea8860f2c7e2b2b25f142f04ad`, parent `9046da5`, verified signature; two Codex P2 findings (one-based OFFSET formula, ASCII-only lower matching) fixed and resolved before the final review without findings. [Final Pre-Merge Audit](https://github.com/RamonRDR/sql-study-guide/pull/5#issuecomment-7643960254).

## Sprint 05 closure

Sprint 05 closed, 11/11 accepted. 2026-12-12 · main `27f802b53ee5ed5be210033eb7c4340c8db34d4a` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/6#issuecomment-7644302114) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/48930209471). Squash of the audited HEAD `a207db4`; tree `99e9af29675887bafd3c5cbe7ce1ed5bfd97d2aa`, parent `1ee039f`, verified signature; one Codex P2 finding (temporary-table setup not rerunnable after M02 in the same connection) fixed and resolved before the final review without findings. [Final Pre-Merge Audit](https://github.com/RamonRDR/sql-study-guide/pull/6#issuecomment-7644276536).

## Sprint 06 closure

Sprint 06 closed, 11/11 accepted. 2026-12-13 · main `ca1d3ac728ce85738b603cc7df89b55e891c447b` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/7#issuecomment-7677447308) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49143911401). Squash of the audited HEAD `5336c71`; tree `50ecc010891f98bd447af0d208292ba22a0bf9cb`, parent `27f802b`, verified signature; two Codex P2 findings (the left-join count check and cancelled orders in category revenue) fixed and resolved before the final review without findings. [Final Pre-Merge Audit](https://github.com/RamonRDR/sql-study-guide/pull/7#issuecomment-7644603855).

## Sprint 07 closure

Sprint 07 closed, 11/11 accepted. 2026-12-14 · main `27e5d773e3e9eba9633c0fc4e8b462e4fbc53794` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/8#issuecomment-7717807558) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49420864972). Squash of the audited HEAD `af30d99`; tree `386d77fe91b16e1c4f32e6002d7646168b625dfc`, parent `ca1d3ac`, verified signature; no Codex findings on the stacked HEAD or the updated HEAD. [Final Pre-Merge Audit](https://github.com/RamonRDR/sql-study-guide/pull/8#issuecomment-7677640386).

## Sprint 08 closure

Sprint 08 closed, 11/11 accepted. 2026-12-14 · main `a265c00746c122c7802932546d85e1360c0f0304` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/9#issuecomment-7717920297) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49423300608). Squash of the audited HEAD `b311e84`; tree `786aea64c6d46356ceb8b33b72235890363b935d`, parent `27e5d77`, verified signature; two Codex P2 findings (the broken SQLite view leaking into later lessons and the explicit rollback after a failed migration step) fixed and resolved before the final review without findings. [Final Pre-Merge Audit](https://github.com/RamonRDR/sql-study-guide/pull/9#issuecomment-7717853907).

## Sprint 09 closure

Sprint 09 closed, 11/11 accepted. 2026-12-14 · main `e74be7edc28286c5e889cdb4862fc94b48144901` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/10#issuecomment-7718084019) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49424500359). Squash of the audited HEAD `811887c`; tree `cafcb5641945a6ccf2c6e431eafe4f93507292e3`, parent `a265c00`, verified signature; one Codex P2 finding (the missing-savepoint example ran outside a transaction) fixed and resolved before the final review without findings. [Final Pre-Merge Audit](https://github.com/RamonRDR/sql-study-guide/pull/10#issuecomment-7718050042).

## Sprint 10 closure

Sprint 10 closed, 11/11 accepted. 2026-12-15 · main `064745fca179f835933e2260aeb4f7134084bb38` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/11#issuecomment-7718870287) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49429489305). Squash of the audited HEAD `db97705`; tree `3b1adbf55cb88b7b54026b5485554b0efcf3ff54`, parent `e74be7e`, verified signature; three Codex P2 findings (the incomplete BCNF decomposition, the incomplete 2NF split and the reconciliation that hid missing groups) fixed and resolved before the final review without findings. [Final Pre-Merge Audit](https://github.com/RamonRDR/sql-study-guide/pull/11#issuecomment-7718243434).

## Sprint 11 closure

Sprint 11 closed, 11/11 accepted. 2026-12-15 · main `05cc49e1489f3a7fb66c6eeac0744463eb55a6a3` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/12#issuecomment-7719933825) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49438178902). Squash of the audited HEAD `95859d3`; tree `7f4d4d34bbdb2c4dcd57db498580692a8a3ed94d`, parent `064745f`, verified signature; the Codex review completed without findings after two attempts that did not complete. [Final Pre-Merge Audit](https://github.com/RamonRDR/sql-study-guide/pull/12#issuecomment-7719147018).

## Sprint 12 closure

Sprint 12 closed, 11/11 accepted. 2026-12-15 · main `dc6a78c0dcab7e64bc2f1e2f784523ca7cf057f8` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/13#issuecomment-7722899910) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49459255825). Squash of the audited HEAD `ab53a3a`; tree `94d8588b34c146cabdae2fe79e214645476d88b5`, parent `05cc49e`, verified signature; no Codex findings on the M10 work; one P1 citing a commit absent from the repository was answered with evidence and resolved before the final review without findings. [Final Pre-Merge Audit](https://github.com/RamonRDR/sql-study-guide/pull/13#issuecomment-7720133735).

## Sprint 13 closure

Sprint 13 closed, 11/11 accepted. 2026-12-15 · main `0dffddb83579a6ba0b04f922dedf7d47773fee31` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/14#issuecomment-7723121576) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49460809656). Squash of the audited HEAD `e178e58`; tree `665cf5da0423cadc1d40119110bbeedf327e44f5`, parent `dc6a78c`, verified signature; two Codex P2 findings (empty email guard, reset before reload) were fixed, answered and resolved, and the final reviews completed without findings; [Final Pre-Merge Audit](https://github.com/RamonRDR/sql-study-guide/pull/14#issuecomment-7723076570).

## Sprint 14 closure

Sprint 14 closed, 11/11 accepted. 2026-12-15 · main `3a68c3aaf03aead5812203bd43449e4abc3e372d` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/15#issuecomment-7723727120) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49464624681). Squash of the audited HEAD `180c927`; tree `4e81db6483eca4bd987444e96479d2e72a679384`, parent `0dffddb`, verified signature; one Codex P2 finding (outer joins on SQLite before 3.39) was fixed, answered and resolved, and the final review completed without findings; [Final Pre-Merge Audit](https://github.com/RamonRDR/sql-study-guide/pull/15#issuecomment-7723686139).

## Sprint 15 closure

Sprint 15 closed, 11/11 accepted. 2026-12-15 · main `560bb6bf46ac1c56fda0823edfaa98680c955bfe` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/16#issuecomment-7735055364) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49539881355). Squash of the audited HEAD `91bdb9f`; tree `414afc23295dac4a63b520367dbbafcf29a28465`, parent `3a68c3a`, verified signature; one Codex P2 finding on psql backslashes was a JSON-escape false positive, answered with evidence and a regression test, and one valid P2 finding on the QS12 keyset ordering was fixed; both were resolved and the final review completed without findings; [Final Pre-Merge Audit](https://github.com/RamonRDR/sql-study-guide/pull/16#issuecomment-7724209794).

## Sprint 16 closure

Sprint 16 closed, 11/11 accepted. 2026-12-15 · main `497f09937a209e6aa256cd860d6b4d6af043e3ee` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/17#issuecomment-7737756939) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49557206529). Squash of the audited HEAD `db5f1cf`; tree `94b0b4733e32031beb54441ebc50d003643b1f12`, parent `560bb6b`, verified signature; eight valid Codex P2 content findings across five review rounds were fixed, answered and resolved, a self-review of all 60 answers added three corrections, and the final review completed without findings; [Final Pre-Merge Audit](https://github.com/RamonRDR/sql-study-guide/pull/17#issuecomment-7737306657).

## Sprint 17 closure

Sprint 17 closed, 11/11 accepted. 2026-12-15 · main `711f4c9cb4dfdfb12d079996c107b9077f29d63d` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/18#issuecomment-7738637271) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49563300611). Squash of the audited HEAD `9cbae12`; tree `59cdbbd926af25fa16da4581543dece2d8ff3567`, parent `497f099`, verified signature; the Codex review completed without findings on the first round; [Final Pre-Merge Audit](https://github.com/RamonRDR/sql-study-guide/pull/18#issuecomment-7738149630).

## Sprint 18 closure

Sprint 18 closed, 11/11 accepted. 2026-12-15 · main `4d83a4988cc883602226e7c4afc22adcc441784d` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/19#issuecomment-7740197646) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49574316155). Squash of the audited HEAD `b14172e`; tree `a32a760b0bc66a924b984891f19a378933f338f6`, parent `711f4c9`, verified signature; six valid Codex P2 findings across five review rounds and one Windows-only fixture failure were fixed, answered and resolved, and the final review completed without findings; [Final Pre-Merge Audit](https://github.com/RamonRDR/sql-study-guide/pull/19#issuecomment-7739700345).

## Sprint 19 closure

Sprint 19 closed, 11/11 accepted. 2026-12-15 · main `f702ae62602e56c8871efad20053881a78816104` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/20#issuecomment-7741606235) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49583060310). Squash of the audited HEAD `0584926`; tree `6ec84b1261ad0c435c68396e724c057ec8ee5563`, parent `4d83a49`, verified signature; six valid Codex P2 findings across five review rounds and one Codex-side review failure were fixed, answered, resolved or re-requested, and the final review completed without findings; [Final Pre-Merge Audit](https://github.com/RamonRDR/sql-study-guide/pull/20#issuecomment-7740900084).

## Sprint 20 closure

Sprint 20 closed, 11/11 accepted. 2026-12-15 · main `a850d0cb41a10117ed8d00bbe05f93196db20892` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/21#issuecomment-7745063407) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49607403756). Squash of the audited HEAD `36c3214`; tree `fd0cc4f3f31530b0cc78f2a47cea2f2023b01100`, parent `f702ae6`, verified signature; the Codex Review on the exact HEAD completed without findings, and the maintainer chose the symbol and color and approved the art; [Final Pre-Merge Audit](https://github.com/RamonRDR/sql-study-guide/pull/21#issuecomment-7744210386).

## Sprint 21 closure

Sprint 21 closed, 11/11 accepted. 2026-12-15 · main `8ed72d164dbbbb44e26b0f0943d4c7becd8f77f2` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/22#issuecomment-7747617812) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49626656479). Squash of the audited HEAD `609aa4a`; tree `10950d5c0f5c19a029f431c6145143902e5b0967`, parent `a850d0c`, verified signature; two Codex P1 findings that cited review-environment commits absent from this repository were answered with evidence and resolved without code change, the final review completed without findings, and the maintainer confirmed the social preview upload; [Final Pre-Merge Audit](https://github.com/RamonRDR/sql-study-guide/pull/22#issuecomment-7746539791).

## Sprint 22 closure

Sprint 22 closed, 11/11 accepted. 2026-12-16 · main `522f7b6f446b78f61dfd81a26ea3bab5880f6bab` · [Official closure](https://github.com/RamonRDR/sql-study-guide/pull/23#issuecomment-7756230655) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49642239592). Squash of the audited HEAD `b1853f3`; tree `7dcbdce5b3121f99cc8fa2955975ba98774f9666`, parent `8ed72d1`, verified signature; the Codex Review on the exact HEAD completed without findings, and the maintainer published the release v1.0.0 with tag v1.0.0 on 522f7b6, not a draft or pre-release; [Final Pre-Merge Audit](https://github.com/RamonRDR/sql-study-guide/pull/23#issuecomment-7748943853).
