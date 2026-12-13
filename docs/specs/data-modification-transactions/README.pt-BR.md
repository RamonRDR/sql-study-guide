# Sprint 09 · Modificação de dados e transações

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: nove aulas do M07 (27 documentos Markdown) sobre INSERT, UPDATE, DELETE, UPSERT com ON CONFLICT, RETURNING, transações e ACID, savepoints e recuperação de erros, níveis de isolamento e anomalias, e bloqueios e concorrência. O contrato 0.2.0 e o dataset v1.0.0 não mudam; IDs, pré-requisitos, o inventário Extended e os 156 caminhos reservados restantes são preservados. Todo exemplo que muda linhas do dataset roda dentro de BEGIN e ROLLBACK, comandos que devem falhar rodam sozinhos, os exemplos de upsert e de carga usam tabelas temporárias removidas antes, e os passos de bloqueio do SQLite usam um arquivo de prática descartável. Resultados e erros específicos de um motor são indicados. Este PR está empilhado sobre o PR da Sprint 08 e não registra encerramento: o encerramento da Sprint 08 é registrado aqui depois do merge da Sprint 08. Sem alterações em release, catálogo de referência, banco de avaliações ou integração.

Sequência: especificação → casos fixos → conteúdo → validação e testes → CI/Codex → auditoria → squash autorizado → encerramento pós-merge. Nenhum gate é declarado antes da evidência.

## Escopo de evidências

`scripts/m07_smoke.py` executa os exemplos de comando único do M07 pelo executor de casos compartilhado, cada um em uma cópia nova do dataset, e compara valores exatos ou mensagens de erro por motor: 41 casos, 37 no SQLite e 38 no PostgreSQL. O controle de transações é verificado à parte, porque o executor de casos controla a própria transação. Cinco sessões do SQLite rodam em um arquivo descartável em um diretório temporário: rollback de uma transferência, um comando que falha e deixa a transação aberta, recuperação com savepoint, um segundo escritor recusado com database is locked enquanto as leituras continuam, e um leitor em WAL que vê o valor antigo até o COMMIT. Dois scripts de sessão do PostgreSQL verificam que um erro aborta a transação e que um savepoint a recupera, outros dois verificam os níveis REPEATABLE READ e SERIALIZABLE, e um executa o exemplo do savepoint inexistente exatamente como publicado, sem a transação do executor. As diferenças documentadas são verificadas: erros de INSERT posicional, changes(), TRUNCATE, a mesma chave duas vezes em um upsert, CTEs que modificam dados, tratamento de erros dentro de transações e FOR UPDATE. Sessões concorrentes do PostgreSQL são descritas, mas não executadas. Os blocos SQL das aulas são gerados a partir das mesmas listas, e um teste verifica cada comando nos três idiomas.

## Critérios de aceite

- [ ] AC-09.01 · Encerramento da Sprint 08 registrado depois do seu merge
- [ ] AC-09.02 · Especificação trilíngue e escopo de evidências
- [ ] AC-09.03 · Exatamente nove aulas do M07, 27 arquivos localizados
- [ ] AC-09.04 · Estrutura controlada, objetivos e navegação validados
- [ ] AC-09.05 · 122 IDs, caminhos e dependências preservados; 52 entradas planejadas
- [ ] AC-09.06 · INSERT, UPDATE, DELETE, UPSERT e RETURNING verificados nos dois motores
- [ ] AC-09.07 · Transações, savepoints, isolamento e bloqueios do SQLite verificados com sessões; diferenças entre motores explícitas
- [ ] AC-09.08 · Todo comando publicado verificado e presente nos três idiomas
- [ ] AC-09.09 · Três runners e job PostgreSQL aprovados com logs reais
- [ ] AC-09.10 · Codex Review no HEAD exato e auditoria independente
- [ ] AC-09.11 · Squash autorizado e encerramento pós-merge
