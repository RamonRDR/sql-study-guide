# RIGHT e FULL OUTER JOIN

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Usar RIGHT e FULL joins e verificar o suporte do dialeto por versão

## Pré-requisitos

[LEFT JOIN e correspondências ausentes](../left-join/README.pt-BR.md).

## Conceitos

RIGHT JOIN mantém todas as linhas da tabela da direita; é um LEFT JOIN com as tabelas trocadas, e a maioria das equipes escreve LEFT JOIN por consistência. FULL OUTER JOIN mantém as linhas sem correspondência dos dois lados, preenchendo o lado ausente com NULL. Ele serve para conciliações, como comparar a contagem da prateleira com a contagem do sistema, em que um item pode faltar em qualquer uma das listas.

O PostgreSQL suporta os dois há muito tempo. O SQLite adicionou RIGHT e FULL OUTER JOIN na versão 3.39.0; versões anteriores, que este guia ainda aceita a partir da 3.35, falham com RIGHT and FULL OUTER JOINs are not currently supported. Confira a versão com SELECT sqlite_version() antes de depender deles, ou reescreva um RIGHT JOIN como LEFT JOIN. Esta aula cria duas pequenas tabelas temporárias para a conciliação.

## Exemplos

Um RIGHT JOIN equivalente ao LEFT JOIN anterior; depois crie as duas contagens:

```sql
SELECT c.customer_id, c.name, o.order_id FROM orders AS o RIGHT JOIN customers AS c ON c.customer_id = o.customer_id ORDER BY c.customer_id, o.order_id;
```

```sql
DROP TABLE IF EXISTS shelf_count;
DROP TABLE IF EXISTS system_count;
CREATE TEMP TABLE shelf_count (sku TEXT PRIMARY KEY, counted INTEGER NOT NULL);
CREATE TEMP TABLE system_count (sku TEXT PRIMARY KEY, expected INTEGER NOT NULL);
INSERT INTO shelf_count (sku, counted) VALUES ('CAB-001', 48), ('CAB-002', 30), ('OFF-009', 5);
INSERT INTO system_count (sku, expected) VALUES ('CAB-001', 48), ('CAB-002', 29), ('TOL-001', 14);
```

Concilie as duas listas e depois mantenha só as diferenças:

```sql
SELECT COALESCE(s.sku, y.sku) AS item, s.counted, y.expected FROM shelf_count AS s FULL OUTER JOIN system_count AS y ON y.sku = s.sku ORDER BY item;
SELECT COALESCE(s.sku, y.sku) AS item, s.counted, y.expected FROM shelf_count AS s FULL OUTER JOIN system_count AS y ON y.sku = s.sku WHERE s.sku IS NULL OR y.sku IS NULL OR s.counted <> y.expected ORDER BY item;
```

## Resultados esperados

O RIGHT JOIN devolve as mesmas sete linhas do LEFT JOIN de clientes e pedidos, incluindo Elena Mock com order_id NULL. O FULL OUTER JOIN devolve CAB-001 com 48 e 48, CAB-002 com 30 e 29, OFF-009 com 5 e NULL, e TOL-001 com NULL e 14. A consulta de diferenças devolve as três últimas. No SQLite anterior à 3.39.0, essas consultas falham com o erro acima.

## Erros comuns

Misturar LEFT e RIGHT JOIN na mesma consulta e perder de vista qual lado é preservado. Ordenar ou agrupar um FULL OUTER JOIN por uma coluna de um só lado, que é NULL nas linhas sem correspondência do outro lado; use COALESCE na chave. Supor que todo build do SQLite suporta esses joins.

## Segurança

Joins apenas leem dados. As tabelas temporárias desaparecem quando a conexão fecha; os comandos DROP permitem executar a preparação de novo.

## Atividade guiada

Reescreva o exemplo de RIGHT JOIN como um LEFT JOIN que devolva as mesmas linhas. Depois adicione em shelf_count uma linha para TOL-001 com 14 e preveja como a consulta de diferenças muda antes de executá-la.

## Resumo

RIGHT JOIN espelha o LEFT JOIN e FULL OUTER JOIN mantém linhas sem correspondência dos dois lados; o SQLite precisa da 3.39.0 ou mais nova para os dois.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: LEFT JOIN e correspondências ausentes](../left-join/README.pt-BR.md) · [Próxima: Self joins](../self-join/README.pt-BR.md)
