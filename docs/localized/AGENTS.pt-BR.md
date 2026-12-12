# Instruções para agentes

[English](../../AGENTS.md) · [Português](AGENTS.pt-BR.md) · [Español](AGENTS.es.md)

Cada PR: aprovação de escopo, verificação da base, branch autorizada, implementação/testes, PR, logs do Actions, Codex Review no HEAD exato, correção e revalidação de findings, Final Pre-Merge Audit separada, autorização explícita de squash, squash, verificação pós-merge de CI/commit/tree/parent/branch/proteção da main, encerramento. Sem push direto na main, auto-merge, bypass, force push ou threads de revisão abertas. Conventional Commits em inglês; autoria noreply do mantenedor; verificar metadados reais. Sinal verde não é autorização. PR de bootstrap antes dos checks obrigatórios; o administrador autoriza separadamente ruleset ativo, checks reais estritos, histórico linear, conversas resolvidas, PR obrigatório, somente squash, sem bypass, sem force/exclusão da main, exclusão automática de branches; readback antes de prosseguir. Nunca desativar checks para fazer merge.

Leia constitution e specification; use apenas ferramentas da stdlib do Python no QA. Mantenha paridade de idiomas; sem alegações geradas sem revisão, execução destrutiva fora de bancos descartáveis, dados reais, links privados do Drive ou credenciais. Preserve as releases dos guias existentes. Execute validadores, smoke checks e testes unitários; relate limitações e não fabrique resultados.
