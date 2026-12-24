<div align="center">

# SQL Study Guide

### Estude. Entenda. Pratique.

<img src="../../docs/assets/learning-hub/banner.png" alt="Ramon Rodriguez Learning Hub, SQL Study Guide. Cilindro de banco de dados âmbar dentro de um hexágono cyan com chaves de código e livro aberto. Estude. Entenda. Pratique." width="100%" />

<p align="center"><strong>Escolha seu idioma</strong><br/><sub>Disponível em 3 idiomas</sub></p>
<p align="center">
  <a href="../../README.md"><img src="../../docs/assets/language-badges/language-en-v2.svg" alt="English (EN)" width="207" height="34" /></a>
  <a href="README.pt-BR.md"><img src="../../docs/assets/language-badges/language-pt-br-v2.svg" alt="Português do Brasil (PT-BR)" width="207" height="34" /></a>
  <a href="README.es.md"><img src="../../docs/assets/language-badges/language-es-v2.svg" alt="Español (ES)" width="207" height="34" /></a>
</p>

<!-- learning-hub:start -->
<p align="center"><strong>Ramon Rodriguez Learning Hub</strong><br/><sub>Estude. Entenda. Pratique.</sub></p>
<p align="center"><a href="https://github.com/RamonRDR/learning-hub/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/badge-pt-br.svg" alt="Explore o Learning Hub" width="207" height="34" /></a></p>
<p align="center">
  <a href="https://github.com/RamonRDR/python-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-python-pt-br.svg" alt="Estude Python" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/git-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-git-pt-br.svg" alt="Estude Git" width="207" height="34" /></a>
  <a href="README.pt-BR.md" title="Guia atual"><img src="../assets/learning-hub/study-sql-pt-br.svg" alt="Estude SQL (Guia atual)" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/terminal-cli-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-terminal-pt-br.svg" alt="Estude Terminal" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/http-api-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-http-api-pt-br.svg" alt="Estude HTTP &amp; API" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/fastapi-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-fastapi-pt-br.svg" alt="Estude FastAPI" width="207" height="34" /></a>
  <a href="https://github.com/RamonRDR/software-testing-study-guide/blob/main/docs/localized/README.pt-BR.md"><img src="../assets/learning-hub/study-software-testing-pt-br.svg" alt="Estude Software Testing" width="207" height="34" /></a>
  <br/><sub>Guia atual: SQL</sub>
</p>
<p align="center"><a href="../specs/learning-hub-foundation/related-guides.pt-BR.md">Temas de estudo relacionados: SQL, Python, Git, Terminal, HTTP &amp; API, FastAPI e Software Testing</a></p>
<!-- learning-hub:end -->

<p align="center"><sub>Criado e mantido por Ramon Rodriguez</sub></p>
<p align="center">
  <a href="https://www.linkedin.com/in/ramon-e-rodriguez/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-0A66C2" /></a>
  <a href="https://ramonrodriguez.com.br/"><img alt="Portfolio" src="https://img.shields.io/badge/Portfolio-334155" /></a>
  <a href="https://rdrlabs.com.br/"><img alt="RDR Labs" src="https://img.shields.io/badge/RDR%20Labs-0F766E" /></a>
  <a href="https://github.com/RamonRDR"><img alt="GitHub" src="https://img.shields.io/badge/GitHub-24292F" /></a>
</p>

<hr />

<!-- technical-badges:start -->
<p align="center"><strong>Tecnologia e integração contínua</strong></p>
<p align="center">
  <a href="../../modules/m00/installing-sqlite/README.pt-BR.md"><img alt="SQLite 3.35+ Primary" src="https://img.shields.io/badge/SQLite-3.35%2B%20primary-B07A00" /></a>
  <a href="../../modules/m00/installing-postgresql/README.pt-BR.md"><img alt="PostgreSQL 16+ Secondary" src="https://img.shields.io/badge/PostgreSQL-16%2B%20secondary-336791" /></a>
  <a href="../../LICENSE"><img alt="License MIT" src="https://img.shields.io/badge/License-MIT-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/sql-study-guide/actions/workflows/quality.yml"><img alt="GitHub Actions Quality" src="https://github.com/RamonRDR/sql-study-guide/actions/workflows/quality.yml/badge.svg?branch=main" /></a>
</p>

<hr />

<p align="center"><strong>Ferramentas e dependências</strong></p>
<p align="center">
  <a href="CONTRIBUTING.pt-BR.md"><img alt="Python 3.12 CI" src="https://img.shields.io/badge/Python-3.12%20CI-3776AB" /></a>
  <a href="CONTRIBUTING.pt-BR.md"><img alt="Python stdlib QA" src="https://img.shields.io/badge/Python%20stdlib-QA-3776AB" /></a>
  <img alt="SQLite CLI Local practice" src="https://img.shields.io/badge/SQLite%20CLI-Local%20practice-B07A00" />
  <img alt="psql Optional" src="https://img.shields.io/badge/psql-Optional-336791" />
</p>

<hr />

