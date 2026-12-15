# Quizzes Mid-level

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Verificar conceitos de nível Mid-level com 64 quizzes determinísticos

## Pré-requisitos

[O dataset de prática de estoque](../../modules/m00/inventory-dataset/README.pt-BR.md)

## Instruções

Responda a cada questão antes de abrir o gabarito. Uma resposta correta vale um ponto, qualquer outra vale zero; registre sua nota como x/64. Respostas de escolha única são letras de opção, respostas de verdadeiro ou falso são verdadeiro ou falso, e respostas de texto curto precisam coincidir exatamente com um valor aceito, ou sem diferenciar maiúsculas e minúsculas quando o gabarito indicar. As consultas se referem ao dataset fictício de prática num banco descartável. A nota é uma autoavaliação, não uma certificação.

[Catálogo canônico](../../curriculum/assessment-catalog.json) · [Especificação técnica](../../docs/specs/quizzes-exercises/README.pt-BR.md)

## Questões

### QM01 · Subquery escalar com várias linhas

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Subqueries escalares](../../modules/m05/scalar-subqueries/README.pt-BR.md)

Uma subquery escalar retorna duas linhas. O que acontece?

- A. Os dois motores retornam a primeira linha
- B. O PostgreSQL falha; o SQLite usa a primeira linha
- C. Os dois motores falham
- D. Os dois motores retornam NULL

### QM02 · Produto mais caro

Dificuldade: Fundamental · Senioridade recomendada: Mid-level · Formato: Texto curto.

Referências curriculares: [Subqueries escalares](../../modules/m05/scalar-subqueries/README.pt-BR.md)

Que sku esta consulta retorna?

```sql
SELECT sku FROM products WHERE unit_price_cents = (SELECT max(unit_price_cents) FROM products);
```

### QM03 · NOT IN com um NULL

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Subqueries com IN e EXISTS](../../modules/m05/in-exists-subqueries/README.pt-BR.md)

A subquery de WHERE x NOT IN (SELECT y FROM t) retorna 1 e NULL. Quantas linhas passam para x = 2?

- A. `0`
- B. `1`
- C. `2`
- D. Um erro

### QM04 · Subquery correlacionada

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Subqueries correlacionadas](../../modules/m05/correlated-subqueries/README.pt-BR.md)

O que torna uma subquery correlacionada?

- A. Usa GROUP BY
- B. Aparece no FROM
- C. Referencia uma coluna da consulta externa
- D. Retorna uma linha

### QM05 · Acima da média da categoria

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Subqueries correlacionadas](../../modules/m05/correlated-subqueries/README.pt-BR.md) · [Semi-joins e anti-joins](../../modules/m04/semi-anti-joins/README.pt-BR.md)

Qual consulta lista os produtos com preço acima da média da própria categoria?

- A. `SELECT sku FROM products WHERE unit_price_cents > (SELECT avg(unit_price_cents) FROM products)`
- B. `SELECT sku FROM products p WHERE unit_price_cents > (SELECT avg(unit_price_cents) FROM products q WHERE q.category_id = p.category_id)`
- C. `SELECT sku FROM products WHERE EXISTS (SELECT avg(unit_price_cents) FROM products)`
- D. `SELECT sku FROM products WHERE unit_price_cents > avg(unit_price_cents) GROUP BY category_id`

### QM06 · Agregado de agregados

Dificuldade: Fundamental · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Tabelas derivadas](../../modules/m05/derived-tables/README.pt-BR.md)

Como obter o maior total de pedido quando os totais vêm de sum(quantity * unit_price_cents) por pedido?

- A. max(sum(quantity * unit_price_cents)) num único SELECT
- B. ORDER BY sum(...) sem GROUP BY
- C. HAVING max(...)
- D. Agrupar numa subquery e depois tirar o max

### QM07 · Por que usar uma CTE

Dificuldade: Fundamental · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Common table expressions](../../modules/m05/common-table-expressions/README.pt-BR.md)

Qual é o principal benefício de WITH totals AS (...) SELECT ... FROM totals?

- A. Nomeia um passo e deixa a consulta legível
- B. Salva o resultado para sessões futuras
- C. Sempre roda mais rápido que uma subquery
- D. Cria um índice

### QM08 · Contagem de CTE recursiva

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Texto curto.

Referências curriculares: [CTEs recursivas](../../modules/m05/recursive-ctes/README.pt-BR.md)

Quantas linhas esta consulta retorna?

```sql
WITH RECURSIVE n(v) AS (SELECT 1 UNION ALL SELECT v + 1 FROM n WHERE v < 5) SELECT v FROM n;
```

