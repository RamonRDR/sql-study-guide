# Funções de data e hora

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Filtrar e formatar datas e horas, comparando SQLite e PostgreSQL

## Pré-requisitos

[Filtrando com WHERE](../where-filters/README.pt-BR.md) e [Tipos de dados essenciais](../../m01/data-types/README.pt-BR.md).

## Conceitos

Filtrar datas funciona igual nos dois motores quando elas estão guardadas em formato ISO: compare com literais ISO. Um intervalo semiaberto, com início incluído e fim excluído, evita lacunas e sobreposições entre períodos consecutivos.

Aritmética e formatação de datas mudam. O SQLite trabalha com texto ISO por meio de date, datetime, strftime e julianday. O PostgreSQL tem tipos de data e timestamp de verdade: somar um inteiro a uma data soma dias, subtrair duas datas devolve dias, e to_char formata valores. CURRENT_DATE existe nos dois, mas o resultado muda todo dia, então os exercícios o evitam.

## Exemplos

Um intervalo semiaberto que funciona nos dois motores:

```sql
SELECT order_id FROM orders WHERE ordered_on >= '2026-01-10' AND ordered_on < '2026-01-20' ORDER BY order_id;
```

Somente SQLite:

```sql
SELECT date('2026-01-28', '+7 days') AS due_on;
SELECT order_id, strftime('%Y-%m', ordered_on) AS order_month FROM orders WHERE order_id = 1;
SELECT julianday('2026-01-28') - julianday('2026-01-05') AS days;
```

Somente PostgreSQL:

```sql
SELECT DATE '2026-01-28' + 7 AS due_on;
SELECT order_id, to_char(ordered_on, 'YYYY-MM') AS order_month FROM orders WHERE order_id = 1;
SELECT DATE '2026-01-28' - DATE '2026-01-05' AS days;
```

## Resultados esperados

O intervalo devolve os pedidos 3 e 4. Os dois motores calculam o vencimento 2026-02-04 e o mês 2026-01 para o pedido 1. A diferença em dias é 23.0 no SQLite, um número real, e 23 no PostgreSQL, um inteiro.

## Erros comuns

Usar BETWEEN com timestamps e perder eventos do fim do último dia. Guardar datas em formato local que não ordena. Misturar funções específicas de um motor em código que precisa rodar nos dois.

## Segurança

Estas consultas apenas leem dados. Evite CURRENT_DATE em testes e exercícios, porque os resultados mudam com o tempo.

## Atividade guiada

Liste os pedidos feitos na segunda metade de janeiro de 2026 com um intervalo semiaberto. Depois calcule, no seu motor, a data 30 dias depois de cada pedido.

## Resumo

Filtre com literais ISO e intervalos semiabertos nos dois motores; aritmética e formatação de datas usam funções específicas de cada motor.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Funções de texto](../text-functions/README.pt-BR.md)
