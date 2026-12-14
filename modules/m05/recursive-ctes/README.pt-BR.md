# CTEs recursivas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Percorrer hierarquias como árvores de categorias com CTEs recursivas

## Pré-requisitos

[Common table expressions](../common-table-expressions/README.pt-BR.md) e [Self joins](../../m04/self-join/README.pt-BR.md).

## Conceitos

Uma CTE recursiva, declarada com WITH RECURSIVE, tem duas partes unidas por UNION ALL. O membro âncora produz as linhas iniciais; o membro recursivo se refere à própria CTE e produz as próximas linhas a partir das anteriores. O motor repete o membro recursivo até que ele não acrescente linhas novas.

Isso percorre hierarquias de qualquer profundidade, o que self joins só fazem um nível de cada vez. O membro recursivo precisa de uma condição que o faça parar, como um valor máximo ou o fim da hierarquia; caso contrário a consulta roda para sempre. Levar uma coluna de profundidade ou de caminho documenta como cada linha foi alcançada. Esta aula reutiliza a tabela temporária locations da aula de self joins.

## Exemplos

Uma sequência de números; depois crie a tabela temporária:

```sql
WITH RECURSIVE numbers (n) AS (SELECT 1 UNION ALL SELECT n + 1 FROM numbers WHERE n < 5) SELECT n FROM numbers;
```

```sql
DROP TABLE IF EXISTS locations;
CREATE TEMP TABLE locations (location_id INTEGER PRIMARY KEY, name TEXT NOT NULL, parent_id INTEGER REFERENCES locations (location_id));
INSERT INTO locations (location_id, name, parent_id) VALUES (1, 'Main site', NULL), (2, 'North Hub', 1), (3, 'South Hub', 1), (4, 'Aisle N1', 2), (5, 'Aisle N2', 2), (6, 'Aisle S1', 3);
```

A hierarquia inteira com profundidades e o caminho de um corredor até a raiz:

```sql
WITH RECURSIVE tree (location_id, name, depth) AS (SELECT location_id, name, 0 FROM locations WHERE parent_id IS NULL UNION ALL SELECT l.location_id, l.name, t.depth + 1 FROM locations AS l JOIN tree AS t ON l.parent_id = t.location_id) SELECT name, depth FROM tree ORDER BY depth, name;
WITH RECURSIVE path (location_id, parent_id, trail) AS (SELECT location_id, parent_id, name FROM locations WHERE location_id = 5 UNION ALL SELECT l.location_id, l.parent_id, l.name || ' > ' || p.trail FROM locations AS l JOIN path AS p ON l.location_id = p.parent_id) SELECT trail FROM path WHERE parent_id IS NULL;
```

## Resultados esperados

A sequência devolve de 1 a 5. A árvore devolve Main site na profundidade 0, North Hub e South Hub na profundidade 1, e Aisle N1, Aisle N2 e Aisle S1 na profundidade 2. A consulta de caminho devolve Main site > North Hub > Aisle N2.

## Erros comuns

Omitir a condição de parada e criar um laço infinito. Usar UNION em vez de UNION ALL sem saber que isso muda como as duplicatas param a recursão. Fazer o join na direção errada e descer em vez de subir.

## Segurança

Uma CTE recursiva sem condição de parada pode consumir memória e tempo até que o motor ou um timeout a interrompa. Em dados com ciclos, leve um caminho visitado e pare quando uma linha se repetir.

## Atividade guiada

Liste todos os locais abaixo de North Hub com sua profundidade relativa a North Hub. Depois gere as datas de 2026-01-01 a 2026-01-07 com uma CTE recursiva, uma vez com a função date do SQLite e outra com aritmética de datas do PostgreSQL.

## Resumo

WITH RECURSIVE combina um membro âncora e um recursivo com UNION ALL para percorrer hierarquias de qualquer profundidade; inclua sempre uma condição de parada.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Common table expressions](../common-table-expressions/README.pt-BR.md) · [Próxima: Fundamentos de window functions](../window-basics/README.pt-BR.md)
