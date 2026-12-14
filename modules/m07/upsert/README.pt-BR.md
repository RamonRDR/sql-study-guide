# UPSERT com ON CONFLICT

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Inserir ou atualizar linhas com ON CONFLICT

## Pré-requisitos

[INSERT](../insert/README.pt-BR.md) e [Restrições UNIQUE e CHECK](../../m06/unique-and-check/README.pt-BR.md).

## Conceitos

Um upsert insere uma linha ou atualiza a linha existente quando o insert violaria uma restrição de unicidade. Os dois motores o escrevem como INSERT ... ON CONFLICT (alvo) DO UPDATE SET ...; o SQLite o suporta desde a versão 3.24. O alvo nomeia as colunas únicas que decidem o conflito. No SET, a linha existente usa o nome da tabela, e a linha proposta usa o nome especial excluded. DO NOTHING mantém a linha existente, e um WHERE depois de DO UPDATE só atualiza quando uma condição vale.

Os motores diferem quando um comando propõe a mesma chave duas vezes. O PostgreSQL rejeita, porque uma linha não pode ser afetada duas vezes por um comando; o SQLite processa as linhas uma depois da outra e atualiza a mesma linha duas vezes. Esta aula usa uma tabela temporária stock_levels, recriada antes de cada exemplo.

## Exemplos

Crie a tabela; execute este bloco de novo antes de cada exemplo:

```sql
DROP TABLE IF EXISTS stock_levels;
CREATE TEMP TABLE stock_levels (product_id INTEGER PRIMARY KEY, on_hand INTEGER NOT NULL);
INSERT INTO stock_levels (product_id, on_hand) VALUES (1, 40), (2, 15);
```

Uma chave nova é inserida:

```sql
INSERT INTO stock_levels (product_id, on_hand) VALUES (3, 10) ON CONFLICT (product_id) DO UPDATE SET on_hand = stock_levels.on_hand + excluded.on_hand;
SELECT product_id, on_hand FROM stock_levels ORDER BY product_id;
```

Uma chave existente soma ao estoque:

```sql
INSERT INTO stock_levels (product_id, on_hand) VALUES (1, 10) ON CONFLICT (product_id) DO UPDATE SET on_hand = stock_levels.on_hand + excluded.on_hand;
SELECT product_id, on_hand FROM stock_levels ORDER BY product_id;
```

DO NOTHING mantém a linha existente:

```sql
INSERT INTO stock_levels (product_id, on_hand) VALUES (2, 99) ON CONFLICT (product_id) DO NOTHING;
SELECT product_id, on_hand FROM stock_levels ORDER BY product_id;
```

Atualize só quando o novo valor for maior:

```sql
INSERT INTO stock_levels (product_id, on_hand) VALUES (1, 30), (2, 25) ON CONFLICT (product_id) DO UPDATE SET on_hand = excluded.on_hand WHERE excluded.on_hand > stock_levels.on_hand;
SELECT product_id, on_hand FROM stock_levels ORDER BY product_id;
```

Um INSERT simples em uma chave existente:

```sql
INSERT INTO stock_levels (product_id, on_hand) VALUES (1, 5);
```

A mesma chave duas vezes em um comando e, no SQLite, o resultado:

```sql
INSERT INTO stock_levels (product_id, on_hand) VALUES (1, 5), (1, 5) ON CONFLICT (product_id) DO UPDATE SET on_hand = stock_levels.on_hand + excluded.on_hand;
```

```sql
SELECT product_id, on_hand FROM stock_levels ORDER BY product_id;
```

## Resultados esperados

A chave nova adiciona o produto 3 com 10. A chave existente transforma 40 em 50. DO NOTHING mantém 40 e 15. O update condicional mantém o produto 1 em 40, porque 30 é menor, e eleva o produto 2 para 25. O INSERT simples falha com UNIQUE constraint failed: stock_levels.product_id ou duplicate key value violates unique constraint. Com a chave duas vezes, o PostgreSQL informa ON CONFLICT DO UPDATE command cannot affect row a second time, enquanto o SQLite aplica as duas linhas e o produto 1 chega a 50.

## Erros comuns

Escrever ON CONFLICT em colunas sem restrição de unicidade. Confundir a linha existente com excluded. Usar upsert onde um duplicado deveria ser erro. Enviar a mesma chave duas vezes em um comando do PostgreSQL.

## Segurança

Um upsert pode sobrescrever dados em silêncio. Use-o só quando substituir ou somar é a regra desejada, e teste antes em uma tabela temporária, como aqui.

## Atividade guiada

Escreva um upsert que registra uma mudança de preço em uma tabela temporária price_list com chave sku, mantendo o menor entre o preço existente e o proposto. Teste um sku novo, um preço maior e um preço menor.

## Resumo

INSERT ... ON CONFLICT insere ou atualiza em um único comando; excluded é a linha proposta, e os dois motores o suportam com pequenas diferenças.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: DELETE](../delete/README.pt-BR.md) · [Próxima: RETURNING](../returning/README.pt-BR.md)
