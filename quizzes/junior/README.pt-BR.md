# Quizzes Junior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Verificar conceitos de nível Junior com 64 quizzes determinísticos

## Pré-requisitos

[O dataset de prática de estoque](../../modules/m00/inventory-dataset/README.pt-BR.md)

## Instruções

Responda a cada questão antes de abrir o gabarito. Uma resposta correta vale um ponto, qualquer outra vale zero; registre sua nota como x/64. Respostas de escolha única são letras de opção, respostas de verdadeiro ou falso são verdadeiro ou falso, e respostas de texto curto precisam coincidir exatamente com um valor aceito, ou sem diferenciar maiúsculas e minúsculas quando o gabarito indicar. As consultas se referem ao dataset fictício de prática num banco descartável. A nota é uma autoavaliação, não uma certificação.

[Catálogo canônico](../../curriculum/assessment-catalog.json) · [Especificação técnica](../../docs/specs/quizzes-exercises/README.pt-BR.md)

## Questões

### QJ01 · O que um SGBD acrescenta

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Bancos de dados e SGBDs](../../modules/m00/what-is-a-database/README.pt-BR.md)

Em comparação com um arquivo de planilha, o que um sistema gerenciador de banco de dados acrescenta?

- A. Gráficos automáticos para toda tabela
- B. Regras impostas, consultas e alterações concorrentes seguras
- C. Dados que nunca podem ser perdidos
- D. Nenhuma necessidade de projetar tabelas

### QJ02 · Linhas e colunas

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Visão geral dos bancos relacionais](../../modules/m00/relational-overview/README.pt-BR.md)

No modelo relacional, o que uma linha da tabela products representa?

- A. Um atributo comum a todos os produtos
- B. A lista de todos os nomes de produtos
- C. Um produto com os seus atributos
- D. Uma consulta salva no banco

### QJ03 · Modelo de implantação do SQLite

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [SQLite e PostgreSQL](../../modules/m00/sqlite-and-postgresql/README.pt-BR.md)

Como uma aplicação normalmente acessa um banco SQLite?

- A. Por uma biblioteca que abre um arquivo de banco local
- B. Por um servidor de rede na porta 5432
- C. Apenas por um navegador web
- D. Por uma conta na nuvem

### QJ04 · Conferir a versão do SQLite

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Texto curto.

Referências curriculares: [Instalando e abrindo o SQLite](../../modules/m00/installing-sqlite/README.pt-BR.md)

Informe a função SQL que retorna a versão da biblioteca SQLite dentro de uma consulta, sem parênteses.

### QJ05 · Sair do psql

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Clientes e ferramentas SQL](../../modules/m00/sql-clients/README.pt-BR.md)

Qual metacomando do psql encerra a sessão?

- A. `EXIT`
- B. `QUIT SESSION`
- C. `\dt`
- D. `\q`

### QJ06 · Contar as categorias

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Texto curto.

Referências curriculares: [O dataset de prática de estoque](../../modules/m00/inventory-dataset/README.pt-BR.md)

Quantas linhas esta consulta retorna no dataset de prática? Informe o número.

```sql
SELECT name FROM categories;
```

### QJ07 · Praticar numa cópia descartável

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Verdadeiro ou falso.

Referências curriculares: [O dataset de prática de estoque](../../modules/m00/inventory-dataset/README.pt-BR.md)

É seguro rodar os exemplos de UPDATE e DELETE do guia num banco de produção se você pretende desfazê-los.

### QJ08 · Ordem das colunas numa relação

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Tabelas, linhas e colunas](../../modules/m01/tables-rows-columns/README.pt-BR.md)

Por que uma consulta deve nomear as colunas em vez de depender da posição delas?

- A. As posições são aleatórias a cada consulta
- B. O schema pode mudar e as posições se deslocam
- C. Os motores rejeitam SELECT *
- D. Colunas nomeadas rodam mais rápido em todos os casos

### QJ09 · Propósito da chave primária

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Chaves primárias](../../modules/m01/primary-keys/README.pt-BR.md)

O que uma chave primária garante?

- A. Cada linha pode ser identificada de forma única
- B. As linhas são retornadas na ordem da chave
- C. Os valores são sempre consecutivos
- D. A tabela não pode ser usada em joins

### QJ10 · Chaves duplicadas

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Verdadeiro ou falso.

