# Sprint 22 · Release final v1.0.0

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: a preparação da release v1.0.0, sem novo conteúdo de aprendizagem. O changelog nos três idiomas transforma a seção não lançada numa seção 1.0.0 com um resumo e mantém as linhas das sprints como histórico de desenvolvimento. Notas da release nos três idiomas em docs/releases descrevem o que está incluído, como começar, as evidências de verificação, as limitações e os outros guias do Learning Hub. Os três READMEs agora mostram SQL Study Guide 1.0, apontam as notas da release e a página de Releases, e usam a run pós-merge da Sprint 21 como snapshot de qualidade. A tag v1.0.0 e a release no GitHub são criadas no commit de squash só depois do merge, depois que o CI pós-merge passa e com uma autorização separada do mantenedor; a tag nunca é movida depois. A integração com os outros repositórios e qualquer atualização do lock de referência precisam de outra aprovação separada. Renderizadores, catálogos, schemas, o manifest, o contrato 0.2.0, o dataset v1.0.0 e o lock de referência não mudam. O encerramento da Sprint 21 é registrado aqui, incluindo o envio da prévia social confirmado pelo mantenedor.

Sequência: especificação → conteúdo → validação e testes → CI/Codex → auditoria → squash autorizado → CI pós-merge → tag e release autorizadas → encerramento. Nenhum gate é declarado antes da evidência.

## Escopo de evidências

O validador bootstrap e o QA final precisam passar no changelog, nas notas da release e nos READMEs: paridade de idiomas, mesma estrutura, links no mesmo idioma e links locais funcionando. Os números nas notas da release e nos READMEs batem com o manifest e os catálogos, e os números do snapshot de qualidade são os da run nomeada. Os testes, validadores e o consumidor continuam passando, porque nenhuma ferramenta, renderizador, catálogo ou schema mudou. A release é checada depois de existir: a tag aponta para o commit de squash, a release não é rascunho nem pré-release, e suas notas batem com docs/releases/v1.0.0.md. A confirmação do mantenedor sobre o envio da prévia social é registrada como dada; a API REST usada aqui não consegue ler essa configuração.

## Critérios de aceite

- [x] AC-22.01 · Encerramento da Sprint 21 registrado, com o envio da prévia social
- [x] AC-22.02 · Especificação trilíngue
- [x] AC-22.03 · Seção 1.0.0 do changelog nos três idiomas, mantendo o histórico de desenvolvimento
- [x] AC-22.04 · Notas da release nos três idiomas com conteúdo, início, evidências e limitações
- [x] AC-22.05 · Os READMEs mostram 1.0, apontam as notas da release e usam um snapshot verificado
- [x] AC-22.06 · Os números batem com o manifest e os catálogos
- [x] AC-22.07 · Ferramentas, renderizadores, catálogos e o lock de referência inalterados e o consumidor continua passando
- [x] AC-22.08 · Três runners e job PostgreSQL aprovados com logs reais; Codex Review no HEAD exato e auditoria independente
- [x] AC-22.09 · Squash autorizado e CI pós-merge
- [x] AC-22.10 · Tag v1.0.0 autorizada no commit de squash e uma release publicada no GitHub com estas notas
- [x] AC-22.11 · Encerramento pós-release; integração entre repositórios deixada para uma aprovação separada

Sprint 22 encerrada, 11/11 aceitos. 2026-12-16 · main `522f7b6f446b78f61dfd81a26ea3bab5880f6bab` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/23#issuecomment-7756230655) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49642239592).
