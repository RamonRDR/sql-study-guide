# Sprint 09 · Modificação de dados e transações

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: nove aulas do M07 (27 documentos Markdown) sobre INSERT, UPDATE, DELETE, UPSERT com ON CONFLICT, RETURNING, transações e ACID, savepoints e recuperação de erros, níveis de isolamento e anomalias, e bloqueios e concorrência. O contrato 0.2.0 e o dataset v1.0.0 não mudam; IDs, pré-requisitos, o inventário Extended e os 156 caminhos reservados restantes são preservados. Todo exemplo que muda linhas do dataset roda dentro de BEGIN e ROLLBACK, comandos que devem falhar rodam sozinhos, os exemplos de upsert e de carga usam tabelas temporárias removidas antes, e os passos de bloqueio do SQLite usam um arquivo de prática descartável. Resultados e erros específicos de um motor são indicados. O encerramento da Sprint 08 é registrado aqui. Sem alterações em release, catálogo de referência, banco de avaliações ou integração.

Sequência: especificação → casos fixos → conteúdo → validação e testes → CI/Codex → auditoria → squash autorizado → encerramento pós-merge. Nenhum gate é declarado antes da evidência.

## Escopo de evidências

`scripts/m07_smoke.py` executa os exemplos de comando único do M07 pelo executor de casos compartilhado, cada um em uma cópia nova do dataset, e compara valores exatos ou mensagens de erro por motor: 41 casos, 37 no SQLite e 38 no PostgreSQL. O controle de transações é verificado à parte, porque o executor de casos controla a própria transação. Cinco sessões do SQLite rodam em um arquivo descartável em um diretório temporário: rollback de uma transferência, um comando que falha e deixa a transação aberta, recuperação com savepoint, um segundo escritor recusado com database is locked enquanto as leituras continuam, e um leitor em WAL que vê o valor antigo até o COMMIT. Dois scripts de sessão do PostgreSQL verificam que um erro aborta a transação e que um savepoint a recupera, outros dois verificam os níveis REPEATABLE READ e SERIALIZABLE, e um executa o exemplo do savepoint inexistente exatamente como publicado, sem a transação do executor. As diferenças documentadas são verificadas: erros de INSERT posicional, changes(), TRUNCATE, a mesma chave duas vezes em um upsert, CTEs que modificam dados, tratamento de erros dentro de transações e FOR UPDATE. Sessões concorrentes do PostgreSQL são descritas, mas não executadas. Os blocos SQL das aulas são gerados a partir das mesmas listas, e um teste verifica cada comando nos três idiomas.

## Critérios de aceite

- [x] AC-09.01 · Encerramento da Sprint 08 registrado depois do seu merge
- [x] AC-09.02 · Especificação trilíngue e escopo de evidências
- [x] AC-09.03 · Exatamente nove aulas do M07, 27 arquivos localizados
- [x] AC-09.04 · Estrutura controlada, objetivos e navegação validados
- [x] AC-09.05 · 122 IDs, caminhos e dependências preservados; 52 entradas planejadas
- [x] AC-09.06 · INSERT, UPDATE, DELETE, UPSERT e RETURNING verificados nos dois motores
- [x] AC-09.07 · Transações, savepoints, isolamento e bloqueios do SQLite verificados com sessões; diferenças entre motores explícitas
- [x] AC-09.08 · Todo comando publicado verificado e presente nos três idiomas
- [x] AC-09.09 · Três runners e job PostgreSQL aprovados com logs reais
- [x] AC-09.10 · Codex Review no HEAD exato e auditoria independente
- [x] AC-09.11 · Squash autorizado e encerramento pós-merge

Sprint 09 encerrada, 11/11 aceitos. 2026-12-14 · main `e74be7edc28286c5e889cdb4862fc94b48144901` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/10#issuecomment-7718084019) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49424500359).