### QM09 · Parar uma CTE recursiva

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Verdadeiro ou falso.

Referências curriculares: [CTEs recursivas](../../modules/m05/recursive-ctes/README.pt-BR.md)

Uma CTE recursiva sem condição de parada para automaticamente após 100 linhas nos dois motores.

### QM10 · Janela versus GROUP BY

Dificuldade: Fundamental · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Fundamentos de window functions](../../modules/m05/window-basics/README.pt-BR.md)

Como sum(...) OVER (PARTITION BY category_id) difere de GROUP BY category_id?

- A. Retorna uma linha por categoria
- B. Não pode usar sum
- C. Mantém todas as linhas e repete o total da categoria
- D. Exige HAVING

### QM11 · rank versus dense_rank

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Funções de ranking](../../modules/m05/ranking-functions/README.pt-BR.md)

Os valores 30, 20, 20, 10 são ranqueados em ordem decrescente. O que rank() retorna para 10?

- A. `1`
- B. `2`
- C. `3`
- D. `4`

### QM12 · Produto principal por categoria

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Funções de ranking](../../modules/m05/ranking-functions/README.pt-BR.md)

Você precisa de exatamente um produto mais caro por categoria, mesmo com empates. Qual função serve?

- A. `row_number()`
- B. `rank()`
- C. `dense_rank()`
- D. `count(*)`

### QM13 · Frame padrão da janela

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Totais acumulados e frames](../../modules/m05/running-totals/README.pt-BR.md)

Com ORDER BY e sem cláusula de frame, qual frame sum(...) OVER usa?

- A. `ROWS BETWEEN 1 PRECEDING AND CURRENT ROW`
- B. `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`
- C. `ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING`
- D. A partição inteira, sem ordem

### QM14 · Estoque acumulado

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Texto curto.

Referências curriculares: [Totais acumulados e frames](../../modules/m05/running-totals/README.pt-BR.md)

Qual é o último valor do total acumulado do produto 7?

```sql
SELECT movement_id, sum(quantity) OVER (ORDER BY movement_id) FROM stock_movements WHERE product_id = 7 ORDER BY movement_id;
```

### QM15 · lag na primeira linha

Dificuldade: Fundamental · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [LAG, LEAD e comparações entre períodos](../../modules/m05/lag-lead/README.pt-BR.md)

O que lag(ordered_on) OVER (ORDER BY ordered_on) retorna na primeira linha?

- A. A mesma data
- B. A última data
- C. `NULL`
- D. Um erro

### QM16 · Filtrar pelo resultado de uma janela

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Fundamentos de window functions](../../modules/m05/window-basics/README.pt-BR.md)

Por que WHERE row_number() OVER (ORDER BY sku) = 1 falha?

- A. row_number precisa de PARTITION BY
- B. Janelas são avaliadas depois do WHERE
- C. O SQLite não tem row_number
- D. = não compara inteiros

### QM17 · Comportamento do ON DELETE

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Declarando chaves primárias e estrangeiras](../../modules/m06/key-constraints/README.pt-BR.md)

order_items referencia orders com ON DELETE CASCADE. O que acontece quando um pedido é excluído?

- A. Os itens também são excluídos
- B. Os itens ficam com um order_id órfão
- C. Os itens recebem order_id NULL
- D. A exclusão é sempre recusada

### QM18 · Adicionar uma coluna obrigatória

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [ALTER TABLE](../../modules/m06/alter-table/README.pt-BR.md)

ALTER TABLE products ADD COLUMN weight_g INTEGER NOT NULL; falha numa tabela com linhas. Por quê?

- A. INTEGER não é permitido em ALTER TABLE
- B. Não é possível adicionar colunas a tabelas com dados
- C. As linhas existentes ficariam com NULL
- D. O nome é longo demais

### QM19 · Limites do ALTER TABLE no SQLite

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Verdadeiro ou falso.

Referências curriculares: [ALTER TABLE](../../modules/m06/alter-table/README.pt-BR.md) · [Fundamentos de migração de schema](../../modules/m06/schema-migrations/README.pt-BR.md)

O SQLite consegue adicionar uma restrição CHECK a uma tabela existente com ALTER TABLE ADD CONSTRAINT.

### QM20 · Remover uma tabela referenciada

Dificuldade: Fundamental · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Removendo objetos com segurança](../../modules/m06/dropping-safely/README.pt-BR.md)

No PostgreSQL, DROP TABLE categories; enquanto products a referencia. O que acontece?

- A. As duas tabelas são removidas
- B. A remoção é recusada
- C. products.category_id vira NULL
- D. Apenas as linhas são excluídas

