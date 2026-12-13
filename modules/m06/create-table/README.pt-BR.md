# CREATE TABLE

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Criar tabelas com colunas, tipos e valores padrão

## Pré-requisitos

[Tipos de dados essenciais](../../m01/data-types/README.pt-BR.md) e [Afinidade de tipos e tabelas STRICT no SQLite](../../m01/sqlite-type-affinity/README.pt-BR.md).

## Conceitos

CREATE TABLE dá nome a uma tabela e lista suas colunas. Cada coluna tem um nome, um tipo e restrições opcionais como NOT NULL, DEFAULT, PRIMARY KEY ou CHECK. Um DEFAULT fornece um valor quando um INSERT omite a coluna. CREATE TABLE ... AS SELECT copia o resultado de uma consulta para uma nova tabela, mas copia apenas nomes de colunas e valores: nenhuma chave, restrição ou default.

Toda tabela que este módulo cria é temporária (CREATE TEMP TABLE). Ela existe só na conexão atual, desaparece quando a conexão fecha e nunca toca as tabelas do dataset. Cada preparação começa com DROP TABLE IF EXISTS para que você possa executá-la de novo.

Os tipos diferem entre os motores. O PostgreSQL confere cada valor com o tipo declarado. Tabelas comuns do SQLite usam afinidade de tipo: uma coluna declarada INTEGER tenta converter o valor e guarda o texto que não puder ser convertido. Desde o SQLite 3.37, uma tabela STRICT rejeita esses valores. Chaves geradas também diferem: no SQLite, uma coluna INTEGER PRIMARY KEY recebe o próximo número quando você a omite; o PostgreSQL usa GENERATED ALWAYS AS IDENTITY.

## Exemplos

Uma tabela com default e uma linha que omite status:

```sql
DROP TABLE IF EXISTS draft_products;
CREATE TEMP TABLE draft_products (draft_id INTEGER PRIMARY KEY, sku TEXT NOT NULL, name TEXT NOT NULL, unit_price_cents INTEGER NOT NULL, status TEXT NOT NULL DEFAULT 'draft');
INSERT INTO draft_products (draft_id, sku, name, unit_price_cents) VALUES (1, 'NEW-001', 'Desk Lamp', 2590);
SELECT draft_id, sku, name, unit_price_cents, status FROM draft_products;
```

Um retrato copiado de uma consulta:

```sql
DROP TABLE IF EXISTS storage_snapshot;
CREATE TEMP TABLE storage_snapshot AS SELECT sku, unit_price_cents FROM products WHERE category_id = 4;
SELECT sku, unit_price_cents FROM storage_snapshot ORDER BY sku;
```

Um valor de texto em uma coluna INTEGER. O PostgreSQL rejeita o INSERT; o SQLite guarda o texto, e typeof mostra isso:

```sql
DROP TABLE IF EXISTS draft_products;
CREATE TEMP TABLE draft_products (draft_id INTEGER PRIMARY KEY, sku TEXT NOT NULL, name TEXT NOT NULL, unit_price_cents INTEGER NOT NULL, status TEXT NOT NULL DEFAULT 'draft');
INSERT INTO draft_products (draft_id, sku, name, unit_price_cents) VALUES (2, 'NEW-002', 'Shelf Label', 'cheap');
SELECT unit_price_cents, typeof(unit_price_cents) FROM draft_products;
```

Só no SQLite, uma tabela STRICT:

```sql
DROP TABLE IF EXISTS strict_drafts;
CREATE TEMP TABLE strict_drafts (draft_id INTEGER PRIMARY KEY, unit_price_cents INTEGER NOT NULL) STRICT;
INSERT INTO strict_drafts (draft_id, unit_price_cents) VALUES (1, 'cheap');
```

Só no SQLite, uma chave atribuída por INTEGER PRIMARY KEY:

```sql
DROP TABLE IF EXISTS draft_products;
CREATE TEMP TABLE draft_products (draft_id INTEGER PRIMARY KEY, sku TEXT NOT NULL, name TEXT NOT NULL, unit_price_cents INTEGER NOT NULL, status TEXT NOT NULL DEFAULT 'draft');
INSERT INTO draft_products (sku, name, unit_price_cents) VALUES ('NEW-003', 'Cable Clip', 120);
SELECT draft_id, sku FROM draft_products;
```

Só no PostgreSQL, uma coluna identity:

```sql
DROP TABLE IF EXISTS draft_tags;
CREATE TEMP TABLE draft_tags (tag_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY, label TEXT NOT NULL);
INSERT INTO draft_tags (label) VALUES ('seasonal'), ('fragile');
SELECT tag_id, label FROM draft_tags ORDER BY tag_id;
```

## Resultados esperados

A primeira consulta devolve 1, NEW-001, Desk Lamp, 2590 e draft: status veio do default. O retrato contém STO-001 (1990), STO-002 (690) e STO-003 (540). O PostgreSQL interrompe o insert de texto com invalid input syntax for type integer; o SQLite aceita, e typeof devolve cheap e text. A tabela STRICT falha com cannot store TEXT value in INTEGER column. O SQLite atribui draft_id 1 a NEW-003. O PostgreSQL numera as tags como 1 (seasonal) e 2 (fragile).

## Erros comuns

Esperar que CREATE TABLE AS copie chaves e restrições. Confiar que o SQLite rejeita um valor do tipo errado em uma tabela comum. Escrever INTEGER PRIMARY KEY e esperar que o PostgreSQL preencha o valor. Criar tabelas de prática sem TEMP em um banco que importa.

## Segurança

Execute estes exemplos apenas em um banco descartável. TEMP mantém cada objeto na conexão atual, e as linhas DROP TABLE IF EXISTS afetam só as tabelas de prática nomeadas nesta lição.

## Atividade guiada

Crie uma tabela temporária draft_suppliers com um id, um nome e um country_code com default 'BR'. Insira uma linha sem country_code e leia-a de volta. Depois copie os produtos de Cables para uma tabela de retrato com CREATE TABLE AS e liste suas colunas.

## Resumo

CREATE TABLE declara colunas, tipos e defaults; CREATE TABLE AS copia dados sem restrições; o PostgreSQL aplica tipos com rigor, enquanto o SQLite precisa de tabelas STRICT para isso.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Próxima: NOT NULL e DEFAULT](../not-null-default/README.pt-BR.md)