Referências curriculares: [Chaves primárias](../../modules/m01/primary-keys/README.pt-BR.md)

Duas linhas da tabela categories podem ter o mesmo category_id.

### QJ11 · O que uma chave estrangeira impede

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Chaves estrangeiras e relacionamentos](../../modules/m01/foreign-keys/README.pt-BR.md)

products.category_id referencia categories. Qual alteração a chave estrangeira rejeita?

- A. Renomear um produto
- B. Adicionar uma nova categoria
- C. Inserir um produto com category_id 99
- D. Mudar o preço de um produto

### QJ12 · Dinheiro em centavos inteiros

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Tipos de dados essenciais](../../modules/m01/data-types/README.pt-BR.md)

Por que o dataset guarda preços em unit_price_cents como inteiros?

- A. Inteiros usam menos disco que qualquer outro tipo
- B. SQL não consegue guardar decimais
- C. Preços são sempre números inteiros de unidades monetárias
- D. Para evitar erros de arredondamento de ponto flutuante

### QJ13 · Afinidade de tipo no SQLite

Dificuldade: Intermediária · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Afinidade de tipos e tabelas STRICT no SQLite](../../modules/m01/sqlite-type-affinity/README.pt-BR.md)

Numa tabela SQLite comum (não STRICT), uma coluna declarada INTEGER recebe o texto '42'. O que é armazenado?

- A. O texto '42'
- B. O inteiro 42
- C. Um erro
- D. NULL

### QJ14 · Uma coluna de data

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Tipos do PostgreSQL](../../modules/m01/postgresql-types/README.pt-BR.md)

orders.ordered_on é declarada DATE. O que o PostgreSQL faz com o valor '2026-02-30'?

- A. Rejeita como data inválida
- B. Guarda como texto
- C. Arredonda para 2026-03-02
- D. Guarda NULL

### QJ15 · NULL comparado com NULL

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [NULL e lógica de três valores](../../modules/m01/null-semantics/README.pt-BR.md)

O que esta consulta retorna nos dois motores?

```sql
SELECT CASE WHEN NULL = NULL THEN 'yes' ELSE 'no' END;
```

- A. `yes`
- B. `NULL`
- C. `no`
- D. `an error`

### QJ16 · O marcador de valor ausente

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Texto curto.

Referências curriculares: [NULL e lógica de três valores](../../modules/m01/null-semantics/README.pt-BR.md)

Informe a palavra-chave SQL que representa um valor ausente ou desconhecido.

### QJ17 · Identificadores entre aspas

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Nomenclatura e identificadores](../../modules/m01/naming-and-identifiers/README.pt-BR.md)

No PostgreSQL, uma tabela foi criada como "Products" com aspas duplas. Qual consulta a encontra?

- A. `SELECT * FROM Products`
- B. `SELECT * FROM "Products"`
- C. `SELECT * FROM products`
- D. `SELECT * FROM 'Products'`

### QJ18 · Escolher as colunas

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [SELECT e lista de colunas](../../modules/m02/select-columns/README.pt-BR.md)

Qual consulta retorna apenas o sku e o nome de todos os produtos?

- A. `SELECT sku, name FROM products`
- B. `SELECT * FROM products`
- C. `SELECT * FROM products WHERE sku AND name`
- D. `SELECT products(sku, name)`

### QJ19 · Filtrar com WHERE

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Texto curto.

Referências curriculares: [Filtrando com WHERE](../../modules/m02/where-filters/README.pt-BR.md)

Quantas linhas esta consulta retorna? Informe o número.

```sql
SELECT order_id FROM orders WHERE status = 'shipped';
```

### QJ20 · Encontrar valores ausentes

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Filtrando valores NULL](../../modules/m02/null-filters/README.pt-BR.md)

Qual condição encontra linhas cuja coluna discount está ausente?

- A. `WHERE discount = NULL`
- B. `WHERE discount = 0`
- C. `WHERE discount = ''`
- D. `WHERE discount IS NULL`

### QJ21 · BETWEEN é inclusivo

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Texto curto.

Referências curriculares: [IN, BETWEEN e LIKE](../../modules/m02/in-between-like/README.pt-BR.md)

Quantos produtos esta consulta conta? Informe o número.

