# Filtros e operadores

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

Aulas relacionadas: [Filtrando com WHERE](../../modules/m02/where-filters/README.pt-BR.md) · [IN, BETWEEN e LIKE](../../modules/m02/in-between-like/README.pt-BR.md) · [Funções de texto](../../modules/m02/text-functions/README.pt-BR.md) · [Filtrando valores NULL](../../modules/m02/null-filters/README.pt-BR.md) · [NULL e lógica de três valores](../../modules/m01/null-semantics/README.pt-BR.md)

[Catálogo canônico](../../curriculum/reference-catalog.json) · [Especificação técnica](../../docs/specs/sql-reference/README.pt-BR.md)

## Operações

### Comparar valores · `m12.filtering-operators.compare-values`

Manter as linhas em que uma comparação com =, <>, <, <=, > ou >= é verdadeira.

Efeito: Apenas lê dados. · Aulas relacionadas: [Filtrando com WHERE](../../modules/m02/where-filters/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT ... WHERE column_a < 600`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT sku FROM products WHERE unit_price_cents < 600 ORDER BY sku;
```

Resultado:

```text
OFF-001
STO-003
```

### Combinar condições · `m12.filtering-operators.combine-conditions`

Combinar condições com AND, OR e NOT; use parênteses para deixar a precedência explícita.

Efeito: Apenas lê dados. · Aulas relacionadas: [Filtrando com WHERE](../../modules/m02/where-filters/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT ... WHERE a AND (b OR NOT c)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT sku FROM products WHERE active = 1 AND (category_id = 2 OR unit_price_cents < 500) ORDER BY sku;
```

Resultado:

```text
OFF-001
TOL-001
TOL-002
```

### Corresponder a uma lista · `m12.filtering-operators.match-list`

Manter as linhas cujo valor é igual a um item de uma lista com IN.

Efeito: Apenas lê dados. · Aulas relacionadas: [IN, BETWEEN e LIKE](../../modules/m02/in-between-like/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT ... WHERE column_a IN (value_1, value_2)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT order_id FROM orders WHERE status IN ('pending', 'cancelled') ORDER BY order_id;
```

Resultado:

```text
3
4
6
```

### Corresponder a um intervalo · `m12.filtering-operators.match-range`

Manter as linhas dentro de um intervalo inclusivo com BETWEEN.

Efeito: Apenas lê dados. · Aulas relacionadas: [IN, BETWEEN e LIKE](../../modules/m02/in-between-like/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT ... WHERE column_a BETWEEN low AND high`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT order_id FROM orders WHERE ordered_on BETWEEN '2026-01-10' AND '2026-01-20' ORDER BY order_id;
```

Resultado:

```text
3
4
5
```

### Corresponder a um padrão · `m12.filtering-operators.match-pattern`

Comparar texto com LIKE, em que % representa qualquer sequência e _ um caractere.

Efeito: Apenas lê dados. · Aulas relacionadas: [IN, BETWEEN e LIKE](../../modules/m02/in-between-like/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT ... WHERE column_a LIKE '%part%'`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT sku FROM products WHERE name LIKE '%cable%' ORDER BY sku;
```

Resultado:

```text
CAB-001
CAB-002
CAB-003
```

### Correspondência sem diferenciar maiúsculas · `m12.filtering-operators.case-insensitive-match`

Comparar texto sem considerar maiúsculas e minúsculas; a forma portável compara valores em minúsculas.

Efeito: Apenas lê dados. · Aulas relacionadas: [IN, BETWEEN e LIKE](../../modules/m02/in-between-like/README.pt-BR.md) · [Funções de texto](../../modules/m02/text-functions/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT ... WHERE LOWER(column_a) LIKE 'part%'`

**SQLite** · `verified`

```sql
SELECT sku FROM products WHERE name LIKE 'usb%' ORDER BY sku;
```

Resultado:

```text
CAB-001
CAB-002
```

**PostgreSQL** · `verified`

```sql
SELECT sku FROM products WHERE name ILIKE 'usb%' ORDER BY sku;
```

Resultado:

```text
CAB-001
CAB-002
```

Nota: O LIKE do SQLite ignora maiúsculas em letras ASCII por padrão; o LIKE do PostgreSQL diferencia maiúsculas e ILIKE é uma extensão do PostgreSQL. lower(name) LIKE 'usb%' funciona nos dois.

### Testar NULL · `m12.filtering-operators.test-null`

Encontrar valores ausentes com IS NULL; uma comparação como = NULL nunca é verdadeira.

Efeito: Apenas lê dados. · Aulas relacionadas: [Filtrando valores NULL](../../modules/m02/null-filters/README.pt-BR.md) · [NULL e lógica de três valores](../../modules/m01/null-semantics/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT ... WHERE column_a IS NULL`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT c.name FROM customers c LEFT JOIN orders o ON o.customer_id = c.customer_id WHERE o.order_id IS NULL;
```

Resultado:

```text
Elena Mock
```

### Comparação segura com NULL · `m12.filtering-operators.null-safe-comparison`

Tratar dois NULLs como iguais e um NULL e um valor como diferentes.

Efeito: Apenas lê dados. · Aulas relacionadas: [NULL e lógica de três valores](../../modules/m01/null-semantics/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT ... WHERE column_a IS DISTINCT FROM column_b`

**SQLite** · `verified`

```sql
SELECT count(*) FROM (SELECT 1 AS a, CAST(NULL AS INTEGER) AS b UNION ALL SELECT NULL, NULL UNION ALL SELECT 1, 1) AS t WHERE a IS NOT b;
```

Resultado:

```text
1
```

**PostgreSQL** · `verified`

```sql
SELECT count(*) FROM (SELECT 1 AS a, CAST(NULL AS INTEGER) AS b UNION ALL SELECT NULL, NULL UNION ALL SELECT 1, 1) AS t WHERE a IS DISTINCT FROM b;
```

Resultado:

```text
1
```

Nota: O SQLite usa IS e IS NOT para essa comparação há muito tempo e aceita IS DISTINCT FROM apenas desde a 3.39; o PostgreSQL usa IS DISTINCT FROM.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Consultas](../querying/README.pt-BR.md) · [Próximo: Funções de texto e data](../text-date-functions/README.pt-BR.md)
