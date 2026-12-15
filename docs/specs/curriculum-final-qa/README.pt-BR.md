# Sprint 19 · QA final do currículo

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: uma passada final de qualidade em todo o currículo publicado, sem conteúdo novo. Acrescenta `scripts/final_qa.py`, seus testes e um passo de CI. Toda página Markdown rastreada é checada quanto à paridade de idiomas: uma página em inglês tem suas páginas em português e espanhol, e os arquivos comunitários da raiz são localizados em docs/localized/; os dois templates do GitHub em .github/ ficam isentos porque o GitHub os lê só em inglês. Toda âncora local de título precisa resolver, para títulos ATX com até três espaços de recuo e para títulos setext. Fora de código (incluindo trechos de código em linha), qualquer sintaxe de link além de links em linha simples e imagens em linha sem título é recusada, porque as checagens de links não conseguiriam segui-la: links com título, por referência, entre sinais de menor e maior ou em várias linhas, definições de referência, autolinks e links HTML crus, e imagens locais precisam ser arquivos rastreados. Uma página localizada precisa apontar para a versão no mesmo idioma de outra página; os seletores de idioma são a exceção. Cada página trilíngue precisa manter a estrutura do inglês: níveis de título, blocos de código byte a byte (só o marcador de resultado vazio de um bloco de resultado em texto é traduzido), o número de linhas de texto não vazias, linhas de tabela, itens de lista (qualquer marcador, inclusive dentro de citações), destinos de links locais, links externos e imagens; cercas contam como código atrás de qualquer recuo, marcador de citação ou de lista, e texto recuado por quatro espaços ou uma tabulação é recusado, porque um bloco de código recuado escaparia da comparação de código. Uma revisão manual conferiu o inventário declarado com o manifest e os catálogos. Uma correção de consistência: a página PT/ES do projeto de migração de schema agora usa o mesmo marcador localizado de resultado vazio das páginas geradas de exercícios. Renderizadores, catálogos, schemas, o manifest, o contrato 0.2.0, o dataset v1.0.0 e o lock de referência não mudam. O encerramento da Sprint 18 é registrado aqui.

Sequência: especificação → casos fixos → conteúdo → validação e testes → CI/Codex → auditoria → squash autorizado → encerramento pós-merge. Nenhum gate é declarado antes da evidência.

## Escopo de evidências

`python -m scripts.final_qa` checa os 506 arquivos Markdown rastreados. tests/test_final_qa.py o roda neste repositório e numa pequena árvore trilíngue sintética. Precisam ser apontados: um idioma ausente, uma âncora ausente ou de título repetido, uma âncora para outra página e uma página localizada que aponta para a versão em inglês de outra página. Também precisam ser apontados uma mudança em qualquer uma das oito chaves de estrutura num único idioma, um marcador de resultado vazio no idioma errado, sem tradução ou fora de um bloco de resultado em texto, um exemplo SQL alterado dentro de uma cerca recuada, uma forma de link sem suporte e uma imagem ausente ou alterada; código dentro de cercas é ignorado para links e títulos. A revisão manual constatou que o inventário declarado no README, no ADR e nos objetivos das páginas bate com o manifest e os catálogos: 14 módulos, 122 entradas, 100 operações de referência, 160 quizzes, 30 exercícios, 60 perguntas técnicas, 3 simulados e 8 projetos, com 253 registros de avaliação. Também constatou que todo link com fragmento aponta para páginas externas de encerramento ou CI, então nenhuma âncora interna está em uso ainda; a checagem de âncoras protege conteúdo futuro. O consumidor do Learning Hub continua retornando PASS para o lock de referência, porque nenhum renderizador, catálogo ou schema mudou. Essas checagens provam estrutura e links em casos fixos; não substituem uma pessoa lendo para conferir sentido ou qualidade da tradução.

## Critérios de aceite

- [x] AC-19.01 · Encerramento da Sprint 18 registrado
- [x] AC-19.02 · Especificação trilíngue
- [x] AC-19.03 · Paridade de idiomas para toda página Markdown rastreada, com isenções documentadas
- [x] AC-19.04 · Âncoras de título resolvem e páginas localizadas apontam para páginas do mesmo idioma
- [x] AC-19.05 · Paridade estrutural: níveis de título, código idêntico, tabelas, listas e links
- [x] AC-19.06 · O inventário declarado bate com o manifest e os catálogos
- [x] AC-19.07 · Correção de consistência limitada ao marcador de resultado vazio da página do projeto; renderizadores, catálogos e o lock de referência inalterados e o consumidor continua passando
- [x] AC-19.08 · Testes sintéticos discriminantes para cada checagem; o repositório passa
- [x] AC-19.09 · O handoff documenta como mudanças de ferramentas afetam pins antigos
- [x] AC-19.10 · Três runners e job PostgreSQL aprovados com logs reais; Codex Review no HEAD exato e auditoria independente
- [x] AC-19.11 · Squash autorizado e encerramento pós-merge

Sprint 19 encerrada, 11/11 aceitos. 2026-12-15 · main `f702ae62602e56c8871efad20053881a78816104` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/20#issuecomment-7741606235) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49583060310).
