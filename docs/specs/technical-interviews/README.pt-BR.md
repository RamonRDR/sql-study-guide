# Sprint 16 · Entrevistas técnicas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: as perguntas de entrevista técnica do M13, 60 perguntas abertas (24 Junior, 24 Mid-level, 12 Senior) guardadas em curriculum/interview-catalog.json com o seu schema 1.0.0 em schemas/interview-catalog.schema.json, seguindo o padrão de catálogo de entrevistas dos outros guias do Learning Hub. Cada registro tem um ID estável (TJ01–TS12), dificuldade, senioridade recomendada, título, pergunta e resposta modelo localizados, uma âncora de avaliação para cada dimensão da rubrica (C correção técnica, J justificativa e trade-offs, V verificação e evidências, S segurança e comunicação), erros comuns e um aprofundamento, e cita aulas ou projetos publicados. As respostas são avaliadas por uma pessoa: 0–2 pontos por dimensão, 7–8 satisfatório, 5–6 revisar, 0–4 insuficiente, e uma recomendação insegura se sobrepõe à nota. As três páginas em interviews/questions/ são geradas a partir do catálogo e precisam ser idênticas a ele byte a byte. O contrato 0.2.0 e o dataset v1.0.0 não mudam; IDs, caminhos, dependências e o inventário Extended são preservados; os três simulados continuam planejados. O encerramento da Sprint 15 é registrado aqui. Sem alterações em release ou integração.

Sequência: especificação → casos fixos → conteúdo → validação e testes → CI/Codex → auditoria → squash autorizado → encerramento pós-merge. Nenhum gate é declarado antes da evidência.

## Escopo de evidências

`python -m scripts.interview_catalog` valida o catálogo contra o seu schema e o manifesto (sequência de IDs, orçamento por senioridade, fontes publicadas, as quatro âncoras, pelo menos um erro comum, títulos únicos, resposta modelo diferente da pergunta, a rubrica fixa) e confere que toda página gerada está atualizada. As perguntas são abertas e avaliadas por uma pessoa, então nenhum SQL é executado para elas; os fatos de SQL nas respostas modelo se apoiam em comportamentos já verificados pelas checagens do M00 ao M12. O conteúdo foi revisado manualmente quanto à precisão técnica e à prática segura. As notas são autoavaliação ou treino de entrevista, não uma nota automática, uma certificação nem uma promessa de contratação.

## Critérios de aceite

- [x] AC-16.01 · Encerramento da Sprint 15 registrado
- [x] AC-16.02 · Especificação trilíngue e escopo de evidências
- [x] AC-16.03 · Catálogo e schema 1.0.0 com 60 perguntas técnicas
- [x] AC-16.04 · IDs estáveis, dificuldade e senioridade recomendada em toda pergunta
- [x] AC-16.05 · 122 IDs, caminhos e dependências preservados; 3 entradas planejadas
- [x] AC-16.06 · Respostas modelo, âncoras C/J/V/S, erros comuns e aprofundamentos em toda pergunta
- [x] AC-16.07 · Rubrica humana com limites e prioridade da segurança explícitos
- [x] AC-16.08 · 3 páginas geradas idênticas ao catálogo nos três idiomas
- [x] AC-16.09 · Três runners e job PostgreSQL aprovados com logs reais
- [x] AC-16.10 · Codex Review no HEAD exato e auditoria independente
- [x] AC-16.11 · Squash autorizado e encerramento pós-merge

Sprint 16 encerrada, 11/11 aceitos. 2026-12-15 · main `497f09937a209e6aa256cd860d6b4d6af043e3ee` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/17#issuecomment-7737756939) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49557206529).
