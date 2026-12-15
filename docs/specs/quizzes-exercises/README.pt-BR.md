# Sprint 15 · Quizzes e exercícios

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: as quatro entradas de prática do M13, 160 quizzes (64 Junior, 64 Mid-level, 32 Senior) e 30 exercícios SQL (12, 12, 6), guardados em curriculum/assessment-catalog.json com o seu schema 1.0.0 em schemas/assessment-catalog.schema.json, seguindo o padrão de catálogo de avaliações dos outros guias do Learning Hub. Cada registro tem um ID estável (QJ01–QS32, EJ01–ES06), formato, dificuldade, senioridade recomendada, título, enunciado ou tarefa e explicação localizados, e as aulas ou projetos publicados em que se baseia. Os quizzes são de escolha única (opções A–D), verdadeiro ou falso, ou texto curto com valores aceitos e regra exata ou sem diferenciar maiúsculas e minúsculas; 42 trazem uma consulta de verificação cujo resultado está fixado no catálogo. Os exercícios indicam as colunas esperadas, se a ordem das linhas importa, uma solução de referência por motor e as linhas esperadas exatas. As 12 páginas em quizzes/ e exercises/ são geradas a partir do catálogo e precisam ser idênticas a ele byte a byte. O contrato 0.2.0 e o dataset v1.0.0 não mudam; IDs, caminhos, dependências e o inventário Extended são preservados; perguntas técnicas e simulados continuam planejados. O encerramento da Sprint 14 é registrado aqui. Sem alterações em release ou integração.

Sequência: especificação → casos fixos → conteúdo → validação e testes → CI/Codex → auditoria → squash autorizado → encerramento pós-merge. Nenhum gate é declarado antes da evidência.

## Escopo de evidências

`python -m scripts.assessment_catalog` valida o catálogo contra o seu schema e o manifesto (sequência de IDs, orçamento por senioridade, entrada, fontes publicadas, regras de resposta e opções, todos os formatos de quiz em cada nível, verificação de texto igual à primeira resposta aceita, um comando por solução, largura das linhas) e confere que toda página gerada está atualizada. `scripts/m13_smoke.py` executa as 42 verificações de quiz e as 30 soluções de referência dos exercícios pelo executor de casos compartilhado numa cópia nova do dataset, no SQLite e no PostgreSQL; três exercícios usam uma solução diferente por motor. Exercícios sem ordem são comparados por um ORDER BY externo sobre todas as colunas. Respostas de escolha, verdadeiro ou falso e texto sem verificação são revisadas manualmente. Os resultados são evidência para as versões de motor indicadas, não uma certificação de compatibilidade; as notas são autoavaliação, não certificação.

## Critérios de aceite

- [x] AC-15.01 · Encerramento da Sprint 14 registrado
- [x] AC-15.02 · Especificação trilíngue e escopo de evidências
- [x] AC-15.03 · Catálogo e schema 1.0.0 com 160 quizzes e 30 exercícios
- [x] AC-15.04 · IDs estáveis, formatos, dificuldade e senioridade recomendada em todo registro
- [x] AC-15.05 · 122 IDs, caminhos e dependências preservados; 4 entradas planejadas
- [x] AC-15.06 · Verificações de quiz e soluções de exercícios conferidas nos dois motores com resultados exatos
- [x] AC-15.07 · Gabaritos explicam toda resposta; regras de texto são explícitas
- [x] AC-15.08 · 12 páginas geradas idênticas ao catálogo nos três idiomas
- [x] AC-15.09 · Três runners e job PostgreSQL aprovados com logs reais
- [x] AC-15.10 · Codex Review no HEAD exato e auditoria independente
- [x] AC-15.11 · Squash autorizado e encerramento pós-merge

Sprint 15 encerrada, 11/11 aceitos. 2026-12-15 · main `560bb6bf46ac1c56fda0823edfaa98680c955bfe` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/16#issuecomment-7735055364) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49539881355).
