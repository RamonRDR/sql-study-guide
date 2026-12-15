# Banco de catálogo de estoque

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Criar um schema de estoque com restrições, carregar dados fictícios e responder perguntas básicas

## Pré-requisitos

[Declarando chaves primárias e estrangeiras](../../modules/m06/key-constraints/README.pt-BR.md) · [Construindo relatórios de resumo](../../modules/m03/summary-reports/README.pt-BR.md).

## Cenário

Uma pequena loja de ferragens mantém o catálogo numa planilha e vive encontrando erros de digitação, preços negativos e códigos duplicados. Você vai projetar duas tabelas cujas restrições tornam esses erros impossíveis, carregar os dados fictícios da loja e responder às primeiras perguntas do dono com SQL.

## Tarefas

1. Crie catalog_brands, com uma chave e um nome único e obrigatório.
2. Crie catalog_items, com uma chave, um SKU único de exatamente sete caracteres, um nome obrigatório, uma marca obrigatória que precisa existir, um preço em centavos que não pode ser negativo e um estoque com padrão 0 que não pode ser negativo.
3. Carregue quatro marcas, Acorn Tools, Lumen Office, Harbor Storage e Pine Kitchen, e os seis itens listados na solução de referência.
4. Responda a quatro perguntas: quantas marcas e itens existem; quantos itens cada marca tem, incluindo marcas sem itens; quais itens têm menos de 5 unidades em estoque; e o valor total do estoque em centavos.
5. Prove que as restrições funcionam: tente um preço negativo, um SKU duplicado, uma marca inexistente e um SKU curto.

## Resultados esperados

Execute as perguntas:

```sql
SELECT (SELECT COUNT(*) FROM catalog_brands) AS brands, (SELECT COUNT(*) FROM catalog_items) AS items;
SELECT b.name, COUNT(i.item_id) AS items FROM catalog_brands AS b LEFT JOIN catalog_items AS i ON i.brand_id = b.brand_id GROUP BY b.brand_id, b.name ORDER BY b.name;
SELECT sku, stock FROM catalog_items WHERE stock < 5 ORDER BY stock, sku;
SELECT SUM(price_cents * stock) AS stock_value_cents FROM catalog_items;
```

```text
4 | 6

Acorn Tools | 2
Harbor Storage | 2
Lumen Office | 2
Pine Kitchen | 0

LUM-002 | 0
HAR-002 | 2
ACR-002 | 3

72550
```

Cada um destes comandos precisa falhar, deixando os dados intactos:

```sql
INSERT INTO catalog_items (item_id, sku, name, brand_id, price_cents) VALUES (7, 'ACR-003', 'Tape', 1, -100);
INSERT INTO catalog_items (item_id, sku, name, brand_id, price_cents) VALUES (7, 'ACR-001', 'Tape', 1, 300);
INSERT INTO catalog_items (item_id, sku, name, brand_id, price_cents) VALUES (7, 'PIN-001', 'Tea towel', 9, 450);
INSERT INTO catalog_items (item_id, sku, name, brand_id, price_cents) VALUES (7, 'PIN-1', 'Tea towel', 4, 450);
```

No SQLite, as chaves estrangeiras só são verificadas depois deste comando na mesma conexão:

```sql
-- SQLite
PRAGMA foreign_keys = ON;
```

## Validação

Suas tabelas são aprovadas quando as quatro perguntas retornam exatamente os resultados acima e os quatro comandos de proteção falham com um erro de CHECK, UNIQUE, CHECK e chave estrangeira, respectivamente. O SQLite informa CHECK constraint failed, UNIQUE constraint failed: catalog_items.sku e FOREIGN KEY constraint failed; o PostgreSQL informa violates check constraint, duplicate key value violates unique constraint e violates foreign key constraint.

## Solução de referência

Tente as tarefas antes de ler isto. O script remove primeiro as tabelas do projeto, então pode ser executado de novo:

```sql
DROP TABLE IF EXISTS catalog_items;
DROP TABLE IF EXISTS catalog_brands;
CREATE TABLE catalog_brands (brand_id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE);
CREATE TABLE catalog_items (item_id INTEGER PRIMARY KEY, sku TEXT NOT NULL UNIQUE CHECK (length(sku) = 7), name TEXT NOT NULL, brand_id INTEGER NOT NULL REFERENCES catalog_brands (brand_id), price_cents INTEGER NOT NULL CHECK (price_cents >= 0), stock INTEGER NOT NULL DEFAULT 0 CHECK (stock >= 0));
INSERT INTO catalog_brands (brand_id, name) VALUES (1, 'Acorn Tools'), (2, 'Lumen Office'), (3, 'Harbor Storage'), (4, 'Pine Kitchen');
INSERT INTO catalog_items (item_id, sku, name, brand_id, price_cents, stock) VALUES (1, 'ACR-001', 'Claw hammer', 1, 1890, 12), (2, 'ACR-002', 'Hex key set', 1, 990, 3), (3, 'LUM-001', 'Desk organizer', 2, 1490, 8), (4, 'LUM-002', 'Stapler', 2, 690, 0), (5, 'HAR-001', 'Storage box 10 L', 3, 1290, 20), (6, 'HAR-002', 'Drawer unit', 3, 4590, 2);
```

## Rubrica

- Correção, 40%: as quatro respostas batem exatamente, incluindo Pine Kitchen com 0 itens.
- Integridade, 30%: cada comando de proteção falha por causa de uma restrição, não de um erro de digitação.
- Modelagem, 20%: chaves, NOT NULL, UNIQUE, CHECK e DEFAULT são usados onde as regras pedem, e valores monetários ficam em centavos inteiros.
- Repetibilidade, 10%: o script pode ser executado duas vezes sem erros.

## Segurança

Trabalhe apenas no seu banco de prática descartável. O projeto cria apenas as tabelas catalog_brands e catalog_items e as remove antes; as marcas e os itens são fictícios.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Próximo: Relatórios de vendas e estoque](../sales-stock-reports/README.pt-BR.md)