### QM21 · O que uma view guarda

Dificuldade: Fundamental · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Views](../../modules/m06/views/README.pt-BR.md)

O que uma view comum guarda?

- A. Uma cópia das linhas no momento da criação
- B. Um índice
- C. Apenas permissões
- D. A definição da consulta

### QM22 · Colunas geradas

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Colunas geradas](../../modules/m06/generated-columns/README.pt-BR.md)

Uma tabela tem total GENERATED ALWAYS AS (qty * price) STORED. O que acontece em UPDATE t SET total = 0?

- A. Um erro: colunas geradas não podem receber valores
- B. total vira 0 até a próxima inserção
- C. qty vira 0
- D. O comando é ignorado

### QM23 · Ordem dos passos de migração

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Fundamentos de migração de schema](../../modules/m06/schema-migrations/README.pt-BR.md)

Você precisa renomear uma coluna usada por uma aplicação. Qual ordem é a mais segura?

- A. Renomear e depois implantar o código
- B. Remover a coluna e recriá-la
- C. Adicionar a coluna nova, preencher, trocar o código, remover a antiga
- D. Editar o arquivo da tabela diretamente

### QM24 · Nomear a restrição

Dificuldade: Fundamental · Senioridade recomendada: Mid-level · Formato: Texto curto.

Referências curriculares: [Restrições UNIQUE e CHECK](../../modules/m06/unique-and-check/README.pt-BR.md)

Qual palavra-chave de restrição faz o banco rejeitar um segundo cliente com o mesmo e-mail? Informe uma palavra.

### QM25 · CHECK e NULL

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Verdadeiro ou falso.

Referências curriculares: [Restrições UNIQUE e CHECK](../../modules/m06/unique-and-check/README.pt-BR.md)

CHECK (quantity > 0) rejeita uma linha cuja quantity é NULL.

### QM26 · Alvo do ON CONFLICT

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [UPSERT com ON CONFLICT](../../modules/m07/upsert/README.pt-BR.md)

A que se refere a lista de colunas em ON CONFLICT (sku) DO UPDATE?

- A. Colunas a atualizar
- B. Uma restrição ou índice único cuja violação dispara a atualização
- C. Colunas a retornar
- D. Uma chave estrangeira

### QM27 · excluded num upsert

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [UPSERT com ON CONFLICT](../../modules/m07/upsert/README.pt-BR.md)

Em ON CONFLICT (category_id) DO UPDATE SET name = excluded.name, o que é excluded.name?

- A. O nome da linha que você tentou inserir
- B. O nome armazenado atualmente
- C. Um nome excluído
- D. NULL

### QM28 · RETURNING da nova chave

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Texto curto.

Referências curriculares: [RETURNING](../../modules/m07/returning/README.pt-BR.md)

Que valor este comando retorna?

```sql
INSERT INTO warehouses (warehouse_id, code, name) VALUES (3, 'WH-E', 'East Hub') RETURNING code;
```

### QM29 · Atualizar a partir de outra tabela

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [UPDATE](../../modules/m07/update/README.pt-BR.md)

Qual UPDATE define active = 0 para produtos do fornecedor 3 de um jeito aceito pelos dois motores?

- A. `UPDATE products JOIN suppliers USING (supplier_id) SET active = 0`
- B. `UPDATE products SET active = 0 FROM suppliers`
- C. `UPDATE products, suppliers SET active = 0 WHERE supplier_id = 3`
- D. `UPDATE products SET active = 0 WHERE supplier_id = 3`

### QM30 · Savepoints

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Savepoints e recuperação de erros](../../modules/m07/savepoints/README.pt-BR.md)

Dentro de uma transação, ROLLBACK TO SAVEPOINT s1 é executado. O que é desfeito?

- A. A transação inteira
- B. Nada; apenas nomeia um ponto
- C. As alterações feitas depois de s1
- D. As alterações feitas antes de s1

### QM31 · Isolamento padrão do PostgreSQL

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Níveis de isolamento e anomalias](../../modules/m07/isolation-levels/README.pt-BR.md)

Qual nível de isolamento o PostgreSQL usa por padrão?

- A. `READ UNCOMMITTED`
- B. `READ COMMITTED`
- C. `REPEATABLE READ`
- D. `SERIALIZABLE`

### QM32 · Uma leitura não repetível

Dificuldade: Avançada · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Níveis de isolamento e anomalias](../../modules/m07/isolation-levels/README.pt-BR.md)

Em READ COMMITTED, uma transação lê um preço duas vezes e obtém valores diferentes. Por quê?

