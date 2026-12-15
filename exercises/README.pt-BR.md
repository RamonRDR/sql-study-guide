# Exercícios SQL

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Resolver 30 exercícios SQL corrigidos por comparação determinística de resultados

## Pré-requisitos

[O dataset de prática de estoque](../modules/m00/inventory-dataset/README.pt-BR.md)

## Instruções

Escreva uma consulta por exercício e rode-a numa cópia nova do dataset de prática num banco descartável. Ela está correta quando o resultado tem as colunas esperadas na ordem e os mesmos valores, comparados como texto, com a mesma ordem de linhas quando o exercício diz que a ordem importa. Qualquer consulta que produza esse resultado está correta; a solução de referência é uma opção. Registre sua nota como x/30.

[Catálogo canônico](../curriculum/assessment-catalog.json) · [Especificação técnica](../docs/specs/quizzes-exercises/README.pt-BR.md)

## Exercícios

### EJ01 · Lista de preços dos produtos

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Consulta SQL.

Referências curriculares: [SELECT e lista de colunas](../modules/m02/select-columns/README.pt-BR.md) · [Ordenando com ORDER BY](../modules/m02/order-by/README.pt-BR.md)

Liste SKU, nome e preço unitário em centavos de todos os produtos, do mais barato ao mais caro. Desempate por SKU.

Colunas esperadas: `sku`, `name`, `unit_price_cents`. A ordem das linhas importa.

### EJ02 · Produtos inativos

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Consulta SQL.

Referências curriculares: [Filtrando com WHERE](../modules/m02/where-filters/README.pt-BR.md)

Retorne product_id e nome de todos os produtos inativos.

Colunas esperadas: `product_id`, `name`. A ordem das linhas não importa.

### EJ03 · Cabos pelo prefixo do SKU

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Consulta SQL.

Referências curriculares: [IN, BETWEEN e LIKE](../modules/m02/in-between-like/README.pt-BR.md)

Retorne SKU e nome dos produtos cujo SKU começa com CAB, ordenados por SKU.

Colunas esperadas: `sku`, `name`. A ordem das linhas importa.

### EJ04 · Pedidos num intervalo de datas

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Consulta SQL.

Referências curriculares: [IN, BETWEEN e LIKE](../modules/m02/in-between-like/README.pt-BR.md) · [Ordenando com ORDER BY](../modules/m02/order-by/README.pt-BR.md)

Retorne order_id e ordered_on dos pedidos feitos de 2026-01-10 a 2026-01-20, inclusive, por data.

Colunas esperadas: `order_id`, `ordered_on`. A ordem das linhas importa.

### EJ05 · Pedidos por status

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Consulta SQL.

Referências curriculares: [GROUP BY](../modules/m03/group-by/README.pt-BR.md) · [COUNT(*), COUNT(coluna) e COUNT(DISTINCT)](../modules/m03/count-variants/README.pt-BR.md)

Conte os pedidos de cada status. Retorne status e order_count, ordenados por status.

Colunas esperadas: `status`, `order_count`. A ordem das linhas importa.

### EJ06 · Estatísticas de preço

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Consulta SQL.

Referências curriculares: [Funções de agregação](../modules/m03/aggregate-functions/README.pt-BR.md)

Retorne o menor e o maior preço unitário entre produtos ativos, como min_price e max_price.

Colunas esperadas: `min_price`, `max_price`. A ordem das linhas importa.

### EJ07 · Produtos com a categoria

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Consulta SQL.

Referências curriculares: [INNER JOIN](../modules/m04/inner-join/README.pt-BR.md)

Liste o nome de cada produto com o nome da categoria, ordenado por product_id. Nomeie as colunas product e category.

Colunas esperadas: `product`, `category`. A ordem das linhas importa.

### EJ08 · Produtos por fornecedor

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Consulta SQL.

Referências curriculares: [INNER JOIN](../modules/m04/inner-join/README.pt-BR.md) · [GROUP BY](../modules/m03/group-by/README.pt-BR.md)

Retorne o nome de cada fornecedor e a quantidade de produtos como product_count, ordenado pelo nome do fornecedor.

Colunas esperadas: `supplier`, `product_count`. A ordem das linhas importa.

### EJ09 · Pedidos por cliente, incluindo zero

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Consulta SQL.

