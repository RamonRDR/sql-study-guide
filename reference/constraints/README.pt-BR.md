# Restrições

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Comparar intenção, sintaxe, efeito e suporte por dialeto de 6 operações lógicas

## Escopo

Uma entrada por operação lógica, com uma forma em SQL padrão e variantes para SQLite e PostgreSQL. Os exemplos rodam no dataset fictício de prática; sintaxe parecida nunca é tomada como prova de comportamento equivalente, e cada diferença é indicada numa nota.

Status:

- `standard`: Forma definida pelo padrão SQL, mostrada como base conceitual; não executada.
- `extension`: Nenhuma forma padrão é afirmada; cada motor usa a sua própria sintaxe.
- `verified`: Exemplo executado por scripts/m12_smoke.py numa cópia nova do dataset de prática, com o resultado mostrado.
- `documentary`: Sintaxe mostrada, mas não executada pelas verificações da referência; a linha de evidência indica a aula cujas verificações a cobrem, ou nenhuma.
- `unsupported`: O motor não tem equivalente direto; veja a nota.

Aulas relacionadas: [Chaves primárias](../../modules/m01/primary-keys/README.pt-BR.md) · [Declarando chaves primárias e estrangeiras](../../modules/m06/key-constraints/README.pt-BR.md) · [Chaves estrangeiras e relacionamentos](../../modules/m01/foreign-keys/README.pt-BR.md) · [Restrições UNIQUE e CHECK](../../modules/m06/unique-and-check/README.pt-BR.md) · [NOT NULL e DEFAULT](../../modules/m06/not-null-default/README.pt-BR.md)

[Catálogo canônico](../../curriculum/reference-catalog.json) · [Especificação técnica](../../docs/specs/sql-reference/README.pt-BR.md)

## Operações

### Chave primária · `m12.constraints.primary-key`

Identificar cada linha de forma única; uma chave duplicada é rejeitada.

Efeito: Altera linhas; pratique numa cópia descartável do dataset. · Aulas relacionadas: [Chaves primárias](../../modules/m01/primary-keys/README.pt-BR.md) · [Declarando chaves primárias e estrangeiras](../../modules/m06/key-constraints/README.pt-BR.md)

**SQL padrão** · `standard`: `id INTEGER PRIMARY KEY`

**SQLite** · `verified`

```sql
INSERT INTO categories (category_id, name) VALUES (1, 'Duplicate');
```

Erro esperado contendo: `UNIQUE constraint failed: categories.category_id`

**PostgreSQL** · `verified`

```sql
INSERT INTO categories (category_id, name) VALUES (1, 'Duplicate');
```

Erro esperado contendo: `duplicate key value violates unique constraint`

Nota: No SQLite, uma coluna de chave primária que não seja INTEGER PRIMARY KEY aceita NULL, a menos que também seja declarada NOT NULL.

### Chave estrangeira · `m12.constraints.foreign-key`

Exigir que a linha referenciada exista; uma referência órfã é rejeitada.

Efeito: Altera linhas; pratique numa cópia descartável do dataset. · Aulas relacionadas: [Chaves estrangeiras e relacionamentos](../../modules/m01/foreign-keys/README.pt-BR.md) · [Declarando chaves primárias e estrangeiras](../../modules/m06/key-constraints/README.pt-BR.md)

**SQL padrão** · `standard`: `category_id INTEGER REFERENCES categories (category_id)`

**SQLite** · `verified`

```sql
INSERT INTO products (product_id, sku, name, category_id, supplier_id, unit_price_cents) VALUES (99, 'BAD-001', 'Orphan', 99, 1, 100);
```

Erro esperado contendo: `FOREIGN KEY constraint failed`

**PostgreSQL** · `verified`

```sql
INSERT INTO products (product_id, sku, name, category_id, supplier_id, unit_price_cents) VALUES (99, 'BAD-001', 'Orphan', 99, 1, 100);
```

Erro esperado contendo: `violates foreign key constraint`

Nota: O SQLite só aplica chaves estrangeiras depois de PRAGMA foreign_keys = ON em cada conexão; as verificações aqui ativam essa opção.

### Restrição UNIQUE · `m12.constraints.unique`

Rejeitar uma segunda linha com o mesmo valor numa coluna única.

Efeito: Altera linhas; pratique numa cópia descartável do dataset. · Aulas relacionadas: [Restrições UNIQUE e CHECK](../../modules/m06/unique-and-check/README.pt-BR.md)

**SQL padrão** · `standard`: `email VARCHAR(200) NOT NULL UNIQUE`

**SQLite** · `verified`

```sql
INSERT INTO customers (customer_id, name, email) VALUES (9, 'Copy', 'ana@example.com');
```

Erro esperado contendo: `UNIQUE constraint failed: customers.email`

**PostgreSQL** · `verified`

```sql
INSERT INTO customers (customer_id, name, email) VALUES (9, 'Copy', 'ana@example.com');
```

Erro esperado contendo: `duplicate key value violates unique constraint`

### Restrição CHECK · `m12.constraints.check`

Rejeitar uma linha para a qual uma condição é falsa.

Efeito: Altera linhas; pratique numa cópia descartável do dataset. · Aulas relacionadas: [Restrições UNIQUE e CHECK](../../modules/m06/unique-and-check/README.pt-BR.md)

**SQL padrão** · `standard`: `price INTEGER CHECK (price >= 0)`

**SQLite** · `verified`

```sql
UPDATE products SET unit_price_cents = -1 WHERE product_id = 1;
```

Erro esperado contendo: `CHECK constraint failed`

**PostgreSQL** · `verified`

```sql
UPDATE products SET unit_price_cents = -1 WHERE product_id = 1;
```

Erro esperado contendo: `violates check constraint`

Nota: Um CHECK cuja condição resulta em NULL passa nos dois motores.

### NOT NULL · `m12.constraints.not-null`

Rejeitar um valor ausente numa coluna obrigatória.

Efeito: Altera linhas; pratique numa cópia descartável do dataset. · Aulas relacionadas: [NOT NULL e DEFAULT](../../modules/m06/not-null-default/README.pt-BR.md)

**SQL padrão** · `standard`: `name VARCHAR(100) NOT NULL`

**SQLite** · `verified`

```sql
INSERT INTO categories (category_id, name) VALUES (9, NULL);
```

Erro esperado contendo: `NOT NULL constraint failed: categories.name`

**PostgreSQL** · `verified`

```sql
INSERT INTO categories (category_id, name) VALUES (9, NULL);
```

Erro esperado contendo: `violates not-null constraint`

### Valor padrão · `m12.constraints.default-value`

Preencher uma coluna omitida com o seu valor padrão declarado.

Efeito: Altera linhas; pratique numa cópia descartável do dataset. · Aulas relacionadas: [NOT NULL e DEFAULT](../../modules/m06/not-null-default/README.pt-BR.md)

**SQL padrão** · `standard`: `active INTEGER DEFAULT 1 NOT NULL`

**SQLite · PostgreSQL** · `verified`

```sql
INSERT INTO products (product_id, sku, name, category_id, supplier_id, unit_price_cents) VALUES (13, 'STO-004', 'Bin lid', 4, 1, 390);
SELECT active FROM products WHERE product_id = 13;
```

Resultado:

```text
1
```

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Definição de dados](../data-definition/README.pt-BR.md) · [Próximo: Modificação e transações](../modification-transactions/README.pt-BR.md)
