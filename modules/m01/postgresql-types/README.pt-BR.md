# Tipos do PostgreSQL

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar tipos do PostgreSQL como numeric, text, timestamptz, boolean e colunas identity

## Pré-requisitos

[Tipos de dados essenciais](../data-types/README.pt-BR.md) e a [configuração do PostgreSQL](../../m00/installing-postgresql/README.pt-BR.md), que é opcional.

## Conceitos

O PostgreSQL aplica os tipos das colunas com rigor e rejeita valores que não podem ser convertidos. Tipos principais: integer e bigint para números inteiros; numeric(p, s) para decimais exatos com precisão e escala; text para textos de qualquer tamanho; boolean para verdadeiro e falso; date para dias do calendário; e timestamptz para instantes no tempo, guardados em UTC e exibidos no fuso horário da sessão.

Uma coluna identity gera chaves substitutas automaticamente: GENERATED ALWAYS AS IDENTITY cria números que a aplicação não consegue sobrescrever por engano. Colunas identity seguem o padrão SQL e substituem a notação antiga serial.

## Exemplos

Crie uma tabela temporária com vários tipos e leia os dados de volta:

```sql
CREATE TEMP TABLE price_check (
  id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  amount numeric(10, 2) NOT NULL,
  in_stock boolean NOT NULL,
  checked_at timestamptz NOT NULL);
INSERT INTO price_check (amount, in_stock, checked_at) VALUES (12.9, true, '2026-01-05 10:00:00+00');
SELECT id, amount, in_stock, checked_at AT TIME ZONE 'UTC' FROM price_check;
```

Depois tente um valor inválido:

```sql
CREATE TEMP TABLE typed_values (value integer);
INSERT INTO typed_values (value) VALUES ('twelve');
```

Estes comandos são específicos do PostgreSQL.

## Resultados esperados

O SELECT devolve 1, 12.90, t e 2026-01-05 10:00:00: a identity gerou 1, o numeric manteve duas casas decimais e o timestamp aparece em UTC. A última inserção falha com invalid input syntax for type integer.

## Erros comuns

Usar timestamp sem fuso horário para eventos reais e perder o deslocamento. Esperar que numeric(10, 2) guarde mais de duas casas decimais: os valores são arredondados para a escala. Inserir valores explícitos em uma coluna GENERATED ALWAYS AS IDENTITY, o que é rejeitado.

## Segurança

Tabelas temporárias somem quando a sessão termina. Execute estes exemplos no sql_guide_practice, nunca em um banco que você queira manter.

## Atividade guiada

Adicione a price_check uma linha com amount 7.456 e preveja o valor guardado. Depois execute SET TIME ZONE com um fuso à sua escolha e selecione checked_at sem AT TIME ZONE para ver como a exibição muda.

## Resumo

Os tipos do PostgreSQL são aplicados: numeric para valores exatos, timestamptz para instantes, boolean para flags e colunas identity para chaves substitutas.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Afinidade de tipos e tabelas STRICT no SQLite](../sqlite-type-affinity/README.pt-BR.md) · [Próxima: NULL e lógica de três valores](../null-semantics/README.pt-BR.md)
