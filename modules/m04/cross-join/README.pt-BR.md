# CROSS JOIN e produtos cartesianos acidentais

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Reconhecer produtos cartesianos intencionais e acidentais

## Pré-requisitos

[INNER JOIN](../inner-join/README.pt-BR.md).

## Conceitos

CROSS JOIN devolve todas as combinações de linhas das duas tabelas: o produto cartesiano. Com 12 produtos e 2 depósitos ele devolve 24 linhas. Ele é útil de propósito, por exemplo para montar uma grade com todos os depósitos e categorias antes de contar o que existe em cada célula.

O mesmo produto aparece por acidente quando falta uma condição de join. Listar tabelas com vírgulas e esquecer a condição no WHERE, ou escrever um ON que não relaciona as tabelas, multiplica as linhas. Um resultado com muito mais linhas do que qualquer uma das tabelas, ou totais grandes demais por um fator redondo, é o sinal mais comum.

## Exemplos

Um produto intencional, uma grade de depósitos e categorias, um produto acidental e a correção:

```sql
SELECT COUNT(*) AS combinations FROM products CROSS JOIN warehouses;
SELECT w.code, c.name AS category FROM warehouses AS w CROSS JOIN categories AS c ORDER BY w.code, c.name;
SELECT COUNT(*) AS rows_returned FROM orders, order_items;
SELECT COUNT(*) AS rows_returned FROM orders AS o JOIN order_items AS oi ON oi.order_id = o.order_id;
```

## Resultados esperados

A primeira consulta devolve 24 combinações. A grade devolve 8 linhas: WH-N e WH-S com Cables, Hand Tools, Office Supplies e Storage. Listar orders e order_items sem condição devolve 72 linhas, 6 pedidos vezes 12 linhas; juntá-los por order_id devolve as 12 linhas reais.

## Erros comuns

Usar a sintaxe com vírgula e esquecer a condição de join. Confiar em totais sem conferir a contagem de linhas. Adicionar DISTINCT para esconder as duplicatas de um produto acidental em vez de corrigir a condição.

## Segurança

Um produto cartesiano de duas tabelas grandes pode devolver milhões de linhas e sobrecarregar o servidor. Conte as linhas antes em tabelas desconhecidas e prefira JOIN explícito com ON a vírgulas.

## Atividade guiada

Monte com CROSS JOIN a grade de todos os depósitos e todos os motivos de stock_movements, usando os três valores de reason. Depois preveja a contagem de linhas antes de executar.

## Resumo

CROSS JOIN devolve todas as combinações de propósito; um produto cartesiano acidental vem de uma condição de join ausente ou errada e aparece como contagens de linhas infladas.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Self joins](../self-join/README.pt-BR.md) · [Próxima: Semi-joins e anti-joins](../semi-anti-joins/README.pt-BR.md)
