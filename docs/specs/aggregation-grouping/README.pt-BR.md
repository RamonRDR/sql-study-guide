# Sprint 05 · Agregação e agrupamento

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: sete aulas do M03 (21 documentos Markdown) sobre funções de agregação, GROUP BY, HAVING, as formas de COUNT, agregação condicional com CASE e FILTER, armadilhas de agrupamento e relatórios de resumo em uma tabela. O contrato 0.2.0 e o dataset v1.0.0 não mudam; IDs, pré-requisitos, o inventário Extended e os 267 caminhos reservados restantes são preservados. As aulas de agregação e de COUNT criam pequenas tabelas temporárias, stock_counts e supplier_contacts, porque o dataset declara todas as colunas como NOT NULL. Resultados e erros específicos de um motor são indicados. Joins ficam no M04. Sem alterações em release, catálogo de referência, banco de avaliações ou integração.

Sequência: especificação → casos fixos → conteúdo → validação e testes → CI/Codex → auditoria → squash autorizado → encerramento pós-merge. Nenhum gate é declarado antes da evidência.

## Escopo de evidências

`scripts/m03_smoke.py` executa todos os comandos SQL publicados no M03 pelo executor de casos compartilhado, cada um em uma cópia nova do dataset, e compara valores exatos ou mensagens de erro por motor: 32 casos, todos no SQLite e no PostgreSQL. As diferenças documentadas são verificadas, não escondidas: o tipo e a exibição de AVG e ROUND, colunas soltas do SQLite que o PostgreSQL rejeita, alias no HAVING que o PostgreSQL rejeita e as mensagens de erro de uma agregação no WHERE. O SQLite roda no Ubuntu, Windows e macOS; o PostgreSQL no Ubuntu contra o container 16.x fixado e o servidor pré-instalado. Um teste verifica que cada comando aparece literalmente nos três idiomas. A formatação de exibição dos clientes e agregações não citadas nas aulas continuam não verificadas.

## Critérios de aceite

- [x] AC-05.01 · Encerramento da Sprint 04 registrado
- [x] AC-05.02 · Especificação trilíngue e escopo de evidências
- [x] AC-05.03 · Exatamente sete aulas do M03, 21 arquivos localizados
- [x] AC-05.04 · Estrutura controlada, objetivos e navegação validados
- [x] AC-05.05 · 122 IDs, caminhos e dependências preservados; 89 entradas planejadas
- [x] AC-05.06 · Agregações, tratamento de NULL, GROUP BY, HAVING e formas de COUNT verificados nos dois motores
- [x] AC-05.07 · Diferenças de dialeto em tipos de AVG, colunas soltas e alias no HAVING explícitas
- [x] AC-05.08 · Todo comando publicado verificado e presente nos três idiomas
- [x] AC-05.09 · Três runners e job PostgreSQL aprovados com logs reais
- [x] AC-05.10 · Codex Review no HEAD exato e auditoria independente
- [x] AC-05.11 · Squash autorizado e encerramento pós-merge

Sprint 05 encerrada, 11/11 aceitos. 2026-12-12 · main `27f802b53ee5ed5be210033eb7c4340c8db34d4a` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/6#issuecomment-7644302114) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/48930209471).
