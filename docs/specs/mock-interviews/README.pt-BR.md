# Sprint 17 · Simulados de entrevista

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: os três simulados de entrevista do M13, Junior (30 minutos), Mid-level (45) e Senior (60), guardados em curriculum/mock-catalog.json com o seu schema 1.0.0 em schemas/mock-catalog.schema.json, seguindo o padrão de catálogo de simulados dos outros guias do Learning Hub. Cada simulado tem um ID estável (MJ01, MM01, MS01), dificuldade, senioridade recomendada, objetivo e cenário localizados, e uma agenda de abertura, três rodadas cronometradas e encerramento que soma a sua duração. Cada rodada tem um ID estável, fontes em aulas ou projetos publicados, uma pergunta, um aprofundamento, uma resposta modelo, uma resposta esperada ao aprofundamento, uma âncora de avaliação para cada dimensão da rubrica (C correção técnica, J justificativa e trade-offs, V verificação e evidências, S segurança e comunicação) e erros comuns. Uma pessoa pontua cada rodada de 0 a 8 e a sessão de 0 a 24: 21–24 satisfatório, 15–20 revisar, 0–14 insuficiente, e uma proposta criticamente insegura torna a sessão insuficiente qualquer que seja a nota. As nove páginas em interviews/mocks/ são geradas a partir do catálogo e precisam ser idênticas a ele byte a byte. Com os simulados, as 122 entradas do manifesto ficam publicadas e o status do guia passa a publicado; é um status do currículo, não uma release. O contrato 0.2.0 e o dataset v1.0.0 não mudam; IDs, caminhos, dependências e o inventário Extended são preservados. O encerramento da Sprint 16 é registrado aqui. Sem alterações em release, tag ou integração.

Sequência: especificação → casos fixos → conteúdo → validação e testes → CI/Codex → auditoria → squash autorizado → encerramento pós-merge. Nenhum gate é declarado antes da evidência.

## Escopo de evidências

`python -m scripts.mock_catalog` valida o catálogo contra o seu schema e o manifesto (um simulado por nível com a duração do inventário e a dificuldade da entrada, IDs e ordem das rodadas, minutos da agenda que somam a duração, fontes publicadas, as quatro âncoras, pelo menos um erro comum, títulos de rodada únicos, resposta modelo diferente da pergunta, a aritmética da rubrica) e confere que toda página gerada está atualizada. Os simulados são abertos e avaliados por uma pessoa, então nenhum SQL é executado para eles; os fatos de SQL nas respostas modelo se apoiam em comportamentos já verificados pelas checagens do M00 ao M12 e em fatos do dataset conferidos com o seed. O conteúdo foi revisado manualmente quanto à precisão técnica e à prática segura. As notas são autoavaliação ou treino de entrevista, não uma nota automática, uma certificação nem uma promessa de contratação.

## Critérios de aceite

- [x] AC-17.01 · Encerramento da Sprint 16 registrado
- [x] AC-17.02 · Especificação trilíngue e escopo de evidências
- [x] AC-17.03 · Catálogo e schema 1.0.0 com 3 simulados cronometrados
- [x] AC-17.04 · IDs estáveis, dificuldade, senioridade recomendada e agendas de 30/45/60 minutos
- [x] AC-17.05 · 122 IDs, caminhos e dependências preservados; todas as entradas publicadas
- [x] AC-17.06 · Três rodadas por simulado com perguntas, aprofundamentos, respostas modelo, âncoras C/J/V/S e erros comuns
- [x] AC-17.07 · Rubrica da sessão com limites e veto crítico de segurança explícitos
- [x] AC-17.08 · 9 páginas geradas idênticas ao catálogo nos três idiomas
- [x] AC-17.09 · Três runners e job PostgreSQL aprovados com logs reais
- [x] AC-17.10 · Codex Review no HEAD exato e auditoria independente
- [x] AC-17.11 · Squash autorizado e encerramento pós-merge

Sprint 17 encerrada, 11/11 aceitos. 2026-12-15 · main `711f4c9cb4dfdfb12d079996c107b9077f29d63d` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/18#issuecomment-7738637271) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49563300611).
