# Window functions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar intenção, sintaxe, efeito e suporte por dialeto de 8 operações lógicas

## Escopo

Uma entrada por operação lógica, com uma forma em SQL padrão e variantes para SQLite e PostgreSQL. Os exemplos rodam no dataset fictício de prática; sintaxe parecida nunca é tomada como prova de comportamento equivalente, e cada diferença é indicada numa nota.

Status:

- `standard`: Forma definida pelo padrão SQL, mostrada como base conceitual; não executada.
- `extension`: Nenhuma forma padrão é afirmada; cada motor usa a sua própria sintaxe.
- `verified`: Exemplo executado por scripts/m12_smoke.py numa cópia nova do dataset de prática, com o resultado mostrado.
- `documentary`: Sintaxe mostrada, mas não executada pelas verificações da referência; a linha de evidência indica a aula cujas verificações a cobrem, ou nenhuma.
- `unsupported`: O motor não tem equivalente direto; veja a nota.

Aulas relacionadas: [Fundamentos de window functions](../../modules/m05/window-basics/README.pt-BR.md) · [Funções de ranking](../../modules/m05/ranking-functions/README.pt-BR.md) · [Totais acumulados e frames](../../modules/m05/running-totals/README.pt-BR.md) · [LAG, LEAD e comparações entre períodos](../../modules/m05/lag-lead/README.pt-BR.md)

[Catálogo canônico](../../curriculum/reference-catalog.json) · [Especificação técnica](../../docs/specs/sql-reference/README.pt-BR.md)

## Operações

### Numerar linhas · `m12.window-functions.row-number`

Atribuir 1, 2, 3 ... na ordem da janela com row_number.

Efeito: Apenas lê dados. · Aulas relacionadas: [Fundamentos de window functions](../../modules/m05/window-basics/README.pt-BR.md) · [Funções de ranking](../../modules/m05/ranking-functions/README.pt-BR.md)

**SQL padrão** · `standard`: `ROW_NUMBER() OVER (ORDER BY column_a)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT sku, row_number() OVER (ORDER BY unit_price_cents DESC) AS position FROM products WHERE category_id = 1 ORDER BY position;
```

Resultado:

```text
CAB-003 | 1
CAB-002 | 2
CAB-001 | 3
```

### Ranking com lacunas · `m12.window-functions.rank`

Dar o mesmo posto aos empates e pular as posições seguintes com rank.

Efeito: Apenas lê dados. · Aulas relacionadas: [Funções de ranking](../../modules/m05/ranking-functions/README.pt-BR.md)

**SQL padrão** · `standard`: `RANK() OVER (ORDER BY column_a DESC)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT order_id, product_id, rank() OVER (ORDER BY quantity DESC) AS position FROM order_items WHERE order_id IN (1, 2, 5) ORDER BY position, order_id, product_id;
```

Resultado:

```text
1 | 7 | 1
5 | 8 | 2
1 | 1 | 3
2 | 9 | 3
5 | 5 | 3
2 | 4 | 6
5 | 3 | 6
```

### Ranking sem lacunas · `m12.window-functions.dense-rank`

Dar o mesmo posto aos empates e continuar com o número seguinte com dense_rank.

Efeito: Apenas lê dados. · Aulas relacionadas: [Funções de ranking](../../modules/m05/ranking-functions/README.pt-BR.md)

**SQL padrão** · `standard`: `DENSE_RANK() OVER (ORDER BY column_a DESC)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT order_id, product_id, dense_rank() OVER (ORDER BY quantity DESC) AS position FROM order_items WHERE order_id IN (1, 2, 5) ORDER BY position, order_id, product_id;
```

Resultado:

```text
1 | 7 | 1
5 | 8 | 2
1 | 1 | 3
2 | 9 | 3
5 | 5 | 3
2 | 4 | 4
5 | 3 | 4
```

### Agregado por partição · `m12.window-functions.partition-aggregate`

Mostrar um agregado do grupo em cada linha com PARTITION BY, sem colapsar as linhas.

Efeito: Apenas lê dados. · Aulas relacionadas: [Fundamentos de window functions](../../modules/m05/window-basics/README.pt-BR.md)

**SQL padrão** · `standard`: `MAX(column_a) OVER (PARTITION BY column_b)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT sku, unit_price_cents, max(unit_price_cents) OVER (PARTITION BY category_id) FROM products WHERE category_id IN (1, 4) ORDER BY sku;
```

Resultado:

```text
CAB-001 | 1290 | 2190
CAB-002 | 1690 | 2190
CAB-003 | 2190 | 2190
STO-001 | 1990 | 1990
STO-002 | 690 | 1990
STO-003 | 540 | 1990
```

### Total acumulado · `m12.window-functions.running-total`

Acumular uma soma na ordem da janela.

Efeito: Apenas lê dados. · Aulas relacionadas: [Totais acumulados e frames](../../modules/m05/running-totals/README.pt-BR.md)

**SQL padrão** · `standard`: `SUM(column_a) OVER (ORDER BY column_b)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT movement_id, quantity, sum(quantity) OVER (ORDER BY movement_id) FROM stock_movements WHERE product_id = 1 ORDER BY movement_id;
```

Resultado:

```text
1 | 50 | 50
12 | -2 | 48
```

### Frame deslizante · `m12.window-functions.sliding-frame`

Agregar sobre um número fixo de linhas vizinhas com ROWS BETWEEN.

Efeito: Apenas lê dados. · Aulas relacionadas: [Totais acumulados e frames](../../modules/m05/running-totals/README.pt-BR.md)

**SQL padrão** · `standard`: `SUM(column_a) OVER (ORDER BY column_b ROWS BETWEEN 1 PRECEDING AND CURRENT ROW)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT movement_id, sum(quantity) OVER (ORDER BY movement_id ROWS BETWEEN 1 PRECEDING AND CURRENT ROW) FROM stock_movements WHERE product_id IN (1, 7) ORDER BY movement_id;
```

Resultado:

```text
1 | 50
6 | 150
12 | 98
13 | -7
```

### Valor da linha anterior · `m12.window-functions.previous-row`

Ler um valor da linha anterior na ordem da janela com lag.

Efeito: Apenas lê dados. · Aulas relacionadas: [LAG, LEAD e comparações entre períodos](../../modules/m05/lag-lead/README.pt-BR.md)

**SQL padrão** · `standard`: `LAG(column_a) OVER (ORDER BY column_b)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT order_id, ordered_on, lag(ordered_on) OVER (ORDER BY ordered_on) FROM orders WHERE customer_id = 1 ORDER BY ordered_on;
```

Resultado:

```text
1 | 2026-01-05 | NULL
3 | 2026-01-12 | 2026-01-05
```

### Valor da próxima linha · `m12.window-functions.next-row`

Ler um valor da próxima linha na ordem da janela com lead.

Efeito: Apenas lê dados. · Aulas relacionadas: [LAG, LEAD e comparações entre períodos](../../modules/m05/lag-lead/README.pt-BR.md)

**SQL padrão** · `standard`: `LEAD(column_a) OVER (ORDER BY column_b)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT order_id, lead(order_id) OVER (ORDER BY order_id) FROM orders WHERE status = 'shipped' ORDER BY order_id;
```

Resultado:

```text
1 | 2
2 | 5
5 | NULL
```

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Subqueries e CTEs](../subqueries-ctes/README.pt-BR.md) · [Próximo: Definição de dados](../data-definition/README.pt-BR.md)
