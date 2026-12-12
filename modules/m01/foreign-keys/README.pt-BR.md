# Chaves estrangeiras e relacionamentos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Explicar como chaves estrangeiras modelam relacionamentos um-para-muitos e integridade referencial

## Pré-requisitos

[Chaves primárias](../primary-keys/README.pt-BR.md).

## Conceitos

Uma chave estrangeira é uma coluna cujos valores precisam corresponder a uma chave primária ou única de outra tabela, chamada de pai. products.category_id referencia categories.category_id: cada produto aponta para uma categoria, e uma categoria pode ser referenciada por muitos produtos. Esse é um relacionamento um-para-muitos.

Integridade referencial significa que nenhuma linha filha aponta para um pai inexistente. O SGBD verifica isso em inserções, atualizações e na exclusão do pai. O PostgreSQL sempre aplica chaves estrangeiras; o SQLite só as aplica depois de PRAGMA foreign_keys = ON na conexão.

## Exemplos

Encontre os filhos da categoria 4 e depois a linha pai para a qual apontam:

```sql
SELECT sku, category_id FROM products WHERE category_id = 4 ORDER BY sku;
SELECT name FROM categories WHERE category_id = 4;
```

Depois tente inserir um produto que referencia uma categoria inexistente:

```sql
INSERT INTO products (product_id, sku, name, category_id, supplier_id, unit_price_cents) VALUES (13, 'BAD-001', 'Orphan product', 99, 1, 100);
```

## Resultados esperados

A primeira consulta devolve STO-001, STO-002 e STO-003, todos com categoria 4; a segunda devolve Storage. A inserção falha: o SQLite informa FOREIGN KEY constraint failed quando as chaves estrangeiras estão ligadas, e o PostgreSQL informa uma violação da restrição de chave estrangeira.

## Erros comuns

Esquecer PRAGMA foreign_keys = ON no SQLite, de modo que a linha órfã é aceita em silêncio. Excluir uma linha pai que ainda tem filhos. Declarar a chave estrangeira do lado errado: ela pertence ao lado muitos.

## Segurança

Se a inserção órfã funcionar porque as chaves estrangeiras estavam desligadas, recarregue o dataset com o pragma ativado. Nunca desative verificações de restrição para fazer os dados caberem.

## Atividade guiada

Liste todas as chaves estrangeiras do schema do dataset e desenhe os relacionamentos entre as oito tabelas, marcando o lado um e o lado muitos de cada um.

## Resumo

Chaves estrangeiras modelam relacionamentos um-para-muitos e mantêm toda referência válida; ative-as explicitamente no SQLite.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Chaves primárias](../primary-keys/README.pt-BR.md) · [Próxima: Tipos de dados essenciais](../data-types/README.pt-BR.md)
