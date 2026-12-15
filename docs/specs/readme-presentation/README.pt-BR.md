# Sprint 21 · README e apresentação do repositório

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: a apresentação do README do repositório em três idiomas, seguindo o padrão do Git Study Guide escolhido pelo mantenedor. Os READMEs em inglês, português e espanhol abrem com um bloco centralizado: título, slogan, o banner aprovado, badges de idioma, o bloco do Learning Hub com os badges Learning Hub, Estude Python, Estude Git e Estude SQL (SQL marcado como guia atual), os links públicos do mantenedor e badges técnicos de um snapshot de CI verificado. Abaixo vêm a introdução, como estudar, pré-requisitos, uma tabela de roteiro de aprendizagem gerada a partir do manifest, o status atual, a identidade visual e a lista de recursos. Os três badges de idioma são copiados byte a byte do Git Study Guide v1.0.0. Para checar esses blocos, o QA final agora segue links e imagens HTML simples (uma tag a com href e title opcional, uma tag img com src, alt, width e height) exatamente como links e imagens Markdown, e continua recusando qualquer outra forma de link ou imagem HTML. Na paridade de estrutura, as variantes localizadas de um asset (nome-en, nome-pt-br, nome-es) e o README da raiz ou de docs/localized/ de outro repositório GitHub contam como um único destino, e uma página localizada precisa usar a própria variante de um asset localizado. O validador bootstrap também lê destinos de links e imagens HTML, e aceita um título que abre dentro de um bloco centralizado. O envio da imagem de prévia social é uma configuração do repositório que só o mantenedor pode mudar; é feito depois do merge. O encerramento da Sprint 20 é registrado aqui.

Sequência: especificação → escolha de layout → conteúdo → validação e testes → CI/Codex → auditoria → squash autorizado → encerramento pós-merge → envio da prévia social pelo mantenedor. Nenhum gate é declarado antes da evidência.

## Escopo de evidências

Os três READMEs passam pelo validador bootstrap e pelo QA final: mesma estrutura, mesmos destinos de links locais, mesmos links externos depois da regra de variantes e mesmas imagens depois da regra de variantes. tests/test_final_qa.py monta um bloco de apresentação trilíngue sintético e precisa apontar uma página localizada que usa o badge de outro idioma, uma imagem alterada ou ausente, um link para outro repositório externo, uma página localizada que aponta para uma página em inglês, um destino de link local alterado e uma âncora ausente dentro de links HTML, e precisa recusar links HTML com outros atributos ou aspas simples e imagens com manipulador de evento, sem src ou com dois atributos src. tests/test_bootstrap.py checa os destinos de links lidos de Markdown e HTML e a regra do título. Cada regra nova também foi removida uma vez para confirmar que um teste falha. Os números dos badges são um snapshot de uma execução de CI nomeada, não métricas ao vivo. Renderizadores, catálogos, schemas, o manifest, o contrato 0.2.0, o dataset v1.0.0 e o lock de referência não mudam, então o consumidor do Learning Hub continua retornando PASS. A renderização do próprio GitHub para os READMEs é inspecionada na branch publicada; estas checagens não substituem esse olhar.

## Critérios de aceite

- [x] AC-21.01 · Encerramento da Sprint 20 registrado
- [x] AC-21.02 · Especificação trilíngue
- [x] AC-21.03 · Layout escolhido pelo mantenedor: o padrão do Git Study Guide
- [x] AC-21.04 · Três READMEs com banner, badges de idioma, bloco do Learning Hub, links do mantenedor e badges técnicos
- [x] AC-21.05 · Roteiro de aprendizagem gerado a partir do manifest; números batem com os catálogos
- [x] AC-21.06 · Badges de idioma copiados byte a byte de uma versão publicada
- [x] AC-21.07 · O QA final segue links e imagens HTML simples e recusa outras formas, com as regras de variantes localizadas
- [x] AC-21.08 · Testes discriminantes para cada regra nova; o repositório passa
- [x] AC-21.09 · Renderizadores, catálogos e o lock de referência inalterados e o consumidor continua passando
- [x] AC-21.10 · Três runners e job PostgreSQL aprovados com logs reais; Codex Review no HEAD exato e auditoria independente
- [x] AC-21.11 · Squash autorizado, encerramento pós-merge e prévia social enviada pelo mantenedor

Sprint 21 encerrada, 11/11 aceitos. 2026-12-15 · main `8ed72d164dbbbb44e26b0f0943d4c7becd8f77f2` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/22#issuecomment-7747617812) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49626656479).
