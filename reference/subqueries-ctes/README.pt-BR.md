# Subqueries e CTEs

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

Aulas relacionadas: [Subqueries escalares](../../modules/m05/scalar-subqueries/README.pt-BR.md) · [Subqueries com IN e EXISTS](../../modules/m05/in-exists-subqueries/README.pt-BR.md) · [Subqueries correlacionadas](../../modules/m05/correlated-subqueries/README.pt-BR.md) · [Tabelas derivadas](../../modules/m05/derived-tables/README.pt-BR.md) · [Common table expressions](../../modules/m05/common-table-expressions/README.pt-BR.md) · [CTEs recursivas](../../modules/m05/recursive-ctes/README.pt-BR.md)

[Catálogo canônico](../../curriculum/reference-catalog.json) · [Especificação técnica](../../docs/specs/sql-reference/README.pt-BR.md)

## Operações

### Subquery escalar · `m12.subqueries-ctes.scalar-subquery`

Usar uma subquery que retorna um valor dentro de uma expressão.

Efeito: Apenas lê dados. · Aulas relacionadas: [Subqueries escalares](../../modules/m05/scalar-subqueries/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT ... WHERE column_a = (SELECT MAX(column_a) FROM t)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT sku FROM products WHERE unit_price_cents = (SELECT max(unit_price_cents) FROM products);
```

Resultado:

```text
TOL-001
```

Nota: Se uma subquery escalar retorna mais de uma linha, o PostgreSQL gera erro e o SQLite usa a primeira linha em silêncio.

### Subquery com IN · `m12.subqueries-ctes.in-subquery`

Manter as linhas cujo valor aparece no resultado de uma subquery.

Efeito: Apenas lê dados. · Aulas relacionadas: [Subqueries com IN e EXISTS](../../modules/m05/in-exists-subqueries/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT ... WHERE key IN (SELECT key FROM t)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT name FROM customers WHERE customer_id IN (SELECT customer_id FROM orders WHERE status = 'pending') ORDER BY name;
```

Resultado:

```text
Ana Example
Bruno Sample
```

Nota: NOT IN não retorna linhas quando a subquery produz um NULL; prefira NOT EXISTS para anti-joins.

### EXISTS e NOT EXISTS · `m12.subqueries-ctes.exists-subquery`

Testar se uma subquery correlacionada encontra pelo menos uma linha.

Efeito: Apenas lê dados. · Aulas relacionadas: [Subqueries com IN e EXISTS](../../modules/m05/in-exists-subqueries/README.pt-BR.md) · [Subqueries correlacionadas](../../modules/m05/correlated-subqueries/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT ... WHERE NOT EXISTS (SELECT 1 FROM t WHERE t.key = outer.key)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT name FROM customers c WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.customer_id);
```

Resultado:

```text
Elena Mock
```

### Tabela derivada · `m12.subqueries-ctes.derived-table`

Consultar o resultado de uma subquery no FROM como se fosse uma tabela.

Efeito: Apenas lê dados. · Aulas relacionadas: [Tabelas derivadas](../../modules/m05/derived-tables/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT ... FROM (SELECT ...) AS alias`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT max(total) FROM (SELECT order_id, sum(quantity * unit_price_cents) AS total FROM order_items GROUP BY order_id) AS t;
```

Resultado:

```text
8470
```

Nota: O PostgreSQL anterior à versão 16 exige alias numa tabela derivada; o SQLite não.

### Common table expression · `m12.subqueries-ctes.common-table-expression`

Nomear um resultado intermediário com WITH e consultá-lo logo abaixo.

Efeito: Apenas lê dados. · Aulas relacionadas: [Common table expressions](../../modules/m05/common-table-expressions/README.pt-BR.md)

**SQL padrão** · `standard`: `WITH name AS (SELECT ...) SELECT ... FROM name`

**SQLite · PostgreSQL** · `verified`

```sql
WITH totals AS (SELECT order_id, sum(quantity * unit_price_cents) AS total FROM order_items GROUP BY order_id) SELECT order_id, total FROM totals WHERE total > 7000 ORDER BY order_id;
```

Resultado:

```text
2 | 8470
4 | 7960
```

### CTE recursiva · `m12.subqueries-ctes.recursive-cte`

Gerar linhas passo a passo com WITH RECURSIVE e uma condição de parada.

Efeito: Apenas lê dados. · Aulas relacionadas: [CTEs recursivas](../../modules/m05/recursive-ctes/README.pt-BR.md)

**SQL padrão** · `standard`: `WITH RECURSIVE name (n) AS (SELECT 1 UNION ALL SELECT n + 1 FROM name WHERE n < 3) SELECT n FROM name`

**SQLite · PostgreSQL** · `verified`

```sql
WITH RECURSIVE days(n) AS (SELECT 1 UNION ALL SELECT n + 1 FROM days WHERE n < 3) SELECT n FROM days;
```

Resultado:

```text
1
2
3
```

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Joins e operações de conjunto](../joins-set-operations/README.pt-BR.md) · [Próximo: Window functions](../window-functions/README.pt-BR.md)