- A. Outra transação confirmou uma alteração entre as leituras
- B. A primeira leitura viu dados não confirmados
- C. O índice foi reconstruído
- D. A consulta usou um cache

### QM33 · Atualização perdida

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Bloqueios e concorrência](../../modules/m07/locking-concurrency/README.pt-BR.md)

Duas sessões leem estoque 10, cada uma subtrai 1 na aplicação e grava 9. Como evitar a atualização perdida?

- A. Ler o valor duas vezes
- B. Usar um tipo inteiro maior
- C. UPDATE ... SET qty = qty - 1 no banco
- D. Adicionar um índice em qty

### QM34 · Escritores no SQLite

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Verdadeiro ou falso.

Referências curriculares: [Bloqueios e concorrência](../../modules/m07/locking-concurrency/README.pt-BR.md)

O SQLite permite apenas um escritor por vez em cada arquivo de banco.

### QM35 · DELETE com subquery

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [DELETE](../../modules/m07/delete/README.pt-BR.md)

Qual comando exclui movimentações de estoque de produtos inativos?

- A. `DELETE stock_movements JOIN products USING (product_id) WHERE active = 0`
- B. `DELETE FROM stock_movements WHERE product_id IN (SELECT product_id FROM products WHERE active = 0)`
- C. `DELETE FROM stock_movements, products WHERE active = 0`
- D. `DELETE * FROM stock_movements WHERE active = 0`

### QM36 · Comando para concluir uma transação

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Texto curto.

Referências curriculares: [Transações e ACID](../../modules/m07/transactions/README.pt-BR.md)

Informe o comando que torna permanentes as alterações da transação atual, sem o ponto e vírgula.

### QM37 · Entidade ou atributo

Dificuldade: Fundamental · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Dos requisitos às entidades](../../modules/m08/requirements-to-entities/README.pt-BR.md)

Fornecedores têm nome, país e muitos produtos. Como fornecedor deve ser modelado?

- A. Uma tabela referenciada por products
- B. Uma coluna de texto repetida em products
- C. Uma lista separada por vírgulas em products
- D. Uma view

### QM38 · Cardinalidade

Dificuldade: Fundamental · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Diagramas ER e cardinalidade](../../modules/m08/er-diagrams/README.pt-BR.md)

Um pedido tem muitos itens e cada item pertence a um pedido. Onde fica a chave estrangeira?

- A. orders.item_id
- B. order_items.order_id
- C. Apenas numa tabela separada
- D. Nas duas tabelas

### QM39 · Muitos-para-muitos

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Relacionamentos muitos-para-muitos](../../modules/m08/many-to-many/README.pt-BR.md)

Produtos podem ter muitas tags e tags se aplicam a muitos produtos. Qual é o desenho usual?

- A. Uma coluna tags com uma lista
- B. Colunas tag1, tag2, tag3
- C. Uma tabela product_tags com (product_id, tag_id) como chave
- D. Uma chave estrangeira de tags para products

### QM40 · Primeira forma normal

Dificuldade: Fundamental · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Primeira forma normal](../../modules/m08/first-normal-form/README.pt-BR.md)

Qual coluna viola a primeira forma normal?

- A. `email = 'ana@example.com'`
- B. `unit_price_cents = 1290`
- C. `ordered_on = '2026-01-05'`
- D. `phones = '555-0100, 555-0101'`

### QM41 · Dependência transitiva

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Segunda e terceira formas normais](../../modules/m08/second-third-normal-forms/README.pt-BR.md)

Uma tabela products guarda supplier_id e supplier_country. Qual forma normal isso quebra?

- A. `1NF`
- B. `2NF`
- C. `3NF`
- D. Nenhuma

### QM42 · Dependência parcial

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Segunda e terceira formas normais](../../modules/m08/second-third-normal-forms/README.pt-BR.md)

order_items tem a chave (order_id, product_id) e também guarda product_name. Qual forma é quebrada?

- A. `1NF`
- B. `2NF`
- C. `3NF`
- D. `BCNF`

### QM43 · Preço no momento da venda

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Verdadeiro ou falso.

Referências curriculares: [Segunda e terceira formas normais](../../modules/m08/second-third-normal-forms/README.pt-BR.md)

Guardar unit_price_cents em order_items quebra a 3FN porque products já tem um preço.

### QM44 · Quando desnormalizar

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Trade-offs da desnormalização](../../modules/m08/denormalization/README.pt-BR.md)

O que deve vir antes de desnormalizar uma tabela por velocidade?

- A. Medir a consulta e tentar índices
- B. Remover todas as chaves estrangeiras
- C. Converter todas as colunas em texto
- D. Nada; é sempre mais rápido

