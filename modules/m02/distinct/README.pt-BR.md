# DISTINCT e duplicatas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Remover linhas duplicadas e explicar o significado e o custo do DISTINCT

## Pré-requisitos

[SELECT e lista de colunas](../select-columns/README.pt-BR.md).

## Conceitos

DISTINCT remove linhas duplicadas do resultado. Ele compara linhas inteiras da lista do SELECT, não uma coluna: com duas colunas, um par só é duplicado quando os dois valores se repetem. COUNT(DISTINCT coluna) conta valores diferentes.

Para remover duplicatas, o motor precisa ordenar ou usar hash no resultado, o que custa tempo e memória em dados grandes. DISTINCT é a ferramenta certa para pedir valores únicos. Quando usado para esconder duplicatas causadas por um erro na consulta, como um join errado mais adiante no guia, ele mascara o problema real.

## Exemplos

Valores distintos de uma coluna, de um par de colunas e uma contagem distinta:

```sql
SELECT DISTINCT customer_id FROM orders ORDER BY customer_id;
SELECT DISTINCT status FROM orders ORDER BY status;
SELECT DISTINCT customer_id, status FROM orders ORDER BY customer_id, status;
SELECT COUNT(DISTINCT customer_id) AS customers FROM orders;
```

## Resultados esperados

A primeira consulta devolve os clientes 1, 2, 3 e 4. A segunda devolve cancelled, pending e shipped. A terceira devolve seis pares: cliente 1 pending e shipped, cliente 2 pending e shipped, cliente 3 cancelled e cliente 4 shipped. A última devolve 4.

## Erros comuns

Esperar que DISTINCT valha só para a primeira coluna. Acrescentar DISTINCT para calar duplicatas inesperadas em vez de procurar a causa. Escrever DISTINCT entre parênteses como se fosse função de uma coluna.

## Segurança

DISTINCT apenas lê dados. Em tabelas grandes, verifique o custo antes de usá-lo em consultas frequentes.

## Atividade guiada

Liste os pares distintos de category_id e supplier_id em products e depois conte quantos fornecedores diferentes cada resultado menciona. Explique por que a lista de pares é maior que a de fornecedores.

## Resumo

DISTINCT remove linhas duplicadas considerando todas as colunas selecionadas; use-o para pedir valores únicos, não para esconder erros de consulta.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: LIMIT e OFFSET](../limit-offset/README.pt-BR.md) · [Próxima: Expressões CASE](../case-expressions/README.pt-BR.md)
