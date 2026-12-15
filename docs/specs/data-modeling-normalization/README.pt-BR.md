# Sprint 10 · Modelagem de dados e normalização

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: oito aulas do M08 (24 documentos Markdown) sobre transformar requisitos em entidades, diagramas ER com cardinalidade e opcionalidade, relacionamentos muitos-para-muitos, primeira forma normal, segunda e terceira formas normais, BCNF e quando parar, trade-offs da desnormalização e revisão de um modelo de dados. O contrato 0.2.0 e o dataset v1.0.0 não mudam; IDs, pré-requisitos, o inventário Extended e os 132 caminhos reservados restantes são preservados. Todo modelo que uma aula constrói é um conjunto de tabelas temporárias removidas antes, e o dataset é apenas lido. Diagramas ER são blocos de texto simples. Consultas ao catálogo específicas de um motor são indicadas. O encerramento da Sprint 09 é registrado aqui. Sem alterações em release, catálogo de referência, banco de avaliações ou integração.

Sequência: especificação → casos fixos → conteúdo → validação e testes → CI/Codex → auditoria → squash autorizado → encerramento pós-merge. Nenhum gate é declarado antes da evidência.

## Escopo de evidências

`scripts/m08_smoke.py` executa todos os comandos SQL publicados no M08 pelo executor de casos compartilhado, cada um em uma cópia nova do dataset, e compara valores exatos ou mensagens de erro por motor: 34 casos, 33 no SQLite e 33 no PostgreSQL. Os casos conferem afirmações de cardinalidade contra os dados, aplicam regras um-para-um e muitos-para-muitos com chaves, mostram uma coluna-lista fora da 1FN devolvendo um falso positivo, detectam violações de dependências parciais, transitivas e de BCNF com GROUP BY e COUNT(DISTINCT), provam uma decomposição sem perdas e reconciliam um resumo desnormalizado depois de um desvio. A diferença documentada entre motores é a consulta ao catálogo de colunas que aceitam nulos, incluindo a conversão para minúsculas de nomes sem aspas no PostgreSQL. Um teste também executa os casos do SQLite em ordem em uma única conexão, como faria quem estuda. Os blocos SQL das aulas são gerados a partir da mesma lista de casos, e um teste verifica cada comando nos três idiomas; os diagramas ER são ilustrações e não são executados.

## Critérios de aceite

- [x] AC-10.01 · Encerramento da Sprint 09 registrado depois do seu merge
- [x] AC-10.02 · Especificação trilíngue e escopo de evidências
- [x] AC-10.03 · Exatamente oito aulas do M08, 24 arquivos localizados
- [x] AC-10.04 · Estrutura controlada, objetivos e navegação validados
- [x] AC-10.05 · 122 IDs, caminhos e dependências preservados; 44 entradas planejadas
- [x] AC-10.06 · Regras de modelagem e verificações de formas normais conferidas nos dois motores com tabelas temporárias
- [x] AC-10.07 · Diferenças de catálogo e conversão de identificadores explícitas
- [x] AC-10.08 · Todo comando publicado verificado e presente nos três idiomas
- [x] AC-10.09 · Três runners e job PostgreSQL aprovados com logs reais
- [x] AC-10.10 · Codex Review no HEAD exato e auditoria independente
- [x] AC-10.11 · Squash autorizado e encerramento pós-merge

Sprint 10 encerrada, 11/11 aceitos. 2026-12-15 · main `064745fca179f835933e2260aeb4f7134084bb38` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/11#issuecomment-7718870287) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49429489305).
