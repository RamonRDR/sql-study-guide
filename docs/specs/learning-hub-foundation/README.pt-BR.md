# Sprint 18 · Fundação Learning Hub

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md) · [Contrato de integração](integration-contract.pt-BR.md) · [Handoff](handoff.pt-BR.md)

Escopo: uma fundação do lado do guia para um futuro consumidor do Learning Hub, sem alterar nenhum outro repositório. Acrescenta um lock de revisão externo (schemas/revision-lock.schema.json 1.0.0), um lock de referência que fixa o commit de encerramento da Sprint 17 (tests/fixtures/learning-hub/reference-lock.json), um consumidor de referência offline e somente leitura (scripts/learning_hub_consumer.py) com seus testes, e o contrato de integração e o handoff localizados neste diretório. O job de qualidade do CI faz checkout do histórico completo para que o commit fixado esteja presente e roda o consumidor contra o lock de referência. O lock de referência é um fixture, não um lock ativo de registro ou de site: o registro do Learning Hub hoje lista só os adaptadores python e git, e incluir este guia ali, uma release, uma tag, links recíprocos ou qualquer site ou runtime exigem aprovação separada. O conteúdo do currículo, os catálogos, os schemas, o contrato 0.2.0 e o dataset v1.0.0 não mudam. O encerramento da Sprint 17 é registrado aqui.

Sequência: especificação → casos fixos → conteúdo → validação e testes → CI/Codex → auditoria → squash autorizado → encerramento pós-merge. Nenhum gate é declarado antes da evidência.

## Escopo de evidências

tests/test_learning_hub_consumer.py roda o consumidor neste repositório e num clone novo com o lock de referência real, e em commits sintéticos montados com plumbing do Git num clone temporário: locks inválidos (campos ausentes ou extras, IDs abreviados ou em maiúsculas, versões sem suporte, caminhos de blob errados, chaves duplicadas, JSON inválido, constantes não finitas, tamanho excessivo, aninhamento profundo), falhas de objeto (commit ausente, tree no lugar de commit, tree misturada, cabeçalhos de commit malformados), trees inseguras (symlink, modo executável, colisão de maiúsculas, nomes inseguros ou não ASCII, um nome reservado do Windows, um blob grande demais, um arquivo fixado ausente, e diretórios vazios com nome inseguro, reservado, em colisão ou profundo demais) e falhas de conteúdo (uma página gerada desatualizada, um catálogo sem as páginas regeneradas, um schema alterado, divergência de versão, um link local quebrado, UTF-8 inválido, uma página publicada removida, um manifest com aninhamento profundo). Links para a raiz do snapshot (`.` e `./`) continuam válidos. Uma seleção local ao teste mostra o rollback: um candidato inválido mantém o lock aprovado, um candidato sintético válido só é selecionado depois do PASS e selecionar de novo o lock aprovado o restaura. Os objetos, refs e a árvore de trabalho do repositório não mudam com uma execução. Isso prova as checagens do consumidor em casos fixos; não é um sandbox contra código hostil, uma verificação de assinatura nem um rollback de produção.

## Critérios de aceite

- [x] AC-18.01 · Encerramento da Sprint 17 registrado
- [x] AC-18.02 · Especificação, contrato de integração e handoff trilíngues
- [x] AC-18.03 · Schema do lock de revisão 1.0.0 com forma estrita, versões exatas e 12 caminhos fixados
- [x] AC-18.04 · O lock de referência fixa o commit e a tree de encerramento da Sprint 17; não é ativo nem autorreferente
- [x] AC-18.05 · Consumidor offline e somente leitura: schemas confiáveis, identidade de objetos brutos, sem fetch, checkout, replacement nem execução
- [x] AC-18.06 · Checagens da tree completa: só arquivos regulares, caminhos seguros sem colisão e limites de tamanho
- [x] AC-18.07 · Validadores confiáveis e páginas geradas byte a byte em memória; links locais resolvidos
- [x] AC-18.08 · Testes negativos discriminantes, repositório que não muda e rollback local ao teste
- [x] AC-18.09 · Currículo, catálogos, schemas e outros repositórios inalterados; sem registro, release nem tag
- [x] AC-18.10 · Três runners e job PostgreSQL aprovados com logs reais; Codex Review no HEAD exato e auditoria independente
- [x] AC-18.11 · Squash autorizado e encerramento pós-merge

Sprint 18 encerrada, 11/11 aceitos. 2026-12-15 · main `4d83a4988cc883602226e7c4afc22adcc441784d` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/19#issuecomment-7740197646) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49574316155).
