# Afinidade de tipos e tabelas STRICT no SQLite

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar a afinidade de tipos do SQLite, seus riscos e tabelas STRICT

## Pré-requisitos

[Tipos de dados essenciais](../data-types/README.pt-BR.md).

## Conceitos

Em tabelas comuns do SQLite, o tipo declarado é uma preferência chamada afinidade de tipo, não uma regra. Uma coluna declarada INTEGER converte texto que parece número em inteiro, mas guarda outros textos como texto. Cada valor mantém sua própria classe de armazenamento: NULL, INTEGER, REAL, TEXT ou BLOB, que typeof revela.

Essa flexibilidade é conveniente, mas arriscada: valores errados entram em silêncio e comparações se comportam de forma inesperada. Desde o SQLite 3.37, uma tabela STRICT aplica os tipos declarados e rejeita valores que não podem ser guardados exatamente. Tabelas STRICT só aceitam os tipos INTEGER, INT, REAL, TEXT, BLOB e ANY. O mínimo deste guia, 3.35, não suporta STRICT, então confira sua versão antes.

## Exemplos

Crie duas tabelas temporárias. A primeira usa afinidade, a segunda é STRICT:

```sql
CREATE TEMP TABLE loose_values (value INTEGER);
INSERT INTO loose_values (value) VALUES ('12'), ('twelve');
SELECT value, typeof(value) FROM loose_values ORDER BY rowid;
CREATE TEMP TABLE strict_values (value INTEGER) STRICT;
INSERT INTO strict_values (value) VALUES ('twelve');
```

Estes comandos são específicos do SQLite.

## Resultados esperados

O SELECT devolve 12 com classe de armazenamento integer e twelve com classe text: as duas linhas foram aceitas. A última inserção falha com cannot store TEXT value in INTEGER column, e a tabela STRICT continua vazia.

## Erros comuns

Supor que uma coluna declarada INTEGER só contém inteiros. Usar STRICT em um SQLite anterior ao 3.37, que acusa erro de sintaxe. Declarar tipos como VARCHAR(20) em uma tabela STRICT, que só aceita os seis tipos listados.

## Segurança

Tabelas temporárias somem quando a conexão fecha, então estes exemplos não deixam nada no arquivo de prática.

## Atividade guiada

Insira 3.5, '007' e um texto vazio em loose_values e preveja as classes de armazenamento antes de conferir com typeof. Depois repita com uma versão STRICT da tabela e anote quais valores são rejeitados.

## Resumo

A afinidade do SQLite converte quando consegue e guarda como está quando não; tabelas STRICT, a partir do 3.37, tornam os tipos declarados obrigatórios.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Tipos de dados essenciais](../data-types/README.pt-BR.md) · [Próxima: Tipos do PostgreSQL](../postgresql-types/README.pt-BR.md)
