# Auditoria

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

Base verificada em 2026-12-12: pública, MIT, commit raiz da main com autoria noreply do mantenedor e verificado pelo GitHub, apenas README e LICENSE, 20 topics planejados, descrição e website definidos, zero PRs/execuções/releases/tags/rulesets antes do bootstrap. Readback das configurações de merge: somente squash, auto-merge desligado, exclusão automática de branches ligada, sugestão de atualização de branch ligada, wiki e discussions desligados. Configurações de permissão do Actions não legíveis pelo caminho de API desta sessão; confirmação do mantenedor pendente. Governança inicial desprotegida, como esperado. Topics serão reconciliados antes da publicação. Discovery da Sprint 00 aprovado em 2026-12-12 com perfil Extended; escopo das sprints 00–22 aprovado em lote, squash autorizado por PR. Nenhuma administração, merge, release, ativação de consumidor ou alteração em outros repositórios é autorizada por este documento. Resultados de CI, revisão, auditoria pré-merge e evidências pós-merge permanecem pendentes; sem alegação de varredura exaustiva de segredos ou de compatibilidade de motores.

- Base: `5bd6d9d71bbbba753b3e3973adc1185cdc07e061`
- Tree: `23799d59d93dc657cf15d1a8ad530c59a3749d66`
- Repository: `RamonRDR/sql-study-guide`
- Profile: Extended

O bootstrap usa a biblioteca padrão do Python apenas para mantenedores. Os comandos de smoke no CI são fixos e rodam em bancos descartáveis: SQLite em memória no Ubuntu, Windows e macOS; PostgreSQL dentro de transação revertida com tabela temporária apenas no Ubuntu. PostgreSQL no Windows e macOS, outras versões dos motores e ambientes dos estudantes não são certificados.

## Encerramento da 01B

PR #1 integrado por squash autorizado: main `d3459f1cc7ae2e2d2f43b85e461c7a043e867dc2`, tree `c50bf908add6d3d490bebd4b013085500da68dd5`, parent `5bd6d9d`, autoria noreply do mantenedor, assinatura verificada. Codex Review sem achados no HEAD final exato; CI-01B.01 (asserção de caminho no Windows) corrigido e encerrado antes do merge. CI pós-merge com 4/4 jobs aprovados. [Auditoria final pré-merge](https://github.com/RamonRDR/sql-study-guide/pull/1#issuecomment-7641759744) · [Encerramento](https://github.com/RamonRDR/sql-study-guide/pull/1#issuecomment-7641839065) · [CI pós-merge](https://github.com/RamonRDR/sql-study-guide/actions/runs/48916240695).

OBS-01B.01: o PostgreSQL pré-instalado no runner Ubuntu é 18.7, então a 01B não comprovou o mínimo 16. Resolução proposta na 01D: container de serviço `postgres:16.16` fixado por digest, com verificação exata da versão major, mantendo o servidor pré-instalado como ponto de dados extra. Encerrado: o CI do PR #2 registrou `server_version_num=160016 (expected major 16)` no container fixado.

## Readback do ruleset (01C)

Ruleset `main protection` (id 29338509), lido em 2026-12-12: ativo, alvo branch padrão, lista de bypass vazia; bloqueia exclusão e atualizações non-fast-forward; exige histórico linear e pull requests (0 aprovações, resolução de conversas, somente squash); checks obrigatórios estritos `Repository Quality (ubuntu-latest)`, `Repository Quality (windows-latest)`, `Repository Quality (macos-latest)` e `PostgreSQL Smoke (ubuntu-latest)` do GitHub Actions. Configurações de permissão do Actions continuam ilegíveis pelo caminho de API desta sessão; confirmação do mantenedor pendente.

## Encerramento da 01D

