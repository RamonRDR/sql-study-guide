# Configuração opcional do PostgreSQL

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Instalar o PostgreSQL localmente, conectar com psql e usar um banco descartável sem credenciais reais

## Pré-requisitos

[SQLite e PostgreSQL](../sqlite-and-postgresql/README.pt-BR.md). Esta aula é opcional: a trilha principal usa o SQLite.

## Conceitos

O PostgreSQL roda como um servidor local. Instale-o com o instalador oficial para Windows ou macOS, ou com os pacotes da sua distribuição Linux; instaladores podem exigir direitos de administrador. O psql é o cliente de linha de comando que se conecta ao servidor.

Cada conexão usa um role (um usuário do banco). Crie um banco separado e descartável para praticar, para poder removê-lo sem afetar mais nada. Nunca use senhas reais ou credenciais de produção para praticar; prefira a autenticação local que a sua instalação configura.

## Exemplos

Confira o cliente, crie um banco de prática, conecte-se e depois remova-o quando terminar:

```sh
psql --version
createdb sql_guide_practice
psql -d sql_guide_practice
```

Dentro do psql:

```sql
SHOW server_version;
SELECT 'hello, SQL' AS greeting;
```

Digite `\q` para sair do psql e depois execute `dropdb sql_guide_practice` para apagar o banco de prática.

## Resultados esperados

O psql informa a versão 16 ou superior, a versão do servidor é 16 ou superior e a consulta de saudação devolve hello, SQL. Depois do dropdb, o banco de prática não existe mais.

## Erros comuns

Conexão recusada: o servidor não está rodando. O role não existe: seu usuário do sistema operacional não tem um role correspondente; crie um ou conecte-se com o role criado pelo instalador. Executar SQL no terminal do sistema operacional em vez de dentro do psql.

## Segurança

Trabalhe apenas no sql_guide_practice ou em outro banco criado para prática. Nunca guarde senhas em aulas, scripts ou repositórios, e não versione arquivos de senha.

## Atividade guiada

Instale o PostgreSQL, crie o sql_guide_practice, conecte-se com o psql e execute os dois comandos. Depois remova o banco e confirme que a conexão com ele falha.

## Resumo

O PostgreSQL é um servidor local que você acessa com o psql; pratique em um banco descartável que pode ser removido a qualquer momento.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Instalando e abrindo o SQLite](../installing-sqlite/README.pt-BR.md) · [Próxima: Clientes e ferramentas SQL](../sql-clients/README.pt-BR.md)
