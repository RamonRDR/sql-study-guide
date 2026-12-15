# Sprint 12 · Segurança e integração com aplicações

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Escopo: oito aulas do M10 (24 documentos Markdown) sobre SQL injection, consultas parametrizadas, o módulo sqlite3 do Python, scripts com psql, roles e privilégios, configurações de conexão e segredos, backup e restauração, e dados sensíveis e privacidade. O contrato 0.2.0 e o dataset v1.0.0 não mudam; IDs, pré-requisitos, o inventário Extended e os 84 caminhos reservados restantes são preservados. Os payloads de injection rodam apenas contra os dados locais de prática, todo exemplo Python usa só a biblioteca padrão, nenhum exemplo contém credencial real, e o dataset é fictício, com domínios de exemplo reservados. O encerramento da Sprint 11 é registrado aqui. Sem alterações em release, catálogo de referência, banco de avaliações ou integração.

Sequência: especificação → casos fixos → conteúdo → validação e testes → CI/Codex → auditoria → squash autorizado → encerramento pós-merge. Nenhum gate é declarado antes da evidência.

## Escopo de evidências

`scripts/m10_smoke.py` executa todos os comandos SQL, scripts psql e programas Python publicados no M10. Os resultados SQL passam pelo executor de casos compartilhado, cada um em uma cópia nova do dataset: 13 casos, 8 no SQLite e 11 no PostgreSQL, incluindo as buscas injetada e escapada, prepared statements, mascaramento com as funções de texto de cada motor e uma cópia pseudonimizada com verificação de vazamento. As 12 verificações Python executam cada programa com o interpretador atual em modo isolado, numa pasta temporária com um inventory-practice.db novo, e comparam a saída exatamente; variáveis de configuração e de segredo são removidas do ambiente. VACUUM INTO e a verificação de integridade rodam em arquivos descartáveis. Sete scripts psql rodam em sessões próprias a partir de uma pasta temporária, conferindo saída, mensagens de erro e status de saída, inclusive a exportação CSV. A sessão de roles cria uma role dentro de uma transação desfeita; ela é obrigatória no contêiner fixado do PostgreSQL 16 e informada como SKIP onde a role atual não pode criar roles. pg_dump e pg_restore são documentados, não executados. Um teste verifica cada comando, script, programa e saída esperada nos três idiomas. Outros drivers, permissões de arquivo do sistema operacional e gerenciadores de segredos reais continuam não verificados.

## Critérios de aceite

- [x] AC-12.01 · Encerramento da Sprint 11 registrado
- [x] AC-12.02 · Especificação trilíngue e escopo de evidências
- [x] AC-12.03 · Exatamente oito aulas do M10, 24 arquivos localizados
- [x] AC-12.04 · Estrutura controlada, objetivos e navegação validados
- [x] AC-12.05 · 122 IDs, caminhos e dependências preservados; 28 entradas planejadas
- [x] AC-12.06 · Injection, parâmetros, mascaramento e pseudonimização conferidos nos dois motores
- [x] AC-12.07 · Programas Python, scripts psql e backups SQLite executados com saída exata
- [x] AC-12.08 · Sessão de roles obrigatória no contêiner PostgreSQL fixado, SKIP explícito nos demais
- [x] AC-12.09 · Todo exemplo publicado presente nos três idiomas; nenhuma credencial real
- [x] AC-12.10 · Codex Review no HEAD exato e auditoria independente
- [x] AC-12.11 · Squash autorizado e encerramento pós-merge

Sprint 12 encerrada, 11/11 aceitos. 2026-12-15 · main `dc6a78c0dcab7e64bc2f1e2f784523ca7cf057f8` · [Encerramento oficial](https://github.com/RamonRDR/sql-study-guide/pull/13#issuecomment-7722899910) · [CI](https://github.com/RamonRDR/sql-study-guide/actions/runs/49459255825).
