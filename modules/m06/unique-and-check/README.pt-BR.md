# Restrições UNIQUE e CHECK

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Expressar regras de negócio com restrições UNIQUE e CHECK

## Pré-requisitos

[NOT NULL e DEFAULT](../not-null-default/README.pt-BR.md).

## Conceitos

UNIQUE proíbe duas linhas com o mesmo valor em uma coluna, ou com a mesma combinação em uma lista de colunas. NULL não é igual a nada, então os dois motores aceitam vários NULLs em uma coluna UNIQUE. O PostgreSQL 15 em diante pode declarar UNIQUE NULLS NOT DISTINCT para permitir um único NULL; o SQLite não tem essa opção.

CHECK declara uma condição que toda linha deve cumprir. Um check de coluna como quantity > 0 protege um valor; um check de tabela que mantém starts_on até ends_on relaciona várias colunas. Um CHECK só falha quando sua condição é falsa. Quando a condição é desconhecida porque um valor é NULL, a linha é aceita, então combine CHECK com NOT NULL quando o valor for obrigatório.

Dê nome às suas restrições com CONSTRAINT nome. O nome aparece nas mensagens de erro e facilita encontrar e mudar a regra depois.

## Exemplos

Um SKU duplicado:

```sql
DROP TABLE IF EXISTS draft_skus;
CREATE TEMP TABLE draft_skus (draft_id INTEGER PRIMARY KEY, sku TEXT NOT NULL UNIQUE, barcode TEXT UNIQUE, quantity INTEGER CONSTRAINT positive_quantity CHECK (quantity > 0));
INSERT INTO draft_skus (draft_id, sku, quantity) VALUES (1, 'NEW-001', 5);
INSERT INTO draft_skus (draft_id, sku, quantity) VALUES (2, 'NEW-001', 3);
```

Duas linhas sem código de barras:

```sql
DROP TABLE IF EXISTS draft_skus;
CREATE TEMP TABLE draft_skus (draft_id INTEGER PRIMARY KEY, sku TEXT NOT NULL UNIQUE, barcode TEXT UNIQUE, quantity INTEGER CONSTRAINT positive_quantity CHECK (quantity > 0));
INSERT INTO draft_skus (draft_id, sku, barcode) VALUES (1, 'NEW-001', NULL), (2, 'NEW-002', NULL);
SELECT COUNT(*) AS without_barcode FROM draft_skus WHERE barcode IS NULL;
```

Só no PostgreSQL, no máximo um NULL:

```sql
DROP TABLE IF EXISTS draft_barcodes;
CREATE TEMP TABLE draft_barcodes (barcode TEXT UNIQUE NULLS NOT DISTINCT);
INSERT INTO draft_barcodes (barcode) VALUES (NULL);
INSERT INTO draft_barcodes (barcode) VALUES (NULL);
```

Um check que falha e um NULL que passa por ele:

```sql
DROP TABLE IF EXISTS draft_skus;
CREATE TEMP TABLE draft_skus (draft_id INTEGER PRIMARY KEY, sku TEXT NOT NULL UNIQUE, barcode TEXT UNIQUE, quantity INTEGER CONSTRAINT positive_quantity CHECK (quantity > 0));
INSERT INTO draft_skus (draft_id, sku, quantity) VALUES (1, 'NEW-001', 0);
INSERT INTO draft_skus (draft_id, sku, quantity) VALUES (1, 'NEW-001', NULL);
SELECT draft_id, quantity FROM draft_skus;
```

Um check de tabela entre duas colunas:

```sql
DROP TABLE IF EXISTS price_windows;
CREATE TEMP TABLE price_windows (window_id INTEGER PRIMARY KEY, starts_on DATE NOT NULL, ends_on DATE NOT NULL, CONSTRAINT ordered_dates CHECK (starts_on <= ends_on));
INSERT INTO price_windows (window_id, starts_on, ends_on) VALUES (1, '2026-02-10', '2026-02-01');
```

## Resultados esperados

O segundo NEW-001 falha: o SQLite informa UNIQUE constraint failed: draft_skus.sku e o PostgreSQL informa duplicate key value violates unique constraint. As duas linhas sem código de barras são aceitas, então a contagem é 2. Com NULLS NOT DISTINCT, o PostgreSQL rejeita o segundo NULL. Quantidade 0 viola positive_quantity nos dois motores, enquanto quantidade NULL é aceita e devolve 1 e NULL. A janela com datas invertidas viola ordered_dates.

## Erros comuns

Supor que UNIQUE também bloqueia NULLs repetidos. Confiar no CHECK para exigir um valor. Escrever checks que chamam funções cujo resultado muda com o tempo, como a data atual. Deixar restrições sem nome e depois ter dificuldade para ler o erro.

## Segurança

Uma restrição violada rejeita o comando inteiro e deixa a tabela inalterada. Estas tabelas são temporárias.

## Atividade guiada

Crie uma tabela temporária draft_discounts com um código único, um percentual que deve ficar entre 1 e 90 e uma data valid_until obrigatória. Tente um código duplicado, um percentual de 95 e um percentual NULL, e preveja cada resultado antes de executar.

## Resumo

UNIQUE bloqueia valores duplicados mas permite NULLs repetidos; CHECK rejeita condições falsas mas aceita as desconhecidas, então combine-o com NOT NULL.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: NOT NULL e DEFAULT](../not-null-default/README.pt-BR.md) · [Próxima: Declarando chaves primárias e estrangeiras](../key-constraints/README.pt-BR.md)