```sql
SELECT count(*) FROM products WHERE unit_price_cents BETWEEN 1290 AND 1990;
```

### QJ22 · Curingas do LIKE

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [IN, BETWEEN e LIKE](../../modules/m02/in-between-like/README.pt-BR.md)

Qual padrão corresponde a todo SKU que começa com CAB- seguido de exatamente três caracteres?

- A. `'CAB-%%%'`
- B. `'CAB-*'`
- C. `'CAB-___'`
- D. `'CAB-???'`

### QJ23 · Corresponder a uma lista de valores

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [IN, BETWEEN e LIKE](../../modules/m02/in-between-like/README.pt-BR.md)

Qual condição é equivalente a status = 'pending' OR status = 'cancelled'?

- A. `status BETWEEN 'pending' AND 'cancelled'`
- B. `status IN ('pending', 'cancelled')`
- C. `status LIKE 'pending, cancelled'`
- D. `status = ('pending', 'cancelled')`

### QJ24 · Direção padrão da ordenação

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Ordenando com ORDER BY](../../modules/m02/order-by/README.pt-BR.md)

ORDER BY unit_price_cents sem ASC ou DESC ordena como?

- A. Crescente, menor primeiro
- B. Decrescente, maior primeiro
- C. Na ordem de inserção
- D. Aleatoriamente

### QJ25 · Ordem sem ORDER BY

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Verdadeiro ou falso.

Referências curriculares: [Ordenando com ORDER BY](../../modules/m02/order-by/README.pt-BR.md)

Sem ORDER BY, uma consulta sempre retorna as linhas na ordem da chave primária.

### QJ26 · Produto mais barato

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Texto curto.

Referências curriculares: [Ordenando com ORDER BY](../../modules/m02/order-by/README.pt-BR.md)

Que sku esta consulta retorna? Informe-o exatamente.

```sql
SELECT sku FROM products ORDER BY unit_price_cents LIMIT 1;
```

### QJ27 · Segunda página de resultados

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [LIMIT e OFFSET](../../modules/m02/limit-offset/README.pt-BR.md)

Com páginas de 5 linhas, qual cláusula retorna a segunda página?

- A. `LIMIT 10 OFFSET 5`
- B. `LIMIT 5 OFFSET 5`
- C. `LIMIT 5 OFFSET 10`
- D. `LIMIT 2 OFFSET 5`

### QJ28 · Status distintos

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Texto curto.

Referências curriculares: [DISTINCT e duplicatas](../../modules/m02/distinct/README.pt-BR.md)

Quantas linhas esta consulta retorna? Informe o número.

```sql
SELECT DISTINCT status FROM orders;
```

### QJ29 · CASE sem ELSE

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Expressões CASE](../../modules/m02/case-expressions/README.pt-BR.md)

Uma expressão CASE não tem ELSE e nenhum WHEN corresponde. Qual é o resultado?

- A. `0`
- B. `''`
- C. Um erro
- D. `NULL`

### QJ30 · Concatenar texto

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Funções de texto](../../modules/m02/text-functions/README.pt-BR.md)

Qual operador junta dois valores de texto no SQLite e no PostgreSQL?

- A. `+`
- B. `&`
- C. `||`
- D. `.`

### QJ31 · Tamanho do texto

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Texto curto.

Referências curriculares: [Funções de texto](../../modules/m02/text-functions/README.pt-BR.md)

Que número esta consulta retorna?

```sql
SELECT length('CAB-001');
```

### QJ32 · Datas ISO ordenam corretamente

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Funções de data e hora](../../modules/m02/date-time-functions/README.pt-BR.md)

Por que o dataset escreve datas como AAAA-MM-DD?

- A. A comparação de texto passa a seguir a ordem das datas
- B. É mais curto que outros formatos
- C. É o único formato aceito pelo SQL
- D. Esconde o fuso horário

### QJ33 · Aritmética no SELECT

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [SELECT e lista de colunas](../../modules/m02/select-columns/README.pt-BR.md)

O que esta consulta retorna para o pedido 1, produto 1?

```sql
SELECT quantity * unit_price_cents FROM order_items WHERE order_id = 1 AND product_id = 1;
```

- A. `1290`
- B. `2580`
- C. `1292`
- D. `3870`

### QJ34 · AND antes de OR

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Filtrando com WHERE](../../modules/m02/where-filters/README.pt-BR.md)

