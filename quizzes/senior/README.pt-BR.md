# Quizzes Senior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Verificar conceitos de nível Senior com 32 quizzes determinísticos

## Pré-requisitos

[O dataset de prática de estoque](../../modules/m00/inventory-dataset/README.pt-BR.md)

## Instruções

Responda a cada questão antes de abrir o gabarito. Uma resposta correta vale um ponto, qualquer outra vale zero; registre sua nota como x/32. Respostas de escolha única são letras de opção, respostas de verdadeiro ou falso são verdadeiro ou falso, e respostas de texto curto precisam coincidir exatamente com um valor aceito, ou sem diferenciar maiúsculas e minúsculas quando o gabarito indicar. As consultas se referem ao dataset fictício de prática num banco descartável. A nota é uma autoavaliação, não uma certificação.

[Catálogo canônico](../../curriculum/assessment-catalog.json) · [Especificação técnica](../../docs/specs/quizzes-exercises/README.pt-BR.md)

## Questões

### QS01 · Write skew

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Escolha única.

Referências curriculares: [Níveis de isolamento e anomalias](../../modules/m07/isolation-levels/README.pt-BR.md)

Duas transações REPEATABLE READ verificam que pelo menos um armazém fica aberto e depois cada uma fecha um armazém diferente. Qual nível impede os dois commits?

- A. `READ UNCOMMITTED`
- B. `READ COMMITTED`
- C. `REPEATABLE READ`
- D. `SERIALIZABLE`

### QS02 · Falhas de serialização

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Escolha única.

Referências curriculares: [Níveis de isolamento e anomalias](../../modules/m07/isolation-levels/README.pt-BR.md) · [Bloqueios e concorrência](../../modules/m07/locking-concurrency/README.pt-BR.md)

Sob SERIALIZABLE, uma transação falha com erro de serialização. O que a aplicação deve fazer?

- A. Ignorar o erro e fazer commit
- B. Repetir a transação inteira
- C. Repetir apenas o comando que falhou
- D. Mudar para READ UNCOMMITTED

### QS03 · Processar fila com SKIP LOCKED

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Escolha única.

Referências curriculares: [Bloqueios e concorrência](../../modules/m07/locking-concurrency/README.pt-BR.md)

Vários workers do PostgreSQL pegam pedidos pendentes. O que SELECT ... FOR UPDATE SKIP LOCKED acrescenta?

- A. Os workers pulam linhas bloqueadas por outros
- B. As linhas são lidas sem nenhum bloqueio
- C. A tabela é bloqueada para escrita
- D. Deadlocks ficam impossíveis em toda consulta

### QS04 · Prevenção de deadlocks

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Escolha única.

Referências curriculares: [Bloqueios e concorrência](../../modules/m07/locking-concurrency/README.pt-BR.md)

Duas transações atualizam os produtos 1 e 2 em ordens opostas e entram em deadlock. Qual é a prevenção usual?

- A. Usar transações mais longas
- B. Desativar chaves estrangeiras
- C. Atualizar linhas numa ordem consistente de chave
- D. Usar READ UNCOMMITTED

### QS05 · Transações longas

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Verdadeiro ou falso.

Referências curriculares: [Transações e ACID](../../modules/m07/transactions/README.pt-BR.md) · [Bloqueios e concorrência](../../modules/m07/locking-concurrency/README.pt-BR.md)

Manter uma transação do PostgreSQL aberta enquanto espera a entrada do usuário é inofensivo se ela apenas leu dados.

### QS06 · Linhas estimadas versus reais

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Escolha única.

Referências curriculares: [Lendo planos de execução](../../modules/m09/execution-plans/README.pt-BR.md)

EXPLAIN ANALYZE mostra um nó estimado em 10 linhas que retornou 50.000. Qual é a primeira ação mais provável?

- A. Adicionar um índice em todas as colunas
- B. Rodar ANALYZE e comparar o plano de novo
- C. Aumentar a memória do servidor
- D. Reescrever a consulta em outra linguagem

### QS07 · Efeitos colaterais do EXPLAIN ANALYZE

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Escolha única.

Referências curriculares: [Lendo planos de execução](../../modules/m09/execution-plans/README.pt-BR.md)

O que acontece quando você roda EXPLAIN ANALYZE DELETE FROM stock_movements; no PostgreSQL?

- A. As linhas são realmente excluídas
- B. Apenas o plano é mostrado
- C. Falha porque DELETE não pode ser explicado
- D. As linhas são excluídas e depois restauradas

### QS08 · Índice de cobertura

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Escolha única.

