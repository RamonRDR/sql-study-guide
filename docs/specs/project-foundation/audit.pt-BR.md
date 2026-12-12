# Auditoria

[English](audit.md) · [Português](audit.pt-BR.md) · [Español](audit.es.md)

Base verificada em 2026-12-12: pública, MIT, commit raiz da main com autoria noreply do mantenedor e verificado pelo GitHub, apenas README e LICENSE, 20 topics planejados, descrição e website definidos, zero PRs/execuções/releases/tags/rulesets antes do bootstrap. Readback das configurações de merge: somente squash, auto-merge desligado, exclusão automática de branches ligada, sugestão de atualização de branch ligada, wiki e discussions desligados. Configurações de permissão do Actions não legíveis pelo caminho de API desta sessão; confirmação do mantenedor pendente. Governança inicial desprotegida, como esperado. Topics serão reconciliados antes da publicação. Discovery da Sprint 00 aprovado em 2026-12-12 com perfil Extended; escopo das sprints 00–22 aprovado em lote, squash autorizado por PR. Nenhuma administração, merge, release, ativação de consumidor ou alteração em outros repositórios é autorizada por este documento. Resultados de CI, revisão, auditoria pré-merge e evidências pós-merge permanecem pendentes; sem alegação de varredura exaustiva de segredos ou de compatibilidade de motores.

- Base: `5bd6d9d71bbbba753b3e3973adc1185cdc07e061`
- Tree: `23799d59d93dc657cf15d1a8ad530c59a3749d66`
- Repository: `RamonRDR/sql-study-guide`
- Profile: Extended

O bootstrap usa a biblioteca padrão do Python apenas para mantenedores. Os comandos de smoke no CI são fixos e rodam em bancos descartáveis: SQLite em memória no Ubuntu, Windows e macOS; PostgreSQL dentro de transação revertida com tabela temporária apenas no Ubuntu. PostgreSQL no Windows e macOS, outras versões dos motores e ambientes dos estudantes não são certificados.
