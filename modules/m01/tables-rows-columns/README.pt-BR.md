# Tabelas, linhas e colunas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Relacionar relações, tuplas e atributos a tabelas, linhas e colunas

## Pré-requisitos

[Suas primeiras consultas](../../m00/first-queries/README.pt-BR.md), com o dataset de estoque carregado em um banco de prática.

## Conceitos

O modelo relacional, proposto por E. F. Codd, descreve os dados como relações. Uma relação é um conjunto de tuplas que compartilham os mesmos atributos; cada atributo tem um domínio, o conjunto de valores que pode assumir. O SQL usa nomes mais amigáveis: relação é tabela, tupla é linha e atributo é coluna com um tipo de dado.

Duas ideias do modelo importam no dia a dia. Primeiro, uma relação é um conjunto, então as linhas não têm ordem própria e não deveriam se repetir. Segundo, cada coluna guarda um único valor do seu tipo por linha. Tabelas SQL relaxam algumas regras, por exemplo permitem linhas duplicadas quando nenhuma chave proíbe, e é por isso que chaves e restrições importam.

## Exemplos

Leia uma linha da tabela products. Cada coluna do resultado é um atributo, e a linha é uma tupla:

```sql
SELECT product_id, sku, name FROM products WHERE product_id = 4;
```

Use `.schema products` no sqlite3 ou `\d products` no psql para ver as colunas e seus tipos.

## Resultados esperados

Uma linha: 4, TOL-001, Screwdriver set. O schema lista sete colunas, de product_id a active, cada uma com um tipo declarado.

## Erros comuns

Tratar a posição da linha como significativa, por exemplo a quarta linha, em vez de identificar linhas por valores. Guardar vários valores em uma coluna, como uma lista de tags separadas por vírgula, o que quebra a regra de um valor por coluna.

## Segurança

Esta aula apenas lê dados. Continue usando o banco de prática ou :memory: em todos os exemplos.

## Atividade guiada

Descreva a tabela orders em termos relacionais: dê o nome da relação, liste os atributos com seus domínios e escreva uma tupla do dataset como uma lista de valores entre parênteses.

## Resumo

Tabelas, linhas e colunas são os nomes SQL para relações, tuplas e atributos; as linhas formam um conjunto sem ordem, identificado por valores.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: Chaves primárias](../primary-keys/README.pt-BR.md)