Referências curriculares: [LEFT JOIN e correspondências ausentes](../modules/m04/left-join/README.pt-BR.md) · [COUNT(*), COUNT(coluna) e COUNT(DISTINCT)](../modules/m03/count-variants/README.pt-BR.md)

Retorne o nome de todos os clientes com a quantidade de pedidos como order_count, incluindo clientes sem pedidos, ordenado por customer_id.

Colunas esperadas: `name`, `order_count`. A ordem das linhas importa.

### EJ10 · Valor de cada pedido

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Consulta SQL.

Referências curriculares: [Funções de agregação](../modules/m03/aggregate-functions/README.pt-BR.md) · [INNER JOIN](../modules/m04/inner-join/README.pt-BR.md)

Retorne order_id e o total do pedido em centavos como total_cents (quantidade vezes preço unitário), ordenado por order_id.

Colunas esperadas: `order_id`, `total_cents`. A ordem das linhas importa.

### EJ11 · Clientes com vários pedidos

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Consulta SQL.

Referências curriculares: [Filtrando grupos com HAVING](../modules/m03/having/README.pt-BR.md)

Retorne o customer_id dos clientes com mais de um pedido, com order_count, ordenado por customer_id.

Colunas esperadas: `customer_id`, `order_count`. A ordem das linhas importa.

### EJ12 · Faixas de preço

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Consulta SQL.

Referências curriculares: [Expressões CASE](../modules/m02/case-expressions/README.pt-BR.md)

Retorne sku e uma coluna band: 'low' abaixo de 1000 centavos, 'mid' de 1000 a 2499, 'high' a partir de 2500. Ordene por sku.

Colunas esperadas: `sku`, `band`. A ordem das linhas importa.

### EM01 · Produtos nunca pedidos

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Consulta SQL.

Referências curriculares: [Semi-joins e anti-joins](../modules/m04/semi-anti-joins/README.pt-BR.md) · [Subqueries com IN e EXISTS](../modules/m05/in-exists-subqueries/README.pt-BR.md)

Retorne product_id e nome dos produtos que não aparecem em nenhum item de pedido.

Colunas esperadas: `product_id`, `name`. A ordem das linhas não importa.

### EM02 · Receita enviada por categoria

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Consulta SQL.

Referências curriculares: [LEFT JOIN e correspondências ausentes](../modules/m04/left-join/README.pt-BR.md) · [Agregação condicional](../modules/m03/conditional-aggregation/README.pt-BR.md)

Para cada categoria, retorne name e revenue_cents apenas de pedidos enviados, incluindo 0 para categorias sem vendas enviadas. Ordene por name.

Colunas esperadas: `name`, `revenue_cents`. A ordem das linhas importa.

### EM03 · Estoque disponível por armazém

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Consulta SQL.

Referências curriculares: [GROUP BY](../modules/m03/group-by/README.pt-BR.md) · [INNER JOIN](../modules/m04/inner-join/README.pt-BR.md)

Retorne code do armazém, sku e on_hand (soma das quantidades movimentadas) para cada par com estoque, ordenado por code e sku.

Colunas esperadas: `code`, `sku`, `on_hand`. A ordem das linhas importa.

### EM04 · Produto mais caro por categoria

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Consulta SQL.

Referências curriculares: [Fundamentos de window functions](../modules/m05/window-basics/README.pt-BR.md) · [Funções de ranking](../modules/m05/ranking-functions/README.pt-BR.md)

Retorne category_id, sku e unit_price_cents do produto mais caro de cada categoria, ordenado por category_id.

Colunas esperadas: `category_id`, `sku`, `unit_price_cents`. A ordem das linhas importa.

### EM05 · Receita acumulada por data

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Consulta SQL.

Referências curriculares: [Totais acumulados e frames](../modules/m05/running-totals/README.pt-BR.md)

Para pedidos enviados, retorne ordered_on, o total do pedido como total_cents e running_cents, a soma acumulada por data. Ordene por data.

Colunas esperadas: `ordered_on`, `total_cents`, `running_cents`. A ordem das linhas importa.

### EM06 · Pedido anterior por cliente

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Consulta SQL.

Referências curriculares: [LAG, LEAD e comparações entre períodos](../modules/m05/lag-lead/README.pt-BR.md)

Para os clientes 1 e 2, retorne customer_id, order_id e previous_order_id (NULL no primeiro pedido), ordenado por customer_id e ordered_on.

