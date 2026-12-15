# Scripts com psql

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Executar scripts SQL com variáveis do psql e ON_ERROR_STOP

## Pré-requisitos

[Transações e ACID](../../m07/transactions/README.pt-BR.md) · [Configuração opcional do PostgreSQL](../../m00/installing-postgresql/README.pt-BR.md).

## Conceitos

O psql executa SQL a partir de arquivos, além do modo interativo: a opção -f lê um script, e -X ignora o seu arquivo pessoal de inicialização, para que o script se comporte igual para todos. Dentro de um script, linhas que começam com uma barra invertida são meta-comandos do psql, interpretados pelo próprio psql e nunca enviados ao servidor.

O meta-comando set define uma variável, e a opção -v define uma pela linha de comando. Uma referência como :category_id é substituída pelo valor como texto puro, enquanto :'email' é substituída pelo valor como um literal SQL corretamente entre aspas, de modo que a entrada não consegue escapar das aspas. O meta-comando gset, colocado depois de uma consulta no lugar do ponto e vírgula, guarda as colunas da única linha do resultado em variáveis com os nomes das colunas, e echo imprime texto.

Por padrão, o psql informa o erro e continua com o próximo comando. Ligar ON_ERROR_STOP faz com que ele pare no primeiro erro e saia com status 3, o que permite que scripts de shell e agendadores detectem a falha. Combinado com --single-transaction, um script aplica todas as suas alterações ou nenhuma. O meta-comando copy executa COPY pelo cliente, lendo ou gravando arquivos no seu computador em vez de no servidor.

## Exemplos

Um script, office-products.sql, com uma variável, e um comando que o executa sem alinhamento nem cabeçalhos:

```sql
\set ON_ERROR_STOP on
\set category_id 3
SELECT sku, unit_price_cents FROM products WHERE category_id = :category_id ORDER BY sku;
```

```sh
psql -X -A -t -d sql_guide_practice -f office-products.sql
```

```text
OFF-001|450
OFF-002|790
OFF-003|2490
```

Um script, customer-lookup.sql, que recebe o email pela linha de comando como literal entre aspas:

```sql
\set ON_ERROR_STOP on
SELECT customer_id, name FROM customers WHERE email = :'email';
```

```sh
psql -X -A -t -d sql_guide_practice -v email=ana@example.com -f customer-lookup.sql
psql -X -A -t -d sql_guide_practice -v "email=' OR '1' = '1" -f customer-lookup.sql
```

Guardar o resultado de uma consulta numa variável e imprimi-lo:

```sql
SELECT COUNT(*) AS active_products FROM products WHERE active = 1 \gset
\echo active products: :active_products
```

```text
active products: 11
```

O mesmo script com erro, com ON_ERROR_STOP ligado e desligado:

```sql
\set ON_ERROR_STOP on
SELECT 'first';
SELECT 1 / 0;
SELECT 'still running';
```

```sql
\set ON_ERROR_STOP off
SELECT 'first';
SELECT 1 / 0;
SELECT 'still running';
```

Exportar uma consulta para um arquivo CSV na pasta atual:

```sql
\copy (SELECT sku, unit_price_cents FROM products WHERE category_id = 3 ORDER BY sku) TO 'office-prices.csv' WITH (FORMAT csv, HEADER)
```

```text
sku,unit_price_cents
OFF-001,450
OFF-002,790
OFF-003,2490
```

Aplicar um script de alterações por completo ou não aplicar nada:

```sh
psql -X -v ON_ERROR_STOP=1 --single-transaction -d sql_guide_practice -f changes.sql
```

## Resultados esperados

O primeiro script imprime os três produtos de escritório. A busca imprime 1|Ana Example para o email real e nada para o payload, porque :'email' coloca a entrada inteira entre aspas como um único literal. O script com gset imprime active products: 11. Com ON_ERROR_STOP ligado, o psql imprime first, informa division by zero e sai com status 3 sem executar o último comando; com ele desligado, o psql também imprime still running e sai com status 0. A exportação cria office-prices.csv com uma linha de cabeçalho e três linhas de dados.

## Erros comuns

Usar :email em vez de :'email' para texto, o que cola o valor sem aspas. Esquecer ON_ERROR_STOP em scripts que alteram dados. Usar gset com uma consulta que retorna várias linhas, o que é um erro. Esperar que COPY grave no computador do cliente, que é justamente o papel do meta-comando copy.

## Segurança

Execute scripts de alteração com --single-transaction e ON_ERROR_STOP ligado, apenas no seu banco de prática. A exportação grava um arquivo na pasta atual; apague-o quando terminar.

## Atividade guiada

Escreva um script que receba um SKU com -v, guarde o preço com gset, imprima-o com echo e pare com status diferente de zero se o SKU não existir. Dica: gset informa um erro quando a consulta não retorna linha, então ON_ERROR_STOP encerra o script.

## Resumo

Scripts do psql combinam SQL com variáveis, aspas seguras em literais, parada no erro e arquivos no cliente, o que os torna blocos confiáveis para automação.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Módulo sqlite3 do Python (opcional)](../python-sqlite3/README.pt-BR.md) · [Próxima: Roles e privilégios](../roles-privileges/README.pt-BR.md)