PR #2 integrado por squash autorizado: main `820134ecc2272993a36a13c54e76065f7b77dfeb`, tree `ecb9e621334c1af78e258c965507f67c51ca02be` (idêntica ao HEAD auditado `32e0792`), parent `d3459f1`, assinatura verificada. Codex Review sem achados no HEAD exato; nenhum achado aberto. CI pós-merge 4/4 aprovado. [Auditoria final pré-merge](https://github.com/RamonRDR/sql-study-guide/pull/2#issuecomment-7642332097) · [Encerramento](https://github.com/RamonRDR/sql-study-guide/pull/2#issuecomment-7642349682) · [CI pós-merge](https://github.com/RamonRDR/sql-study-guide/actions/runs/48919185631).

## Confirmação das configurações do Actions

Capturas de tela do mantenedor, 2026-12-12: permissões de workflow em leitura de conteúdo e pacotes do repositório; o GitHub Actions não pode criar nem aprovar pull requests; actions precisam estar fixadas pelo SHA completo do commit (ativado após revisão; a [nova execução do CI da main](https://github.com/RamonRDR/sql-study-guide/actions/runs/48920653759) passou 4/4 com a regra ativa). Workflows de pull requests de forks exigem aprovação para quem contribui pela primeira vez. A confirmação pendente anterior está encerrada.

## Encerramento da Sprint 02

Sprint 02 encerrada, 13/13 aceitos. 2026-12-12 · main `07494f7ece75eca1f5b977294f9d609eae897fbb` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/3#issuecomment-7642603523) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/48920653759). Squash do HEAD auditado `b7d04ed`; tree `9858d10cc6f03eab2b4cc036204d509d926f048b`, parent `820134e`, assinatura verificada; Codex Review sem achados. [Auditoria final pré-merge](https://github.com/RamonRDR/sql-study-guide/pull/3#issuecomment-7642568651).

## Encerramento da Sprint 03

Sprint 03 encerrada, 12/12 aceitos. 2026-12-12 · main `9046da590d974b096e08003ec998842742449cfe` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/4#issuecomment-7643516019) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/48925752483). Squash do HEAD auditado `9224761`; tree `a693a9ce5899d2e420f5f8dedec518b248ed06ce`, parent `07494f7`, assinatura verificada; Codex Review sem achados. [Auditoria final pré-merge](https://github.com/RamonRDR/sql-study-guide/pull/4#issuecomment-7643492437).

## Encerramento da Sprint 04

Sprint 04 encerrada, 11/11 aceitos. 2026-12-12 · main `1ee039f48b013bc989117585d2083bebee88820b` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/5#issuecomment-7644032623) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/48928652303). Squash do HEAD auditado `afda9bc`; tree `328049b189b7c7ea8860f2c7e2b2b25f142f04ad`, parent `9046da5`, assinatura verificada; dois achados P2 do Codex (fórmula do OFFSET com páginas a partir de um, comparação com lower só para ASCII) corrigidos e resolvidos antes da revisão final sem achados. [Auditoria final pré-merge](https://github.com/RamonRDR/sql-study-guide/pull/5#issuecomment-7643960254).

## Encerramento da Sprint 05

Sprint 05 encerrada, 11/11 aceitos. 2026-12-12 · main `27f802b53ee5ed5be210033eb7c4340c8db34d4a` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/6#issuecomment-7644302114) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/48930209471). Squash do HEAD auditado `a207db4`; tree `99e9af29675887bafd3c5cbe7ce1ed5bfd97d2aa`, parent `1ee039f`, assinatura verificada; um achado P2 do Codex (preparação da tabela temporária não reexecutável depois do M02 na mesma conexão) corrigido e resolvido antes da revisão final sem achados. [Auditoria final pré-merge](https://github.com/RamonRDR/sql-study-guide/pull/6#issuecomment-7644276536).

## Encerramento da Sprint 06

Sprint 06 encerrada, 11/11 aceitos. 2026-12-13 · main `ca1d3ac728ce85738b603cc7df89b55e891c447b` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/7#issuecomment-7677447308) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49143911401). Squash do HEAD auditado `5336c71`; tree `50ecc010891f98bd447af0d208292ba22a0bf9cb`, parent `27f802b`, assinatura verificada; dois achados P2 do Codex (a conferência de contagem do left join e pedidos cancelados na receita por categoria) corrigidos e resolvidos antes da revisão final sem achados. [Auditoria final pré-merge](https://github.com/RamonRDR/sql-study-guide/pull/7#issuecomment-7644603855).

## Encerramento da Sprint 07

Sprint 07 encerrada, 11/11 aceitos. 2026-12-14 · main `27e5d773e3e9eba9633c0fc4e8b462e4fbc53794` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/8#issuecomment-7717807558) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49420864972). Squash do HEAD auditado `af30d99`; tree `386d77fe91b16e1c4f32e6002d7646168b625dfc`, parent `ca1d3ac`, assinatura verificada; nenhum achado do Codex no HEAD empilhado nem no HEAD atualizado. [Auditoria final pré-merge](https://github.com/RamonRDR/sql-study-guide/pull/8#issuecomment-7677640386).

## Encerramento da Sprint 08

Sprint 08 encerrada, 11/11 aceitos. 2026-12-14 · main `a265c00746c122c7802932546d85e1360c0f0304` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/9#issuecomment-7717920297) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49423300608). Squash do HEAD auditado `b311e84`; tree `786aea64c6d46356ceb8b33b72235890363b935d`, parent `27e5d77`, assinatura verificada; dois achados P2 do Codex (a view quebrada do SQLite vazando para aulas seguintes e o rollback explícito após uma etapa de migração com falha) corrigidos e resolvidos antes da revisão final sem achados. [Auditoria final pré-merge](https://github.com/RamonRDR/sql-study-guide/pull/9#issuecomment-7717853907).

## Encerramento da Sprint 09

Sprint 09 encerrada, 11/11 aceitos. 2026-12-14 · main `e74be7edc28286c5e889cdb4862fc94b48144901` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/10#issuecomment-7718084019) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49424500359). Squash do HEAD auditado `811887c`; tree `cafcb5641945a6ccf2c6e431eafe4f93507292e3`, parent `a265c00`, assinatura verificada; um achado P2 do Codex (o exemplo de savepoint inexistente rodava fora de uma transação) corrigido e resolvido antes da revisão final sem achados. [Auditoria final pré-merge](https://github.com/RamonRDR/sql-study-guide/pull/10#issuecomment-7718050042).

## Encerramento da Sprint 10

Sprint 10 encerrada, 11/11 aceitos. 2026-12-15 · main `064745fca179f835933e2260aeb4f7134084bb38` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/11#issuecomment-7718870287) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49429489305). Squash do HEAD auditado `db97705`; tree `3b1adbf55cb88b7b54026b5485554b0efcf3ff54`, parent `e74be7e`, assinatura verificada; três achados P2 do Codex (a decomposição em BCNF incompleta, a divisão da 2FN incompleta e a reconciliação que escondia grupos ausentes) corrigidos e resolvidos antes da revisão final sem achados. [Auditoria final pré-merge](https://github.com/RamonRDR/sql-study-guide/pull/11#issuecomment-7718243434).

## Encerramento da Sprint 11

Sprint 11 encerrada, 11/11 aceitos. 2026-12-15 · main `05cc49e1489f3a7fb66c6eeac0744463eb55a6a3` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/12#issuecomment-7719933825) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49438178902). Squash do HEAD auditado `95859d3`; tree `7f4d4d34bbdb2c4dcd57db498580692a8a3ed94d`, parent `064745f`, assinatura verificada; a revisão do Codex foi concluída sem achados depois de duas tentativas que não terminaram. [Auditoria final pré-merge](https://github.com/RamonRDR/sql-study-guide/pull/12#issuecomment-7719147018).

## Encerramento da Sprint 12

Sprint 12 encerrada, 11/11 aceitos. 2026-12-15 · main `dc6a78c0dcab7e64bc2f1e2f784523ca7cf057f8` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/13#issuecomment-7722899910) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49459255825). Squash do HEAD auditado `ab53a3a`; tree `94d8588b34c146cabdae2fe79e214645476d88b5`, parent `05cc49e`, assinatura verificada; nenhum achado do Codex no trabalho do M10; um P1 que citava um commit inexistente no repositório foi respondido com evidências e resolvido antes da revisão final sem achados. [Auditoria final pré-merge](https://github.com/RamonRDR/sql-study-guide/pull/13#issuecomment-7720133735).

## Encerramento da Sprint 13

Sprint 13 encerrada, 11/11 aceitos. 2026-12-15 · main `0dffddb83579a6ba0b04f922dedf7d47773fee31` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/14#issuecomment-7723121576) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49460809656). Squash do HEAD auditado `e178e58`; tree `665cf5da0423cadc1d40119110bbeedf327e44f5`, parent `dc6a78c`, assinatura verificada; dois achados P2 do Codex (proteção contra e-mail vazio, limpeza antes de recarregar) foram corrigidos, respondidos e resolvidos, e as revisões finais terminaram sem achados; [Auditoria final pré-merge](https://github.com/RamonRDR/sql-study-guide/pull/14#issuecomment-7723076570).

## Encerramento da Sprint 14

Sprint 14 encerrada, 11/11 aceitos. 2026-12-15 · main `3a68c3aaf03aead5812203bd43449e4abc3e372d` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/15#issuecomment-7723727120) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49464624681). Squash do HEAD auditado `180c927`; tree `4e81db6483eca4bd987444e96479d2e72a679384`, parent `0dffddb`, assinatura verificada; um achado P2 do Codex (outer joins no SQLite antes da 3.39) foi corrigido, respondido e resolvido, e a revisão final terminou sem achados; [Auditoria final pré-merge](https://github.com/RamonRDR/sql-study-guide/pull/15#issuecomment-7723686139).

## Encerramento da Sprint 15

Sprint 15 encerrada, 11/11 aceitos. 2026-12-15 · main `560bb6bf46ac1c56fda0823edfaa98680c955bfe` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/16#issuecomment-7735055364) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49539881355). Squash do HEAD auditado `91bdb9f`; tree `414afc23295dac4a63b520367dbbafcf29a28465`, parent `3a68c3a`, assinatura verificada; um achado P2 do Codex sobre barras invertidas no psql era um falso positivo de escape JSON, respondido com evidência e um teste de regressão, e um achado P2 válido sobre a ordenação por chave do QS12 foi corrigido; ambos foram resolvidos e a revisão final terminou sem achados; [Auditoria final pré-merge](https://github.com/RamonRDR/sql-study-guide/pull/16#issuecomment-7724209794).

## Encerramento da Sprint 16

Sprint 16 encerrada, 11/11 aceitos. 2026-12-15 · main `497f09937a209e6aa256cd860d6b4d6af043e3ee` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/17#issuecomment-7737756939) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49557206529). Squash do HEAD auditado `db5f1cf`; tree `94b0b4733e32031beb54441ebc50d003643b1f12`, parent `560bb6b`, assinatura verificada; oito achados P2 válidos de conteúdo do Codex em cinco rodadas de revisão foram corrigidos, respondidos e resolvidos, uma autorrevisão das 60 respostas acrescentou três correções e a revisão final terminou sem achados; [Auditoria final pré-merge](https://github.com/RamonRDR/sql-study-guide/pull/17#issuecomment-7737306657).

## Encerramento da Sprint 17

Sprint 17 encerrada, 11/11 aceitos. 2026-12-15 · main `711f4c9cb4dfdfb12d079996c107b9077f29d63d` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/18#issuecomment-7738637271) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49563300611). Squash do HEAD auditado `9cbae12`; tree `59cdbbd926af25fa16da4581543dece2d8ff3567`, parent `497f099`, assinatura verificada; a revisão do Codex terminou sem apontamentos na primeira rodada; [Auditoria final pré-merge](https://github.com/RamonRDR/sql-study-guide/pull/18#issuecomment-7738149630).

## Encerramento da Sprint 18

Sprint 18 encerrada, 11/11 aceitos. 2026-12-15 · main `4d83a4988cc883602226e7c4afc22adcc441784d` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/19#issuecomment-7740197646) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49574316155). Squash do HEAD auditado `b14172e`; tree `a32a760b0bc66a924b984891f19a378933f338f6`, parent `711f4c9`, assinatura verificada; seis apontamentos P2 válidos do Codex em cinco rodadas de revisão e uma falha de fixture só no Windows foram corrigidos, respondidos e resolvidos, e a revisão final terminou sem apontamentos; [Auditoria final pré-merge](https://github.com/RamonRDR/sql-study-guide/pull/19#issuecomment-7739700345).

## Encerramento da Sprint 19

Sprint 19 encerrada, 11/11 aceitos. 2026-12-15 · main `f702ae62602e56c8871efad20053881a78816104` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/20#issuecomment-7741606235) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49583060310). Squash do HEAD auditado `0584926`; tree `6ec84b1261ad0c435c68396e724c057ec8ee5563`, parent `4d83a49`, assinatura verificada; seis apontamentos P2 válidos do Codex em cinco rodadas de revisão e uma falha de revisão do lado do Codex foram corrigidos, respondidos, resolvidos ou solicitados de novo, e a revisão final terminou sem apontamentos; [Auditoria final pré-merge](https://github.com/RamonRDR/sql-study-guide/pull/20#issuecomment-7740900084).

## Encerramento da Sprint 20

Sprint 20 encerrada, 11/11 aceitos. 2026-12-15 · main `a850d0cb41a10117ed8d00bbe05f93196db20892` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/21#issuecomment-7745063407) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49607403756). Squash do HEAD auditado `36c3214`; tree `fd0cc4f3f31530b0cc78f2a47cea2f2023b01100`, parent `f702ae6`, assinatura verificada; a Codex Review no HEAD exato terminou sem apontamentos, e o mantenedor escolheu o símbolo e a cor e aprovou a arte; [Auditoria final pré-merge](https://github.com/RamonRDR/sql-study-guide/pull/21#issuecomment-7744210386).

## Encerramento da Sprint 21

Sprint 21 encerrada, 11/11 aceitos. 2026-12-15 · main `8ed72d164dbbbb44e26b0f0943d4c7becd8f77f2` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/22#issuecomment-7747617812) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49626656479). Squash do HEAD auditado `609aa4a`; tree `10950d5c0f5c19a029f431c6145143902e5b0967`, parent `a850d0c`, assinatura verificada; dois apontamentos P1 do Codex que citavam commits do ambiente de revisão ausentes deste repositório foram respondidos com evidências e resolvidos sem mudança de código, a revisão final terminou sem apontamentos, e o mantenedor confirmou o envio da prévia social; [Auditoria final pré-merge](https://github.com/RamonRDR/sql-study-guide/pull/22#issuecomment-7746539791).

## Encerramento da Sprint 22

Sprint 22 encerrada, 11/11 aceitos. 2026-12-16 · main `522f7b6f446b78f61dfd81a26ea3bab5880f6bab` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/23#issuecomment-7756230655) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49642239592). Squash do HEAD auditado `b1853f3`; tree `7dcbdce5b3121f99cc8fa2955975ba98774f9666`, parent `8ed72d1`, assinatura verificada; a Codex Review no HEAD exato terminou sem apontamentos, e o mantenedor publicou a release v1.0.0 com a tag v1.0.0 em 522f7b6, sem ser rascunho nem pré-release; [Auditoria final pré-merge](https://github.com/RamonRDR/sql-study-guide/pull/23#issuecomment-7748943853).
