# Execução segura e menor privilégio

[English](0004-safe-execution.md) · [Português](0004-safe-execution.pt-BR.md) · [Español](0004-safe-execution.es.md)

Status: aceito no PR #1 (squash `d3459f1`); apenas decisões, sem alegação de implementação.

Usar bancos descartáveis (em memória ou arquivos temporários) e dados fictícios; alertar antes de comandos destrutivos como DROP, DELETE ou UPDATE sem WHERE. Consultas parametrizadas sempre que houver entrada. Smoke checks fixos; sem SQL arbitrário do estudante no CI ou em servidor; sem privilégios administrativos obrigatórios.

Revisar por meio de ADR revisado; preservar revisões anteriores.
