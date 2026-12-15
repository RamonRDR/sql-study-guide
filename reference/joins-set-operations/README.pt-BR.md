# Joins e operações de conjunto

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar intenção, sintaxe, efeito e suporte por dialeto de 10 operações lógicas

## Escopo

Uma entrada por operação lógica, com uma forma em SQL padrão e variantes para SQLite e PostgreSQL. Os exemplos rodam no dataset fictício de prática; sintaxe parecida nunca é tomada como prova de comportamento equivalente, e cada diferença é indicada numa nota.

Status:

- `standard`: Forma definida pelo padrão SQL, mostrada como base conceitual; não executada.
- `extension`: Nenhuma forma padrão é afirmada; cada motor usa a sua própria sintaxe.
- `verified`: Exemplo executado por scripts/m12_smoke.py numa cópia nova do dataset de prática, com o resultado mostrado.
- `documentary`: Sintaxe mostrada, mas não executada pelas verificações da referência; a linha de evidência indica a aula cujas verificações a cobrem, ou nenhuma.
- `unsupported`: O motor não tem equivalente direto; veja a nota.

Aulas relacionadas: [INNER JOIN](../../modules/m04/inner-join/README.pt-BR.md) · [LEFT JOIN e correspondências ausentes](../../modules/m04/left-join/README.pt-BR.md) · [RIGHT e FULL OUTER JOIN](../../modules/m04/right-full-join/README.pt-BR.md) · [CROSS JOIN e produtos cartesianos acidentais](../../modules/m04/cross-join/README.pt-BR.md) · [Self joins](../../modules/m04/self-join/README.pt-BR.md) · [UNION, INTERSECT e EXCEPT](../../modules/m04/set-operations/README.pt-BR.md) · [Semi-joins e anti-joins](../../modules/m04/semi-anti-joins/README.pt-BR.md)

[Catálogo canônico](../../curriculum/reference-catalog.json) · [Especificação técnica](../../docs/specs/sql-reference/README.pt-BR.md)

## Operações

### Inner join · `m12.joins-set-operations.inner-join`

Combinar linhas de duas tabelas quando a condição de junção corresponde.

