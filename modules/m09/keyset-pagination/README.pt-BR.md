# Paginação por chave

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Substituir varreduras com OFFSET grande por paginação por chave

## Pré-requisitos

[Índices compostos e de cobertura](../composite-indexes/README.pt-BR.md) · [LIMIT e OFFSET](../../m02/limit-offset/README.pt-BR.md).

## Conceitos

A paginação com OFFSET pede uma página pulando linhas: a página 5001 de 3 linhas significa produzir e descartar 15000 linhas antes. Quanto mais funda a página, mais trabalho, mesmo com índice. As páginas também se deslocam quando linhas são inseridas ou apagadas antes delas, então quem lê pode ver uma linha duas vezes ou perder uma.

A paginação por chave, também chamada de seek pagination, guarda a última chave da página anterior e pede as linhas depois dela: WHERE event_id maior que o último id, ORDER BY event_id, LIMIT 3. Com um índice na chave de ordenação, o motor salta direto para o início da página, e inserções antes dela não a deslocam. A chave de ordenação precisa ser única; quando não é, acrescente uma coluna única como critério de desempate e compare as duas, o que valores de linha como (amount_cents, event_id) deixam conciso.

A paginação por chave não salta para um número de página qualquer, então serve para navegação de próxima e anterior e para exportações de dados, enquanto o OFFSET continua aceitável em tabelas pequenas.

## Exemplos

Reconstrua a tabela de laboratório com índices para as duas ordenações:

```sql
DROP TABLE IF EXISTS event_lab;
CREATE TEMP TABLE event_lab AS WITH RECURSIVE n (i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n WHERE i < 20000) SELECT i AS event_id, i % 1000 AS customer_no, (i * 37) % 5000 AS amount_cents, CASE WHEN i % 10 = 0 THEN 'error' ELSE 'ok' END AS status, 'C' || (1000 + i % 1000) AS customer_code FROM n;
CREATE UNIQUE INDEX idx_event_lab_id ON event_lab (event_id);
CREATE INDEX idx_event_lab_amount_id ON event_lab (amount_cents, event_id);
```

A mesma página com OFFSET e com chave:

```sql
SELECT event_id, amount_cents FROM event_lab ORDER BY event_id LIMIT 3 OFFSET 15000;
SELECT event_id, amount_cents FROM event_lab WHERE event_id > 15000 ORDER BY event_id LIMIT 3;
```

Como cada versão usa o índice:

```sql
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id, amount_cents FROM event_lab ORDER BY event_id LIMIT 3 OFFSET 15000;
EXPLAIN QUERY PLAN SELECT event_id, amount_cents FROM event_lab WHERE event_id > 15000 ORDER BY event_id LIMIT 3;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id, amount_cents FROM event_lab WHERE event_id > 15000 ORDER BY event_id LIMIT 3;
```

```text
OFFSET   SCAN event_lab USING INDEX idx_event_lab_id
keyset   SEARCH event_lab USING INDEX idx_event_lab_id (event_id>?)
```

Insira um evento antes da página e pergunte de novo:

```sql
INSERT INTO event_lab (event_id, customer_no, amount_cents, status, customer_code) VALUES (0, 0, 0, 'ok', 'C1000');
SELECT event_id, amount_cents FROM event_lab ORDER BY event_id LIMIT 3 OFFSET 15000;
SELECT event_id, amount_cents FROM event_lab WHERE event_id > 15000 ORDER BY event_id LIMIT 3;
```

Uma página ordenada por valor, com event_id como desempate:

```sql
SELECT event_id, amount_cents FROM event_lab WHERE (amount_cents, event_id) > (0, 10000) ORDER BY amount_cents, event_id LIMIT 3;
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id, amount_cents FROM event_lab WHERE (amount_cents, event_id) > (0, 10000) ORDER BY amount_cents, event_id LIMIT 3;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id, amount_cents FROM event_lab WHERE (amount_cents, event_id) > (0, 10000) ORDER BY amount_cents, event_id LIMIT 3;
```

## Resultados esperados

As duas consultas de página devolvem os eventos 15001, 15002 e 15003 com valores 37, 74 e 111. Para o OFFSET, o SQLite percorre o índice desde o início e descarta 15000 entradas, mas para a chave busca direto no índice; o plano por chave do PostgreSQL mostra Index Cond: (event_id > 15000). Depois de inserir o evento 0, a página com OFFSET se desloca para 15000, 15001 e 15002, enquanto a página por chave não muda. A página depois de (0, 10000) devolve 15000 e 20000 com valor 0 e depois 2973 com valor 1, e os dois motores buscam em idx_event_lab_amount_id com a condição de valor de linha.

## Erros comuns

Paginar por uma chave de ordenação não única sem desempate. Usar OFFSET para páginas fundas de tabelas grandes. Misturar direções de ordenação sem um índice compatível. Guardar o número da página em vez da última chave.

## Segurança

O evento inserido vai apenas para a tabela temporária de laboratório.

## Atividade guiada

Escreva a consulta da página depois de (37, 15001) na ordem por valor e a consulta da página antes do evento 15001 na ordem por event_id, usando ORDER BY event_id DESC e invertendo o resultado.

## Resumo

A paginação por chave busca depois da última chave em vez de pular linhas, o que mantém páginas fundas rápidas e estáveis quando linhas são inseridas.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Consultas N+1 e processamento em lote](../n-plus-one/README.pt-BR.md) · [Próxima: Estatísticas e manutenção](../statistics-maintenance/README.pt-BR.md)
