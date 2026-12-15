# Sprint 13 · Projetos práticos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: os oito projetos práticos do M11 (24 documentos Markdown em projects/): banco de catálogo de estoque, relatórios de vendas e estoque, limpeza e validação de dados, processamento de pedidos com transações, análises com window functions, migração e refatoração de schema, otimização de desempenho de consultas e uma camada segura de acesso a dados. Cada projeto tem cenário, tarefas, resultados esperados, validação, solução de referência e rubrica com pesos, como exige a especificação da fundação. O contrato 0.2.0 e o dataset v1.0.0 não mudam; IDs, pré-requisitos, senioridades (3 Junior, 3 Mid-level, 2 Senior), o inventário Extended e os 60 caminhos reservados restantes são preservados. Os projetos criam apenas as próprias tabelas, removidas antes, e usam dados fictícios com domínios de exemplo reservados. O encerramento da Sprint 12 é registrado aqui. Sem alterações em release, catálogo de referência, banco de avaliações ou integração.

Sequência: especificação → casos fixos → conteúdo → validação e testes → CI/Codex → auditoria → squash autorizado → encerramento pós-merge. Nenhum gate é declarado antes da evidência.

## Escopo de evidências

`scripts/m11_smoke.py` executa todos os comandos, scripts e arquivos Python publicados nos projetos. As consultas de validação passam pelo executor de casos compartilhado depois da solução de referência, cada uma em uma cópia nova do dataset: 37 casos nos dois motores, incluindo as proteções por restrição, a conciliação de três totais de receita, a limpeza com os seus rejeitados, a migração sem perdas e a sua reversão, e os resultados antes e depois das consultas otimizadas. Duas verificações de reinício provam que o dataset pode ser recarregado depois das etapas de limpeza que os projetos publicam. Cinco verificações de plano conferem trechos estáveis, nunca custos ou tempos. As transações de pedidos rodam como uma sessão num arquivo SQLite descartável e numa sessão psql desfeita, conferindo a linha do RETURNING, o CHECK que falha, o rollback e o estoque final. A camada Python de acesso a dados roda a partir de uma pasta temporária, com saída exata. A sessão de roles do PostgreSQL é obrigatória no contêiner fixado do PostgreSQL 16 e informada como SKIP onde a role atual não pode criar roles. Um teste verifica o modelo dos projetos e cada comando, arquivo e saída esperada nos três idiomas. As soluções dos alunos são avaliadas pelas consultas de validação e rubricas publicadas, não pela CI.

## Critérios de aceite

- [x] AC-13.01 · Encerramento da Sprint 12 registrado
- [x] AC-13.02 · Especificação trilíngue e escopo de evidências
- [x] AC-13.03 · Exatamente oito projetos do M11, 24 arquivos localizados
- [x] AC-13.04 · Cenário, tarefas, resultados esperados, validação, solução de referência e rubrica em todo projeto
- [x] AC-13.05 · 122 IDs, caminhos, dependências e senioridades preservados; 20 entradas planejadas
- [x] AC-13.06 · Soluções de referência e consultas de validação conferidas nos dois motores
- [x] AC-13.07 · Transações, planos, camada Python e roles verificados, com regras de SKIP explícitas
- [x] AC-13.08 · Todo comando e arquivo publicado presente nos três idiomas
- [x] AC-13.09 · Três runners e job PostgreSQL aprovados com logs reais
- [x] AC-13.10 · Codex Review no HEAD exato e auditoria independente
- [x] AC-13.11 · Squash autorizado e encerramento pós-merge

Sprint 13 encerrada, 11/11 aceitos. 2026-12-15 · main `0dffddb83579a6ba0b04f922dedf7d47773fee31` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/14#issuecomment-7723121576) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49460809656).
