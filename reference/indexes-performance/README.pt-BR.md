# Índices e desempenho

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar intenção, sintaxe, efeito e suporte por dialeto de 6 operações lógicas

## Escopo

Uma entrada por operação lógica, com uma forma em SQL padrão e variantes para SQLite e PostgreSQL. Os exemplos rodam no dataset fictício de prática; sintaxe parecida nunca é tomada como prova de comportamento equivalente, e cada diferença é indicada numa nota.

Status:

- `standard`: Forma definida pelo padrão SQL, mostrada como base conceitual; não executada.
- `extension`: Nenhuma forma padrão é afirmada; cada motor usa a sua própria sintaxe.
- `verified`: Exemplo executado por scripts/m12_smoke.py numa cópia nova do dataset de prática, com o resultado mostrado.
- `documentary`: Sintaxe mostrada, mas não executada pelas verificações da referência; a linha de evidência indica a aula cujas verificações a cobrem, ou nenhuma.
- `unsupported`: O motor não tem equivalente direto; veja a nota.

Aulas relacionadas: [Índices B-tree](../../modules/m09/btree-indexes/README.pt-BR.md) · [Restrições UNIQUE e CHECK](../../modules/m06/unique-and-check/README.pt-BR.md) · [Índices compostos e de cobertura](../../modules/m09/composite-indexes/README.pt-BR.md) · [Predicados compatíveis com índices](../../modules/m09/index-friendly-predicates/README.pt-BR.md) · [Lendo planos de execução](../../modules/m09/execution-plans/README.pt-BR.md) · [Estatísticas e manutenção](../../modules/m09/statistics-maintenance/README.pt-BR.md)

[Catálogo canônico](../../curriculum/reference-catalog.json) · [Especificação técnica](../../docs/specs/sql-reference/README.pt-BR.md)

## Operações

### Criar um índice · `m12.indexes-performance.create-index`

Acelerar buscas numa coluna; os resultados continuam iguais, só o caminho de acesso muda.

Efeito: Altera o schema; pratique num banco descartável. · Aulas relacionadas: [Índices B-tree](../../modules/m09/btree-indexes/README.pt-BR.md)

**SQL padrão** · `extension`. Nenhuma forma padrão é afirmada; cada motor usa a sua própria sintaxe.

**SQLite · PostgreSQL** · `verified`

```sql
CREATE INDEX ref_idx_orders_customer ON orders (customer_id);
SELECT count(*) FROM orders WHERE customer_id = 1;
```

Resultado:

```text
2
```

Nota: O padrão SQL não define índices; os dois motores usam CREATE INDEX. Os planos são verificados no M09, não aqui.

### Índice único · `m12.indexes-performance.unique-index`

Indexar uma coluna e rejeitar valores duplicados ao mesmo tempo.

Efeito: Altera o schema; pratique num banco descartável. · Aulas relacionadas: [Índices B-tree](../../modules/m09/btree-indexes/README.pt-BR.md) · [Restrições UNIQUE e CHECK](../../modules/m06/unique-and-check/README.pt-BR.md)

**SQL padrão** · `extension`. Nenhuma forma padrão é afirmada; cada motor usa a sua própria sintaxe.

**SQLite** · `verified`

```sql
CREATE UNIQUE INDEX ref_idx_warehouse_name ON warehouses (name);
INSERT INTO warehouses (warehouse_id, code, name) VALUES (3, 'WH-X', 'North Hub');
```

Erro esperado contendo: `UNIQUE constraint failed: warehouses.name`

**PostgreSQL** · `verified`

```sql
CREATE UNIQUE INDEX ref_idx_warehouse_name ON warehouses (name);
INSERT INTO warehouses (warehouse_id, code, name) VALUES (3, 'WH-X', 'North Hub');
```

Erro esperado contendo: `duplicate key value violates unique constraint`

### Índice composto · `m12.indexes-performance.composite-index`

