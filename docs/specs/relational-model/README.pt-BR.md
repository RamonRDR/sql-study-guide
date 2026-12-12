# Sprint 03 · Modelo relacional e tipos de dados

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: oito aulas do M01 (24 documentos Markdown) sobre modelo relacional, chaves, relacionamentos, tipos de dados, afinidade e tabelas STRICT no SQLite, tipos do PostgreSQL, NULL e identificadores. O contrato 0.2.0 e o dataset v1.0.0 não mudam; IDs, pré-requisitos, o inventário Extended e os 318 caminhos reservados restantes são preservados. O inglês é canônico; PT-BR e ES compartilham objetivos, sequência e exemplos. Comandos específicos de um motor são indicados na aula. Sem alterações em release, catálogo de referência, banco de avaliações ou integração.

Sequência: especificação → casos fixos → conteúdo → validação e testes → CI/Codex → auditoria → squash autorizado → encerramento pós-merge. Nenhum gate é declarado antes da evidência.

## Escopo de evidências

`scripts/m01_smoke.py` executa todos os comandos SQL publicados no M01, pelo executor de casos compartilhado `scripts/sql_cases.py`, cada um em uma cópia nova do dataset. Ele compara valores exatos e, para comandos que precisam falhar, a mensagem de erro: chave primária duplicada, chave estrangeira órfã, rejeição por tabela STRICT no SQLite e por tipo no PostgreSQL, e identificadores entre aspas. O SQLite roda em memória no Ubuntu, Windows e macOS; o PostgreSQL roda no Ubuntu contra o container 16.x fixado e o servidor pré-instalado, dentro de savepoints ou de transações abortadas no schema temporário da sessão. Um teste verifica que cada comando aparece literalmente nos três idiomas. Tabelas STRICT exigem SQLite 3.37 ou superior, acima do mínimo 3.35 do guia; a aula avisa isso. A formatação de exibição dos clientes, os metacomandos do psql e versões do SQLite abaixo das dos runners continuam não verificados.

## Critérios de aceite

- [x] AC-03.01 · Encerramento da Sprint 02 e confirmação das configurações do Actions registrados
- [x] AC-03.02 · Especificação trilíngue e escopo de evidências
- [x] AC-03.03 · Exatamente oito aulas do M01, 24 arquivos localizados
- [x] AC-03.04 · Estrutura controlada, objetivos e navegação validados
- [x] AC-03.05 · 122 IDs, caminhos e dependências preservados; 106 entradas planejadas
- [x] AC-03.06 · Chaves e integridade referencial demonstradas com falhas esperadas
- [x] AC-03.07 · Diferenças de tipos entre SQLite e PostgreSQL explícitas
- [x] AC-03.08 · Exemplos de NULL e lógica de três valores verificados nos dois motores
- [x] AC-03.09 · Todo comando publicado verificado e presente nos três idiomas
- [x] AC-03.10 · Três runners e job PostgreSQL aprovados com logs reais
- [x] AC-03.11 · Codex Review no HEAD exato e auditoria independente
- [x] AC-03.12 · Squash autorizado e encerramento pós-merge

Sprint 03 encerrada, 12/12 aceitos. 2026-12-12 · main `9046da590d974b096e08003ec998842742449cfe` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/4#issuecomment-7643516019) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/48925752483).
