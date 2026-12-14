# Colunas geradas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Definir colunas calculadas e comparar o suporte por dialeto

## Pré-requisitos

[CREATE TABLE](../create-table/README.pt-BR.md) e [Funções de texto](../../m02/text-functions/README.pt-BR.md).

## Conceitos

Uma coluna gerada calcula seu valor a partir de outras colunas da mesma linha, com uma expressão declarada uma vez na tabela: GENERATED ALWAYS AS (expressão). O valor acompanha cada insert e update, então não pode se afastar das entradas, e você não pode gravá-lo diretamente.

STORED calcula o valor quando a linha é gravada e o mantém em disco. VIRTUAL o calcula quando a linha é lida. O SQLite (3.31 em diante) suporta os dois e usa VIRTUAL por padrão. O PostgreSQL 16 suporta apenas STORED; o PostgreSQL 18 adiciona VIRTUAL. Escreva STORED em scripts que precisam rodar nos dois.

A expressão só pode usar colunas da mesma linha e funções determinísticas; não pode chamar subqueries nem referenciar outra tabela. No PostgreSQL ela também não pode referenciar outra coluna gerada. O ALTER TABLE do SQLite pode adicionar uma coluna gerada VIRTUAL, mas não uma STORED; o PostgreSQL adiciona colunas STORED e as preenche para as linhas existentes.

## Exemplos

Um total de linha calculado a partir de quantidade e preço:

```sql
DROP TABLE IF EXISTS draft_order_lines;
CREATE TEMP TABLE draft_order_lines (line_id INTEGER PRIMARY KEY, quantity INTEGER NOT NULL, unit_price_cents INTEGER NOT NULL, line_total_cents INTEGER GENERATED ALWAYS AS (quantity * unit_price_cents) STORED);
INSERT INTO draft_order_lines (line_id, quantity, unit_price_cents) VALUES (1, 3, 450), (2, 2, 1290);
SELECT line_id, quantity, unit_price_cents, line_total_cents FROM draft_order_lines ORDER BY line_id;
```

O valor acompanha um update:

```sql
UPDATE draft_order_lines SET quantity = 5 WHERE line_id = 1;
SELECT line_total_cents FROM draft_order_lines WHERE line_id = 1;
```

Gravar a coluna gerada diretamente:

```sql
INSERT INTO draft_order_lines (line_id, quantity, unit_price_cents, line_total_cents) VALUES (3, 1, 100, 999);
```

Só no SQLite, uma coluna VIRTUAL:

```sql
DROP TABLE IF EXISTS draft_labels;
CREATE TEMP TABLE draft_labels (sku TEXT NOT NULL, label TEXT GENERATED ALWAYS AS (lower(sku)) VIRTUAL);
INSERT INTO draft_labels (sku) VALUES ('NEW-001');
SELECT sku, label FROM draft_labels;
```

Adicionar uma coluna gerada STORED a uma tabela existente:

```sql
ALTER TABLE draft_order_lines ADD COLUMN doubled_cents INTEGER GENERATED ALWAYS AS (quantity * unit_price_cents * 2) STORED;
```

## Resultados esperados

As linhas mostram totais 1350 (3 × 450) e 2580 (2 × 1290). Depois do update, a linha 1 totaliza 2250. Gravar line_total_cents falha: o SQLite informa cannot INSERT into generated column e o PostgreSQL informa cannot insert a non-DEFAULT value into column "line_total_cents". O rótulo virtual no SQLite é new-001. O PostgreSQL adiciona doubled_cents; o SQLite informa cannot add a STORED column.

## Erros comuns

Tentar inserir ou atualizar uma coluna gerada. Usar VIRTUAL em um script que precisa rodar no PostgreSQL 16. Colocar uma função não determinística, como a hora atual, na expressão. Adicionar uma coluna STORED com ALTER TABLE no SQLite.

## Segurança

Colunas geradas apenas calculam valores; estas tabelas são temporárias. Em uma tabela real, adicionar uma coluna STORED reescreve todas as linhas, então planeje isso como qualquer outra migração.

## Atividade guiada

Adicione a draft_order_lines uma coluna STORED discounted_cents que aplica um desconto de 10 por cento com aritmética inteira. Atualize uma quantidade e confirme que as duas colunas geradas acompanham.

## Resumo

Colunas geradas mantêm valores derivados coerentes com suas entradas; use STORED pela portabilidade e lembre que só a expressão pode gravá-las.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Views](../views/README.pt-BR.md) · [Próxima: Fundamentos de migração de schema](../schema-migrations/README.pt-BR.md)