Sem parênteses, como a OR b AND c é avaliado?

- A. `(a OR b) AND c`
- B. Da esquerda para a direita com a mesma precedência
- C. `a OR (b AND c)`
- D. É um erro de sintaxe

### QJ35 · Diferente

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Filtrando com WHERE](../../modules/m02/where-filters/README.pt-BR.md)

Qual operador significa diferente no SQL padrão?

- A. `<>`
- B. `=/=`
- C. `NOT=`
- D. `~=`

### QJ36 · count(*) versus count(coluna)

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [COUNT(*), COUNT(coluna) e COUNT(DISTINCT)](../../modules/m03/count-variants/README.pt-BR.md)

Qual é a diferença entre count(*) e count(email)?

- A. Nenhuma; sempre coincidem
- B. count(email) ignora linhas em que email é NULL
- C. count(*) ignora linhas duplicadas
- D. count(email) conta e-mails distintos

### QJ37 · Quantidade total

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Texto curto.

Referências curriculares: [Funções de agregação](../../modules/m03/aggregate-functions/README.pt-BR.md)

Que valor esta consulta retorna?

```sql
SELECT sum(quantity) FROM order_items;
```

### QJ38 · Uma linha por grupo

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [GROUP BY](../../modules/m03/group-by/README.pt-BR.md)

Quantas linhas esta consulta retorna?

```sql
SELECT category_id, count(*) FROM products GROUP BY category_id;
```

- A. `1`
- B. `12`
- C. `4`
- D. `3`

### QJ39 · WHERE ou HAVING

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Filtrando grupos com HAVING](../../modules/m03/having/README.pt-BR.md)

Qual cláusula filtra grupos por um agregado como count(*) > 1?

- A. `WHERE`
- B. `ORDER BY`
- C. `GROUP BY`
- D. `HAVING`

### QJ40 · avg ignora NULLs

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Verdadeiro ou falso.

Referências curriculares: [Funções de agregação](../../modules/m03/aggregate-functions/README.pt-BR.md)

avg(coluna) trata valores NULL como zero.

### QJ41 · Clientes que fizeram pedidos

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Texto curto.

Referências curriculares: [COUNT(*), COUNT(coluna) e COUNT(DISTINCT)](../../modules/m03/count-variants/README.pt-BR.md)

Que número esta consulta retorna?

```sql
SELECT count(DISTINCT customer_id) FROM orders;
```

### QJ42 · Uma coluna fora do GROUP BY

Dificuldade: Intermediária · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Armadilhas de agrupamento](../../modules/m03/grouping-pitfalls/README.pt-BR.md)

SELECT category_id, name, count(*) FROM products GROUP BY category_id; O que acontece?

- A. O PostgreSQL rejeita; o SQLite retorna um nome arbitrário por grupo
- B. Os dois motores retornam o primeiro nome em ordem alfabética
- C. Os dois motores rejeitam
- D. Os dois motores listam todos os nomes

### QJ43 · Contar com uma condição

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Agregação condicional](../../modules/m03/conditional-aggregation/README.pt-BR.md)

Qual expressão conta apenas pedidos enviados dentro de uma consulta de agregação?

- A. `count(status = 'shipped')`
- B. `sum(CASE WHEN status = 'shipped' THEN 1 ELSE 0 END)`
- C. `count(*) WHERE status = 'shipped'`
- D. `max(status = 'shipped')`

### QJ44 · Arredondar um valor de relatório

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Construindo relatórios de resumo](../../modules/m03/summary-reports/README.pt-BR.md)

Por que um relatório deve dividir dinheiro em centavos apenas no fim, depois de somar?

- A. Divisão não é permitida no GROUP BY
- B. Inteiros não podem ser divididos
- C. Os erros de arredondamento não se acumulam linha a linha
- D. É exigido pelo padrão SQL

### QJ45 · Clientes com vários pedidos

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Texto curto.

Referências curriculares: [Filtrando grupos com HAVING](../../modules/m03/having/README.pt-BR.md)

Quantas linhas esta consulta retorna? Informe o número.

```sql
SELECT customer_id FROM orders GROUP BY customer_id HAVING count(*) > 1;
```

### QJ46 · Resultado do inner join

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [INNER JOIN](../../modules/m04/inner-join/README.pt-BR.md)

