# Sprint 04 · Consultas em uma tabela

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: dez aulas do M02 (30 documentos Markdown) sobre lista de colunas e aliases, filtros WHERE, filtros de NULL, IN, BETWEEN e LIKE, ORDER BY, LIMIT e OFFSET, DISTINCT, CASE, funções de texto e funções de data. O contrato 0.2.0 e o dataset v1.0.0 não mudam; IDs, pré-requisitos, o inventário Extended e os 288 caminhos reservados restantes são preservados. As aulas de NULL e de ordenação criam uma pequena tabela temporária, supplier_contacts, porque o dataset declara todas as colunas como NOT NULL. Comandos específicos de um motor são indicados. Sem alterações em release, catálogo de referência, banco de avaliações ou integração.

Sequência: especificação → casos fixos → conteúdo → validação e testes → CI/Codex → auditoria → squash autorizado → encerramento pós-merge. Nenhum gate é declarado antes da evidência.

## Escopo de evidências

`scripts/m02_smoke.py` executa todos os comandos SQL publicados no M02 pelo executor de casos compartilhado, cada um em uma cópia nova do dataset, e compara valores exatos por motor: 46 casos, 43 no SQLite e 42 no PostgreSQL. As diferenças documentadas são verificadas, não escondidas: diferenciação de maiúsculas no LIKE, posição padrão de NULL na ordenação e aritmética e formatação de datas. O SQLite roda no Ubuntu, Windows e macOS; o PostgreSQL no Ubuntu contra o container 16.x fixado e o servidor pré-instalado. Um teste verifica que cada comando aparece literalmente nos três idiomas. A formatação de exibição dos clientes e funções não citadas nas aulas continuam não verificadas.

## Critérios de aceite

- [ ] AC-04.01 · Encerramento da Sprint 03 registrado
- [ ] AC-04.02 · Especificação trilíngue e escopo de evidências
- [ ] AC-04.03 · Exatamente dez aulas do M02, 30 arquivos localizados
- [ ] AC-04.04 · Estrutura controlada, objetivos e navegação validados
- [ ] AC-04.05 · 122 IDs, caminhos e dependências preservados; 96 entradas planejadas
- [ ] AC-04.06 · Filtros, tratamento de NULL, padrões e ordenação verificados nos dois motores
- [ ] AC-04.07 · Diferenças de dialeto em LIKE, ordenação de NULL e funções de data explícitas
- [ ] AC-04.08 · Todo comando publicado verificado e presente nos três idiomas
- [ ] AC-04.09 · Três runners e job PostgreSQL aprovados com logs reais
- [ ] AC-04.10 · Codex Review no HEAD exato e auditoria independente
- [ ] AC-04.11 · Squash autorizado e encerramento pós-merge
