# Consultas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar intenção, sintaxe, efeito e suporte por dialeto de 12 operações lógicas

## Escopo

Uma entrada por operação lógica, com uma forma em SQL padrão e variantes para SQLite e PostgreSQL. Os exemplos rodam no dataset fictício de prática; sintaxe parecida nunca é tomada como prova de comportamento equivalente, e cada diferença é indicada numa nota.

Status:

- `standard`: Forma definida pelo padrão SQL, mostrada como base conceitual; não executada.
- `extension`: Nenhuma forma padrão é afirmada; cada motor usa a sua própria sintaxe.
- `verified`: Exemplo executado por scripts/m12_smoke.py numa cópia nova do dataset de prática, com o resultado mostrado.
- `documentary`: Sintaxe mostrada, mas não executada pelas verificações da referência; a linha de evidência indica a aula cujas verificações a cobrem, ou nenhuma.
- `unsupported`: O motor não tem equivalente direto; veja a nota.

Aulas relacionadas: [SELECT e lista de colunas](../../modules/m02/select-columns/README.pt-BR.md) · [Ordenando com ORDER BY](../../modules/m02/order-by/README.pt-BR.md) · [NULL e lógica de três valores](../../modules/m01/null-semantics/README.pt-BR.md) · [LIMIT e OFFSET](../../modules/m02/limit-offset/README.pt-BR.md) · [Paginação por chave](../../modules/m09/keyset-pagination/README.pt-BR.md) · [DISTINCT e duplicatas](../../modules/m02/distinct/README.pt-BR.md) · [Expressões CASE](../../modules/m02/case-expressions/README.pt-BR.md)

[Catálogo canônico](../../curriculum/reference-catalog.json) · [Especificação técnica](../../docs/specs/sql-reference/README.pt-BR.md)

## Operações

### Selecionar colunas · `m12.querying.select-columns`

Retornar apenas as colunas nomeadas, na ordem listada.

