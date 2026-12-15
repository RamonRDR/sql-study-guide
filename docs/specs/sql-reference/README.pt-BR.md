# Sprint 14 · Referência SQL

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: a referência SQL do M12, um catálogo canônico de 100 operações lógicas nas 12 categorias aprovadas (12, 8, 10, 8, 10, 6, 8, 10, 6, 10, 6, 6), guardado em curriculum/reference-catalog.json com o seu schema 1.0.0 em schemas/reference-catalog.schema.json, seguindo o padrão de catálogo dos outros guias do Learning Hub. Cada operação tem um ID de intenção estável, título, intenção e efeito localizados, as aulas relacionadas e três variantes: a forma em SQL padrão (ou uma declaração explícita de que nenhuma forma padrão é afirmada), SQLite e PostgreSQL. Uma variante de motor é verified (exemplo e resultado esperado), documentary (sintaxe com a aula cujas verificações a cobrem, ou nenhuma) ou unsupported (com uma nota). As 36 páginas em reference/ são geradas a partir do catálogo e precisam ser idênticas a ele byte a byte. O contrato 0.2.0 e o dataset v1.0.0 não mudam; IDs, caminhos, dependências, o inventário Extended e os 24 caminhos reservados restantes são preservados. O encerramento da Sprint 13 é registrado aqui. Sem alterações em release, banco de avaliações ou integração.

Sequência: especificação → casos fixos → conteúdo → validação e testes → CI/Codex → auditoria → squash autorizado → encerramento pós-merge. Nenhum gate é declarado antes da evidência.

## Escopo de evidências

`python -m scripts.reference_catalog` valida o catálogo contra o seu schema e o manifesto (ordem das categorias, orçamento de operações, IDs estáveis, fontes e evidências em aulas publicadas, regras das variantes) e confere que toda página gerada está atualizada. `scripts/m12_smoke.py` executa toda variante verified pelo executor de casos compartilhado numa cópia nova do dataset: 89 variantes no SQLite e 91 no PostgreSQL, incluindo erros de restrição esperados. Variantes idênticas compartilham um caso. Variantes documentary não são executadas: o controle de transações é coberto pelas sessões do M07, planos e estatísticas pelas verificações de plano do M09, roles pela sessão de roles do M10 e VACUUM INTO pela verificação de arquivo do M10; o pg_dump é apenas documentado. Os resultados são evidência para as versões de motor indicadas, não uma certificação de compatibilidade.

## Critérios de aceite

- [x] AC-14.01 · Encerramento da Sprint 13 registrado
- [x] AC-14.02 · Especificação trilíngue e escopo de evidências
- [x] AC-14.03 · Catálogo e schema 1.0.0 com 100 operações em 12 categorias
- [x] AC-14.04 · Variantes padrão, SQLite e PostgreSQL com status explícito em toda operação
- [x] AC-14.05 · 122 IDs, caminhos e dependências preservados; 8 entradas planejadas
- [x] AC-14.06 · Variantes verified conferidas nos dois motores com resultados exatos
- [x] AC-14.07 · Variantes documentary e unsupported indicam a evidência ou uma nota
- [x] AC-14.08 · 36 páginas geradas idênticas ao catálogo nos três idiomas
- [x] AC-14.09 · Três runners e job PostgreSQL aprovados com logs reais
- [x] AC-14.10 · Codex Review no HEAD exato e auditoria independente
- [x] AC-14.11 · Squash autorizado e encerramento pós-merge

Sprint 14 encerrada, 11/11 aceitos. 2026-12-15 · main `3a68c3aaf03aead5812203bd43449e4abc3e372d` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/15#issuecomment-7723727120) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49464624681).