<p align="center"><strong>Testes e execução</strong></p>
<p align="center">
  <a href="https://github.com/RamonRDR/sql-study-guide/actions/runs/49626656479"><img alt="Ubuntu 192 tests PASS" src="https://img.shields.io/badge/Ubuntu-192%20tests%20PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/sql-study-guide/actions/runs/49626656479"><img alt="Windows 192 tests PASS" src="https://img.shields.io/badge/Windows-192%20tests%20PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/sql-study-guide/actions/runs/49626656479"><img alt="PostgreSQL smoke PASS" src="https://img.shields.io/badge/PostgreSQL%20smoke-PASS-2E7D32" /></a>
</p>

<hr />

<p align="center"><strong>Documentação e integridade do repositório</strong></p>
<p align="center">
  <img alt="Documentation EN · PT-BR · ES" src="https://img.shields.io/badge/Documentation-EN%20%C2%B7%20PT--BR%20%C2%B7%20ES-176B87" />
  <a href="https://github.com/RamonRDR/sql-study-guide/actions/runs/49626656479"><img alt="Curriculum contract PASS" src="https://img.shields.io/badge/Curriculum%20contract-PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/sql-study-guide/actions/runs/49626656479"><img alt="Final QA PASS" src="https://img.shields.io/badge/Final%20QA-PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/sql-study-guide/actions/runs/49626656479"><img alt="Locale links PASS" src="https://img.shields.io/badge/Locale%20links-PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/sql-study-guide/actions/runs/49626656479"><img alt="Secrets check PASS" src="https://img.shields.io/badge/Secrets%20check-PASS-2E7D32" /></a>
  <a href="https://github.com/RamonRDR/sql-study-guide/actions/runs/49626656479"><img alt="Learning Hub contract PASS" src="https://img.shields.io/badge/Learning%20Hub%20contract-PASS-2E7D32" /></a>
</p>

<hr />

<p align="center"><strong>Engenharia e desenvolvimento</strong></p>
<p align="center">
  <a href="../../projects/inventory-catalog-database/README.pt-BR.md"><img alt="Practical projects 8" src="https://img.shields.io/badge/Practical%20projects-8-5B21B6" /></a>
  <a href="../../reference/querying/README.pt-BR.md"><img alt="SQL reference 100 operations" src="https://img.shields.io/badge/SQL%20reference-100%20operations-5B21B6" /></a>
  <a href="../../quizzes/junior/README.pt-BR.md"><img alt="Assessments 253" src="https://img.shields.io/badge/Assessments-253-5B21B6" /></a>
  <a href="../../docs/roadmap.pt-BR.md"><img alt="SDD Specifications" src="https://img.shields.io/badge/SDD-Specifications-5B21B6" /></a>
</p>
<sub>Snapshot de qualidade verificado: <a href="https://github.com/RamonRDR/sql-study-guide/actions/runs/49626656479">GitHub Actions run 49626656479</a>. Main pós-merge 8ed72d1, 2026-12-15 UTC. Contagens são snapshots, não métricas ao vivo. Cada job de SO roda a mesma suíte de 192 testes; não some. A checagem de segredos é heurística, e as checagens de links cobrem páginas rastreadas, não a disponibilidade de URLs externas.</sub>
<!-- technical-badges:end -->

</div>

Um guia gratuito, independente e multilíngue de SQL e bancos de dados relacionais: modelagem, consultas, integridade, transações, desempenho e acesso seguro a dados, com SQLite como motor principal e PostgreSQL como secundário. Tudo roda localmente, sem serviço pago e sem exigir assistente de IA.

## Como estudar

Comece pelo [M00: Bancos de dados e SGBDs](../../modules/m00/what-is-a-database/README.pt-BR.md), depois siga os módulos em ordem ou use a [referência SQL](../../reference/querying/README.pt-BR.md) para revisões pontuais. Cada aula lista objetivos e pré-requisitos e mostra os resultados esperados das suas consultas. Pratique no dataset fictício de inventário ou em bancos descartáveis, nunca em dados reais ou de produção. Termine com os [projetos práticos](../../projects/inventory-catalog-database/README.pt-BR.md), [quizzes](../../quizzes/junior/README.pt-BR.md), [exercícios SQL](../../exercises/README.pt-BR.md), [perguntas de entrevista técnica](../../interviews/questions/README.pt-BR.md) e [simulados de entrevista](../../interviews/mocks/junior/README.pt-BR.md).

## Pré-requisitos

Um computador, um terminal e SQLite 3.35 ou mais recente; [instalando o SQLite](../../modules/m00/installing-sqlite/README.pt-BR.md) cobre as plataformas suportadas. PostgreSQL 16 ou mais recente é opcional, para o dialeto secundário. Não é preciso experiência prévia em programação. A CI do mantenedor usa Python 3.12 e sua biblioteca padrão; Python não é pré-requisito para quem estuda.

## Roteiro de aprendizagem