customers JOIN orders ON orders.customer_id = customers.customer_id. Quais clientes aparecem?

- A. Apenas clientes com pelo menos um pedido
- B. Todos os clientes, com NULL para pedidos ausentes
- C. Apenas clientes sem pedidos
- D. Todo cliente combinado com todo pedido

### QJ47 · Left join mantém todos os clientes

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Texto curto.

Referências curriculares: [LEFT JOIN e correspondências ausentes](../../modules/m04/left-join/README.pt-BR.md)

Quantas linhas esta consulta retorna? Informe o número.

```sql
SELECT c.name, o.order_id FROM customers c LEFT JOIN orders o ON o.customer_id = c.customer_id;
```

### QJ48 · Onde filtrar num left join

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [LEFT JOIN e correspondências ausentes](../../modules/m04/left-join/README.pt-BR.md)

Um LEFT JOIN de customers para orders recebe WHERE o.status = 'pending'. O que acontece com clientes sem pedidos?

- A. Continuam com NULLs
- B. Aparecem duas vezes
- C. São removidos pelo WHERE
- D. A consulta falha

### QJ49 · Condição de junção ausente

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Texto curto.

Referências curriculares: [CROSS JOIN e produtos cartesianos acidentais](../../modules/m04/cross-join/README.pt-BR.md)

Quantas linhas esta consulta retorna? Informe o número.

```sql
SELECT p.sku, c.name FROM products p, categories c;
```

### QJ50 · Juntar uma tabela com ela mesma

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Self joins](../../modules/m04/self-join/README.pt-BR.md)

O que é necessário para juntar products com ela mesma?

- A. Uma palavra-chave especial SELF JOIN
- B. Dois aliases diferentes para a mesma tabela
- C. Uma cópia temporária da tabela
- D. Uma chave estrangeira para ela mesma

### QJ51 · UNION ou UNION ALL

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [UNION, INTERSECT e EXCEPT](../../modules/m04/set-operations/README.pt-BR.md)

Qual afirmação sobre UNION e UNION ALL está correta?

- A. UNION ALL remove duplicadas
- B. Diferem apenas na velocidade
- C. UNION exige a mesma tabela dos dois lados
- D. UNION remove duplicadas e UNION ALL as mantém

### QJ52 · Colunas compatíveis

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Verdadeiro ou falso.

Referências curriculares: [UNION, INTERSECT e EXCEPT](../../modules/m04/set-operations/README.pt-BR.md)

As duas consultas de um UNION precisam retornar o mesmo número de colunas.

### QJ53 · Clientes sem pedidos

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Semi-joins e anti-joins](../../modules/m04/semi-anti-joins/README.pt-BR.md)

Qual consulta lista os clientes que nunca fizeram pedidos?

- A. `SELECT c.name FROM customers c LEFT JOIN orders o ON o.customer_id = c.customer_id WHERE o.order_id IS NULL`
- B. `SELECT c.name FROM customers c JOIN orders o ON o.customer_id = c.customer_id WHERE o.order_id IS NULL`
- C. `SELECT c.name FROM customers c JOIN orders o ON o.customer_id <> c.customer_id`
- D. `SELECT name FROM customers WHERE customer_id = NULL`

### QJ54 · Contar depois de um join

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Joins com agregação](../../modules/m04/joins-with-aggregation/README.pt-BR.md)

customers LEFT JOIN orders, agrupado por cliente. Qual agregado mostra 0 para um cliente sem pedidos?

- A. `count(*)`
- B. `sum(1)`
- C. `count(o.order_id)`
- D. `count(c.customer_id)`

### QJ55 · Criar uma tabela

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [CREATE TABLE](../../modules/m06/create-table/README.pt-BR.md)

Qual comando cria uma tabela com chave primária e nome obrigatório?

- A. `ALTER TABLE tags ADD COLUMN name TEXT`
- B. `CREATE TABLE tags (tag_id INTEGER PRIMARY KEY, name TEXT NOT NULL)`
- C. `CREATE INDEX tags ON products (name)`
- D. `INSERT INTO tags (tag_id, name) VALUES (1, 'new')`

### QJ56 · Valores padrão

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [NOT NULL e DEFAULT](../../modules/m06/not-null-default/README.pt-BR.md)

