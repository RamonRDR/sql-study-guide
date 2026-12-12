# Especificação

[English](specification.md) · [Português](specification.pt-BR.md) · [Español](specification.es.md)

Meta v1.0.0, pública, MIT, guide ID `sql-study-guide`. O estudante consegue modelar um schema relacional, criá-lo com restrições de integridade, consultar, agregar e combinar dados, usar subqueries, CTEs e window functions, modificar dados dentro de transações, ler planos de execução e escolher índices, e acessar dados com segurança a partir de uma aplicação com consultas parametrizadas e menor privilégio. Evidência para a trilha Junior Python Backend: persistência relacional com integridade e consultas úteis para o projeto de estoque. SQLite 3.35+ é principal e PostgreSQL 16+ secundário; o SQL padrão é a base conceitual. Sem simulador no navegador, SQL do estudante executado em servidor, correção ou entrevistador por IA, serviço pago, Docker, Python, Git ou Terminal obrigatórios, nem modificações nos guias existentes.

Arquitetura: Markdown localizado é a fonte de aprendizagem; um manifest estruturado (Sprint 01D) descreve IDs estáveis `mNN.slug-semantico`, ordem, objetivos e pré-requisitos sob os [contratos](contracts/README.pt-BR.md) preliminares. Um dataset fictício e determinístico de estoque, o catálogo canônico de referência SQL (cerca de 100 operações lógicas em 12 categorias), bancos de avaliação, schemas e validadores evoluem em sprints próprias. Exercícios são corrigidos por comparação determinística de resultados em bancos descartáveis; a ordem só importa quando o comando a define. Consumidor confiável independente, versões exatas e lock externo na Sprint 18; rejeitar caminhos inseguros, conteúdo ausente/extra/modificado, chaves JSON duplicadas, symlinks/submódulos, versões não suportadas, IDs inválidos e referências quebradas. Nunca executar código do snapshot; staging, validação e ativação apenas de pins aprovados; manter o pin anterior e testar rollback. Marcar compatibilidade não verificada e distinguir evidências por motor, versão e sistema operacional.

Extended: 160 quizzes (64/64/32), 30 exercícios SQL (12/12/6), 60 perguntas técnicas (24/24/12), 8 projetos (3/3/2), 3 simulados (1/1/1; 30/45/60 minutos), na ordem Junior/Mid-level/Senior. 253 registros de avaliação mais 8 projetos; idiomas e variantes de dialeto não multiplicam contagens. Dificuldade e senioridade recomendada são distintas.

## Currículo planejado

- M00 Primeiros passos e fundamentos: 8
- M01 Modelo relacional e tipos de dados: 8
- M02 Consultas em uma tabela: 10
- M03 Agregação e agrupamento: 7
- M04 Joins e operações de conjunto: 9
- M05 Subqueries, CTEs e window functions: 10
- M06 Definição de dados e integridade: 9
- M07 Modificação de dados e transações: 9
- M08 Modelagem de dados e normalização: 8
- M09 Desempenho e índices: 8
- M10 Segurança e integração com aplicações: 8
- M11 Projetos práticos: 8
- M12 Referência SQL: 12
- M13 Prática e entrevistas técnicas: 8

Total: 122 entradas planejadas (94 lições, 8 projetos, 12 categorias de referência, 8 capítulos de avaliação), não concluídas.

## Projetos práticos

- Junior: Inventory Catalog Database
- Junior: Sales & Stock Reports
- Junior: Data Cleanup & Validation
- Mid-level: Order Processing with Transactions
- Mid-level: Analytics with Window Functions
- Mid-level: Schema Migration & Refactoring
- Senior: Query Performance Tuning
- Senior: Secure Data Access Layer

Todos os projetos usam o dataset fictício de estoque e exigem instruções, resultados esperados, validação e rubrica.
