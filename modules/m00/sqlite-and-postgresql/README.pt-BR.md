# SQLite e PostgreSQL

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar SQLite e PostgreSQL por arquitetura, casos de uso e limites

## Pré-requisitos

[Visão geral dos bancos relacionais](../relational-overview/README.pt-BR.md).

## Conceitos

O SQLite é um SGBD embarcado: uma biblioteca que lê e grava um único arquivo de banco diretamente a partir da sua aplicação, sem processo servidor. Serve para ferramentas locais, testes, apps móveis e desktop, e para aprender. Permite um escritor por vez e tem tipagem flexível.

O PostgreSQL é um SGBD cliente-servidor: um processo servidor administra os dados e vários clientes se conectam a ele. Serve para aplicações com muitos usuários e oferece tipos estritos, roles e permissões, além de muitos recursos avançados. Este guia usa o SQLite 3.35 ou superior como motor principal e o PostgreSQL 16 ou superior como secundário, e marca onde o comportamento difere.

## Exemplos

Cada motor informa a versão com um comando diferente:

```sql
-- SQLite
SELECT sqlite_version();
-- PostgreSQL
SHOW server_version;
```

Às vezes é preciso escrever SQL específico de um motor; as aulas indicam isso explicitamente.

## Resultados esperados

O SQLite devolve uma versão como 3.45.1; o PostgreSQL, uma como 16.4. Os números exatos dependem do que você instalar.

## Erros comuns

Esperar que todo comando se comporte igual nos dois motores: funções, tipos e parte da sintaxe mudam. Achar que o SQLite é só um brinquedo: ele é muito usado em produção para cargas embarcadas.

## Segurança

Escolher um motor ainda não exige instalar nada. Você pode concluir toda a trilha principal só com o SQLite.

## Atividade guiada

Para três cenários (um app de notas no celular, uma loja online com muitos usuários simultâneos, uma suíte de testes), escolha SQLite ou PostgreSQL e justifique cada escolha em uma frase.

## Resumo

O SQLite é um motor embarcado de arquivo único; o PostgreSQL é um motor cliente-servidor. Os dois falam SQL, com diferenças que este guia deixa explícitas.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Visão geral dos bancos relacionais](../relational-overview/README.pt-BR.md) · [Próxima: Instalando e abrindo o SQLite](../installing-sqlite/README.pt-BR.md)
