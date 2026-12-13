# Primeira forma normal

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Detectar grupos repetidos e valores não atômicos

## Pré-requisitos

[Diagramas ER e cardinalidade](../er-diagrams/README.pt-BR.md).

## Conceitos

Formas normais são regras que eliminam redundância e as anomalias que ela causa. A primeira forma normal (1FN) exige que cada coluna guarde um único valor do seu domínio e que a tabela não tenha grupos repetidos, como colunas item1, item2 e item3 ou uma lista separada por vírgulas em uma coluna.

Listas em uma coluna parecem práticas, mas derrotam o banco. Buscar exige casamento de padrões, que encontra falsos positivos; contar, fazer join e restringir os elementos exige truques com strings; e nenhuma chave estrangeira consegue conferi-los. A correção da 1FN move cada elemento para a sua própria linha em uma tabela separada, com chave formada pelo pai e pelo elemento. A atomicidade depende do uso: um endereço completo pode ser um único valor se ninguém consulta suas partes.

## Exemplos

Uma tabela legada com uma lista de SKUs por pedido, pesquisada com LIKE:

```sql
DROP TABLE IF EXISTS legacy_orders;
CREATE TEMP TABLE legacy_orders (order_ref TEXT PRIMARY KEY, customer TEXT NOT NULL, skus TEXT NOT NULL);
INSERT INTO legacy_orders (order_ref, customer, skus) VALUES ('A-1', 'Ana Example', 'CAB-001,OFF-002'), ('A-2', 'Bruno Sample', 'CAB-0015,STO-001'), ('A-3', 'Carla Demo', 'TOL-001');
SELECT order_ref FROM legacy_orders WHERE skus LIKE '%CAB-001%' ORDER BY order_ref;
```

Os mesmos dados com uma linha por item do pedido:

```sql
DROP TABLE IF EXISTS legacy_order_lines;
CREATE TEMP TABLE legacy_order_lines (order_ref TEXT NOT NULL, sku TEXT NOT NULL, PRIMARY KEY (order_ref, sku));
INSERT INTO legacy_order_lines (order_ref, sku) VALUES ('A-1', 'CAB-001'), ('A-1', 'OFF-002'), ('A-2', 'CAB-0015'), ('A-2', 'STO-001'), ('A-3', 'TOL-001');
SELECT order_ref FROM legacy_order_lines WHERE sku = 'CAB-001' ORDER BY order_ref;
SELECT order_ref, COUNT(*) AS lines FROM legacy_order_lines GROUP BY order_ref ORDER BY order_ref;
```

## Resultados esperados

LIKE devolve A-1 e A-2, porque o padrão também casa com CAB-0015 dentro da lista de A-2. A tabela atômica devolve só A-1 para CAB-001 e conta 2, 2 e 1 linhas por pedido com um GROUP BY simples.

## Erros comuns

Guardar valores separados por vírgula e separá-los em toda consulta. Adicionar colunas numeradas para valores repetidos. Tratar um valor como não atômico só porque tem partes que ninguém usa. Esquecer a chave primária da nova tabela filha.

## Segurança

As duas tabelas são temporárias; nada muda no dataset.

## Atividade guiada

Uma tabela de fornecedores guarda telefones como phone1 e phone2. Projete uma alternativa em 1FN, crie-a como tabelas temporárias e escreva a consulta que lista fornecedores sem nenhum telefone.

## Resumo

A 1FN guarda um valor por coluna e move grupos repetidos e listas para linhas de uma tabela separada.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Relacionamentos muitos-para-muitos](../many-to-many/README.pt-BR.md) · [Próxima: Segunda e terceira formas normais](../second-third-normal-forms/README.pt-BR.md)
