# Funções de texto e data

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

Aulas relacionadas: [Funções de texto](../../modules/m02/text-functions/README.pt-BR.md) · [Funções de data e hora](../../modules/m02/date-time-functions/README.pt-BR.md)

[Catálogo canônico](../../curriculum/reference-catalog.json) · [Especificação técnica](../../docs/specs/sql-reference/README.pt-BR.md)

## Operações

### Concatenar texto · `m12.text-date-functions.concatenate-text`

Juntar valores de texto com o operador ||.

Efeito: Apenas lê dados. · Aulas relacionadas: [Funções de texto](../../modules/m02/text-functions/README.pt-BR.md)

**SQL padrão** · `standard`: `column_a || ' - ' || column_b`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT sku || ' - ' || name FROM products WHERE product_id = 1;
```

Resultado:

```text
CAB-001 - USB-C cable 1 m
```

Nota: Com ||, um operando NULL torna todo o resultado NULL nos dois motores.

### Mudar maiúsculas e minúsculas · `m12.text-date-functions.change-case`

Converter texto com upper e lower.

Efeito: Apenas lê dados. · Aulas relacionadas: [Funções de texto](../../modules/m02/text-functions/README.pt-BR.md)

**SQL padrão** · `standard`: `UPPER(column_a), LOWER(column_b)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT upper(code), lower(name) FROM warehouses WHERE warehouse_id = 1;
```

Resultado:

```text
WH-N | north hub
```

Nota: Por padrão, upper e lower do SQLite mudam apenas letras ASCII; o PostgreSQL segue a collation do banco.

### Tamanho do texto · `m12.text-date-functions.text-length`

Contar os caracteres de um valor de texto.

Efeito: Apenas lê dados. · Aulas relacionadas: [Funções de texto](../../modules/m02/text-functions/README.pt-BR.md)

**SQL padrão** · `standard`: `CHAR_LENGTH(column_a)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT length(name) FROM categories WHERE category_id = 3;
```

Resultado:

```text
15
```

Nota: Os dois motores aceitam length; o PostgreSQL também aceita o char_length padrão, que o SQLite não oferece.

### Extrair uma substring · `m12.text-date-functions.extract-substring`

Pegar parte de um valor de texto por posição inicial e tamanho, contando a partir de 1.

Efeito: Apenas lê dados. · Aulas relacionadas: [Funções de texto](../../modules/m02/text-functions/README.pt-BR.md)

**SQL padrão** · `standard`: `SUBSTRING(column_a FROM 1 FOR 3)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT substr(sku, 1, 3) FROM products WHERE product_id = 4;
```

Resultado:

```text
TOL
```

Nota: substr funciona nos dois motores; o PostgreSQL também aceita a forma padrão SUBSTRING ... FROM ... FOR.

### Remover espaços nas pontas · `m12.text-date-functions.trim-spaces`

Remover espaços no início e no fim com trim.

Efeito: Apenas lê dados. · Aulas relacionadas: [Funções de texto](../../modules/m02/text-functions/README.pt-BR.md)

**SQL padrão** · `standard`: `TRIM(column_a)`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT '[' || trim('  North  ') || ']';
```

Resultado:

```text
[North]
```

### Substituir texto · `m12.text-date-functions.replace-text`

Substituir todas as ocorrências de uma substring.

Efeito: Apenas lê dados. · Aulas relacionadas: [Funções de texto](../../modules/m02/text-functions/README.pt-BR.md)

**SQL padrão** · `extension`. Nenhuma forma padrão é afirmada; cada motor usa a sua própria sintaxe.

**SQLite · PostgreSQL** · `verified`

```sql
SELECT replace(sku, '-', '') FROM products WHERE product_id = 1;
```

Resultado:

```text
CAB001
```

Nota: replace tem os mesmos argumentos nos dois motores; nenhuma forma padrão é afirmada.

### Data atual · `m12.text-date-functions.current-date`

Ler a data de hoje do relógio do servidor; o resultado muda todo dia, então os testes conferem só o formato.

Efeito: Apenas lê dados. · Aulas relacionadas: [Funções de data e hora](../../modules/m02/date-time-functions/README.pt-BR.md)

**SQL padrão** · `standard`: `CURRENT_DATE`

**SQLite · PostgreSQL** · `verified`

```sql
SELECT length(CAST(CURRENT_DATE AS TEXT));
```

Resultado:

```text
10
```

Nota: O SQLite retorna CURRENT_DATE em UTC como texto AAAA-MM-DD; o PostgreSQL retorna uma data no fuso horário da sessão.

### Extrair parte de uma data · `m12.text-date-functions.extract-date-part`

Ler o ano, o mês ou o dia de uma data.

Efeito: Apenas lê dados. · Aulas relacionadas: [Funções de data e hora](../../modules/m02/date-time-functions/README.pt-BR.md)

**SQL padrão** · `standard`: `EXTRACT(MONTH FROM column_a)`

**SQLite** · `verified`

```sql
SELECT strftime('%m', ordered_on) FROM orders WHERE order_id = 1;
```

Resultado:

```text
01
```

**PostgreSQL** · `verified`

```sql
SELECT EXTRACT(MONTH FROM ordered_on) FROM orders WHERE order_id = 1;
```

Resultado:

```text
1
```

Nota: O SQLite não tem EXTRACT; strftime retorna texto com zero à esquerda. O EXTRACT do PostgreSQL retorna um número.

### Somar dias a uma data · `m12.text-date-functions.add-days`

Calcular uma data alguns dias depois.

Efeito: Apenas lê dados. · Aulas relacionadas: [Funções de data e hora](../../modules/m02/date-time-functions/README.pt-BR.md)

**SQL padrão** · `standard`: `column_a + INTERVAL '7' DAY`

**SQLite** · `verified`

```sql
SELECT date(ordered_on, '+7 days') FROM orders WHERE order_id = 6;
```

Resultado:

```text
2026-02-04
```

**PostgreSQL** · `verified`

```sql
SELECT ordered_on + 7 FROM orders WHERE order_id = 6;
```

Resultado:

```text
2026-02-04
```

Nota: O SQLite usa modificadores de data como '+7 days'; o PostgreSQL soma um inteiro a uma data ou um intervalo a um timestamp.

### Formatar uma data · `m12.text-date-functions.format-date`

Exibir uma data como texto num formato escolhido.

Efeito: Apenas lê dados. · Aulas relacionadas: [Funções de data e hora](../../modules/m02/date-time-functions/README.pt-BR.md)

**SQL padrão** · `extension`. Nenhuma forma padrão é afirmada; cada motor usa a sua própria sintaxe.

**SQLite** · `verified`

```sql
SELECT strftime('%d/%m/%Y', ordered_on) FROM orders WHERE order_id = 1;
```

Resultado:

```text
05/01/2026
```

**PostgreSQL** · `verified`

```sql
SELECT to_char(ordered_on, 'DD/MM/YYYY') FROM orders WHERE order_id = 1;
```

Resultado:

```text
05/01/2026
```

Nota: Os códigos de formato diferem: o strftime do SQLite usa %d, %m e %Y; o to_char do PostgreSQL usa DD, MM e YYYY.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Filtros e operadores](../filtering-operators/README.pt-BR.md) · [Próximo: Agregação](../aggregation/README.pt-BR.md)