Efeito: Apenas lê dados. · Aulas relacionadas: [INNER JOIN](../../modules/m04/inner-join/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT ... FROM a JOIN b ON b.key = a.key`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT p.sku, c.name FROM products p JOIN categories c ON c.category_id = p.category_id WHERE p.product_id IN (1, 4) ORDER BY p.sku;
```

Resultado:

```text
CAB-001 | Cables
TOL-001 | Hand Tools
```

### Left join · `m12.joins-set-operations.left-join`

Manter todas as linhas da tabela da esquerda e preencher correspondências ausentes com NULLs.

Efeito: Apenas lê dados. · Aulas relacionadas: [LEFT JOIN e correspondências ausentes](../../modules/m04/left-join/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT ... FROM a LEFT JOIN b ON b.key = a.key`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT c.name, count(o.order_id) FROM customers c LEFT JOIN orders o ON o.customer_id = c.customer_id GROUP BY c.customer_id, c.name ORDER BY c.customer_id;
```

Resultado:

```text
Ana Example | 2
Bruno Sample | 2
Carla Demo | 1
Diego Test | 1
Elena Mock | 0
```

### Right join · `m12.joins-set-operations.right-join`

Manter todas as linhas da tabela da direita; normalmente reescrito como left join com as tabelas trocadas.

Efeito: Apenas lê dados. · Aulas relacionadas: [RIGHT e FULL OUTER JOIN](../../modules/m04/right-full-join/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT ... FROM a RIGHT JOIN b ON b.key = a.key`

**SQLite · PostgreSQL** · `verified` · SQLite 3.39.0+

```sql
SELECT c.name, o.order_id FROM orders o RIGHT JOIN customers c ON c.customer_id = o.customer_id WHERE o.order_id IS NULL;
```

Resultado:

```text
Elena Mock | NULL
```

Nota: O SQLite suporta RIGHT JOIN desde a 3.39; em versões anteriores, troque as tabelas e use LEFT JOIN.

### Full outer join · `m12.joins-set-operations.full-join`

Manter as linhas sem correspondência dos dois lados, com NULLs onde falta o outro lado.

Efeito: Apenas lê dados. · Aulas relacionadas: [RIGHT e FULL OUTER JOIN](../../modules/m04/right-full-join/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT ... FROM a FULL JOIN b ON b.key = a.key`

**SQLite · PostgreSQL** · `verified` · SQLite 3.39.0+

```sql
SELECT c.name, p.sku FROM (SELECT * FROM categories WHERE category_id <= 2) c FULL JOIN (SELECT * FROM products WHERE unit_price_cents > 2400) p ON p.category_id = c.category_id ORDER BY coalesce(p.sku, ''), coalesce(c.name, '');
```

Resultado:

```text
Cables | NULL
NULL | OFF-003
Hand Tools | TOL-001
```

Nota: O SQLite suporta FULL JOIN desde a 3.39. O exemplo ordena com coalesce porque os motores posicionam NULLs de forma diferente.

### Cross join · `m12.joins-set-operations.cross-join`

Combinar cada linha de uma tabela com cada linha de outra; o número de linhas se multiplica.

Efeito: Apenas lê dados. · Aulas relacionadas: [CROSS JOIN e produtos cartesianos acidentais](../../modules/m04/cross-join/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT ... FROM a CROSS JOIN b`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT w.code, s.name FROM warehouses w CROSS JOIN (SELECT name FROM suppliers WHERE supplier_id <= 2) s ORDER BY w.code, s.name;
```

Resultado:

```text
WH-N | Atlas Parts Co.
WH-N | Blue Harbor Supply
WH-S | Atlas Parts Co.
WH-S | Blue Harbor Supply
```

### Self join · `m12.joins-set-operations.self-join`

Juntar uma tabela com ela mesma usando dois aliases para comparar linhas da mesma tabela.

Efeito: Apenas lê dados. · Aulas relacionadas: [Self joins](../../modules/m04/self-join/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT ... FROM t AS a JOIN t AS b ON ...`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT a.sku, b.sku FROM products a JOIN products b ON b.category_id = a.category_id AND b.unit_price_cents < a.unit_price_cents WHERE a.category_id = 1 ORDER BY a.sku, b.sku;
```

Resultado:

```text
CAB-002 | CAB-001
CAB-003 | CAB-001
CAB-003 | CAB-002
```

### Union · `m12.joins-set-operations.union`

Empilhar dois resultados compatíveis e remover linhas duplicadas.

Efeito: Apenas lê dados. · Aulas relacionadas: [UNION, INTERSECT e EXCEPT](../../modules/m04/set-operations/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT ... UNION SELECT ...`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT country_code FROM suppliers UNION SELECT 'BR' ORDER BY 1;
```

Resultado:

```text
BR
ES
US
```

### Union all · `m12.joins-set-operations.union-all`

Empilhar dois resultados compatíveis e manter todas as linhas, inclusive duplicadas.

Efeito: Apenas lê dados. · Aulas relacionadas: [UNION, INTERSECT e EXCEPT](../../modules/m04/set-operations/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT ... UNION ALL SELECT ...`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT 'BR' UNION ALL SELECT country_code FROM suppliers ORDER BY 1;
```

Resultado:

```text
BR
BR
ES
US
```

### Intersect · `m12.joins-set-operations.intersect`

Retornar as linhas distintas presentes nos dois resultados.

Efeito: Apenas lê dados. · Aulas relacionadas: [UNION, INTERSECT e EXCEPT](../../modules/m04/set-operations/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT ... INTERSECT SELECT ...`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT customer_id FROM orders WHERE status = 'shipped' INTERSECT SELECT customer_id FROM orders WHERE status = 'pending' ORDER BY 1;
```

Resultado:

```text
1
2
```

### Except · `m12.joins-set-operations.except`

Retornar as linhas distintas do primeiro resultado que não aparecem no segundo.

Efeito: Apenas lê dados. · Aulas relacionadas: [UNION, INTERSECT e EXCEPT](../../modules/m04/set-operations/README.pt-BR.md) · [Semi-joins e anti-joins](../../modules/m04/semi-anti-joins/README.pt-BR.md)

**SQL padrão** · `standard`: `SELECT ... EXCEPT SELECT ...`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT customer_id FROM customers EXCEPT SELECT customer_id FROM orders ORDER BY 1;
```

Resultado:

```text
5
```

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Agregação](../aggregation/README.pt-BR.md) · [Próximo: Subqueries e CTEs](../subqueries-ctes/README.pt-BR.md)