Referências curriculares: [Índices compostos e de cobertura](../../modules/m09/composite-indexes/README.pt-BR.md) · [Predicados compatíveis com índices](../../modules/m09/index-friendly-predicates/README.pt-BR.md)

O que torna um índice de cobertura para uma consulta?

- A. É único
- B. Está na chave primária
- C. Inclui todas as colunas que a consulta lê
- D. Foi o último a ser criado

### QS09 · Curinga no início

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Escolha única.

Referências curriculares: [Predicados compatíveis com índices](../../modules/m09/index-friendly-predicates/README.pt-BR.md)

Por que um índice B-tree em name não atende WHERE name LIKE '%cable'?

- A. LIKE nunca usa índices
- B. A coluna é texto
- C. O índice é pequeno demais
- D. O índice é ordenado pelo início do valor

### QS10 · Índices por trás de restrições

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Texto curto.

Referências curriculares: [Índices B-tree](../../modules/m09/btree-indexes/README.pt-BR.md) · [Declarando chaves primárias e estrangeiras](../../modules/m06/key-constraints/README.pt-BR.md)

Além de PRIMARY KEY, qual palavra-chave de restrição faz os dois motores criarem um índice automaticamente? Informe uma palavra.

### QS11 · Índices de chave estrangeira

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Verdadeiro ou falso.

Referências curriculares: [Índices B-tree](../../modules/m09/btree-indexes/README.pt-BR.md) · [Chaves estrangeiras e relacionamentos](../../modules/m01/foreign-keys/README.pt-BR.md)

O PostgreSQL indexa automaticamente order_items.order_id por ser uma chave estrangeira.

### QS12 · Paginação por chave com empates

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Escolha única.

Referências curriculares: [Paginação por chave](../../modules/m09/keyset-pagination/README.pt-BR.md)

As páginas são ordenadas por ordered_on e depois por order_id como desempate único, porque datas podem empatar. Qual condição continua depois da linha (2026-01-12, 3)?

- A. `WHERE ordered_on > '2026-01-12'`
- B. `WHERE (ordered_on, order_id) > ('2026-01-12', 3)`
- C. `WHERE order_id > 3`
- D. `WHERE ordered_on >= '2026-01-12'`

### QS13 · Tuplas mortas

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Escolha única.

Referências curriculares: [Estatísticas e manutenção](../../modules/m09/statistics-maintenance/README.pt-BR.md)

Por que uma tabela do PostgreSQL que recebe muitos UPDATEs precisa de VACUUM?

- A. Updates deixam versões antigas das linhas
- B. Índices são excluídos no update
- C. As estatísticas são apagadas
- D. As restrições são desativadas

### QS14 · Resultados materializados

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Escolha única.

Referências curriculares: [Trade-offs da desnormalização](../../modules/m08/denormalization/README.pt-BR.md) · [Como uma consulta é executada](../../modules/m09/query-execution/README.pt-BR.md)

Uma consulta de painel sobre todos os itens de pedido é lenta, mas pode ficar alguns minutos desatualizada. O que serve melhor?

- A. Uma view comum
- B. Remover o ORDER BY
- C. Uma tabela de resumo ou materialized view atualizada periodicamente
- D. Copiar os dados para uma planilha

### QS15 · Chave natural ou substituta

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Escolha única.

Referências curriculares: [Revisando um modelo de dados](../../modules/m08/model-review/README.pt-BR.md) · [Declarando chaves primárias e estrangeiras](../../modules/m06/key-constraints/README.pt-BR.md)

Por que o dataset usa product_id como chave e mantém sku como UNIQUE?

- A. SKUs não podem ser indexados
- B. Inteiros são obrigatórios em chaves
- C. UNIQUE é mais rápido que PRIMARY KEY
- D. As referências sobrevivem a mudanças de SKU e os SKUs continuam únicos

### QS16 · Migrações reversíveis

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Escolha única.

Referências curriculares: [Fundamentos de migração de schema](../../modules/m06/schema-migrations/README.pt-BR.md) · [Migração e refatoração de schema](../../projects/schema-migration-refactoring/README.pt-BR.md)

Uma migração separa uma coluna numa nova tabela. O que a torna segura para reverter?

- A. Manter os dados antigos, verificar e testar um script de rollback
- B. Remover a coluna antiga primeiro
- C. Rodar duas vezes
- D. Desativar as restrições durante a migração

### QS17 · DDL transacional

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Verdadeiro ou falso.

Referências curriculares: [Fundamentos de migração de schema](../../modules/m06/schema-migrations/README.pt-BR.md)

