# Sprint 20 · Identidade visual

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: a identidade visual V1 do SQL Study Guide, seguindo o padrão de guia de estudo do Learning Hub usado no Git Study Guide. O mantenedor escolheu o símbolo (um cilindro de banco de dados) e a cor de acento (âmbar #F5B416) entre opções desenhadas e aprovou a arte completa numa prancha de revisão. Acrescenta docs/assets/learning-hub com um logo, um símbolo nas variantes escura, clara e duas monocromáticas, um banner, uma prévia social do repositório, um card do guia, badges Estude SQL em três idiomas, exports PNG em tamanho nativo e um README de assets trilíngue. O texto é feito de glifos Inter em contorno, então nenhuma fonte é necessária. Nove badges compartilhados são copiados byte a byte: os badges de estudo de Git e Python do Git Study Guide v1.0.0 e os badges do Learning Hub do Learning Hub v1.0.0. tests/test_visual_identity.py checa os assets. A colocação no README e a configuração da prévia social no GitHub pertencem à Sprint 21. Renderizadores, catálogos, schemas, o manifest, o contrato 0.2.0, o dataset v1.0.0 e o lock de referência não mudam. O encerramento da Sprint 19 é registrado aqui.

Sequência: especificação → opções de arte → aprovação do mantenedor → assets → validação e testes → CI/Codex → auditoria → squash autorizado → encerramento pós-merge. Nenhum gate é declarado antes da evidência.

## Escopo de evidências

tests/test_visual_identity.py exige o inventário exato de assets. Todo SVG original precisa ser lido como SVG, ter um título acessível, um viewBox igual ao seu tamanho, texto em contorno e nenhum script, link, imagem externa, estilo, manipulador de evento ou URL externa. Todo export PNG precisa ter o tamanho do seu SVG. Os badges compartilhados precisam manter o SHA-256 fixado e passar pelas mesmas checagens de segurança; o badge compartilhado de Python usa texto vivo e é mantido sem mudança. O símbolo precisa usar o âmbar aprovado e o cyan compartilhado, e cada badge Estude SQL precisa trazer seu rótulo localizado. Os números do card precisam bater com o manifest e os catálogos: 14 módulos, 100 operações de referência, 8 projetos e 160 quizzes. Um caso sintético mostra que cada checagem de segurança recusa entrada ruim. O consumidor do Learning Hub continua retornando PASS para o lock de referência, porque nenhum renderizador, catálogo ou schema mudou. Essas checagens provam inventário, segurança e números; a aparência foi aprovada pelo mantenedor na prancha de revisão, e a renderização no GitHub desktop e mobile é conferida na Sprint 21.

## Critérios de aceite

- [x] AC-20.01 · Encerramento da Sprint 19 registrado
- [x] AC-20.02 · Especificação trilíngue
- [x] AC-20.03 · Símbolo e cor de acento escolhidos pelo mantenedor entre opções desenhadas
- [x] AC-20.04 · Arte completa aprovada pelo mantenedor numa prancha de revisão
- [x] AC-20.05 · Logo, variantes do símbolo, banner, prévia social, card e badges Estude SQL em SVG com exports PNG em tamanho nativo
- [x] AC-20.06 · Badges compartilhados copiados byte a byte de versões publicadas
- [x] AC-20.07 · README de assets trilíngue com notas de licença, fonte e marca e nenhum link privado
- [x] AC-20.08 · Testes de inventário, segurança dos SVGs, tamanhos, cores, rótulos localizados e números dos catálogos; o repositório passa
- [x] AC-20.09 · Renderizadores, catálogos e o lock de referência inalterados e o consumidor continua passando
- [x] AC-20.10 · Três runners e job PostgreSQL aprovados com logs reais; Codex Review no HEAD exato e auditoria independente
- [x] AC-20.11 · Squash autorizado e encerramento pós-merge

Sprint 20 encerrada, 11/11 aceitos. 2026-12-15 · main `a850d0cb41a10117ed8d00bbe05f93196db20892` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/21#issuecomment-7745063407) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49607403756).
