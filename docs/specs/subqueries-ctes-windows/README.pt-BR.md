# Sprint 07 · Subqueries, CTEs e window functions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: dez aulas do M05 (30 documentos Markdown) sobre subqueries escalares, subqueries com IN e EXISTS, subqueries correlacionadas, tabelas derivadas, common table expressions, CTEs recursivas, fundamentos de window functions, funções de ranking, totais acumulados e frames, e LAG e LEAD. O contrato 0.2.0 e o dataset v1.0.0 não mudam; IDs, pré-requisitos, o inventário Extended e os 210 caminhos reservados restantes são preservados. A aula de NOT IN cria uma tabela temporária review_list com um NULL, e a aula de CTEs recursivas reutiliza a tabela temporária locations do M04; cada preparação remove a sua tabela antes. Resultados e erros específicos de um motor são indicados. O encerramento da Sprint 06 é registrado aqui. Sem alterações em release, catálogo de referência, banco de avaliações ou integração.

Sequência: especificação → casos fixos → conteúdo → validação e testes → CI/Codex → auditoria → squash autorizado → encerramento pós-merge. Nenhum gate é declarado antes da evidência.

## Escopo de evidências

`scripts/m05_smoke.py` executa todos os comandos SQL publicados no M05 pelo executor de casos compartilhado, cada um em uma cópia nova do dataset, e compara valores exatos ou mensagens de erro por motor: 38 casos, 37 no SQLite e 37 no PostgreSQL. As diferenças documentadas são verificadas, não escondidas: uma subquery escalar com várias linhas, que o SQLite aceita usando a primeira linha e o PostgreSQL rejeita; o tipo de AVG sobre uma tabela derivada; as mensagens de erro de uma window function no WHERE; e diferenças de dias com julianday no SQLite e subtração de DATE no PostgreSQL. O SQLite roda no Ubuntu, Windows e macOS; o PostgreSQL no Ubuntu contra o container 16.x fixado e o servidor pré-instalado. Os blocos SQL das aulas são gerados a partir da mesma lista de casos, e um teste verifica cada comando nos três idiomas. Planos de consulta e desempenho continuam não verificados.

## Critérios de aceite

- [x] AC-07.01 · Encerramento da Sprint 06 registrado depois do seu merge
- [x] AC-07.02 · Especificação trilíngue e escopo de evidências
- [x] AC-07.03 · Exatamente dez aulas do M05, 30 arquivos localizados
- [x] AC-07.04 · Estrutura controlada, objetivos e navegação validados
- [x] AC-07.05 · 122 IDs, caminhos e dependências preservados; 70 entradas planejadas
- [x] AC-07.06 · Subqueries, CTEs, recursão e window functions verificadas nos dois motores
- [x] AC-07.07 · Diferenças de dialeto em subqueries escalares, tipos de AVG, erros de janela e aritmética de datas explícitas
- [x] AC-07.08 · Todo comando publicado verificado e presente nos três idiomas
- [x] AC-07.09 · Três runners e job PostgreSQL aprovados com logs reais
- [x] AC-07.10 · Codex Review no HEAD exato e auditoria independente
- [x] AC-07.11 · Squash autorizado e encerramento pós-merge

Sprint 07 encerrada, 11/11 aceitos. 2026-12-14 · main `27e5d773e3e9eba9633c0fc4e8b462e4fbc53794` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/8#issuecomment-7717807558) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49420864972).