No PostgreSQL, um CREATE TABLE que falhou dentro de um BEGIN pode ser desfeito junto com o resto da transação.

### QS18 · Privilégios padrão

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Escolha única.

Referências curriculares: [Roles e privilégios](../../modules/m10/roles-privileges/README.pt-BR.md)

Uma role somente leitura recebeu SELECT em todas as tabelas atuais. Uma tabela nova é criada depois. O que a role pode fazer com ela?

- A. Lê-la automaticamente
- B. Nada até uma concessão ou privilégios padrão a cobrirem
- C. Escrever nela
- D. Removê-la

### QS19 · Segurança em nível de linha

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Escolha única.

Referências curriculares: [Roles e privilégios](../../modules/m10/roles-privileges/README.pt-BR.md)

Cada sessão do portal de clientes pode ler apenas os próprios pedidos no PostgreSQL. Qual recurso impõe isso no banco?

- A. Uma restrição UNIQUE
- B. Um índice em customer_id
- C. Políticas de segurança em nível de linha
- D. Uma restrição CHECK

### QS20 · Coluna de ordenação dinâmica

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Escolha única.

Referências curriculares: [SQL injection](../../modules/m10/sql-injection/README.pt-BR.md) · [Consultas parametrizadas](../../modules/m10/parameterized-queries/README.pt-BR.md)

Usuários escolhem a coluna de ordenação de um relatório. Como o código deve montar o ORDER BY?

- A. Mapear a escolha para uma lista permitida de colunas
- B. Passar o nome da coluna como parâmetro
- C. Escapar aspas na entrada e concatenar
- D. Ordenar apenas no navegador

### QS21 · Credencial vazada

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Escolha única.

Referências curriculares: [Configurações de conexão e segredos](../../modules/m10/connection-secrets/README.pt-BR.md)

Uma senha de banco foi enviada a um repositório público e removida no commit seguinte. O que precisa acontecer?

- A. Nada, foi removida
- B. Tornar o repositório privado
- C. Adicioná-la ao .gitignore
- D. Trocar a senha e revisar os acessos

### QS22 · Cópia online no SQLite

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Texto curto.

Referências curriculares: [Backup e restauração](../../modules/m10/backup-restore/README.pt-BR.md)

Informe o comando SQLite de duas palavras que grava uma cópia consistente do banco aberto num novo arquivo, sem o nome do arquivo.

### QS23 · Retenção

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Escolha única.

Referências curriculares: [Dados sensíveis e privacidade](../../modules/m10/data-privacy/README.pt-BR.md)

Uma regra diz que e-mails de clientes devem ser removidos 30 dias depois do encerramento da conta. Qual abordagem é mais confiável?

- A. Excluir manualmente quando alguém lembrar
- B. Uma tarefa agendada e registrada, com backups sob a mesma política
- C. Esconder a coluna na aplicação
- D. Manter os dados, mas criptografar os backups

### QS24 · ROWS versus RANGE

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Escolha única.

Referências curriculares: [Fundamentos de window functions](../../modules/m05/window-basics/README.pt-BR.md) · [Totais acumulados e frames](../../modules/m05/running-totals/README.pt-BR.md)

Duas linhas têm o mesmo valor de ORDER BY. Por que o total acumulado pode diferir entre frames ROWS e RANGE?

- A. ROWS ignora o ORDER BY
- B. RANGE pula NULLs
- C. RANGE soma os pares juntos; ROWS vai linha a linha
- D. Nunca diferem

### QS25 · Ciclos numa hierarquia

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Escolha única.

Referências curriculares: [CTEs recursivas](../../modules/m05/recursive-ctes/README.pt-BR.md)

Uma CTE recursiva percorre ligações parent_id, e os dados contêm um ciclo. Como mantê-la finita?

- A. Acompanhar o caminho ou a profundidade e parar ao revisitar
- B. Adicionar ORDER BY
- C. Usar um LEFT JOIN
- D. Nada; os motores detectam ciclos

### QS26 · Conciliar duas listas

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Texto curto.

Referências curriculares: [UNION, INTERSECT e EXCEPT](../../modules/m04/set-operations/README.pt-BR.md) · [Subqueries com IN e EXISTS](../../modules/m05/in-exists-subqueries/README.pt-BR.md)

Quantos IDs de produto aparecem em stock_movements, mas em nenhum item de pedido? Informe o número.

```sql
SELECT product_id FROM stock_movements EXCEPT SELECT product_id FROM order_items;
```