products.active é declarada NOT NULL DEFAULT 1. Um INSERT omite active. O que é armazenado?

- A. `1`
- B. `NULL`
- C. `0`
- D. Um erro

### QJ57 · Uma restrição CHECK

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Restrições UNIQUE e CHECK](../../modules/m06/unique-and-check/README.pt-BR.md)

Qual restrição rejeita um preço negativo?

- A. `UNIQUE (unit_price_cents)`
- B. `NOT NULL`
- C. `DEFAULT 0`
- D. `CHECK (unit_price_cents >= 0)`

### QJ58 · UNIQUE e NULL

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Verdadeiro ou falso.

Referências curriculares: [Restrições UNIQUE e CHECK](../../modules/m06/unique-and-check/README.pt-BR.md)

Uma coluna UNIQUE aceita várias linhas com NULL no SQLite e no PostgreSQL por padrão.

### QJ59 · Inserir com colunas explícitas

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [INSERT](../../modules/m07/insert/README.pt-BR.md)

Por que listar as colunas em INSERT INTO warehouses (warehouse_id, code, name) VALUES (...)?

- A. É exigido pelo SQLite
- B. Deixa a inserção mais rápida
- C. Resiste à reordenação de colunas e permite padrões
- D. Pula as verificações de restrições

### QJ60 · UPDATE sem WHERE

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Verdadeiro ou falso.

Referências curriculares: [UPDATE](../../modules/m07/update/README.pt-BR.md)

UPDATE products SET active = 0; altera apenas o primeiro produto.

### QJ61 · Conferir antes de excluir

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [DELETE](../../modules/m07/delete/README.pt-BR.md)

Qual é o primeiro passo mais seguro antes de DELETE FROM stock_movements WHERE reason = 'adjustment'?

- A. Remover as chaves estrangeiras
- B. Rodar SELECT com o mesmo WHERE
- C. Excluir sem WHERE e recarregar
- D. Desativar as restrições

### QJ62 · Desfazer uma transação

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Transações e ACID](../../modules/m07/transactions/README.pt-BR.md)

Dentro de um BEGIN, um UPDATE alterou as linhas erradas. Qual comando o descarta?

- A. `COMMIT`
- B. `END`
- C. `UNDO`
- D. `ROLLBACK`

### QJ63 · Atomicidade

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [Transações e ACID](../../modules/m07/transactions/README.pt-BR.md)

A inserção de um pedido e a atualização de estoque rodam numa transação, e a segunda falha. O que a atomicidade garante?

- A. Ou as duas alterações persistem ou nenhuma
- B. A primeira alteração é sempre mantida
- C. O comando que falhou é repetido
- D. Outros usuários veem a primeira alteração

### QJ64 · Identificar um risco de injeção

Dificuldade: Fundamental · Senioridade recomendada: Junior · Formato: Escolha única.

Referências curriculares: [SQL injection](../../modules/m10/sql-injection/README.pt-BR.md)

Uma aplicação monta "SELECT * FROM customers WHERE email = '" + input + "'". Qual é o risco?

- A. Apenas consultas lentas
- B. Nenhum se a entrada for curta
- C. A entrada pode reescrever a consulta
- D. O arquivo do banco cresce

## Gabarito

**QJ01 · Resposta:** B.

B está correta: o SGBD impõe regras, responde a consultas e coordena alterações concorrentes. A, C e D descrevem coisas que um SGBD não garante.

**QJ02 · Resposta:** C.

C: uma linha é um fato sobre um produto, e cada coluna guarda um atributo dele.

**QJ03 · Resposta:** A.

A: o SQLite é uma biblioteca embutida que lê e grava um arquivo local; o PostgreSQL é um servidor acessado por uma conexão.

**QJ04 · Resposta:** `sqlite_version` (sem diferenciar maiúsculas e minúsculas).

SELECT sqlite_version(); retorna a versão da biblioteca que executa a consulta, que pode ser diferente da ferramenta de linha de comando instalada separadamente.

**QJ05 · Resposta:** D.

D: comandos com barra invertida são tratados pelo próprio psql, não enviados ao servidor; \q sai.

**QJ06 · Resposta:** `4`.

O dataset tem quatro categorias: Cables, Hand Tools, Office Supplies e Storage.

**QJ07 · Resposta:** falso.