### QM45 · FNBC

Dificuldade: Avançada · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [BCNF e quando parar](../../modules/m08/bcnf-and-limits/README.pt-BR.md)

O que a forma normal de Boyce-Codd exige além da 3FN?

- A. Nenhum NULL
- B. Uma chave substituta
- C. Apenas duas colunas por tabela
- D. Todo determinante é uma superchave

### QM46 · Contar as tabelas do dataset

Dificuldade: Fundamental · Senioridade recomendada: Mid-level · Formato: Texto curto.

Referências curriculares: [Revisando um modelo de dados](../../modules/m08/model-review/README.pt-BR.md)

Quantas tabelas o dataset de prática define? Informe o número.

### QM47 · Ordem lógica de processamento

Dificuldade: Fundamental · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Como uma consulta é executada](../../modules/m09/query-execution/README.pt-BR.md)

Em que ordem lógica estas cláusulas são aplicadas?

- A. `SELECT, FROM, WHERE, GROUP BY, HAVING, ORDER BY`
- B. `FROM, WHERE, GROUP BY, HAVING, SELECT, ORDER BY`
- C. `FROM, SELECT, WHERE, ORDER BY, GROUP BY, HAVING`
- D. `WHERE, FROM, SELECT, GROUP BY, ORDER BY, HAVING`

### QM48 · O custo de um índice

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Índices B-tree](../../modules/m09/btree-indexes/README.pt-BR.md)

Qual é o principal custo de adicionar um índice?

- A. As consultas retornam linhas diferentes
- B. As leituras ficam mais lentas
- C. Escritas mais lentas e espaço extra
- D. As restrições deixam de funcionar

### QM49 · Coluna inicial de um índice

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Índices compostos e de cobertura](../../modules/m09/composite-indexes/README.pt-BR.md)

Existe um índice em (product_id, moved_on). Qual filtro pode usá-lo mais diretamente?

- A. `WHERE product_id = 1 AND moved_on >= '2026-01-03'`
- B. `WHERE moved_on >= '2026-01-03'`
- C. `WHERE quantity > 0`
- D. `WHERE reason = 'sale'`

### QM50 · Função sobre coluna indexada

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Predicados compatíveis com índices](../../modules/m09/index-friendly-predicates/README.pt-BR.md)

Existe um índice em customers.email. Por que WHERE lower(email) = 'ana@example.com' pode não usá-lo?

- A. lower não é permitido no WHERE
- B. O índice guarda email, não lower(email)
- C. E-mails não podem ser indexados
- D. A tabela é pequena demais

### QM51 · Planos em tabelas pequenas

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Verdadeiro ou falso.

Referências curriculares: [Lendo planos de execução](../../modules/m09/execution-plans/README.pt-BR.md)

Numa tabela com poucas linhas, uma varredura completa no plano sempre significa que falta um índice.

### QM52 · O padrão N+1

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Consultas N+1 e processamento em lote](../../modules/m09/n-plus-one/README.pt-BR.md)

Uma aplicação carrega 50 pedidos e depois roda uma consulta por pedido para buscar os itens. Qual é a correção usual?

- A. Adicionar mais conexões
- B. Guardar cada resultado em cache para sempre
- C. Rodar as consultas em ordem aleatória
- D. Carregar os itens com uma consulta com join ou IN

### QM53 · Paginação por chave

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Paginação por chave](../../modules/m09/keyset-pagination/README.pt-BR.md)

Por que WHERE order_id > :last ORDER BY order_id LIMIT 20 pode ser melhor que OFFSET em páginas profundas?

- A. Salta as linhas puladas em vez de lê-las
- B. Retorna mais linhas
- C. Não precisa de índice
- D. Permite pular para qualquer número de página

### QM54 · Atualizar estatísticas do planejador

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Texto curto.

Referências curriculares: [Estatísticas e manutenção](../../modules/m09/statistics-maintenance/README.pt-BR.md)

Informe o comando SQL que os dois motores usam para atualizar as estatísticas do planejador.

### QM55 · Placeholders para valores

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Consultas parametrizadas](../../modules/m10/parameterized-queries/README.pt-BR.md)

O que um placeholder de parâmetro pode substituir num comando?

- A. Um nome de tabela
- B. Um nome de coluna no ORDER BY
- C. Um valor, como um e-mail
- D. Uma cláusula WHERE inteira

### QM56 · Parâmetros no sqlite3 do Python

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Módulo sqlite3 do Python (opcional)](../../modules/m10/python-sqlite3/README.pt-BR.md)

