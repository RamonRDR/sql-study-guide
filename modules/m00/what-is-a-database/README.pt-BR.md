# Bancos de dados e SGBDs

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar o que são banco de dados, SGBD e SQL e como se relacionam

## Pré-requisitos

Nenhum. Basta um computador em que você consiga ler estas aulas; a instalação começa em uma aula posterior.

## Conceitos

Um banco de dados é uma coleção organizada e persistente de dados, feita para ser armazenada, consultada e alterada com confiabilidade. Um sistema gerenciador de banco de dados (SGBD) é o software que guarda esses dados, aplica suas regras, controla o acesso simultâneo e responde às requisições. SQL (Structured Query Language) é a linguagem padrão com que você descreve quais dados quer ou como eles devem mudar; o SGBD decide como fazer.

Uma planilha ou um arquivo de texto também guardam dados, mas um SGBD acrescenta regras de integridade, transações, vários usuários ao mesmo tempo e buscas eficientes. SQLite e PostgreSQL são dois SGBDs; ambos entendem SQL, com diferenças de dialeto que você aprenderá a reconhecer.

## Exemplos

O mesmo comando pede um valor ao SGBD. Ele funciona no SQLite e no PostgreSQL:

```sql
SELECT 'hello, SQL' AS greeting;
```

Você vai executá-lo nas aulas de instalação. Os exemplos são didáticos; veja o [escopo de evidências](../../../docs/specs/getting-started/README.pt-BR.md) para saber o que é realmente testado.

## Resultados esperados

O SGBD devolve um resultado com uma coluna chamada greeting e uma linha contendo hello, SQL. A forma como o resultado aparece na tela depende do cliente e das configurações dele.

## Erros comuns

Chamar o próprio SGBD de SQL: SQL é a linguagem, SQLite ou PostgreSQL é o sistema. Achar que todo banco de dados é um único arquivo: o SQLite guarda um arquivo, enquanto o PostgreSQL roda um servidor que administra o próprio armazenamento.

## Segurança

Nenhum dado é alterado nesta aula. Em todo o guia você pratica apenas em bancos descartáveis com dados fictícios, nunca em um banco com dados reais ou de produção.

## Atividade guiada

Escreva uma frase definindo banco de dados, outra para SGBD e outra para SQL. Depois cite um aplicativo que você usa todo dia e imagine quais dados ele precisa guardar de forma persistente.

## Resumo

Um banco de dados guarda dados, um SGBD os administra e SQL é a linguagem com que você pede dados ou alterações ao SGBD.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Visão geral dos bancos relacionais](../relational-overview/README.pt-BR.md)