Efeito: Apenas lê dados. · Aulas relacionadas: [SELECT e lista de colunas](../../modules/m02/select-columns/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT column_a, column_b FROM table_name`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT code, name FROM warehouses ORDER BY code;
```

Resultado:

```text
WH-N | North Hub
WH-S | South Hub
```

### Selecionar todas as colunas · `m12.querying.select-all-columns`

Retornar todas as colunas com *, útil para explorar, mas frágil em código de aplicação.

Efeito: Apenas lê dados. · Aulas relacionadas: [SELECT e lista de colunas](../../modules/m02/select-columns/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT * FROM table_name`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT * FROM warehouses ORDER BY warehouse_id;
```

Resultado:

```text
1 | WH-N | North Hub
2 | WH-S | South Hub
```

### Alias de coluna · `m12.querying.column-alias`

Renomear uma coluna de saída com AS; o alias nomeia o resultado, não a coluna armazenada.

Efeito: Apenas lê dados. · Aulas relacionadas: [SELECT e lista de colunas](../../modules/m02/select-columns/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT column_a AS alias_name FROM table_name`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT name AS category_name FROM categories ORDER BY category_name;
```

Resultado:

```text
Cables
Hand Tools
Office Supplies
Storage
```

### Coluna calculada · `m12.querying.computed-column`

Calcular um valor por linha a partir de outras colunas na lista do SELECT.

Efeito: Apenas lê dados. · Aulas relacionadas: [SELECT e lista de colunas](../../modules/m02/select-columns/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT column_a * column_b AS result FROM table_name`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT product_id, quantity * unit_price_cents AS line_total_cents FROM order_items WHERE order_id = 1 ORDER BY product_id;
```

Resultado:

```text
1 | 2580
7 | 2250
```

### Ordenar de forma decrescente · `m12.querying.order-descending`

Ordenar linhas do maior para o menor com DESC; sem ORDER BY, a ordem das linhas não é garantida.

Efeito: Apenas lê dados. · Aulas relacionadas: [Ordenando com ORDER BY](../../modules/m02/order-by/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT column_a FROM table_name ORDER BY column_a DESC`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT code FROM warehouses ORDER BY code DESC;
```

Resultado:

```text
WH-S
WH-N
```

### Ordenar por várias colunas · `m12.querying.order-multiple-columns`

Desempatar com chaves de ordenação adicionais, cada uma com a sua direção.

Efeito: Apenas lê dados. · Aulas relacionadas: [Ordenando com ORDER BY](../../modules/m02/order-by/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT ... ORDER BY column_a ASC, column_b DESC`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT category_id, sku FROM products WHERE category_id <= 2 ORDER BY category_id, unit_price_cents DESC;
```

Resultado:

```text
1 | CAB-003
1 | CAB-002
1 | CAB-001
2 | TOL-001
2 | TOL-002
2 | TOL-003
```

### Posicionar NULLs no início ou no fim · `m12.querying.nulls-ordering`

Escolher onde os NULLs ficam com NULLS FIRST ou NULLS LAST, em vez de depender do padrão do motor.

Efeito: Apenas lê dados. · Aulas relacionadas: [Ordenando com ORDER BY](../../modules/m02/order-by/README.pt-BR.md) · [NULL e lógica de três valores](../../modules/m01/null-semantics/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT ... ORDER BY column_a NULLS FIRST`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT c.name, o.order_id FROM customers c LEFT JOIN orders o ON o.customer_id = c.customer_id AND o.status = 'pending' ORDER BY o.order_id NULLS FIRST, c.name;
```

Resultado:

```text
Carla Demo | NULL
Diego Test | NULL
Elena Mock | NULL
Ana Example | 3
Bruno Sample | 6
```

Nota: Os padrões diferem: em ordem crescente o SQLite coloca os NULLs primeiro e o PostgreSQL por último. O SQLite aceita NULLS FIRST e NULLS LAST desde a versão 3.30.

### Limitar linhas · `m12.querying.limit-rows`

Retornar no máximo N linhas; combine com ORDER BY para que a seleção seja determinística.

Efeito: Apenas lê dados. · Aulas relacionadas: [LIMIT e OFFSET](../../modules/m02/limit-offset/README.pt-BR.md)

**SQL padrão** · `extension`. Nenhuma forma padrão é afirmada; cada motor usa a sua própria sintaxe.

**SQLite · PostgreSQL** · `verified`

```sql
SELECT sku FROM products ORDER BY unit_price_cents DESC LIMIT 3;
```

Resultado:

```text
TOL-001
OFF-003
CAB-003
```

Nota: LIMIT é uma extensão comum; a forma padrão é FETCH FIRST, mostrada na próxima operação.

### Buscar as primeiras linhas · `m12.querying.fetch-first`

Limitar linhas com a cláusula padrão FETCH FIRST.

Efeito: Apenas lê dados. · Aulas relacionadas: [LIMIT e OFFSET](../../modules/m02/limit-offset/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT ... ORDER BY column_a FETCH FIRST 3 ROWS ONLY`

**SQLite** · `unsupported`. O motor não tem equivalente direto; veja a nota.

**PostgreSQL** · `verified`

```sql
SELECT sku FROM products ORDER BY unit_price_cents DESC FETCH FIRST 3 ROWS ONLY;
```

Resultado:

```text
TOL-001
OFF-003
CAB-003
```

Nota: O SQLite não aceita FETCH FIRST; use LIMIT nele.

### Pular linhas · `m12.querying.skip-rows`

Pular as primeiras linhas com OFFSET para ler uma página; offsets grandes ainda percorrem as linhas puladas.

Efeito: Apenas lê dados. · Aulas relacionadas: [LIMIT e OFFSET](../../modules/m02/limit-offset/README.pt-BR.md) · [Paginação por chave](../../modules/m09/keyset-pagination/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT ... ORDER BY column_a OFFSET 3 ROWS FETCH NEXT 3 ROWS ONLY`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT sku FROM products ORDER BY unit_price_cents DESC LIMIT 3 OFFSET 3;
```

Resultado:

```text
STO-001
CAB-002
CAB-001
```

### Remover linhas duplicadas · `m12.querying.distinct-rows`

Retornar uma vez cada combinação distinta das colunas selecionadas.

Efeito: Apenas lê dados. · Aulas relacionadas: [DISTINCT e duplicatas](../../modules/m02/distinct/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT DISTINCT column_a FROM table_name`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT DISTINCT status FROM orders ORDER BY status;
```

Resultado:

```text
cancelled
pending
shipped
```

### Expressão condicional · `m12.querying.case-expression`

Escolher um valor por linha com CASE WHEN ... THEN ... ELSE ... END.

Efeito: Apenas lê dados. · Aulas relacionadas: [Expressões CASE](../../modules/m02/case-expressions/README.pt-BR.md)

**SQL padrão** · `standard`: `CASE WHEN condition THEN value_a ELSE value_b END`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT sku, CASE WHEN unit_price_cents >= 2000 THEN 'high' ELSE 'standard' END AS price_band FROM products WHERE category_id = 1 ORDER BY sku;
```

Resultado:

```text
CAB-001 | standard
CAB-002 | standard
CAB-003 | high
```

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Próximo: Filtros e operadores](../filtering-operators/README.pt-BR.md)