Qual chamada passa o e-mail com segurança no módulo sqlite3 do Python?

- A. `cur.execute("SELECT name FROM customers WHERE email = '%s'" % email)`
- B. `cur.execute("SELECT name FROM customers WHERE email = ?", (email,))`
- C. `cur.execute("SELECT name FROM customers WHERE email = ?")`
- D. `cur.execute(f"SELECT name FROM customers WHERE email = '{email}'")`

### QM57 · Parar um script psql em caso de erro

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Scripts com psql](../../modules/m10/psql-scripting/README.pt-BR.md)

Qual configuração do psql faz um script parar no primeiro erro com status de saída diferente de zero?

- A. `\set ON_ERROR_STOP on`
- B. `\timing on`
- C. `\pset null NULL`
- D. `\x on`

### QM58 · Menor privilégio

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Roles e privilégios](../../modules/m10/roles-privileges/README.pt-BR.md)

Uma aplicação de relatórios apenas lê products e orders. Qual concessão serve?

- A. `ALTER ROLE report_app SUPERUSER`
- B. `GRANT ALL ON ALL TABLES IN SCHEMA public TO report_app`
- C. `ALTER TABLE products OWNER TO report_app`
- D. `GRANT SELECT ON products, orders TO report_app`

### QM59 · Credenciais no repositório

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Verdadeiro ou falso.

Referências curriculares: [Configurações de conexão e segredos](../../modules/m10/connection-secrets/README.pt-BR.md)

Fazer commit de uma senha de banco é aceitável se o repositório for privado.

### QM60 · Um backup confiável

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Backup e restauração](../../modules/m10/backup-restore/README.pt-BR.md)

O que prova que um backup é utilizável?

- A. O arquivo existe
- B. O arquivo é grande
- C. Uma restauração de teste seguida de verificações
- D. O comando de backup não mostrou erro

### QM61 · Minimização de dados

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Dados sensíveis e privacidade](../../modules/m10/data-privacy/README.pt-BR.md)

Um banco de teste precisa de clientes realistas. Qual é a fonte mais segura?

- A. Uma cópia da produção
- B. Linhas fictícias geradas com domínios reservados
- C. Dados de produção com nomes embaralhados
- D. Um vazamento público de dados

### QM62 · Contar linhas injetadas

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Texto curto.

Referências curriculares: [Consultas parametrizadas](../../modules/m10/parameterized-queries/README.pt-BR.md)

Uma consulta vulnerável acrescenta uma entrada a WHERE email = '...'. A entrada é x' OR '1'='1. Quantos clientes a consulta resultante retorna?

```sql
SELECT name FROM customers WHERE email = 'x' OR '1'='1';
```

### QM63 · Suporte a FULL JOIN

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [RIGHT e FULL OUTER JOIN](../../modules/m04/right-full-join/README.pt-BR.md)

Qual é a primeira versão do SQLite que aceita RIGHT e FULL OUTER JOIN?

- A. `3.25.0`
- B. `3.35.0`
- C. `3.39.0`
- D. `3.44.0`

### QM64 · Multiplicação por join

Dificuldade: Intermediária · Senioridade recomendada: Mid-level · Formato: Escolha única.

Referências curriculares: [Armadilhas de agrupamento](../../modules/m03/grouping-pitfalls/README.pt-BR.md) · [Joins com agregação](../../modules/m04/joins-with-aggregation/README.pt-BR.md)

Somar totais de pedidos depois de juntar orders a order_items e a stock_movements por product_id dá um valor alto demais. Por quê?

- A. O join multiplica as linhas de itens pelas movimentações
- B. sum ignora NULLs
- C. Estouro de inteiro
- D. Falta ORDER BY

## Gabarito

**QM01 · Resposta:** B.

B: o PostgreSQL gera um erro; o SQLite usa a primeira linha em silêncio, o que esconde o defeito.

**QM02 · Resposta:** `TOL-001`.

O jogo de chaves de fenda, a 3490 centavos, tem o preço máximo.

**QM03 · Resposta:** A.

A: 2 <> NULL é desconhecido, então NOT IN é desconhecido e a linha é filtrada. Prefira NOT EXISTS.

**QM04 · Resposta:** C.

C: ela referencia uma coluna da consulta externa, então é avaliada para cada linha externa.

**QM05 · Resposta:** B.

B correlaciona a subquery por category_id. A compara com a média global, C não tem condição e D não é válida.

**QM06 · Resposta:** D.

D: agregue por pedido numa tabela derivada ou CTE e depois tire o max do resultado. Aninhar max(sum(...)) não é permitido.

**QM07 · Resposta:** A.

