# Sprint 06 · Joins e operações de conjunto

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: nove aulas do M04 (27 documentos Markdown) sobre por que joins existem, INNER JOIN, LEFT JOIN, RIGHT e FULL OUTER JOIN, self joins, CROSS JOIN, semi-joins e anti-joins, UNION, INTERSECT e EXCEPT, e joins com agregação. O contrato 0.2.0 e o dataset v1.0.0 não mudam; IDs, pré-requisitos, o inventário Extended e os 240 caminhos reservados restantes são preservados. As aulas de self join e de FULL OUTER JOIN criam pequenas tabelas temporárias, locations, shelf_count e system_count, porque o dataset não tem hierarquia nem uma segunda contagem; cada preparação remove a sua tabela antes para poder ser executada de novo. Resultados e erros específicos de um motor são indicados. Sem alterações em release, catálogo de referência, banco de avaliações ou integração.

Sequência: especificação → casos fixos → conteúdo → validação e testes → CI/Codex → auditoria → squash autorizado → encerramento pós-merge. Nenhum gate é declarado antes da evidência.

## Escopo de evidências

`scripts/m04_smoke.py` executa todos os comandos SQL publicados no M04 pelo executor de casos compartilhado, cada um em uma cópia nova do dataset, e compara valores exatos ou mensagens de erro por motor: 39 casos, todos no SQLite e no PostgreSQL. As diferenças documentadas são verificadas, não escondidas: as mensagens de coluna ambígua, o INTERSECT ALL, que só o PostgreSQL aceita, e RIGHT e FULL OUTER JOIN, que o SQLite suporta a partir da 3.39.0; em um SQLite mais antigo o smoke espera o erro documentado. O SQLite roda no Ubuntu, Windows e macOS; o PostgreSQL no Ubuntu contra o container 16.x fixado e o servidor pré-instalado. Um teste verifica que cada comando aparece literalmente nos três idiomas; os blocos SQL das aulas são gerados a partir da mesma lista de casos. A formatação de exibição dos clientes e os planos de consulta continuam não verificados.

## Critérios de aceite

- [x] AC-06.01 · Encerramento da Sprint 05 registrado
- [x] AC-06.02 · Especificação trilíngue e escopo de evidências
- [x] AC-06.03 · Exatamente nove aulas do M04, 27 arquivos localizados
- [x] AC-06.04 · Estrutura controlada, objetivos e navegação validados
- [x] AC-06.05 · 122 IDs, caminhos e dependências preservados; 80 entradas planejadas
- [x] AC-06.06 · Joins inner, outer, self, cross, semi e anti e operações de conjunto verificados nos dois motores
- [x] AC-06.07 · Diferenças de dialeto no suporte a outer joins, INTERSECT ALL e mensagens de erro explícitas
- [x] AC-06.08 · Todo comando publicado verificado e presente nos três idiomas
- [x] AC-06.09 · Três runners e job PostgreSQL aprovados com logs reais
- [x] AC-06.10 · Codex Review no HEAD exato e auditoria independente
- [x] AC-06.11 · Squash autorizado e encerramento pós-merge

Sprint 06 encerrada, 11/11 aceitos. 2026-12-13 · main `ca1d3ac728ce85738b603cc7df89b55e891c447b` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/7#issuecomment-7677447308) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49143911401).