Colunas esperadas: `customer_id`, `order_id`, `previous_order_id`. A ordem das linhas importa.

### EM07 · Clientes acima do gasto médio

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Consulta SQL.

Referências curriculares: [Common table expressions](../modules/m05/common-table-expressions/README.pt-BR.md)

Usando uma CTE do gasto não cancelado por cliente, retorne customer_id e spend_cents dos clientes acima do gasto médio, ordenado por customer_id.

Colunas esperadas: `customer_id`, `spend_cents`. A ordem das linhas importa.

### EM08 · Produtos pedidos juntos

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Consulta SQL.

Referências curriculares: [Self joins](../modules/m04/self-join/README.pt-BR.md)

Retorne cada par de product_ids que aparecem no mesmo pedido, uma vez por par com first_id < second_id, ordenado pelos dois IDs.

Colunas esperadas: `first_id`, `second_id`. A ordem das linhas importa.

### EM09 · Pivô de status de pedido

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Consulta SQL.

Referências curriculares: [Agregação condicional](../modules/m03/conditional-aggregation/README.pt-BR.md)

Retorne uma linha com as colunas shipped, pending e cancelled contendo a quantidade de pedidos de cada status.

Colunas esperadas: `shipped`, `pending`, `cancelled`. A ordem das linhas importa.

### EM10 · Produtos recebidos e vendidos

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Consulta SQL.

Referências curriculares: [UNION, INTERSECT e EXCEPT](../modules/m04/set-operations/README.pt-BR.md)

Retorne os product_ids com pelo menos uma movimentação de recebimento e pelo menos uma de venda, ordenados por product_id.

Colunas esperadas: `product_id`. A ordem das linhas importa.

### EM11 · Lista de SKUs por categoria

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Consulta SQL.

Referências curriculares: [Funções de texto](../modules/m02/text-functions/README.pt-BR.md) · [GROUP BY](../modules/m03/group-by/README.pt-BR.md)

Retorne category_id e os SKUs dos seus produtos num único texto, ordenados e separados por ', ', como skus. Ordene por category_id.

Colunas esperadas: `category_id`, `skus`. A ordem das linhas importa.

### EM12 · Upsert de uma categoria

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Consulta SQL.

Referências curriculares: [UPSERT com ON CONFLICT](../modules/m07/upsert/README.pt-BR.md)

Numa cópia de rascunho, insira a categoria 4 'Storage Boxes' ou renomeie-a se o ID existir, retornando category_id e name.

Colunas esperadas: `category_id`, `name`. A ordem das linhas importa.

### ES01 · Calendário dos dias de pedido de janeiro

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Consulta SQL.

Referências curriculares: [CTEs recursivas](../modules/m05/recursive-ctes/README.pt-BR.md)

Gere todas as datas de 2026-01-05 a 2026-01-12 e retorne day e order_count (0 quando não houver), ordenado por day.

Colunas esperadas: `day`, `order_count`. A ordem das linhas importa.

### ES02 · Conciliar vendas com estoque

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Consulta SQL.

Referências curriculares: [Relatórios de vendas e estoque](../projects/sales-stock-reports/README.pt-BR.md) · [Joins com agregação](../modules/m04/joins-with-aggregation/README.pt-BR.md)

Para pedidos enviados, compare as unidades vendidas por produto com as unidades nas movimentações de venda. Retorne product_id, sold_units e moved_units onde forem diferentes, ordenado por product_id.

Colunas esperadas: `product_id`, `sold_units`, `moved_units`. A ordem das linhas importa.

### ES03 · Participação na receita por categoria

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Consulta SQL.

Referências curriculares: [Funções de ranking](../modules/m05/ranking-functions/README.pt-BR.md) · [Fundamentos de window functions](../modules/m05/window-basics/README.pt-BR.md)

Para pedidos não cancelados, retorne o nome da categoria, revenue_cents e share_pct, o percentual da receita total arredondado a uma casa decimal, ordenado pela receita decrescente.

Colunas esperadas: `name`, `revenue_cents`, `share_pct`. A ordem das linhas importa.

### ES04 · Segunda página com paginação por chave

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Consulta SQL.

Referências curriculares: [Paginação por chave](../modules/m09/keyset-pagination/README.pt-BR.md)