Falso: pratique apenas num banco descartável com o dataset fictício; um plano para desfazer não substitui o isolamento.

**QJ08 · Resposta:** B.

B: nomear colunas mantém a consulta correta quando colunas são adicionadas ou reordenadas.

**QJ09 · Resposta:** A.

A: a chave identifica cada linha de forma única; ela não diz nada sobre ordem ou significado.

**QJ10 · Resposta:** falso.

Falso: category_id é a chave primária, então inserir uma duplicata falha nos dois motores.

**QJ11 · Resposta:** C.

C: um produto não pode apontar para uma categoria inexistente. O SQLite só impõe isso com PRAGMA foreign_keys = ON.

**QJ12 · Resposta:** D.

D: ponto flutuante binário não representa exatamente a maioria das frações decimais; centavos inteiros ficam exatos nos dois motores.

**QJ13 · Resposta:** B.

B: a afinidade INTEGER converte texto que parece inteiro. Um texto como 'abc' seria guardado como texto; tabelas STRICT o rejeitam.

**QJ14 · Resposta:** A.

A: o PostgreSQL valida datas e rejeita 30 de fevereiro. O SQLite não tem tipo de data e guardaria o texto, a menos que um CHECK o rejeite.

**QJ15 · Resposta:** C.

C: NULL = NULL é desconhecido, não verdadeiro, então o CASE segue o ramo ELSE.

**QJ16 · Resposta:** `null` (sem diferenciar maiúsculas e minúsculas).

NULL marca um valor ausente ou desconhecido; não é zero nem texto vazio.

**QJ17 · Resposta:** B.

B: identificadores entre aspas mantêm a caixa exata; nomes sem aspas viram minúsculas. Prefira nomes snake_case sem aspas.

**QJ18 · Resposta:** A.

A lista as duas colunas no SELECT. B retorna todas as colunas, C filtra linhas e D não é SQL válido.

**QJ19 · Resposta:** `3`.

Os pedidos 1, 2 e 5 estão enviados.

**QJ20 · Resposta:** D.

D: apenas IS NULL testa NULL; = NULL nunca é verdadeiro e as outras opções comparam com valores reais.

**QJ21 · Resposta:** `3`.

BETWEEN inclui os dois limites: 1290, 1690 e 1990 estão dentro, e 2190 está acima do intervalo.

**QJ22 · Resposta:** C.

C: _ corresponde a exatamente um caractere, então três sublinhados correspondem a três. % corresponderia a qualquer tamanho.

**QJ23 · Resposta:** B.

B: IN testa a pertinência à lista. BETWEEN compara um intervalo de textos, o que não é a mesma coisa.

**QJ24 · Resposta:** A.

A: crescente é o padrão. Use DESC para o maior primeiro.

**QJ25 · Resposta:** falso.

Falso: sem ORDER BY a ordem não é garantida e pode mudar com planos, índices ou versões.

**QJ26 · Resposta:** `OFF-001`.

OFF-001, o pacote de notas adesivas a 450 centavos, é o produto mais barato.

**QJ27 · Resposta:** B.

B: OFFSET pula as 5 primeiras linhas e LIMIT pega as 5 seguintes. Mantenha um ORDER BY para que as páginas sejam estáveis.

**QJ28 · Resposta:** `3`.

Seis pedidos usam três status diferentes: shipped, pending e cancelled.

**QJ29 · Resposta:** D.

D: um CASE sem ELSE resulta em NULL quando nada corresponde.

**QJ30 · Resposta:** C.

C: || é o operador padrão de concatenação. + é aritmético, e & é um operador bit a bit no PostgreSQL.

**QJ31 · Resposta:** `7`.

length conta caracteres: CAB-001 tem sete.

**QJ32 · Resposta:** A.

A: no SQLite datas são texto, e o texto ISO 8601 ordena e compara na ordem das datas; o PostgreSQL também o lê sem ambiguidade.

**QJ33 · Resposta:** B.

B: quantidade 2 vezes 1290 centavos é 2580.

**QJ34 · Resposta:** C.

C: AND tem precedência maior que OR. Escreva os parênteses para deixar a intenção explícita.

**QJ35 · Resposta:** A.

A: <> é padrão; os dois motores também aceitam !=.

**QJ36 · Resposta:** B.

