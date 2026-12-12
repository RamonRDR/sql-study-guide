# Instalando e abrindo o SQLite

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Instalar ou localizar o SQLite e abrir um banco em memória ou arquivo descartável

## Pré-requisitos

[SQLite e PostgreSQL](../sqlite-and-postgresql/README.pt-BR.md).

## Conceitos

O shell de linha de comando sqlite3 permite digitar SQL e ver os resultados. O macOS e muitas distribuições Linux já o incluem. No Windows, use as ferramentas de linha de comando pré-compiladas oficiais do site do SQLite ou um gerenciador de pacotes; no Linux, use o pacote da sua distribuição. Gerenciadores de pacotes podem pedir direitos de administrador para instalar; praticar SQL nunca exige isso.

Abrir o sqlite3 sem nome de arquivo, ou com :memory:, cria um banco temporário em memória que some quando você sai. Informar um nome de arquivo cria ou abre esse arquivo. Use um arquivo de prática dedicado, que você possa apagar a qualquer momento.

## Exemplos

Confira a versão e abra um banco em memória:

```sh
sqlite3 --version
sqlite3 :memory:
```

No prompt do sqlite, execute:

```sql
SELECT sqlite_version();
SELECT 1 + 1 AS two;
SELECT 'hello, SQL' AS greeting;
```

Digite `.quit` para sair do shell.

## Resultados esperados

A versão é 3.35 ou superior. O segundo comando devolve 2 e o terceiro devolve hello, SQL. Se você abriu um nome de arquivo em vez de :memory:, agora existe um arquivo novo na pasta atual.

## Erros comuns

Digitar comandos SQL no terminal do sistema operacional em vez de no prompt do sqlite. Esquecer o ponto e vírgula final: o shell espera mais entrada e mostra um prompt de continuação. Uma versão antiga, abaixo de 3.35, sem recursos usados depois, como RETURNING.

## Segurança

Use :memory: ou um arquivo de prática como inventory-practice.db em uma pasta dedicada. Não abra arquivos de banco que pertencem a outros aplicativos; você poderia danificá-los.

## Atividade guiada

Instale ou localize o sqlite3, anote a versão, abra um banco em memória e execute os três comandos. Saia e confirme que nada ficou gravado em disco.

## Resumo

O sqlite3 é o shell do SQLite; :memory: dá um banco descartável e um nome de arquivo dá um banco de prática persistente.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: SQLite e PostgreSQL](../sqlite-and-postgresql/README.pt-BR.md) · [Próxima: Configuração opcional do PostgreSQL](../installing-postgresql/README.pt-BR.md)