As páginas têm 3 produtos ordenados por unit_price_cents decrescente e depois product_id. A última linha da página 1 foi (2190, 3). Retorne product_id e unit_price_cents da página 2.

Colunas esperadas: `product_id`, `unit_price_cents`. A ordem das linhas importa.

### ES05 · Clientes com vários cabos

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Consulta SQL.

Referências curriculares: [Relacionamentos muitos-para-muitos](../modules/m08/many-to-many/README.pt-BR.md) · [Filtrando grupos com HAVING](../modules/m03/having/README.pt-BR.md)

Retorne o customer_id dos clientes que, somando todos os pedidos, compraram pelo menos dois produtos diferentes da categoria 1 (Cables). Ordene por customer_id.

Colunas esperadas: `customer_id`. A ordem das linhas importa.

### ES06 · Saldo de estoque após cada movimentação

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Consulta SQL.

Referências curriculares: [LAG, LEAD e comparações entre períodos](../modules/m05/lag-lead/README.pt-BR.md) · [Análises com window functions](../projects/window-analytics/README.pt-BR.md)

Para o produto 1 em qualquer armazém, retorne movement_id, quantity e balance, o estoque acumulado após cada movimentação, ordenado por moved_on e movement_id.

Colunas esperadas: `movement_id`, `quantity`, `balance`. A ordem das linhas importa.

## Gabarito

**EJ01 · Solução de referência**

SQLite e PostgreSQL:

```sql
SELECT sku, name, unit_price_cents FROM products ORDER BY unit_price_cents, sku;
```

Resultado esperado:

```text
sku | name | unit_price_cents
OFF-001 | Sticky notes pack | 450
STO-003 | Label holder (5) | 540
STO-002 | Shelf divider | 690
OFF-002 | Ballpoint pens (10) | 790
TOL-003 | Utility knife | 890
TOL-002 | Tape measure 5 m | 1150
CAB-001 | USB-C cable 1 m | 1290
CAB-002 | USB-C cable 2 m | 1690
STO-001 | Plastic bin 20 L | 1990
CAB-003 | HDMI cable 2 m | 2190
OFF-003 | A4 paper ream | 2490
TOL-001 | Screwdriver set | 3490
```

Selecione as três colunas e ordene pelo preço, com sku como desempate determinístico.

**EJ02 · Solução de referência**

SQLite e PostgreSQL:

```sql
SELECT product_id, name FROM products WHERE active = 0;
```

Resultado esperado:

```text
product_id | name
6 | Utility knife
```

active é guardado como 0 ou 1 nos dois motores, então compare com 0.

**EJ03 · Solução de referência**

SQLite e PostgreSQL:

```sql
SELECT sku, name FROM products WHERE sku LIKE 'CAB-%' ORDER BY sku;
```

Resultado esperado:

```text
sku | name
CAB-001 | USB-C cable 1 m
CAB-002 | USB-C cable 2 m
CAB-003 | HDMI cable 2 m
```

LIKE com % no fim corresponde ao prefixo; os SKUs são maiúsculos, então diferenças de caixa não importam aqui.

**EJ04 · Solução de referência**

SQLite e PostgreSQL:

```sql
SELECT order_id, ordered_on FROM orders WHERE ordered_on BETWEEN '2026-01-10' AND '2026-01-20' ORDER BY ordered_on;
```

Resultado esperado:

```text
order_id | ordered_on
3 | 2026-01-12
4 | 2026-01-15
5 | 2026-01-20
```

BETWEEN inclui as duas pontas. Datas ISO comparam corretamente como texto no SQLite e como DATE no PostgreSQL.

**EJ05 · Solução de referência**

SQLite e PostgreSQL:

```sql
SELECT status, count(*) AS order_count FROM orders GROUP BY status ORDER BY status;
```

Resultado esperado:

```text
status | order_count
cancelled | 1
pending | 2
shipped | 3
```

Agrupe por status e conte as linhas de cada grupo.

**EJ06 · Solução de referência**

SQLite e PostgreSQL:

```sql
SELECT min(unit_price_cents) AS min_price, max(unit_price_cents) AS max_price FROM products WHERE active = 1;
```

Resultado esperado:

```text
min_price | max_price
450 | 3490
```

Filtre primeiro com WHERE e depois agregue as linhas restantes numa só.

**EJ07 · Solução de referência**

SQLite e PostgreSQL:

```sql
SELECT p.name AS product, c.name AS category FROM products AS p JOIN categories AS c ON c.category_id = p.category_id ORDER BY p.product_id;
```

Resultado esperado:

```text
product | category
USB-C cable 1 m | Cables
USB-C cable 2 m | Cables
HDMI cable 2 m | Cables
Screwdriver set | Hand Tools
Tape measure 5 m | Hand Tools
Utility knife | Hand Tools
Sticky notes pack | Office Supplies
Ballpoint pens (10) | Office Supplies
A4 paper ream | Office Supplies
Plastic bin 20 L | Storage
Shelf divider | Storage
Label holder (5) | Storage
```

Faça o join pela chave estrangeira e dê alias às duas colunas name para não colidirem.

**EJ08 · Solução de referência**

SQLite e PostgreSQL:

```sql
SELECT s.name AS supplier, count(*) AS product_count FROM suppliers AS s JOIN products AS p ON p.supplier_id = s.supplier_id GROUP BY s.supplier_id, s.name ORDER BY s.name;
```

Resultado esperado:

```text
supplier | product_count
Atlas Parts Co. | 4
Blue Harbor Supply | 4
Cedar Line Goods | 4
```

Todo fornecedor tem produtos, então um inner join basta; agrupe pela chave e pelo nome.

**EJ09 · Solução de referência**

SQLite e PostgreSQL:

```sql
SELECT c.name, count(o.order_id) AS order_count FROM customers AS c LEFT JOIN orders AS o ON o.customer_id = c.customer_id GROUP BY c.customer_id, c.name ORDER BY c.customer_id;
```

Resultado esperado:

```text
name | order_count
Ana Example | 2
Bruno Sample | 2
Carla Demo | 1
Diego Test | 1
Elena Mock | 0
```

O LEFT JOIN mantém Elena Mock, e count(o.order_id) ignora o NULL, então ela recebe 0; count(*) daria 1.

**EJ10 · Solução de referência**

SQLite e PostgreSQL:

```sql
SELECT order_id, sum(quantity * unit_price_cents) AS total_cents FROM order_items GROUP BY order_id ORDER BY order_id;
```

Resultado esperado:

```text
order_id | total_cents
1 | 4830
2 | 8470
3 | 3310
4 | 7960
5 | 6860
6 | 5430
```

Use o preço guardado na linha do pedido, que é o preço no momento da venda.

**EJ11 · Solução de referência**

SQLite e PostgreSQL:

```sql
SELECT customer_id, count(*) AS order_count FROM orders GROUP BY customer_id HAVING count(*) > 1 ORDER BY customer_id;
```

Resultado esperado:

```text
customer_id | order_count
1 | 2
2 | 2
```

HAVING filtra grupos depois da agregação; WHERE não pode usar count(*).

**EJ12 · Solução de referência**

SQLite e PostgreSQL:

```sql
SELECT sku, CASE WHEN unit_price_cents < 1000 THEN 'low' WHEN unit_price_cents < 2500 THEN 'mid' ELSE 'high' END AS band FROM products ORDER BY sku;
```

Resultado esperado:

```text
sku | band
CAB-001 | mid
CAB-002 | mid
CAB-003 | mid
OFF-001 | low
OFF-002 | low
OFF-003 | mid
STO-001 | mid
STO-002 | low
STO-003 | low
TOL-001 | high
TOL-002 | mid
TOL-003 | low
```

CASE retorna o primeiro ramo que corresponde, então as condições só precisam dos limites superiores.

**EM01 · Solução de referência**

SQLite e PostgreSQL:

```sql
SELECT p.product_id, p.name FROM products AS p WHERE NOT EXISTS (SELECT 1 FROM order_items AS oi WHERE oi.product_id = p.product_id);
```

Resultado esperado:

```text
product_id | name
6 | Utility knife
```

NOT EXISTS é um anti-join que continua correto mesmo se a subconsulta puder retornar NULLs, ao contrário de NOT IN.

**EM02 · Solução de referência**

SQLite e PostgreSQL:

```sql
SELECT c.name, coalesce(sum(CASE WHEN o.status = 'shipped' THEN oi.quantity * oi.unit_price_cents END), 0) AS revenue_cents FROM categories AS c LEFT JOIN products AS p ON p.category_id = c.category_id LEFT JOIN order_items AS oi ON oi.product_id = p.product_id LEFT JOIN orders AS o ON o.order_id = oi.order_id GROUP BY c.category_id, c.name ORDER BY c.name;
```

