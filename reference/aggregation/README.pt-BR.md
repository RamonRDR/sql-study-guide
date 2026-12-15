# Agregação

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

Aulas relacionadas: [Funções de agregação](../../modules/m03/aggregate-functions/README.pt-BR.md) · [COUNT(*), COUNT(coluna) e COUNT(DISTINCT)](../../modules/m03/count-variants/README.pt-BR.md) · [GROUP BY](../../modules/m03/group-by/README.pt-BR.md) · [Armadilhas de agrupamento](../../modules/m03/grouping-pitfalls/README.pt-BR.md) · [Filtrando grupos com HAVING](../../modules/m03/having/README.pt-BR.md) · [Agregação condicional](../../modules/m03/conditional-aggregation/README.pt-BR.md) · [Construindo relatórios de resumo](../../modules/m03/summary-reports/README.pt-BR.md)

[Catálogo canônico](../../curriculum/reference-catalog.json) · [Especificação técnica](../../docs/specs/sql-reference/README.pt-BR.md)

## Operações

### Contar linhas · `m12.aggregation.count-rows`

Contar linhas com count(*); count(coluna) ignora NULLs.

Efeito: Apenas lê dados. · Aulas relacionadas: [Funções de agregação](../../modules/m03/aggregate-functions/README.pt-BR.md) · [COUNT(*), COUNT(coluna) e COUNT(DISTINCT)](../../modules/m03/count-variants/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT COUNT(*) FROM table_name`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT count(*) FROM orders;
```

Resultado:

```text
6
```

### Contar valores distintos · `m12.aggregation.count-distinct`

Contar quantos valores diferentes e não NULL uma coluna tem.

Efeito: Apenas lê dados. · Aulas relacionadas: [COUNT(*), COUNT(coluna) e COUNT(DISTINCT)](../../modules/m03/count-variants/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT COUNT(DISTINCT column_a) FROM table_name`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT count(DISTINCT customer_id) FROM orders;
```

Resultado:

```text
4
```

### Soma e média · `m12.aggregation.sum-average`

Somar valores com sum e tirar a média com avg; os dois ignoram NULLs.

Efeito: Apenas lê dados. · Aulas relacionadas: [Funções de agregação](../../modules/m03/aggregate-functions/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT SUM(column_a), AVG(column_a) FROM table_name`

**SQLite** · `verified`

```sql
SELECT sum(quantity), avg(quantity) FROM order_items WHERE order_id = 5;
```

Resultado:

```text
6 | 2.0
```

**PostgreSQL** · `verified`

```sql
SELECT sum(quantity), avg(quantity) FROM order_items WHERE order_id = 5;
```

Resultado:

```text
6 | 2.0000000000000000
```

Nota: Os tipos do resultado diferem: o avg do SQLite retorna ponto flutuante e o avg de inteiros no PostgreSQL retorna numeric com muitas casas decimais. Arredonde ou converta antes de comparar.

### Mínimo e máximo · `m12.aggregation.min-max`

Encontrar o menor e o maior valor de uma coluna.

Efeito: Apenas lê dados. · Aulas relacionadas: [Funções de agregação](../../modules/m03/aggregate-functions/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT MIN(column_a), MAX(column_a) FROM table_name`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT min(unit_price_cents), max(unit_price_cents) FROM products;
```

Resultado:

```text
450 | 3490
```

### Agrupar linhas · `m12.aggregation.group-rows`

Agregar por grupo com GROUP BY; toda coluna selecionada é agrupada ou agregada.

Efeito: Apenas lê dados. · Aulas relacionadas: [GROUP BY](../../modules/m03/group-by/README.pt-BR.md) · [Armadilhas de agrupamento](../../modules/m03/grouping-pitfalls/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT column_a, COUNT(*) FROM table_name GROUP BY column_a`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT status, count(*) FROM orders GROUP BY status ORDER BY status;
```

Resultado:

```text
cancelled | 1
pending | 2
shipped | 3
```

Nota: O SQLite aceita colunas soltas que não são agrupadas nem agregadas e retorna o valor de alguma linha; o PostgreSQL as rejeita. Escreva consultas que o PostgreSQL aceite.

### Filtrar grupos · `m12.aggregation.filter-groups`

Manter apenas os grupos cujo agregado atende a uma condição com HAVING.

Efeito: Apenas lê dados. · Aulas relacionadas: [Filtrando grupos com HAVING](../../modules/m03/having/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT ... GROUP BY column_a HAVING COUNT(*) > 1`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT customer_id, count(*) FROM orders GROUP BY customer_id HAVING count(*) > 1 ORDER BY customer_id;
```

Resultado:

```text
1 | 2
2 | 2
```

### Agregado condicional · `m12.aggregation.conditional-aggregate`

Agregar apenas as linhas que atendem a uma condição com FILTER (WHERE ...).

Efeito: Apenas lê dados. · Aulas relacionadas: [Agregação condicional](../../modules/m03/conditional-aggregation/README.pt-BR.md)

**SQL padrão** · `standard`: `COUNT(*) FILTER (WHERE condition)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT count(*) FILTER (WHERE status = 'shipped'), count(*) FROM orders;
```

Resultado:

```text
3 | 6
```

Nota: O SQLite aceita FILTER em agregados desde a 3.30. A alternativa portável é sum(CASE WHEN condição THEN 1 ELSE 0 END).

### Concatenar um grupo · `m12.aggregation.concatenate-group`

Juntar os valores de um grupo num único texto.

Efeito: Apenas lê dados. · Aulas relacionadas: [Construindo relatórios de resumo](../../modules/m03/summary-reports/README.pt-BR.md)

**SQL padrão** · `standard`: `LISTAGG(column_a, ',') WITHIN GROUP (ORDER BY column_a)`

**SQLite** · `verified`

```sql
SELECT group_concat(code, ',') IN ('WH-N,WH-S', 'WH-S,WH-N') FROM warehouses;
```

Resultado:

```text
1
```

**PostgreSQL** · `verified`

```sql
SELECT string_agg(code, ',' ORDER BY code) FROM warehouses;
```

Resultado:

```text
WH-N,WH-S
```

Nota: Antes da 3.44, o group_concat do SQLite não garante a ordem dos valores, por isso o exemplo só confere que os dois códigos aparecem. O string_agg do PostgreSQL aceita ORDER BY dentro da chamada.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Funções de texto e data](../text-date-functions/README.pt-BR.md) · [Próximo: Joins e operações de conjunto](../joins-set-operations/README.pt-BR.md)