### QS27 · Conciliar totais

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Escolha única.

Referências curriculares: [Armadilhas de agrupamento](../../modules/m03/grouping-pitfalls/README.pt-BR.md) · [Relatórios de vendas e estoque](../../projects/sales-stock-reports/README.pt-BR.md)

Um relatório de receita por categoria e outro por cliente dão totais gerais diferentes. Qual é a primeira verificação?

- A. Arredondar os dois totais
- B. Confiar no total maior
- C. Adicionar um índice
- D. Comparar filtros e contagens de linhas dos joins com um total base

### QS28 · Escolher o motor

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Escolha única.

Referências curriculares: [SQLite e PostgreSQL](../../modules/m00/sqlite-and-postgresql/README.pt-BR.md) · [Bloqueios e concorrência](../../modules/m07/locking-concurrency/README.pt-BR.md)

Um serviço web terá muitos escritores concorrentes em vários servidores. Qual motor serve melhor e por quê?

- A. SQLite, porque não tem servidor
- B. PostgreSQL, um servidor com bloqueio em nível de linha
- C. Qualquer um, eles se comportam igual
- D. Nenhum aguenta escritas

### QS29 · Ordenação portável de texto

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Verdadeiro ou falso.

Referências curriculares: [Ordenando com ORDER BY](../../modules/m02/order-by/README.pt-BR.md) · [UNION, INTERSECT e EXCEPT](../../modules/m04/set-operations/README.pt-BR.md)

ORDER BY name retorna texto na mesma ordem no SQLite e em qualquer banco PostgreSQL.

### QS30 · Estoque nunca abaixo de zero

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Escolha única.

Referências curriculares: [Processamento de pedidos com transações](../../projects/order-processing-transactions/README.pt-BR.md)

O processamento de pedidos nunca pode deixar o estoque abaixo de zero sob concorrência. Qual desenho garante isso de forma mais confiável?

- A. Conferir o estoque na aplicação antes de atualizar
- B. Rodar um relatório noturno
- C. Um CHECK (quantity >= 0) na tabela de estoque mais uma transação
- D. Um tipo inteiro maior

### QS31 · Evidência de uma melhoria

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Escolha única.

Referências curriculares: [Otimização de desempenho de consultas](../../projects/query-performance-tuning/README.pt-BR.md)

Que evidência deve acompanhar um índice adicionado para acelerar uma consulta?

- A. Mesmos resultados, mais planos de antes e depois com dados realistas
- B. Uma única execução rápida
- C. O nome do índice
- D. Menos colunas na tabela

### QS32 · Soma de nenhuma linha

Dificuldade: Avançada · Senioridade recomendada: Senior · Formato: Texto curto.

Referências curriculares: [NULL e lógica de três valores](../../modules/m01/null-semantics/README.pt-BR.md) · [Funções de agregação](../../modules/m03/aggregate-functions/README.pt-BR.md)

O que sum() retorna quando nenhuma linha corresponde? Informe a palavra-chave SQL.

```sql
SELECT sum(quantity) FROM order_items WHERE order_id = 99;
```

## Gabarito

**QS01 · Resposta:** D.

D: o SERIALIZABLE do PostgreSQL detecta a dependência perigosa de leitura e escrita e aborta uma das transações, que precisa ser repetida.

**QS02 · Resposta:** B.

B: falhas de serialização são esperadas nesse nível; repita a transação inteira desde o início, com um número limitado de tentativas.

**QS03 · Resposta:** A.

A: cada worker bloqueia as linhas que pega e pula as já bloqueadas, então os workers não se bloqueiam nem processam o mesmo pedido. O SQLite não tem bloqueio de linha.

**QS04 · Resposta:** C.

C: obter bloqueios numa ordem consistente, como product_id crescente, elimina o ciclo.

**QS05 · Resposta:** falso.

Falso: um snapshot antigo impede o VACUUM de remover linhas mortas, e os bloqueios obtidos continuam retidos. Mantenha transações curtas.

**QS06 · Resposta:** B.

B: uma estimativa muito errada geralmente indica estatísticas desatualizadas ou ausentes; atualize-as e compare o plano de novo antes de mudar o schema.

**QS07 · Resposta:** A.

A: ANALYZE executa o comando de verdade. Envolva-o em BEGIN e ROLLBACK ao medir escritas.

**QS08 · Resposta:** C.

C: quando o índice contém todas as colunas de que a consulta precisa, o motor pode responder pelo índice sem ler as linhas da tabela.

**QS09 · Resposta:** D.