A: uma CTE nomeia um passo intermediário para que a consulta seja lida de cima para baixo. Ela não guarda dados entre consultas.

**QM08 · Resposta:** `5`.

A âncora gera 1 e o passo recursivo acrescenta de 2 a 5, parando quando n chega a 5.

**QM09 · Resposta:** falso.

Falso: nenhum dos motores tem esse limite padrão; a consulta continua até falhar ou ser cancelada. Sempre escreva uma condição de parada.

**QM10 · Resposta:** C.

C: uma função de janela mantém todas as linhas de entrada e acrescenta o valor do grupo a cada uma.

**QM11 · Resposta:** D.

D: rank pula posições depois de empates (1, 2, 2, 4); dense_rank retornaria 3.

**QM12 · Resposta:** A.

A: row_number gera números distintos, então filtrar por 1 mantém uma linha; acrescente uma coluna de desempate ao ORDER BY para torná-lo determinístico.

**QM13 · Resposta:** B.

B: o padrão é RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW, então pares com o mesmo valor de ORDER BY são somados juntos.

**QM14 · Resposta:** `95`.

O produto 7 recebeu 100 unidades e vendeu 5, então o total acumulado termina em 95.

**QM15 · Resposta:** C.

C: não há linha anterior, então lag retorna NULL, a menos que um padrão seja dado como terceiro argumento.

**QM16 · Resposta:** B.

B: funções de janela são calculadas depois do WHERE; calcule-as numa subquery ou CTE e filtre fora.

**QM17 · Resposta:** A.

A: CASCADE exclui também as linhas dependentes. Sem ele, o padrão recusa a exclusão enquanto houver itens.

**QM18 · Resposta:** C.

C: as linhas existentes receberiam NULL, violando o NOT NULL. Adicione um DEFAULT, ou adicione a coluna como opcional, preencha e depois restrinja.

**QM19 · Resposta:** falso.

Falso: o ALTER TABLE do SQLite suporta apenas renomear e adicionar ou remover colunas. Para adicionar uma restrição, crie uma tabela nova, copie as linhas e troque os nomes.

**QM20 · Resposta:** B.

B: o comportamento padrão RESTRICT recusa a remoção; CASCADE também removeria a restrição de chave estrangeira.

**QM21 · Resposta:** D.

D: uma view guarda a consulta; as linhas são calculadas a partir das tabelas base sempre que ela é lida.

**QM22 · Resposta:** A.

A: uma coluna gerada não pode ser escrita diretamente; atualize qty ou price.

**QM23 · Resposta:** C.

C: expandir e contrair mantém os dois nomes funcionando enquanto o código muda e depois remove o antigo.

**QM24 · Resposta:** `unique` (sem diferenciar maiúsculas e minúsculas).

UNIQUE rejeita valores duplicados na coluna; o dataset declara customers.email como UNIQUE.

**QM25 · Resposta:** falso.

Falso: NULL > 0 é desconhecido, e CHECK rejeita apenas falso. Adicione NOT NULL para exigir um valor.

**QM26 · Resposta:** B.

B: o alvo do conflito precisa corresponder a um índice ou restrição única; outras violações continuam gerando erros.

**QM27 · Resposta:** A.

A: excluded é a linha proposta para inserção; a linha existente é referida pelo nome da tabela.

**QM28 · Resposta:** `WH-E`.

RETURNING devolve as colunas da linha inserida, aqui o code.

**QM29 · Resposta:** D.

D filtra com um WHERE simples. B é sintaxe válida nos dois motores, mas atualiza todos os produtos, e A e C são formas que nenhum dos motores aceita.

**QM30 · Resposta:** C.

C: apenas o trabalho depois do savepoint é desfeito; a transação continua aberta e o trabalho anterior é mantido.

**QM31 · Resposta:** B.

B: READ COMMITTED; cada comando vê os dados confirmados antes de começar.

**QM32 · Resposta:** A.

A: cada comando usa um novo snapshot, então uma alteração confirmada no meio fica visível. REPEATABLE READ mantém um snapshot só.

**QM33 · Resposta:** C.

C: um UPDATE atômico calcula a partir do valor atual da linha, então os dois decrementos são aplicados.

**QM34 · Resposta:** verdadeiro.

Verdadeiro: o SQLite serializa escritas com um bloqueio no nível do banco; o modo WAL permite que leitores continuem durante uma escrita.

**QM35 · Resposta:** B.

B filtra com uma subquery IN, que funciona nos dois motores. O produto 6 é o único inativo e tem uma movimentação.

**QM36 · Resposta:** `commit` (sem diferenciar maiúsculas e minúsculas).