Resultado esperado:

```text
name | revenue_cents
Cables | 4770
Hand Tools | 5790
Office Supplies | 9600
Storage | 0
```

Colocar o teste de status no WHERE eliminaria Storage; a agregação condicional mantém todas as categorias, e coalesce transforma a soma vazia em 0.

**EM03 · Solução de referência**

SQLite e PostgreSQL:

```sql
SELECT w.code, p.sku, sum(m.quantity) AS on_hand FROM stock_movements AS m JOIN warehouses AS w ON w.warehouse_id = m.warehouse_id JOIN products AS p ON p.product_id = m.product_id GROUP BY w.code, p.sku HAVING sum(m.quantity) > 0 ORDER BY w.code, p.sku;
```

Resultado esperado:

```text
code | sku | on_hand
WH-N | CAB-001 | 48
WH-N | CAB-002 | 30
WH-N | OFF-001 | 95
WH-N | OFF-003 | 38
WH-N | STO-003 | 45
WH-N | TOL-001 | 14
WH-S | CAB-003 | 19
WH-S | OFF-002 | 57
WH-S | STO-001 | 11
WH-S | STO-002 | 30
WH-S | TOL-002 | 23
WH-S | TOL-003 | 8
```

Vendas são guardadas como movimentações negativas, então a soma simples é o saldo; HAVING mantém só saldos positivos.

**EM04 · Solução de referência**

SQLite e PostgreSQL:

```sql
SELECT category_id, sku, unit_price_cents FROM (SELECT category_id, sku, unit_price_cents, row_number() OVER (PARTITION BY category_id ORDER BY unit_price_cents DESC, sku) AS rn FROM products) AS ranked WHERE rn = 1 ORDER BY category_id;
```

Resultado esperado:

```text
category_id | sku | unit_price_cents
1 | CAB-003 | 2190
2 | TOL-001 | 3490
3 | OFF-003 | 2490
4 | STO-001 | 1990
```

row_number numa tabela derivada escolhe uma linha por grupo; o desempate por sku mantém o resultado determinístico.

**EM05 · Solução de referência**

SQLite e PostgreSQL:

```sql
SELECT o.ordered_on, sum(oi.quantity * oi.unit_price_cents) AS total_cents, sum(sum(oi.quantity * oi.unit_price_cents)) OVER (ORDER BY o.ordered_on) AS running_cents FROM orders AS o JOIN order_items AS oi ON oi.order_id = o.order_id WHERE o.status = 'shipped' GROUP BY o.order_id, o.ordered_on ORDER BY o.ordered_on;
```

Resultado esperado:

```text
ordered_on | total_cents | running_cents
2026-01-05 | 4830 | 4830
2026-01-07 | 8470 | 13300
2026-01-20 | 6860 | 20160
```

Uma janela sobre um agregado roda depois do GROUP BY, então sum(sum(...)) OVER acumula os totais por pedido.

**EM06 · Solução de referência**

SQLite e PostgreSQL:

```sql
SELECT customer_id, order_id, lag(order_id) OVER (PARTITION BY customer_id ORDER BY ordered_on) AS previous_order_id FROM orders WHERE customer_id IN (1, 2) ORDER BY customer_id, ordered_on;
```

Resultado esperado:

```text
customer_id | order_id | previous_order_id
1 | 1 | NULL
1 | 3 | 1
2 | 2 | NULL
2 | 6 | 2
```

lag lê a linha anterior dentro de cada partição e retorna NULL quando não há.

**EM07 · Solução de referência**

SQLite e PostgreSQL:

```sql
WITH spend AS (SELECT o.customer_id, sum(oi.quantity * oi.unit_price_cents) AS spend_cents FROM orders AS o JOIN order_items AS oi ON oi.order_id = o.order_id WHERE o.status <> 'cancelled' GROUP BY o.customer_id) SELECT customer_id, spend_cents FROM spend WHERE spend_cents > (SELECT avg(spend_cents) FROM spend) ORDER BY customer_id;
```

Resultado esperado:

```text
customer_id | spend_cents
2 | 13900
```

A CTE é referenciada duas vezes: uma para as linhas e outra dentro da subconsulta escalar da média.

