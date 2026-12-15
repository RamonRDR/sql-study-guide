# Predicados compatíveis com índices

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Reescrever predicados que impedem o uso de índices

## Pré-requisitos

[Índices B-tree](../btree-indexes/README.pt-BR.md).

## Conceitos

Um predicado é compatível com índices, às vezes chamado de sargable, quando o motor consegue transformá-lo em uma busca no índice: a coluna indexada fica sozinha de um lado da comparação. Envolver a coluna em aritmética ou em uma função a esconde, porque o índice guarda customer_no, não customer_no + 1, e guarda customer_code, não substr(customer_code, 1, 4). O motor então precisa calcular a expressão para cada linha.

A correção é reescrever a condição para deixar a coluna sozinha: leve a aritmética para o lado da constante e troque um prefixo extraído por função por um intervalo na própria coluna. Quando uma função é inevitável, um índice na expressão é outra opção, mas ele atende só àquela expressão exata. Compare também tipos compatíveis, para que o motor não precise converter a coluna.

A condição reescrita precisa devolver as mesmas linhas, então confira os resultados além dos planos.

## Exemplos

Reconstrua a tabela de laboratório com índices em customer_no e customer_code:

```sql
DROP TABLE IF EXISTS event_lab;
CREATE TEMP TABLE event_lab AS WITH RECURSIVE n (i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n WHERE i < 20000) SELECT i AS event_id, i % 1000 AS customer_no, (i * 37) % 5000 AS amount_cents, CASE WHEN i % 10 = 0 THEN 'error' ELSE 'ok' END AS status, 'C' || (1000 + i % 1000) AS customer_code FROM n;
CREATE INDEX idx_event_lab_customer ON event_lab (customer_no);
CREATE INDEX idx_event_lab_code ON event_lab (customer_code);
```

Aritmética na coluna e depois a mesma condição reescrita:

```sql
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE customer_no + 1 = 8;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id FROM event_lab WHERE customer_no + 1 = 8;
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE customer_no = 7;
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id FROM event_lab WHERE customer_no = 7;
-- SQLite and PostgreSQL
SELECT COUNT(*) AS events FROM event_lab WHERE customer_no + 1 = 8;
SELECT COUNT(*) AS events FROM event_lab WHERE customer_no = 7;
```

Uma função na coluna e depois o mesmo prefixo como intervalo:

```sql
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE substr(customer_code, 1, 4) = 'C100';
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id FROM event_lab WHERE substr(customer_code, 1, 4) = 'C100';
-- SQLite
EXPLAIN QUERY PLAN SELECT event_id FROM event_lab WHERE customer_code >= 'C100' AND customer_code < 'C101';
-- PostgreSQL
EXPLAIN (COSTS OFF) SELECT event_id FROM event_lab WHERE customer_code >= 'C100' AND customer_code < 'C101';
-- SQLite and PostgreSQL
SELECT COUNT(*) AS events FROM event_lab WHERE substr(customer_code, 1, 4) = 'C100';
SELECT COUNT(*) AS events FROM event_lab WHERE customer_code >= 'C100' AND customer_code < 'C101';
```

## Resultados esperados

customer_no + 1 = 8 percorre a tabela inteira nos dois motores, enquanto customer_no = 7 busca em idx_event_lab_customer; as duas contagens são 20. substr(customer_code, 1, 4) = 'C100' percorre a tabela, enquanto o intervalo de C100 até C101 busca em idx_event_lab_code; as duas contagens são 200, os eventos dos clientes C1000 a C1009.

## Erros comuns

Aplicar funções como lower ou substr a uma coluna indexada no WHERE. Escrever condições de data ou de aritmética do lado da coluna. Reescrever um predicado sem conferir que ele devolve as mesmas linhas. Criar um índice de expressão para um formato de consulta que depois muda.

## Segurança

Os índices são criados na tabela temporária de laboratório e somem com ela.

## Atividade guiada

Reescreva amount_cents / 100 = 25 de modo que possa usar um índice em amount_cents, prove que as duas formas devolvem a mesma contagem e compare seus planos depois de criar esse índice.

## Resumo

Deixe a coluna indexada sozinha nas comparações; leve os cálculos para o lado da constante e transforme prefixos em intervalos.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Índices compostos e de cobertura](../composite-indexes/README.pt-BR.md) · [Próxima: Consultas N+1 e processamento em lote](../n-plus-one/README.pt-BR.md)