COMMIT torna as alterações duráveis e visíveis para outras sessões.

**QM37 · Resposta:** A.

A: ele tem atributos e relacionamentos próprios, então é uma entidade referenciada por products.

**QM38 · Resposta:** B.

B: num relacionamento um-para-muitos o lado muitos guarda a chave do lado um.

**QM39 · Resposta:** C.

C: uma tabela de junção com uma linha por par, com chave nos dois IDs, resolve o muitos-para-muitos.

**QM40 · Resposta:** D.

D: uma lista de valores numa coluna não é atômica; divida-a em linhas.

**QM41 · Resposta:** C.

C: supplier_country depende de supplier_id, não da chave do produto, o que é uma dependência transitiva.

**QM42 · Resposta:** B.

B: product_name depende de apenas parte da chave composta, o que viola a 2FN.

**QM43 · Resposta:** falso.

Falso: o preço da linha é um fato sobre a venda naquele momento e pode diferir do preço atual; não é derivado da linha do produto.

**QM44 · Resposta:** A.

A: meça a consulta lenta e tente índices ou mudanças na consulta antes; desnormalizar acrescenta trabalho de atualização e risco de inconsistência.

**QM45 · Resposta:** D.

D: na FNBC o lado esquerdo de toda dependência funcional não trivial é uma superchave.

**QM46 · Resposta:** `8`.

categories, suppliers, warehouses, products, customers, orders, order_items e stock_movements.

**QM47 · Resposta:** B.

B: FROM, WHERE, GROUP BY, HAVING, SELECT, ORDER BY. Por isso um alias do SELECT não é visível no WHERE.

**QM48 · Resposta:** C.

C: todo INSERT, UPDATE e DELETE precisa manter o índice, e ele ocupa espaço.

**QM49 · Resposta:** A.

A: o índice é ordenado primeiro por product_id, então igualdade nele mais intervalo em moved_on é uma busca direta.

**QM50 · Resposta:** B.

B: o índice guarda email, não lower(email). Guarde valores normalizados ou crie um índice de expressão.

**QM51 · Resposta:** falso.

Falso: em tabelas pequenas uma varredura costuma ser o plano mais barato. Avalie planos com volumes de dados realistas.

**QM52 · Resposta:** D.

D: busque os itens de todos os pedidos numa consulta com join ou lista IN, em vez de 50 idas e voltas.

**QM53 · Resposta:** A.

A: o índice salta para a última chave vista, enquanto OFFSET ainda lê e descarta todas as linhas puladas.

**QM54 · Resposta:** `analyze` (sem diferenciar maiúsculas e minúsculas).

ANALYZE coleta as estatísticas que o planejador usa para estimar contagens de linhas.

**QM55 · Resposta:** C.

C: placeholders carregam apenas valores. Nomes de tabelas ou colunas precisam vir de uma lista fixa permitida no código.

**QM56 · Resposta:** B.

B associa o valor por um placeholder ? e uma tupla. A e D montam SQL a partir da entrada, e C não passa parâmetros.

**QM57 · Resposta:** A.

A: ON_ERROR_STOP para no primeiro comando que falhar; sem ele o psql continua e pode sair com 0.

**QM58 · Resposta:** D.

D concede apenas as leituras necessárias; superusuário ou propriedade deixaria um defeito ou uma senha vazada alterar qualquer coisa.

**QM59 · Resposta:** falso.

Falso: o histórico guarda o segredo mesmo depois de apagado e repositórios mudam de visibilidade. Use variáveis de ambiente ou um cofre de segredos e troque segredos vazados.

**QM60 · Resposta:** C.

C: apenas uma restauração de teste com verificações nos dados restaurados mostra que o backup funciona.

**QM61 · Resposta:** B.

B: dados fictícios gerados com domínios reservados como example.com não contêm dados pessoais reais.

**QM62 · Resposta:** `5`.

O OR '1'='1' injetado é verdadeiro para todas as linhas, então os cinco clientes vazam. Um parâmetro teria comparado a entrada inteira como um único e-mail.

**QM63 · Resposta:** C.

C: 3.39.0. Em versões anteriores, troque as tabelas para um LEFT JOIN ou combine dois LEFT JOINs com UNION para um full join.

**QM64 · Resposta:** A.

A: cada linha de item se repete uma vez para cada movimentação correspondente, então a soma conta linhas várias vezes. Agregue cada tabela antes do join.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Quizzes Junior](../../quizzes/junior/README.pt-BR.md) · [Próximo: Quizzes Senior](../../quizzes/senior/README.pt-BR.md)
