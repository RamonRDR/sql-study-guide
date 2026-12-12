# Clientes e ferramentas SQL

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar o shell sqlite3, o psql e um cliente gráfico, distinguindo cliente de servidor

## Pré-requisitos

[Instalando e abrindo o SQLite](../installing-sqlite/README.pt-BR.md).

## Conceitos

Um cliente envia SQL e mostra os resultados; o motor executa. No SQLite, o shell sqlite3 embute o motor e abre o arquivo diretamente. No PostgreSQL, o psql é um programa separado que se conecta ao servidor, então o mesmo servidor atende vários clientes ao mesmo tempo.

Os dois shells entendem dois tipos de entrada: comandos SQL, que terminam com ponto e vírgula e são executados pelo motor, e comandos do cliente, que controlam o próprio shell. Os do sqlite3 começam com ponto, como `.tables`; os do psql começam com barra invertida, como `\dt`. Clientes gráficos, como DB Browser for SQLite ou pgAdmin, mostram os mesmos dados em janelas; eles são opcionais.

## Exemplos

Comandos do cliente no sqlite3:

```text
.tables
.schema products
.headers on
.mode column
```

Comandos do cliente no psql:

```text
\dt
\d products
\q
```

Esses são comandos do cliente, não SQL, então não funcionam em outras ferramentas.

## Resultados esperados

Depois de carregar o dataset na próxima aula, `.tables` e `\dt` listam as oito tabelas de estoque, e `.schema products` ou `\d products` descrevem a tabela products. Antes da carga, a lista está vazia.

## Erros comuns

Terminar um comando do cliente com ponto e vírgula, ou enviá-lo de um cliente gráfico que só aceita SQL. Confundir cliente e servidor: fechar o psql não para o servidor PostgreSQL.

## Segurança

Clientes gráficos permitem editar dados com um clique. Abra neles apenas bancos de prática e prefira ler a editar até as aulas de modificação.

## Atividade guiada

Abra uma sessão sqlite3 em memória, execute `.help` e encontre os comandos que mudam o modo de saída. Se instalou o PostgreSQL, execute `\?` no psql e compare as duas listas.

## Resumo

O cliente envia SQL e mostra resultados; o motor executa. Comandos com ponto ou barra invertida controlam os shells, não os dados.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Configuração opcional do PostgreSQL](../installing-postgresql/README.pt-BR.md) · [Próxima: O dataset de prática de estoque](../inventory-dataset/README.pt-BR.md)