**EM08 · Solução de referência**

SQLite e PostgreSQL:

```sql
SELECT DISTINCT a.product_id AS first_id, b.product_id AS second_id FROM order_items AS a JOIN order_items AS b ON b.order_id = a.order_id AND a.product_id < b.product_id ORDER BY first_id, second_id;
```

Resultado esperado:

```text
first_id | second_id
1 | 7
1 | 11
2 | 12
3 | 5
3 | 8
4 | 9
5 | 8
```

Um self-join por order_id emparelha as linhas; a condição < remove pares consigo mesmo e duplicatas espelhadas.

**EM09 · Solução de referência**

SQLite e PostgreSQL:

```sql
SELECT sum(CASE WHEN status = 'shipped' THEN 1 ELSE 0 END) AS shipped, sum(CASE WHEN status = 'pending' THEN 1 ELSE 0 END) AS pending, sum(CASE WHEN status = 'cancelled' THEN 1 ELSE 0 END) AS cancelled FROM orders;
```

Resultado esperado:

```text
shipped | pending | cancelled
3 | 2 | 1
```

A agregação condicional faz o pivô sem sintaxe específica de motor. O PostgreSQL também oferece count(*) FILTER (WHERE ...), e o SQLite suporta FILTER desde a 3.30.

**EM10 · Solução de referência**

SQLite e PostgreSQL:

```sql
SELECT product_id FROM stock_movements WHERE reason = 'receipt' INTERSECT SELECT product_id FROM stock_movements WHERE reason = 'sale' ORDER BY product_id;
```

Resultado esperado:

```text
product_id
1
3
4
5
7
8
9
```

INTERSECT retorna linhas distintas presentes nas duas entradas; ORDER BY vale para a consulta composta inteira.

**EM11 · Solução de referência**

SQLite:

```sql
SELECT category_id, group_concat(sku, ', ') AS skus FROM (SELECT category_id, sku FROM products ORDER BY category_id, sku) AS s GROUP BY category_id ORDER BY category_id;
```

PostgreSQL:

```sql
SELECT category_id, string_agg(sku, ', ' ORDER BY sku) AS skus FROM products GROUP BY category_id ORDER BY category_id;
```

Resultado esperado:

```text
category_id | skus
1 | CAB-001, CAB-002, CAB-003
2 | TOL-001, TOL-002, TOL-003
3 | OFF-001, OFF-002, OFF-003
4 | STO-001, STO-002, STO-003
```

A função difere: o SQLite tem group_concat e o PostgreSQL tem string_agg com ORDER BY dentro da chamada. No SQLite antes da 3.44, alimentar group_concat com uma subconsulta ordenada segue essa ordem na prática, mas sem garantia; o SQLite 3.44+ aceita group_concat(sku, ', ' ORDER BY sku), que garante.

**EM12 · Solução de referência**

SQLite e PostgreSQL:

```sql
INSERT INTO categories (category_id, name) VALUES (4, 'Storage Boxes') ON CONFLICT (category_id) DO UPDATE SET name = excluded.name RETURNING category_id, name;
```

Resultado esperado:

```text
category_id | name
4 | Storage Boxes
```

ON CONFLICT ... DO UPDATE com excluded é comum aos dois motores; RETURNING mostra a linha final.

**ES01 · Solução de referência**

SQLite:

```sql
WITH RECURSIVE days(day) AS (SELECT '2026-01-05' UNION ALL SELECT date(day, '+1 day') FROM days WHERE day < '2026-01-12') SELECT d.day, count(o.order_id) AS order_count FROM days AS d LEFT JOIN orders AS o ON o.ordered_on = d.day GROUP BY d.day ORDER BY d.day;
```

PostgreSQL:

```sql
WITH RECURSIVE days(day) AS (SELECT DATE '2026-01-05' UNION ALL SELECT day + 1 FROM days WHERE day < DATE '2026-01-12') SELECT d.day, count(o.order_id) AS order_count FROM days AS d LEFT JOIN orders AS o ON o.ordered_on = d.day GROUP BY d.day ORDER BY d.day;
```

Resultado esperado:

```text
day | order_count
2026-01-05 | 1
2026-01-06 | 0
2026-01-07 | 1
2026-01-08 | 0
2026-01-09 | 0
2026-01-10 | 0
2026-01-11 | 0
2026-01-12 | 1
```

