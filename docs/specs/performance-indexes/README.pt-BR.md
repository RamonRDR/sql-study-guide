# Sprint 11 · Desempenho e índices

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: oito aulas do M09 (24 documentos Markdown) sobre como uma consulta é executada, leitura de planos de execução, índices B-tree, índices compostos e de cobertura, predicados compatíveis com índices, consultas N+1 e processamento em lote, paginação por chave, e estatísticas e manutenção. O contrato 0.2.0 e o dataset v1.0.0 não mudam; IDs, pré-requisitos, o inventário Extended e os 108 caminhos reservados restantes são preservados. As aulas constroem uma tabela temporária event_lab com 20000 linhas geradas, removida antes, e criam índices apenas nela; o dataset é apenas lido. Planos e estatísticas específicos de um motor são indicados. O encerramento da Sprint 10 é registrado aqui. Sem alterações em release, catálogo de referência, banco de avaliações ou integração.

Sequência: especificação → casos fixos → conteúdo → validação e testes → CI/Codex → auditoria → squash autorizado → encerramento pós-merge. Nenhum gate é declarado antes da evidência.

## Escopo de evidências

`scripts/m09_smoke.py` executa todos os comandos SQL publicados no M09. Os resultados de consultas passam pelo executor de casos compartilhado, cada um em uma cópia nova do dataset, com valores exatos ou mensagens de erro por motor: 28 casos, 25 no SQLite e 27 no PostgreSQL. As verificações de plano rodam EXPLAIN QUERY PLAN no SQLite e EXPLAIN (COSTS OFF) no PostgreSQL e conferem apenas trechos estáveis, como SCAN ou SEARCH, Seq Scan, o nome de um índice ou uma condição de índice, nunca custos ou tempos: 18 verificações, 17 no SQLite e 16 no PostgreSQL. As diferenças documentadas entre motores são conferidas: aliases no WHERE, divisão inteira por zero, o plano para um valor que atende a 90% das linhas depois do ANALYZE e o catálogo de estatísticas de cada motor. Escolhas de plano que mudam com a versão, como os skip scans do PostgreSQL 18 ou os index-only scans, são descritas mas não conferidas. Um teste também executa os casos do SQLite em ordem em uma única conexão. O VACUUM é explicado mas não executado, porque não pode rodar dentro de uma transação. Os blocos SQL das aulas são gerados a partir das mesmas definições, e um teste verifica cada comando nos três idiomas. Custos, tempos e planos com outros volumes de dados continuam não verificados.

## Critérios de aceite

- [x] AC-11.01 · Encerramento da Sprint 10 registrado
- [x] AC-11.02 · Especificação trilíngue e escopo de evidências
- [x] AC-11.03 · Exatamente oito aulas do M09, 24 arquivos localizados
- [x] AC-11.04 · Estrutura controlada, objetivos e navegação validados
- [x] AC-11.05 · 122 IDs, caminhos e dependências preservados; 36 entradas planejadas
- [x] AC-11.06 · Resultados de consultas e trechos estáveis de planos conferidos nos dois motores com uma tabela temporária de laboratório
- [x] AC-11.07 · Diferenças entre motores na resolução de aliases, divisão por zero, escolha de plano e estatísticas explícitas
- [x] AC-11.08 · Todo comando publicado verificado e presente nos três idiomas
- [x] AC-11.09 · Três runners e job PostgreSQL aprovados com logs reais
- [x] AC-11.10 · Codex Review no HEAD exato e auditoria independente
- [x] AC-11.11 · Squash autorizado e encerramento pós-merge

Sprint 11 encerrada, 11/11 aceitos. 2026-12-15 · main `05cc49e1489f3a7fb66c6eeac0744463eb55a6a3` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/12#issuecomment-7719933825) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49438178902).