D: um B-tree é ordenado pelo início do valor; um prefixo desconhecido força uma varredura. Índices de trigramas do PostgreSQL são uma alternativa.

**QS10 · Resposta:** `unique` (sem diferenciar maiúsculas e minúsculas).

Restrições UNIQUE são impostas com um índice. Chaves estrangeiras não ganham índice automático na coluna que referencia.

**QS11 · Resposta:** falso.

Falso: apenas o lado referenciado precisa de índice único. Indexe você mesmo a coluna que referencia quando fizer joins por ela ou excluir linhas pai.

**QS12 · Resposta:** B.

B: com toda página ordenada por (ordered_on, order_id), comparar esse mesmo par não pula nem repete linhas. Os dois motores aceitam valores de linha.

**QS13 · Resposta:** A.

A: o MVCC deixa versões antigas das linhas; o VACUUM torna esse espaço reutilizável. O autovacuum normalmente faz isso em segundo plano.

**QS14 · Resposta:** C.

C: uma tabela de resumo ou uma materialized view do PostgreSQL atualizada periodicamente troca atualidade por velocidade de forma explícita.

**QS15 · Resposta:** D.

D: uma chave substituta continua estável se o código de negócio mudar, enquanto UNIQUE ainda impõe a chave natural.

**QS16 · Resposta:** A.

A: mantenha os dados antigos até o novo caminho ser verificado, rode cada passo numa transação quando o motor permitir e teste o script de rollback.

**QS17 · Resposta:** verdadeiro.

Verdadeiro: o DDL do PostgreSQL é transacional, então uma migração pode rodar numa transação só. O DDL do SQLite também é transacional.

**QS18 · Resposta:** B.

B: concessões valem para objetos existentes. Use ALTER DEFAULT PRIVILEGES para cobrir tabelas criadas depois.

**QS19 · Resposta:** C.

C: políticas de segurança em nível de linha filtram linhas por role ou configuração de sessão, mesmo quando a consulta esquece o WHERE.

**QS20 · Resposta:** A.

A: identificadores não podem ser passados como parâmetros, então mapeie a escolha do usuário para um conjunto fixo de colunas conhecidas.

**QS21 · Resposta:** D.

D: o segredo continua no histórico e pode já ter sido copiado; troque-o e revise os logs de acesso.

**QS22 · Resposta:** `vacuum into` (sem diferenciar maiúsculas e minúsculas).

VACUUM INTO 'file.db' grava uma cópia compactada e consistente; copiar o arquivo enquanto ele é escrito pode capturar um estado inconsistente.

**QS23 · Resposta:** B.

B: uma tarefa agendada e registrada, com consulta testada e backups cobertos pela mesma política, torna a regra verificável.

**QS24 · Resposta:** C.

C: RANGE inclui todos os pares com o mesmo valor, enquanto ROWS conta linhas físicas uma a uma, numa ordem arbitrária entre empates.

**QS25 · Resposta:** A.

A: acompanhar o caminho visitado ou um limite de profundidade impede revisitar nós. UNION em vez de UNION ALL também para linhas repetidas idênticas.

**QS26 · Resposta:** `1`.

Apenas o produto 6, o estilete inativo, tem movimentações, mas nenhuma linha de pedido.

**QS27 · Resposta:** D.

D: compare o conjunto de linhas de cada relatório com o total base; um filtro, como excluir pedidos cancelados, ou um join que perde ou duplica linhas explica a maioria das diferenças.

**QS28 · Resposta:** B.

B: o PostgreSQL é um servidor de rede com bloqueio em nível de linha para escritores concorrentes; o SQLite é excelente para cargas embutidas e de um escritor.

**QS29 · Resposta:** falso.

Falso: o SQLite compara bytes por padrão, enquanto o PostgreSQL segue a collation do banco, então maiúsculas e acentos podem ordenar de forma diferente.

**QS30 · Resposta:** C.

C: um CHECK no banco rejeita qualquer escrita que o viole, independentemente da aplicação, e a transação é desfeita.

**QS31 · Resposta:** A.

A: resultados idênticos mais planos de antes e depois, medidos com dados realistas, mostram que a mudança é correta e útil.

**QS32 · Resposta:** `null` (sem diferenciar maiúsculas e minúsculas).

sum sobre zero linhas é NULL, não 0. Envolva-o em coalesce(sum(...), 0) quando um relatório precisar de zero.

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Quizzes Mid-level](../../quizzes/mid/README.pt-BR.md) · [Próximo: Exercícios SQL](../../exercises/README.pt-BR.md)
