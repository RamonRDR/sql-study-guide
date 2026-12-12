# Sprint 02 · Primeiros passos e fundamentos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: oito aulas do M00 (24 documentos Markdown), o dataset fictício de estoque v1.0.0 ([schema](../../../dataset/inventory/schema.sql), [seed](../../../dataset/inventory/seed.sql)) e o contrato curricular 0.2.0. IDs estáveis, pré-requisitos, o inventário Extended e os 342 caminhos reservados restantes não mudam. O inglês é canônico; PT-BR e ES compartilham objetivos, sequência e exemplos. O status do guia é in-progress enquanto só parte das entradas está publicada; entradas são planned ou published. Aulas publicadas precisam ser arquivos localizados, versionados e não vazios, com a estrutura controlada (título, linha de idiomas, dez seções isoladas, objetivos exatos, uma linha de navegação); caminhos planejados devem continuar ausentes. Sem alterações em release, catálogo de referência, banco de avaliações ou integração.

Sequência: especificação → evolução do contrato e testes de regressão → dataset → conteúdo → checks fixos → CI/Codex → auditoria → squash autorizado → encerramento pós-merge. Nenhum gate é declarado antes da evidência.

## Escopo de evidências

O smoke do M00 carrega o dataset duas vezes (a recriação precisa ser idempotente) e executa apenas os comandos SQL fixos publicados no M00, comparando valores exatos: SQLite em memória pela biblioteca padrão do Python no Ubuntu, Windows e macOS; PostgreSQL via psql no Ubuntu, em uma transação revertida no schema temporário da sessão, contra o container de serviço 16.x fixado e o servidor pré-instalado do runner. O Markdown das aulas nunca é executado. Comandos com ponto do shell sqlite3, metacomandos do psql, instaladores, clientes gráficos, PostgreSQL no Windows e macOS e a formatação dos resultados na tela continuam não verificados. As verificações de estrutura das aulas são estruturais, não uma avaliação de qualidade semântica.

## Critérios de aceite

- [x] AC-02.01 · Encerramento da Sprint 01 registrado e governança inalterada
- [x] AC-02.02 · Especificação trilíngue e escopo de evidências
- [x] AC-02.03 · Contrato 0.2.0: status de publicação do guia e das entradas
- [x] AC-02.04 · Exatamente oito aulas do M00, 24 arquivos localizados
- [x] AC-02.05 · Estrutura controlada das aulas e navegação validadas
- [x] AC-02.06 · 122 IDs, caminhos e dependências preservados; 114 entradas planejadas
- [x] AC-02.07 · Dataset fictício de estoque portável entre SQLite e PostgreSQL
- [x] AC-02.08 · Exemplos publicados batem com o smoke fixo nos dois motores
- [x] AC-02.09 · Prática descartável, sem dados reais nem credenciais
- [x] AC-02.10 · Testes negativos de publicação e contrato
- [x] AC-02.11 · Três runners e job PostgreSQL aprovados com logs reais
- [x] AC-02.12 · Codex Review no HEAD exato e auditoria independente
- [x] AC-02.13 · Squash autorizado e encerramento pós-merge

Sprint 02 encerrada, 13/13 aceitos. 2026-12-12 · main `07494f7ece75eca1f5b977294f9d609eae897fbb` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/3#issuecomment-7642603523) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/48920653759).
