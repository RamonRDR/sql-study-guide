# IN, BETWEEN e LIKE

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Filtrar com IN, BETWEEN, LIKE e comparação sem distinção de maiúsculas por dialeto

## Pré-requisitos

[Filtrando com WHERE](../where-filters/README.pt-BR.md).

## Conceitos

IN testa se um valor pertence a uma lista e substitui uma sequência de igualdades com OR. BETWEEN testa um intervalo inclusivo: os dois limites fazem parte do resultado. LIKE compara padrões de texto: o sinal de porcentagem representa qualquer sequência de caracteres e o sublinhado exatamente um caractere.

A diferenciação de maiúsculas muda por dialeto. No SQLite, LIKE ignora maiúsculas em letras ASCII por padrão; no PostgreSQL, LIKE diferencia maiúsculas e ILIKE as ignora. Para uma comparação portável sem diferenciar maiúsculas em texto ASCII, aplique lower à coluna e compare com um padrão em minúsculas. No SQLite padrão, lower e LIKE só convertem letras ASCII, então lower('ÁRVORE') LIKE 'árvore' é falso; comparação com Unicode depende do motor: o SQLite precisa de uma extensão como a ICU, enquanto lower e ILIKE do PostgreSQL seguem a codificação e o locale do banco.

## Exemplos

Pertinência, um intervalo de datas inclusivo e três formas de buscar um prefixo:

```sql
SELECT sku FROM products WHERE category_id IN (1, 4) AND unit_price_cents < 1000 ORDER BY sku;
SELECT order_id FROM orders WHERE ordered_on BETWEEN '2026-01-07' AND '2026-01-15' ORDER BY order_id;
SELECT sku FROM products WHERE name LIKE 'USB%' ORDER BY sku;
SELECT sku FROM products WHERE name LIKE 'usb%' ORDER BY sku;
SELECT sku FROM products WHERE lower(name) LIKE 'usb%' ORDER BY sku;
```

Somente PostgreSQL:

```sql
SELECT sku FROM products WHERE name ILIKE 'usb%' ORDER BY sku;
```

## Resultados esperados

IN devolve STO-002 e STO-003. BETWEEN devolve os pedidos 2, 3 e 4, incluindo as duas datas-limite. LIKE 'USB%' devolve CAB-001 e CAB-002 nos dois motores. LIKE 'usb%' devolve os mesmos dois no SQLite, mas nenhuma linha no PostgreSQL. A versão com lower e o ILIKE devolvem CAB-001 e CAB-002.

## Erros comuns

Esquecer que BETWEEN inclui os dois limites. Supor que LIKE funciona igual em todos os motores. Usar porcentagem no início do padrão em tabelas grandes sem saber que isso impede o uso comum de índices, assunto do módulo de desempenho.

## Segurança

Estas consultas apenas leem dados. Padrões vindos de usuários devem ser passados como parâmetros, nunca concatenados ao SQL; o módulo de segurança trata disso.

## Atividade guiada

Encontre produtos cujo sku tem exatamente três letras, um hífen e os dígitos 00 seguidos de um único dígito qualquer, usando o curinga sublinhado. Depois encontre pedidos dos clientes 1 ou 2 feitos entre 2026-01-01 e 2026-01-10.

## Resumo

IN testa listas, BETWEEN intervalos inclusivos e LIKE padrões; a comparação sem diferenciar maiúsculas muda por dialeto, e lower a torna portável apenas para texto ASCII.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Filtrando valores NULL](../null-filters/README.pt-BR.md) · [Próxima: Ordenando com ORDER BY](../order-by/README.pt-BR.md)
