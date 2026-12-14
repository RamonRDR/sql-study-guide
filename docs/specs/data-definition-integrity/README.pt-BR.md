# Sprint 08 · Definição de dados e integridade

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: nove aulas do M06 (27 documentos Markdown) sobre CREATE TABLE, NOT NULL e DEFAULT, restrições UNIQUE e CHECK, chaves primárias e estrangeiras com ações ON DELETE, ALTER TABLE, remoção segura de objetos, views, colunas geradas e fundamentos de migração de schema. O contrato 0.2.0 e o dataset v1.0.0 não mudam; IDs, pré-requisitos, o inventário Extended e os 183 caminhos reservados restantes são preservados. Todo objeto que uma aula cria é uma tabela ou view temporária cuja preparação a remove antes, as chaves estrangeiras referenciam apenas outras tabelas temporárias, e os dois exemplos que mudam linhas do dataset rodam dentro de BEGIN e ROLLBACK. Resultados e erros específicos de um motor são indicados. O encerramento da Sprint 07 é registrado aqui. Sem alterações em release, catálogo de referência, banco de avaliações ou integração.

Sequência: especificação → casos fixos → conteúdo → validação e testes → CI/Codex → auditoria → squash autorizado → encerramento pós-merge. Nenhum gate é declarado antes da evidência.

## Escopo de evidências

`scripts/m06_smoke.py` executa todos os comandos SQL publicados no M06 pelo executor de casos compartilhado, cada um em uma cópia nova do dataset com chaves estrangeiras ligadas no SQLite, e compara valores exatos ou mensagens de erro por motor: 55 casos, 49 no SQLite e 46 no PostgreSQL. As diferenças documentadas são verificadas, não escondidas: afinidade de tipo, que deixa o SQLite guardar texto em uma coluna INTEGER que o PostgreSQL rejeita; tabelas STRICT (verificadas no SQLite 3.37 em diante); INTEGER PRIMARY KEY e colunas identity; a palavra-chave DEFAULT em VALUES; ALTER COLUMN TYPE e ADD CONSTRAINT; apagar uma tabela da qual uma view depende, e CASCADE; gravar por uma view simples; colunas geradas VIRTUAL e STORED adicionadas; e consultas ao catálogo para listar colunas. Comandos cujo suporte no SQLite depende da versão não são verificados no SQLite. O SQLite roda no Ubuntu, Windows e macOS; o PostgreSQL no Ubuntu contra o container 16.x fixado e o servidor pré-instalado. Um teste também executa os casos do SQLite em ordem em uma única conexão, como faria quem estuda, para que uma aula não deixe objetos que quebrem uma aula seguinte. Os blocos SQL das aulas são gerados a partir da mesma lista de casos, e um teste verifica cada comando nos três idiomas; as linhas BEGIN, COMMIT e ROLLBACK e PRAGMA foreign_keys = ON mostradas ao redor deles não rodam como casos, porque o executor fornece a própria transação e liga as chaves estrangeiras.

## Critérios de aceite

- [x] AC-08.01 · Encerramento da Sprint 07 registrado depois do seu merge
- [x] AC-08.02 · Especificação trilíngue e escopo de evidências
- [x] AC-08.03 · Exatamente nove aulas do M06, 27 arquivos localizados
- [x] AC-08.04 · Estrutura controlada, objetivos e navegação validados
- [x] AC-08.05 · 122 IDs, caminhos e dependências preservados; 61 entradas planejadas
- [x] AC-08.06 · Restrições, chaves, ALTER, DROP, views, colunas geradas e migrações verificadas nos dois motores
- [x] AC-08.07 · Diferenças de dialeto em tipos, chaves, ALTER TABLE, dependências, views e colunas geradas explícitas
- [x] AC-08.08 · Todo comando publicado verificado e presente nos três idiomas
- [x] AC-08.09 · Três runners e job PostgreSQL aprovados com logs reais
- [x] AC-08.10 · Codex Review no HEAD exato e auditoria independente
- [x] AC-08.11 · Squash autorizado e encerramento pós-merge

Sprint 08 encerrada, 11/11 aceitos. 2026-12-14 · main `a265c00746c122c7802932546d85e1360c0f0304` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/9#issuecomment-7717920297) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49423300608).