B: count(*) conta linhas; count(coluna) conta apenas linhas em que a coluna não é NULL.

**QJ37 · Resposta:** `31`.

As doze linhas de pedido somam 31 unidades.

**QJ38 · Resposta:** C.

C: GROUP BY retorna uma linha por category_id distinto, e são quatro.

**QJ39 · Resposta:** D.

D: WHERE filtra linhas antes do agrupamento e não pode usar agregados; HAVING filtra grupos depois.

**QJ40 · Resposta:** falso.

Falso: funções de agregação, exceto count(*), ignoram NULLs, então a média usa apenas os valores conhecidos.

**QJ41 · Resposta:** `4`.

Os clientes 1, 2, 3 e 4 fizeram pedidos; Elena (5) não.

**QJ42 · Resposta:** A.

A: o PostgreSQL exige que name seja agrupado ou agregado; o SQLite aceita e retorna o nome de alguma linha de cada grupo.

**QJ43 · Resposta:** B.

B soma 1 para cada pedido enviado e 0 nos demais. count(status = 'shipped') contaria verdadeiro e falso igualmente, porque nenhum é NULL.

**QJ44 · Resposta:** C.

C: somar inteiros exatos e converter uma vez evita acumular arredondamento em cada linha.

**QJ45 · Resposta:** `2`.

Ana e Bruno têm dois pedidos cada; os demais têm um ou nenhum.

**QJ46 · Resposta:** A.

A: um inner join mantém apenas pares correspondentes, então clientes sem pedidos desaparecem.

**QJ47 · Resposta:** `7`.

Seis pedidos geram seis linhas, e Elena, que não tem pedido, acrescenta uma linha com NULLs.

**QJ48 · Resposta:** C.

C: o o.status deles é NULL, então o WHERE os remove. Coloque a condição no ON para manter todos os clientes.

**QJ49 · Resposta:** `48`.

Sem condição de junção, cada um dos 12 produtos se combina com cada uma das 4 categorias: 48 linhas.

**QJ50 · Resposta:** B.

B: dois aliases permitem que a consulta se refira a cada cópia da tabela separadamente.

**QJ51 · Resposta:** D.

D: UNION remove linhas duplicadas, o que custa trabalho extra; UNION ALL mantém todas as linhas.

**QJ52 · Resposta:** verdadeiro.

Verdadeiro: operações de conjunto combinam linhas coluna a coluna, então o número de colunas precisa coincidir e os tipos precisam ser compatíveis.

**QJ53 · Resposta:** A.

A: o LEFT JOIN mantém todos os clientes e IS NULL mantém os que não têm correspondência. Elena Mock é a única.

**QJ54 · Resposta:** C.

C: count(o.order_id) ignora o NULL produzido pelo left join; count(*) contaria essa linha como 1.

**QJ55 · Resposta:** B.

B declara a chave e NOT NULL. A adiciona uma coluna a uma tabela existente, C cria um índice e D insere uma linha.

**QJ56 · Resposta:** A.

A: o padrão preenche a coluna omitida, então a restrição NOT NULL é satisfeita.

**QJ57 · Resposta:** D.

D: CHECK rejeita linhas para as quais a condição é falsa.

**QJ58 · Resposta:** verdadeiro.

Verdadeiro: NULLs não são iguais entre si, então não colidem. O PostgreSQL 15 adicionou UNIQUE NULLS NOT DISTINCT para mudar isso.

**QJ59 · Resposta:** C.

C: nomear colunas torna o comando independente da ordem das colunas e deixa colunas omitidas receberem o padrão.

**QJ60 · Resposta:** falso.

Falso: sem WHERE todas as linhas mudam. Rode o WHERE como SELECT antes.

**QJ61 · Resposta:** B.

B: rodar o mesmo WHERE como SELECT mostra exatamente quais linhas seriam excluídas.

**QJ62 · Resposta:** D.

D: ROLLBACK descarta todas as alterações desde o BEGIN; COMMIT as tornaria permanentes.

**QJ63 · Resposta:** A.

A: depois de um rollback nenhuma das alterações permanece, então os dados nunca ficam pela metade.

**QJ64 · Resposta:** C.

C: a entrada concatenada pode mudar o significado do SQL. Use parâmetros.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Próximo: Quizzes Mid-level](../../quizzes/mid/README.pt-BR.md)