Uma CTE recursiva constrói o calendário e um LEFT JOIN preenche as lacunas com 0. A aritmética de datas difere: o SQLite usa date(day, '+1 day'), o PostgreSQL soma um inteiro a um DATE.

**ES02 · Solução de referência**

SQLite e PostgreSQL:

```sql
WITH sold AS (SELECT oi.product_id, sum(oi.quantity) AS units FROM order_items AS oi JOIN orders AS o ON o.order_id = oi.order_id WHERE o.status = 'shipped' GROUP BY oi.product_id), moved AS (SELECT product_id, -sum(quantity) AS units FROM stock_movements WHERE reason = 'sale' GROUP BY product_id) SELECT s.product_id, s.units AS sold_units, coalesce(m.units, 0) AS moved_units FROM sold AS s LEFT JOIN moved AS m ON m.product_id = s.product_id WHERE s.units <> coalesce(m.units, 0) ORDER BY s.product_id;
```

Resultado esperado:

```text
product_id | sold_units | moved_units
(nenhuma linha)
```

Agregue cada lado antes do join, para que nenhuma soma multiplique a outra. O dataset é consistente, então o resultado esperado é vazio: uma conciliação vazia é o caso de sucesso.

**ES03 · Solução de referência**

SQLite e PostgreSQL:

```sql
SELECT c.name, sum(oi.quantity * oi.unit_price_cents) AS revenue_cents, round(100.0 * sum(oi.quantity * oi.unit_price_cents) / sum(sum(oi.quantity * oi.unit_price_cents)) OVER (), 1) AS share_pct FROM order_items AS oi JOIN orders AS o ON o.order_id = oi.order_id JOIN products AS p ON p.product_id = oi.product_id JOIN categories AS c ON c.category_id = p.category_id WHERE o.status <> 'cancelled' GROUP BY c.category_id, c.name ORDER BY revenue_cents DESC;
```

Resultado esperado:

```text
name | revenue_cents | share_pct
Office Supplies | 9600 | 33.2
Cables | 7750 | 26.8
Hand Tools | 5790 | 20.0
Storage | 5760 | 19.9
```

Uma janela OVER () vazia dá o total geral ao lado de cada grupo. Multiplique por 100.0 para evitar divisão inteira; round(numeric, 1) funciona nos dois motores.

**ES04 · Solução de referência**

SQLite e PostgreSQL:

```sql
SELECT product_id, unit_price_cents FROM products WHERE unit_price_cents < 2190 OR (unit_price_cents = 2190 AND product_id > 3) ORDER BY unit_price_cents DESC, product_id LIMIT 3;
```

Resultado esperado:

```text
product_id | unit_price_cents
10 | 1990
2 | 1690
1 | 1290
```

Com direções de ordenação mistas, a comparação de valores de linha não se aplica, então escreva a condição por extenso: preço menor, ou mesmo preço com ID maior.

**ES05 · Solução de referência**

SQLite e PostgreSQL:

```sql
SELECT o.customer_id FROM orders AS o JOIN order_items AS oi ON oi.order_id = o.order_id JOIN products AS p ON p.product_id = oi.product_id WHERE p.category_id = 1 GROUP BY o.customer_id HAVING count(DISTINCT oi.product_id) >= 2 ORDER BY o.customer_id;
```

Resultado esperado:

```text
customer_id
1
```

count(DISTINCT ...) no HAVING conta produtos diferentes entre pedidos, então comprar o mesmo cabo duas vezes não conta duas vezes.

**ES06 · Solução de referência**

SQLite e PostgreSQL:

```sql
SELECT movement_id, quantity, sum(quantity) OVER (ORDER BY moved_on, movement_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS balance FROM stock_movements WHERE product_id = 1 ORDER BY moved_on, movement_id;
```

Resultado esperado:

```text
movement_id | quantity | balance
1 | 50 | 50
12 | -2 | 48
```

Um frame ROWS com ordenação única faz cada saldo depender exatamente das linhas anteriores, mesmo quando duas movimentações têm a mesma data.

## Navegação

[Guia](../docs/localized/README.pt-BR.md) · [Anterior: Quizzes Senior](../quizzes/senior/README.pt-BR.md) · [Próximo: Perguntas de entrevista técnica](../interviews/questions/README.pt-BR.md)