Indexar várias colunas numa ordem escolhida; a primeira coluna é a mais importante.

Efeito: Altera o schema; pratique num banco descartável. · Aulas relacionadas: [Índices compostos e de cobertura](../../modules/m09/composite-indexes/README.pt-BR.md)

**SQL padrão** · `extension`. Nenhuma forma padrão é afirmada; cada motor usa a sua própria sintaxe.

**SQLite · PostgreSQL** · `verified`

```sql
CREATE INDEX ref_idx_movements_product_day ON stock_movements (product_id, moved_on);
SELECT count(*) FROM stock_movements WHERE product_id = 1 AND moved_on >= '2026-01-03';
```

Resultado:

```text
1
```

### Índice parcial · `m12.indexes-performance.partial-index`

Indexar apenas as linhas que atendem a uma condição WHERE.

Efeito: Altera o schema; pratique num banco descartável. · Aulas relacionadas: [Predicados compatíveis com índices](../../modules/m09/index-friendly-predicates/README.pt-BR.md)

**SQL padrão** · `extension`. Nenhuma forma padrão é afirmada; cada motor usa a sua própria sintaxe.

**SQLite · PostgreSQL** · `verified`

```sql
CREATE INDEX ref_idx_pending_orders ON orders (ordered_on) WHERE status = 'pending';
SELECT order_id FROM orders WHERE status = 'pending' ORDER BY ordered_on;
```

Resultado:

```text
3
6
```

Nota: Uma consulta só pode usar um índice parcial quando o seu WHERE implica a condição do índice.

### Mostrar o plano da consulta · `m12.indexes-performance.explain-plan`

Perguntar ao motor como ele vai executar uma consulta, sem alterar dados.

Efeito: Lê ou atualiza informações do planejador; os resultados das consultas não mudam. · Aulas relacionadas: [Lendo planos de execução](../../modules/m09/execution-plans/README.pt-BR.md)

**SQL padrão** · `extension`. Nenhuma forma padrão é afirmada; cada motor usa a sua própria sintaxe.

**SQLite** · `documentary`

```sql
EXPLAIN QUERY PLAN SELECT * FROM orders WHERE customer_id = 1;
```

Evidência: [Lendo planos de execução](../../modules/m09/execution-plans/README.pt-BR.md)

**PostgreSQL** · `documentary`

```sql
EXPLAIN SELECT * FROM orders WHERE customer_id = 1;
```

Evidência: [Lendo planos de execução](../../modules/m09/execution-plans/README.pt-BR.md)

Nota: O texto do plano, os custos e os tempos mudam entre versões, por isso as verificações do M09 conferem apenas trechos estáveis. O EXPLAIN ANALYZE do PostgreSQL executa a consulta.

### Atualizar estatísticas do planejador · `m12.indexes-performance.update-statistics`

Atualizar as estatísticas que o planejador usa para escolher planos.

Efeito: Lê ou atualiza informações do planejador; os resultados das consultas não mudam. · Aulas relacionadas: [Estatísticas e manutenção](../../modules/m09/statistics-maintenance/README.pt-BR.md)

**SQL padrão** · `extension`. Nenhuma forma padrão é afirmada; cada motor usa a sua própria sintaxe.

**SQLite** · `documentary`

```sql
ANALYZE;
```

Evidência: [Estatísticas e manutenção](../../modules/m09/statistics-maintenance/README.pt-BR.md)

**PostgreSQL** · `documentary`

```sql
ANALYZE products;
```

Evidência: [Estatísticas e manutenção](../../modules/m09/statistics-maintenance/README.pt-BR.md)

Nota: O SQLite guarda estatísticas em sqlite_stat1; o PostgreSQL também as atualiza em segundo plano pelo autovacuum.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Modificação e transações](../modification-transactions/README.pt-BR.md) · [Próximo: Segurança e administração](../security-administration/README.pt-BR.md)
