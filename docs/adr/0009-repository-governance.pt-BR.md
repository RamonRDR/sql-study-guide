# Governança do repositório e CI

[English](0009-repository-governance.md) · [Português](0009-repository-governance.pt-BR.md) · [Español](0009-repository-governance.es.md)

Status: aceito no PR #1 (squash `d3459f1`); apenas decisões, sem alegação de implementação.

Cada PR: aprovação de escopo, verificação da base, branch autorizada, implementação/testes, PR, logs do Actions, Codex Review no HEAD exato, correção e revalidação de findings, Final Pre-Merge Audit separada, autorização explícita de squash, squash, verificação pós-merge de CI/commit/tree/parent/branch/proteção da main, encerramento. Sem push direto na main, auto-merge, bypass, force push ou threads de revisão abertas. Conventional Commits em inglês; autoria noreply do mantenedor; verificar metadados reais. Sinal verde não é autorização. PR de bootstrap antes dos checks obrigatórios; o administrador autoriza separadamente ruleset ativo, checks reais estritos, histórico linear, conversas resolvidas, PR obrigatório, somente squash, sem bypass, sem force/exclusão da main, exclusão automática de branches; readback antes de prosseguir. Nunca desativar checks para fazer merge.

Revisão de 2026-12-23, aceita somente após o squash autorizado: o Repository Quality é verificado e obrigatório no Ubuntu e no Windows em cada pull request e na `main`. No macOS, ele roda toda semana na `main` e manualmente antes de cada release, e não é um check obrigatório. A verificação do PostgreSQL no Ubuntu não muda. Motivo: nos repositórios dos guias, muitas vezes o GitHub não tinha runner de macOS disponível, e alguns jobs foram cancelados antes de começar. Consequência: um erro que só acontece no macOS pode ser encontrado depois de um merge. Uma release precisa de uma execução manual do commit exato aprovada nos três sistemas.

Revisar por meio de ADR revisado; preservar revisões anteriores.
