# ALTER TABLE

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Evoluir tabelas e reconhecer os limites do ALTER TABLE por dialeto

## Pré-requisitos

[CREATE TABLE](../create-table/README.pt-BR.md) e [Declarando chaves primárias e estrangeiras](../key-constraints/README.pt-BR.md).

## Conceitos

ALTER TABLE muda uma tabela existente. Os dois motores podem adicionar uma coluna, renomear uma coluna ou tabela e, desde o SQLite 3.35, remover uma coluna. Uma nova coluna NOT NULL precisa de DEFAULT: o SQLite sempre rejeita uma sem ele, e o PostgreSQL a rejeita assim que a tabela tem linhas.

O PostgreSQL consegue mudar muito mais no lugar: ALTER COLUMN ... TYPE, SET ou DROP NOT NULL e ADD CONSTRAINT para checks, chaves e chaves estrangeiras. O SQLite não muda o tipo de uma coluna, e adicionar restrições a uma tabela existente não é portável entre versões do SQLite. O caminho portável é reconstruir a tabela: criar uma nova tabela com a definição desejada, copiar as linhas, apagar a tabela antiga e renomear a nova. A documentação do SQLite descreve o procedimento completo, incluindo desligar as chaves estrangeiras durante a mudança.

## Exemplos

Todo exemplo desta lição começa desta tabela; execute o bloco de novo antes de cada um:

```sql
DROP TABLE IF EXISTS draft_products;
CREATE TEMP TABLE draft_products (draft_id INTEGER PRIMARY KEY, sku TEXT NOT NULL, name TEXT NOT NULL, unit_price_cents INTEGER NOT NULL, status TEXT NOT NULL DEFAULT 'draft');
INSERT INTO draft_products (draft_id, sku, name, unit_price_cents) VALUES (1, 'NEW-001', 'Desk Lamp', 2590);
```

Adicione uma coluna que aceita nulos:

```sql
ALTER TABLE draft_products ADD COLUMN weight_grams INTEGER;
SELECT sku, weight_grams FROM draft_products;
```

Adicione uma coluna NOT NULL sem default:

```sql
ALTER TABLE draft_products ADD COLUMN color TEXT NOT NULL;
```

Adicione-a com default:

```sql
ALTER TABLE draft_products ADD COLUMN color TEXT NOT NULL DEFAULT 'unspecified';
SELECT sku, color FROM draft_products;
```

Renomeie uma coluna:

```sql
ALTER TABLE draft_products RENAME COLUMN name TO product_name;
SELECT sku, product_name FROM draft_products;
```

Remova uma coluna:

```sql
ALTER TABLE draft_products DROP COLUMN status;
SELECT * FROM draft_products;
```

Só no PostgreSQL: mude um tipo e adicione uma restrição. O SQLite rejeita o primeiro comando com erro de sintaxe:

```sql
ALTER TABLE draft_products ALTER COLUMN unit_price_cents TYPE BIGINT;
ALTER TABLE draft_products ADD CONSTRAINT positive_price CHECK (unit_price_cents > 0);
```

A reconstrução portável, adicionando um CHECK:

```sql
DROP TABLE IF EXISTS draft_products_new;
CREATE TEMP TABLE draft_products_new (draft_id INTEGER PRIMARY KEY, sku TEXT NOT NULL, name TEXT NOT NULL, unit_price_cents INTEGER NOT NULL CHECK (unit_price_cents > 0), status TEXT NOT NULL DEFAULT 'draft');
INSERT INTO draft_products_new (draft_id, sku, name, unit_price_cents, status) SELECT draft_id, sku, name, unit_price_cents, status FROM draft_products;
DROP TABLE draft_products;
ALTER TABLE draft_products_new RENAME TO draft_products;
SELECT draft_id, sku, status FROM draft_products;
```

## Resultados esperados

A nova coluna weight_grams é NULL para NEW-001. A coluna NOT NULL sem default falha: o SQLite informa Cannot add a NOT NULL column with default value NULL e o PostgreSQL informa column "color" of relation "draft_products" contains null values. Com o default, color é unspecified. A coluna renomeada devolve Desk Lamp. Depois de remover status, SELECT * devolve 1, NEW-001, Desk Lamp e 2590. O PostgreSQL muda o tipo e adiciona o check; o SQLite informa erro de sintaxe para ALTER COLUMN. A tabela reconstruída devolve 1, NEW-001 e draft.

## Erros comuns

Adicionar uma coluna NOT NULL sem default a uma tabela com linhas. Esperar que o SQLite suporte ALTER COLUMN. Reconstruir uma tabela sem copiar todas as colunas, ou na ordem errada. Renomear uma coluna que views ou o código da aplicação ainda usam.

## Segurança

ALTER TABLE muda a estrutura para todos os usuários da tabela. Pratique em tabelas temporárias e execute mudanças reais como migrações revisadas, em um banco protegido por backup.

## Atividade guiada

A partir de draft_products, adicione uma coluna obrigatória currency com default 'BRL', renomeie unit_price_cents para price_cents e depois reconstrua a tabela para que price_cents seja positivo. Confira as linhas após cada passo.

## Resumo

ALTER TABLE adiciona, renomeia e remove colunas nos dois motores; o PostgreSQL também muda tipos e restrições no lugar, enquanto o SQLite precisa do padrão de reconstrução.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Declarando chaves primárias e estrangeiras](../key-constraints/README.pt-BR.md) · [Próxima: Removendo objetos com segurança](../dropping-safely/README.pt-BR.md)