<table align="center">
  <thead><tr><th scope="col">Ordem</th><th scope="col">Módulo</th><th scope="col">Entradas</th></tr></thead>
  <tbody>
  <tr><td>00</td><td><a href="../../modules/m00/what-is-a-database/README.pt-BR.md">Primeiros passos e fundamentos</a></td><td align="right">8</td></tr>
  <tr><td>01</td><td><a href="../../modules/m01/tables-rows-columns/README.pt-BR.md">Modelo relacional e tipos de dados</a></td><td align="right">8</td></tr>
  <tr><td>02</td><td><a href="../../modules/m02/select-columns/README.pt-BR.md">Consultas em uma tabela</a></td><td align="right">10</td></tr>
  <tr><td>03</td><td><a href="../../modules/m03/aggregate-functions/README.pt-BR.md">Agregação e agrupamento</a></td><td align="right">7</td></tr>
  <tr><td>04</td><td><a href="../../modules/m04/why-joins/README.pt-BR.md">Joins e operações de conjunto</a></td><td align="right">9</td></tr>
  <tr><td>05</td><td><a href="../../modules/m05/scalar-subqueries/README.pt-BR.md">Subqueries, CTEs e window functions</a></td><td align="right">10</td></tr>
  <tr><td>06</td><td><a href="../../modules/m06/create-table/README.pt-BR.md">Definição de dados e integridade</a></td><td align="right">9</td></tr>
  <tr><td>07</td><td><a href="../../modules/m07/insert/README.pt-BR.md">Modificação de dados e transações</a></td><td align="right">9</td></tr>
  <tr><td>08</td><td><a href="../../modules/m08/requirements-to-entities/README.pt-BR.md">Modelagem de dados e normalização</a></td><td align="right">8</td></tr>
  <tr><td>09</td><td><a href="../../modules/m09/query-execution/README.pt-BR.md">Desempenho e índices</a></td><td align="right">8</td></tr>
  <tr><td>10</td><td><a href="../../modules/m10/sql-injection/README.pt-BR.md">Segurança e integração com aplicações</a></td><td align="right">8</td></tr>
  <tr><td>11</td><td><a href="../../projects/inventory-catalog-database/README.pt-BR.md">Projetos práticos</a></td><td align="right">8</td></tr>
  <tr><td>12</td><td><a href="../../reference/querying/README.pt-BR.md">Referência SQL</a></td><td align="right">12</td></tr>
  <tr><td>13</td><td><a href="../../quizzes/junior/README.pt-BR.md">Prática e entrevistas técnicas</a></td><td align="right">8</td></tr>
  </tbody>
</table>

## Status atual

**SQL Study Guide 1.0.** Os 14 módulos (M00–M13) estão publicados: 122 entradas, 100 operações de referência catalogadas em 12 categorias, 8 projetos práticos e 253 registros de avaliação (160 quizzes, 30 exercícios SQL, 60 perguntas técnicas e 3 simulados de 30, 45 e 60 minutos, na ordem Junior, Mid-level e Senior). Idiomas e variantes de dialeto não multiplicam contagens. Notas da release: [v1.0.0](../../docs/releases/v1.0.0.pt-BR.md); as versões oficiais publicadas estão listadas em [Releases](https://github.com/RamonRDR/sql-study-guide/releases). O contrato versionado do Learning Hub e seu lock de referência estão preparados; a integração com o site é trabalho separado.

- [Handoff do Learning Hub](../../docs/specs/learning-hub-foundation/handoff.pt-BR.md)

## Identidade visual

Símbolo original de cilindro de banco de dados em âmbar, com o hexágono cyan compartilhado, chaves de código e livro aberto. [Guia de identidade visual](../../docs/assets/learning-hub/README.pt-BR.md).

## Recursos, governança e contribuição

- [Referência SQL](../../reference/querying/README.pt-BR.md)
- [Projetos práticos](../../projects/inventory-catalog-database/README.pt-BR.md)
- [Quizzes](../../quizzes/junior/README.pt-BR.md)
- [Exercícios SQL](../../exercises/README.pt-BR.md)
- [Perguntas de entrevista técnica](../../interviews/questions/README.pt-BR.md)
- [Simulados de entrevista](../../interviews/mocks/junior/README.pt-BR.md)
- [Roadmap](../../docs/roadmap.pt-BR.md)
- [Especificação](../../docs/specs/project-foundation/specification.pt-BR.md)
- [Decisões de arquitetura](../../docs/adr/README.pt-BR.md)
- [Guia de contribuição](CONTRIBUTING.pt-BR.md)
- [Autoria](AUTHORS.pt-BR.md)
- [Código de conduta](CODE_OF_CONDUCT.pt-BR.md)
- [Política de segurança](SECURITY.pt-BR.md)
- [Suporte](SUPPORT.pt-BR.md)
- [Changelog](CHANGELOG.pt-BR.md)
- [Licença MIT](../../LICENSE)

Criado e mantido por [Ramon Rodriguez](https://ramonrodriguez.com.br/). Projeto educacional independente, sem afiliação, patrocínio ou endosso de SQLite, PostgreSQL ou outras organizações.
