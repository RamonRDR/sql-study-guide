# Perguntas de entrevista técnica

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Preparar respostas para 60 perguntas técnicas com rubricas humanas

## Pré-requisitos

[O dataset de prática de estoque](../../modules/m00/inventory-dataset/README.pt-BR.md)

## Instruções e rubrica humana

Responda a cada pergunta em voz alta ou por escrito antes de ler a resposta modelo, que é uma boa resposta, não a única: aceite raciocínios tecnicamente equivalentes. As perguntas se referem ao dataset fictício de prática; qualquer SQL que você testar roda num banco descartável.

Avaliação apenas humana. Pontue quatro dimensões: C correção técnica, J justificativa e trade-offs, V verificação e evidências, S segurança e comunicação. Para cada uma, dê 0 (ausente ou errado), 1 (parcialmente correto) ou 2 (completo e fundamentado), usando a âncora da pergunta. Total de 0 a 8 por pergunta: 7–8 satisfatório, 5–6 revisar, 0–4 insuficiente. Uma recomendação insegura, como rodar escritas não testadas em dados de produção ou expor um segredo, torna a resposta insuficiente qualquer que seja a nota. Máximo de 192 pontos Junior, 192 Mid-level e 96 Senior. Os aprofundamentos exploram a profundidade e não somam pontos. É autoavaliação ou treino de entrevista, não um corretor automático, uma certificação nem uma promessa de contratação.

[Catálogo canônico](../../curriculum/interview-catalog.json) · [Especificação técnica](../../docs/specs/technical-interviews/README.pt-BR.md)

## Junior

### TJ01 · Explicar o que um banco relacional acrescenta em relação a uma planilha

Dificuldade: Fundamental · Senioridade recomendada: Junior.

Referências curriculares: [Bancos de dados e SGBDs](../../modules/m00/what-is-a-database/README.pt-BR.md) · [Visão geral dos bancos relacionais](../../modules/m00/relational-overview/README.pt-BR.md)

**Pergunta:** Uma pequena loja guarda produtos e pedidos numa planilha compartilhada. Explique o que mudaria ao migrar para um banco relacional como o SQLite e o que isso não resolveria sozinho.

**Resposta modelo:** Um banco relacional guarda dados em tabelas tipadas com chaves e restrições que o SGBD impõe em toda escrita, então duplicatas, valores ausentes e referências quebradas são rejeitados em vez de gravados em silêncio. Consultas SQL combinam tabelas de forma declarativa, e transações mantêm mudanças relacionadas como tudo ou nada. Ele não corrige um modelo ruim, dados de origem ruins nem a falta de backups: o schema ainda precisa ser desenhado, os dados limpos e as cópias testadas.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Cita tabelas, chaves, restrições impostas pelo SGBD, consultas declarativas e transações
- J: Separa o que o motor garante do que ainda depende de desenho e processo
- V: Propõe conferir os dados migrados, por exemplo comparando contagens de linhas e linhas rejeitadas
- S: Menciona praticar numa cópia e manter backups antes de migrar

**Erros comuns**

- Afirmar que um banco torna os dados corretos automaticamente

**Aprofundamento:** Qual regra da planilha você transformaria primeiro numa restrição, e por quê?

### TJ02 · Escolher entre SQLite e PostgreSQL para um primeiro projeto

Dificuldade: Fundamental · Senioridade recomendada: Junior.

Referências curriculares: [SQLite e PostgreSQL](../../modules/m00/sqlite-and-postgresql/README.pt-BR.md)

**Pergunta:** Você está construindo uma ferramenta de estoque desktop para um usuário. Um colega insiste no PostgreSQL. Explique como decidiria entre SQLite e PostgreSQL.

**Resposta modelo:** O SQLite é uma biblioteca embutida que guarda o banco inteiro num arquivo, não precisa de servidor e serve para aplicações de um usuário ou pouca concorrência. O PostgreSQL é um sistema cliente-servidor com usuários, roles, bloqueio em nível de linha e muitos escritores concorrentes pela rede. Para uma ferramenta desktop de um usuário o SQLite costuma bastar e é mais simples de distribuir; o PostgreSQL passa a ser melhor quando vários usuários ou serviços escrevem ao mesmo tempo, ou quando você precisa de roles e acesso em rede. SQL portável mantém uma migração futura possível, mas regras de tipo e algumas funções diferem e precisam ser testadas.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Descreve arquivo único embutido versus cliente-servidor com escritores concorrentes e roles
- J: Baseia a escolha em usuários, concorrência e implantação, não em popularidade
- V: Diz que diferenças entre motores precisam ser testadas nos dois antes de uma migração
- S: Explica a escolha ao colega com critérios concretos em vez de descartar a sugestão

**Erros comuns**

- Chamar o SQLite de brinquedo que não pode ser usado em produção
- Supor que SQL idêntico se comporta igual nos dois motores

**Aprofundamento:** O que faria você migrar essa ferramenta para o PostgreSQL depois?

### TJ03 · Explicar por que toda tabela precisa de chave primária

Dificuldade: Fundamental · Senioridade recomendada: Junior.

Referências curriculares: [Chaves primárias](../../modules/m01/primary-keys/README.pt-BR.md) · [Declarando chaves primárias e estrangeiras](../../modules/m06/key-constraints/README.pt-BR.md)

**Pergunta:** Um colega criou uma tabela customers sem chave primária porque os nomes são "únicos o bastante". Explique o risco e o que você proporia.

**Resposta modelo:** Sem chave primária nada impede linhas duplicadas, e outras tabelas não conseguem referenciar um cliente de forma confiável. Nomes mudam e se repetem, então são identificadores ruins. Adicione uma chave substituta como customer_id INTEGER PRIMARY KEY e imponha a unicidade natural que realmente vale, como o e-mail, com UNIQUE. Antes de adicionar restrições a dados existentes, encontre duplicatas com GROUP BY ... HAVING count(*) > 1 e decida como mesclá-las.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Explica que a chave primária identifica cada linha e é o que as chaves estrangeiras referenciam
- J: Justifica uma chave substituta estável mais UNIQUE nas chaves naturais reais
- V: Confere duplicatas nos dados existentes antes de adicionar a restrição
- S: Planeja a mudança numa cópia e não exclui duplicatas às cegas

**Erros comuns**

- Usar o nome como chave primária

**Aprofundamento:** Como você encontraria as duplicatas que já existem?

### TJ04 · Explicar como chaves estrangeiras protegem linhas relacionadas

Dificuldade: Fundamental · Senioridade recomendada: Junior.

Referências curriculares: [Chaves estrangeiras e relacionamentos](../../modules/m01/foreign-keys/README.pt-BR.md)

**Pergunta:** Um pedido aponta para customer_id 9, mas esse cliente não existe. Explique como isso aconteceu e como chaves estrangeiras evitariam isso no SQLite e no PostgreSQL.

**Resposta modelo:** Ou a coluna não tinha restrição REFERENCES ou ela não era imposta, então uma inserção ou a exclusão do pai deixou um órfão. Uma chave estrangeira faz o SGBD rejeitar uma linha filha cujo pai não existe e, por padrão, bloquear a exclusão de um pai que ainda tem filhos. O PostgreSQL sempre impõe chaves estrangeiras declaradas; o SQLite só as impõe quando PRAGMA foreign_keys = ON está ativo em cada conexão. Para reparar, encontre os órfãos com um LEFT JOIN onde o pai é NULL, corrija ou arquive-os e então ative a restrição.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Explica linhas filhas rejeitadas sem pai e exclusões de pai bloqueadas por padrão
- J: Indica a diferença do pragma no SQLite e por que ela importa em toda conexão
- V: Encontra órfãos com um anti-join antes de ativar a restrição
- S: Não exclui órfãos sem combinar o que eles representam

**Erros comuns**

- Esquecer que o SQLite precisa de PRAGMA foreign_keys = ON por conexão

**Aprofundamento:** O que deve acontecer com os pedidos quando um cliente é excluído, e quem decide?

### TJ05 · Explicar por que WHERE coluna = NULL não retorna nada

Dificuldade: Fundamental · Senioridade recomendada: Junior.

Referências curriculares: [NULL e lógica de três valores](../../modules/m01/null-semantics/README.pt-BR.md) · [Filtrando valores NULL](../../modules/m02/null-filters/README.pt-BR.md)

**Pergunta:** Um relatório filtra WHERE discount = NULL e sempre retorna zero linhas, embora alguns descontos estejam ausentes. Explique por que e como corrigir.

**Resposta modelo:** NULL significa desconhecido, então qualquer comparação com NULL, inclusive NULL = NULL, resulta em UNKNOWN, e o WHERE mantém só as linhas em que a condição é TRUE. Use IS NULL ou IS NOT NULL. A mesma lógica explica por que NOT IN com um NULL na lista não retorna nada e por que count(coluna) ignora NULLs. Quando um padrão faz sentido, coalesce(discount, 0) substitui o NULL na saída sem mudar o dado guardado.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Explica a lógica de três valores e que o WHERE mantém só TRUE
- J: Escolhe IS NULL e explica quando coalesce é apropriado
- V: Verifica com uma contagem das linhas IS NULL antes e depois da correção
- S: Não reescreve dados guardados só para um filtro funcionar

**Erros comuns**

- Guardar o texto 'NULL' ou 0 para a comparação funcionar

**Aprofundamento:** O que NOT IN retorna quando a subconsulta contém um NULL?

### TJ06 · Explicar afinidade de tipos do SQLite versus tipos estritos do PostgreSQL

Dificuldade: Fundamental · Senioridade recomendada: Junior.

Referências curriculares: [Afinidade de tipos e tabelas STRICT no SQLite](../../modules/m01/sqlite-type-affinity/README.pt-BR.md) · [Tipos do PostgreSQL](../../modules/m01/postgresql-types/README.pt-BR.md)

**Pergunta:** Um script insere o texto 'abc' numa coluna INTEGER. Funciona no SQLite e falha no PostgreSQL. Explique a diferença e como escrever schemas portáveis.

**Resposta modelo:** O SQLite usa afinidade de tipos: o tipo declarado é uma preferência, e um valor que não pode ser convertido é guardado como está, então 'abc' continua texto numa coluna INTEGER. O PostgreSQL impõe o tipo declarado e rejeita a inserção. Para portabilidade, declare tipos claros, adicione restrições CHECK para as regras de que você depende, ou use tabelas STRICT do SQLite onde houver, e teste inserções nos dois motores. typeof() no SQLite mostra o que foi realmente guardado.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Descreve afinidade como preferência de conversão e o PostgreSQL como imposição estrita
- J: Propõe restrições CHECK ou tabelas STRICT em vez de confiar nos tipos declarados
- V: Usa typeof() e inserções nos dois motores como evidência
- S: Aponta dados ruins guardados em silêncio como risco de qualidade

**Erros comuns**

- Dizer que o SQLite não tem tipos

**Aprofundamento:** Como você encontraria linhas no SQLite cujo tipo guardado difere do declarado?

### TJ07 · Explicar por que resultados precisam de ORDER BY

Dificuldade: Fundamental · Senioridade recomendada: Junior.

Referências curriculares: [Ordenando com ORDER BY](../../modules/m02/order-by/README.pt-BR.md) · [LIMIT e OFFSET](../../modules/m02/limit-offset/README.pt-BR.md)

**Pergunta:** Uma página mostra "os 5 pedidos mais recentes" com SELECT ... LIMIT 5 e sem ORDER BY. Parecia certo nos testes. Explique o risco e a correção.

**Resposta modelo:** Sem ORDER BY, o SQL retorna linhas em qualquer ordem conveniente para o motor; numa tabela pequena costuma parecer a ordem de inserção, mas pode mudar com índices, updates ou planos. O LIMIT então mantém cinco arbitrárias. Escreva ORDER BY ordered_on DESC, order_id DESC LIMIT 5: a data expressa o significado e o ID único desempata para o resultado ser determinístico.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Afirma que a ordem das linhas é indefinida sem ORDER BY
- J: Explica o desempate único para páginas determinísticas
- V: Observa que um teste aprovado com poucos dados não prova a ordem
- S: Comunica o impacto para o usuário de uma lista "mais recentes" errada

**Erros comuns**

- Confiar na ordem de inserção ou da chave primária sem ORDER BY

**Aprofundamento:** Por que adicionar order_id se ordered_on já ordena por data?

### TJ08 · Explicar a precedência de operadores com AND e OR

Dificuldade: Fundamental · Senioridade recomendada: Junior.

Referências curriculares: [Filtrando com WHERE](../../modules/m02/where-filters/README.pt-BR.md) · [IN, BETWEEN e LIKE](../../modules/m02/in-between-like/README.pt-BR.md)

**Pergunta:** Uma consulta para listar cabos ativos ou ferramentas ativas foi escrita WHERE active = 1 AND category_id = 1 OR category_id = 2. Ela retorna uma ferramenta inativa. Explique por que e corrija.

**Resposta modelo:** AND tem precedência maior que OR, então a condição fica (active = 1 AND category_id = 1) OR category_id = 2, e toda ferramenta passa independentemente de active. Adicione parênteses, active = 1 AND (category_id = 1 OR category_id = 2), ou use active = 1 AND category_id IN (1, 2). Verifique com uma linha que deveria ser excluída, como o estilete inativo.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Explica que AND é aplicado antes de OR
- J: Oferece parênteses ou IN e diz por que IN é mais claro
- V: Verifica com uma linha que precisa ser excluída
- S: Menciona revisar outros relatórios que podem ter o mesmo erro

**Erros comuns**

- Supor que as condições são avaliadas da esquerda para a direita como escritas

**Aprofundamento:** Qual linha de teste prova a correção?

### TJ09 · Explicar WHERE versus HAVING

Dificuldade: Fundamental · Senioridade recomendada: Junior.

Referências curriculares: [GROUP BY](../../modules/m03/group-by/README.pt-BR.md) · [Filtrando grupos com HAVING](../../modules/m03/having/README.pt-BR.md)

**Pergunta:** Explique a diferença entre WHERE e HAVING usando a pergunta "clientes com mais de um pedido enviado".

**Resposta modelo:** WHERE filtra linhas antes do agrupamento; HAVING filtra grupos depois da agregação. Aqui WHERE status = 'shipped' mantém pedidos enviados, GROUP BY customer_id forma um grupo por cliente e HAVING count(*) > 1 mantém os grupos com mais de um. Colocar count(*) no WHERE é um erro, e colocar o teste de status no HAVING seria inválido ou filtraria a coisa errada. Filtrar primeiro no WHERE também reduz o trabalho.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Coloca WHERE antes do agrupamento e HAVING depois da agregação
- J: Explica por que cada condição fica onde está
- V: Confere o resultado contra uma contagem manual de um cliente
- S: Explicita a regra de negócio (quais status contam) antes de escrever SQL

**Erros comuns**

- Usar HAVING para todo filtro

**Aprofundamento:** Como o resultado mudaria se pedidos cancelados também contassem?

### TJ10 · Explicar count(*), count(coluna) e count(DISTINCT coluna)

Dificuldade: Fundamental · Senioridade recomendada: Junior.

Referências curriculares: [COUNT(*), COUNT(coluna) e COUNT(DISTINCT)](../../modules/m03/count-variants/README.pt-BR.md) · [Funções de agregação](../../modules/m03/aggregate-functions/README.pt-BR.md)

**Pergunta:** Três painéis mostram números diferentes de "clientes" a partir da tabela orders: 6, 6 e 4. Explique qual contagem cada um provavelmente usou e qual responde "quantos clientes fizeram pedidos".

**Resposta modelo:** count(*) conta linhas, então 6 pedidos; count(customer_id) conta valores não NULL, também 6 porque a coluna é NOT NULL; count(DISTINCT customer_id) conta clientes diferentes, 4. A pergunta pede clientes distintos, então count(DISTINCT customer_id) é o correto. Os rótulos devem dizer o que é contado, e colunas que aceitam NULL fariam count(coluna) diferir de count(*).

**Âncoras de avaliação (0–2 pontos cada)**

- C: Distingue linhas, valores não NULL e valores distintos
- J: Associa a contagem à pergunta de negócio
- V: Concilia os números com uma consulta rápida de cada variante
- S: Recomenda rótulos claros para os painéis não serem mal interpretados

**Erros comuns**

- Tratar count(coluna) e count(*) como sempre iguais

**Aprofundamento:** Quando count(coluna) seria menor que count(*)?

### TJ11 · Explicar INNER JOIN versus LEFT JOIN

Dificuldade: Fundamental · Senioridade recomendada: Junior.

Referências curriculares: [INNER JOIN](../../modules/m04/inner-join/README.pt-BR.md) · [LEFT JOIN e correspondências ausentes](../../modules/m04/left-join/README.pt-BR.md)

**Pergunta:** Um relatório de clientes feito com INNER JOIN orders perde um cliente. Explique por que e como incluir todos.

**Resposta modelo:** Um inner join mantém só os pares que correspondem, então um cliente sem pedidos desaparece. LEFT JOIN mantém todos os clientes e preenche as colunas de pedido com NULL quando não há correspondência. Conte com count(o.order_id), não count(*), para o cliente sem pedidos mostrar 0. Qualquer filtro do lado dos pedidos vai na cláusula ON; no WHERE ele transformaria o left join de volta num inner join.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Explica linhas correspondentes versus linhas da esquerda preservadas com NULLs
- J: Justifica count(o.order_id) e filtros no ON
- V: Confere o número total de clientes antes e depois
- S: Explica ao dono do relatório por que um cliente estava faltando

**Erros comuns**

- Filtrar a tabela da direita no WHERE depois de um LEFT JOIN

**Aprofundamento:** Onde você colocaria um filtro só para pedidos enviados?

### TJ12 · Explicar por que um join pode inflar uma soma

Dificuldade: Fundamental · Senioridade recomendada: Junior.

Referências curriculares: [Joins com agregação](../../modules/m04/joins-with-aggregation/README.pt-BR.md)

**Pergunta:** A receita por cliente dobrou depois que alguém fez join de stock_movements no relatório de pedidos. Explique a causa e uma correção segura.

**Resposta modelo:** Fazer join de duas tabelas um-para-muitos multiplica linhas: cada item de pedido é repetido uma vez por movimentação correspondente, então sum() o conta várias vezes. Agregue cada lado separadamente numa subconsulta ou CTE até uma linha por chave e depois faça o join dos resumos. Confira a granularidade antes de somar: conte linhas por chave antes e depois do join e compare o total com uma consulta só em order_items.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Identifica a multiplicação de linhas por dois joins um-para-muitos
- J: Propõe agregar antes do join e explica por quê
- V: Compara totais com uma base de tabela única
- S: Avisa os interessados sobre relatórios já publicados com o total errado

**Erros comuns**

- Corrigir com DISTINCT dentro do sum

**Aprofundamento:** Por que sum(DISTINCT ...) não é uma correção confiável?

### TJ13 · Explicar IN, EXISTS e a armadilha do NOT IN

Dificuldade: Fundamental · Senioridade recomendada: Junior.

Referências curriculares: [Subqueries escalares](../../modules/m05/scalar-subqueries/README.pt-BR.md) · [Subqueries com IN e EXISTS](../../modules/m05/in-exists-subqueries/README.pt-BR.md)

**Pergunta:** Explique quando você usaria IN, EXISTS ou NOT EXISTS para encontrar clientes com e sem pedidos, e por que NOT IN pode surpreender.

**Resposta modelo:** IN compara um valor com uma lista ou o resultado de uma subconsulta; EXISTS testa se uma subconsulta correlacionada retorna alguma linha. Ambos respondem "clientes com pedidos" e os planejadores modernos costumam executá-los de forma parecida. Para "sem pedidos", prefira NOT EXISTS: NOT IN não retorna linha nenhuma se a subconsulta produzir um NULL, porque x NOT IN (..., NULL) nunca é TRUE. NOT EXISTS não tem essa armadilha e se lê como um anti-join.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Explica IN, EXISTS e o efeito do NULL no NOT IN
- J: Prefere NOT EXISTS para anti-joins com uma razão
- V: Propõe um teste mínimo com um NULL na subconsulta
- S: Evita afirmações de desempenho sem plano ou medição

**Erros comuns**

- Dizer que EXISTS é sempre mais rápido que IN

**Aprofundamento:** Como você provaria o comportamento do NOT IN com um exemplo pequeno?

### TJ14 · Desenhar restrições para uma tabela nova

Dificuldade: Fundamental · Senioridade recomendada: Junior.

Referências curriculares: [CREATE TABLE](../../modules/m06/create-table/README.pt-BR.md) · [NOT NULL e DEFAULT](../../modules/m06/not-null-default/README.pt-BR.md) · [Restrições UNIQUE e CHECK](../../modules/m06/unique-and-check/README.pt-BR.md)

**Pergunta:** Você precisa criar uma tabela warehouses com código, nome e capacidade. Explique quais restrições adicionaria e por quê.

**Resposta modelo:** Uma chave primária warehouse_id para identificar linhas; code NOT NULL UNIQUE por ser o identificador de negócio; name NOT NULL; capacity INTEGER NOT NULL CHECK (capacity >= 0), talvez com DEFAULT se fizer sentido. Restrições mantêm as regras no banco, então toda aplicação e edição manual as obedece. Teste-as com inserções que precisam falhar, como código duplicado ou capacidade negativa, nos dois motores.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Escolhe PRIMARY KEY, NOT NULL, UNIQUE e CHECK de forma adequada
- J: Explica por que as regras ficam no banco além da aplicação
- V: Testa cada restrição com uma inserção que precisa falhar
- S: Cria e testa a tabela num banco descartável

**Erros comuns**

- Validar só na aplicação

**Aprofundamento:** Qual inserção você rodaria para provar que cada restrição funciona?

### TJ15 · Rodar um UPDATE com segurança

Dificuldade: Fundamental · Senioridade recomendada: Junior.

Referências curriculares: [INSERT](../../modules/m07/insert/README.pt-BR.md) · [UPDATE](../../modules/m07/update/README.pt-BR.md) · [DELETE](../../modules/m07/delete/README.pt-BR.md)

**Pergunta:** Você precisa aumentar em 10% o preço dos três produtos de cabo. Explique como faria isso com segurança.

**Resposta modelo:** Primeiro rode um SELECT com o mesmo WHERE (category_id = 1) e confirme que ele retorna exatamente os três produtos. Depois, dentro de uma transação, rode UPDATE products SET unit_price_cents = round(unit_price_cents * 1.1) WHERE category_id = 1, confira a contagem de linhas afetadas e os novos valores e faça COMMIT só se baterem; senão ROLLBACK. Decida a regra de arredondamento antes, porque centavos inteiros precisam de arredondamento explícito.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Usa um SELECT correspondente, uma transação e uma regra de arredondamento explícita
- J: Explica por que pré-visualização e transação reduzem o risco
- V: Confere a contagem de linhas afetadas antes do COMMIT
- S: Menciona um backup ou os valores antigos registrados antes de escrever

**Erros comuns**

- Rodar UPDATE sem pré-visualizar o WHERE

**Aprofundamento:** Como você desfaria a mudança se notasse um erro depois do COMMIT?

### TJ16 · Explicar o que uma transação garante

Dificuldade: Fundamental · Senioridade recomendada: Junior.

Referências curriculares: [Transações e ACID](../../modules/m07/transactions/README.pt-BR.md)

**Pergunta:** Registrar uma venda insere um pedido, seus itens e uma movimentação de estoque. Explique por que esses comandos devem rodar numa transação e o que acontece se a segunda inserção falhar.

**Resposta modelo:** Uma transação torna o grupo atômico: ou todos os comandos são confirmados ou nenhum é. Se a inserção dos itens falhar, a aplicação faz rollback e o pedido e a movimentação também somem, então os dados nunca mostram uma venda sem itens ou sem estoque. Mudanças confirmadas são duráveis, e o isolamento impede outras sessões de verem a venda pela metade. Sem transação cada comando é confirmado sozinho e uma falha deixa dados parciais.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Explica atomicidade, durabilidade e isolamento neste cenário
- J: Justifica o agrupamento pela regra de negócio de que uma venda é tudo ou nada
- V: Testa uma falha forçada e confere que não restam linhas parciais
- S: Mantém transações curtas e trata o erro explicitamente

**Erros comuns**

- Supor que um erro desfaz automaticamente comandos anteriores sem transação

**Aprofundamento:** Como fica uma transação do PostgreSQL depois que um comando falha?

### TJ17 · Explicar por que uma coluna separada por vírgulas é um problema

Dificuldade: Fundamental · Senioridade recomendada: Junior.

Referências curriculares: [Primeira forma normal](../../modules/m08/first-normal-form/README.pt-BR.md) · [Dos requisitos às entidades](../../modules/m08/requirements-to-entities/README.pt-BR.md)

**Pergunta:** Uma tabela orders tem uma coluna products = 'CAB-001,OFF-001'. Explique os problemas e um modelo melhor.

**Resposta modelo:** A coluna viola a primeira forma normal: um campo guarda uma lista. Não dá para garantir que cada SKU existe, guardar quantidade ou preço por produto, indexar os produtos nem consultar "pedidos que contêm CAB-001" sem uma busca frágil em texto. Modele uma tabela order_items separada com order_id e product_id como chaves estrangeiras, quantidade e preço unitário, e uma chave primária composta. Migre dividindo os textos num script testado e comparando contagens.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Identifica a violação da 1FN e suas consequências
- J: Propõe uma tabela associativa com chaves, quantidade e preço
- V: Planeja verificar a migração comparando contagens
- S: Migra numa cópia e mantém a coluna antiga até verificar

**Erros comuns**

- Manter a lista e buscar com LIKE '%CAB-001%'

**Aprofundamento:** Qual seria a chave primária de order_items, e por quê?

### TJ18 · Modelar um relacionamento muitos-para-muitos

Dificuldade: Fundamental · Senioridade recomendada: Junior.

Referências curriculares: [Relacionamentos muitos-para-muitos](../../modules/m08/many-to-many/README.pt-BR.md) · [Diagramas ER e cardinalidade](../../modules/m08/er-diagrams/README.pt-BR.md)

**Pergunta:** Um produto pode vir de vários fornecedores e um fornecedor vende muitos produtos, cada par com seu próprio preço. Explique como você modelaria isso.

**Resposta modelo:** Crie uma tabela associativa, por exemplo supplier_products, com product_id e supplier_id como chaves estrangeiras e uma chave primária composta (product_id, supplier_id) para cada par aparecer uma vez. Atributos do par, como o preço do fornecedor ou o prazo, ficam nessa tabela, não em products nem em suppliers. Num diagrama ER a associativa aparece como o lado muitos de dois relacionamentos um-para-muitos.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Desenha uma tabela associativa com duas chaves estrangeiras e chave composta
- J: Coloca os atributos do par na associativa e explica por quê
- V: Confere que pares duplicados são rejeitados
- S: Confirma a regra de negócio (um preço por par?) com os interessados

**Erros comuns**

- Guardar o preço em products, perdendo os preços por fornecedor

**Aprofundamento:** Como você encontraria o fornecedor mais barato de cada produto?

### TJ19 · Explicar o que um índice faz e quanto custa

Dificuldade: Fundamental · Senioridade recomendada: Junior.

Referências curriculares: [Índices B-tree](../../modules/m09/btree-indexes/README.pt-BR.md) · [Como uma consulta é executada](../../modules/m09/query-execution/README.pt-BR.md)

**Pergunta:** Um colega sugere criar um índice em todas as colunas "para deixar as consultas rápidas". Explique o que um índice faz e por que essa é uma má ideia.

**Resposta modelo:** Um índice B-tree guarda uma cópia ordenada de algumas colunas com ponteiros para as linhas, então o motor encontra as linhas correspondentes sem varrer a tabela inteira. Todo índice custa espaço em disco e precisa ser atualizado em cada INSERT, UPDATE e DELETE, e índices não usados só acrescentam custo. Indexe as colunas que consultas reais e frequentes usam para filtrar, juntar ou ordenar, e confirme com EXPLAIN que o plano usa o índice.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Explica a estrutura ordenada, buscas mais rápidas e o custo de escrita
- J: Escolhe índices a partir de padrões reais de consulta
- V: Usa EXPLAIN para confirmar que o índice é usado
- S: Discorda de forma construtiva com evidências em vez de opinião

**Erros comuns**

- Acreditar que índices não têm custo

**Aprofundamento:** Como você verificaria se uma consulta usa um índice novo?

### TJ20 · Explicar SQL injection e parâmetros

Dificuldade: Fundamental · Senioridade recomendada: Junior.

Referências curriculares: [SQL injection](../../modules/m10/sql-injection/README.pt-BR.md) · [Consultas parametrizadas](../../modules/m10/parameterized-queries/README.pt-BR.md)

**Pergunta:** Um formulário de busca monta o SQL como "SELECT * FROM products WHERE name = '" + texto + "'". Explique o risco e a correção.

**Resposta modelo:** Concatenar a entrada permite ao usuário mudar o próprio comando: uma aspa no texto fecha a string e o resto vira SQL, que pode ler ou alterar outros dados. Use consultas parametrizadas, como marcadores ? no sqlite3 do Python ou %s no psycopg, para o valor ser enviado separado e nunca interpretado como SQL. Rode também a aplicação com uma role que tenha só os privilégios necessários e teste com entradas que contenham aspas.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Explica como a concatenação muda o comando e como parâmetros impedem isso
- J: Acrescenta privilégio mínimo como defesa em profundidade
- V: Testa com entrada inofensiva contendo aspas num banco descartável
- S: Não demonstra ataques contra sistemas reais

**Erros comuns**

- Confiar em escapar aspas manualmente

**Aprofundamento:** Por que um nome de tabela ou coluna não pode ser passado como parâmetro, e o que fazer então?

### TJ21 · Lidar com a senha do banco num projeto

Dificuldade: Intermediária · Senioridade recomendada: Junior.

Referências curriculares: [Configurações de conexão e segredos](../../modules/m10/connection-secrets/README.pt-BR.md) · [Dados sensíveis e privacidade](../../modules/m10/data-privacy/README.pt-BR.md)

**Pergunta:** Um projeto novo guarda a senha do PostgreSQL em config.py, que está no Git. Explique o que você mudaria.

**Resposta modelo:** Segredos não devem ficar no repositório: qualquer pessoa com acesso, e todo clone e backup, agora tem a senha. Mova-a para uma variável de ambiente ou um arquivo local de segredos ignorado pelo Git, como um arquivo pgpass com permissões restritas, e documente só o nome da variável. Como a senha já está no histórico, troque-a; apagar o arquivo num commit novo não a remove do histórico. Nunca imprima o segredo em logs ou erros.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Tira o segredo do código para o ambiente ou um arquivo ignorado
- J: Explica por que a troca é necessária depois de um commit
- V: Confere um erro claro sem imprimir o segredo
- S: Comunica o vazamento em vez de escondê-lo

**Erros comuns**

- Achar que apagar o arquivo resolve o vazamento

**Aprofundamento:** Como você conferiria que a aplicação falha de forma clara quando a variável está ausente?

### TJ22 · Explicar o que torna um backup confiável

Dificuldade: Intermediária · Senioridade recomendada: Junior.

Referências curriculares: [Backup e restauração](../../modules/m10/backup-restore/README.pt-BR.md)

**Pergunta:** Uma equipe copia o arquivo do SQLite toda noite com a aplicação rodando e nunca o restaurou. Explique os riscos e uma rotina melhor.

**Resposta modelo:** Copiar o arquivo durante escritas pode capturar um estado inconsistente, e um backup não testado é só uma esperança. Use um método consistente: VACUUM INTO 'backup.db' ou a API de backup do SQLite, e pg_dump no PostgreSQL. Guarde as cópias longe do original, mantenha várias gerações e restaure regularmente num local descartável, depois confira a integridade (PRAGMA integrity_check) e as contagens de linhas. Proteja os backups como os dados vivos, pois contêm os mesmos dados pessoais.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Cita métodos de backup consistentes para os dois motores
- J: Explica gerações, armazenamento separado e proteção
- V: Restaura num local descartável e confere integridade e contagens
- S: Nunca testa uma restauração sobre o banco em uso

**Erros comuns**

- Considerar o backup bem-sucedido porque o comando de cópia terminou sem erro

**Aprofundamento:** Com que frequência você testaria uma restauração, e o que conferiria?

### TJ23 · Descrever um projeto SQL que você mostraria numa entrevista

Dificuldade: Intermediária · Senioridade recomendada: Junior.

Referências curriculares: [Banco de catálogo de estoque](../../projects/inventory-catalog-database/README.pt-BR.md) · [Limpeza e validação de dados](../../projects/data-cleanup-validation/README.pt-BR.md)

**Pergunta:** Usando o projeto de catálogo de estoque ou de limpeza de dados, explique o que você construiu, uma decisão que tomou e como conferiu que funcionava.

**Resposta modelo:** Uma boa resposta é específica: cita as tabelas e a pergunta que o projeto responde, uma decisão e a alternativa considerada, por exemplo uma restrição CHECK versus validar num script, e a evidência, como consultas fixas com resultados esperados, linhas inválidas rejeitadas e contagens antes e depois de uma limpeza. Também indica uma limitação com honestidade, como dados fictícios ou testes só no SQLite.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Descreve com precisão o schema e as perguntas que ele responde
- J: Explica uma decisão com a alternativa e o trade-off
- V: Mostra evidência concreta de correção
- S: Indica limitações com honestidade e usa só dados fictícios

**Erros comuns**

- Descrever o projeto só em termos gerais, sem decisão nem evidência

**Aprofundamento:** O que você mudaria se começasse o projeto de novo?

### TJ24 · Explicar como guardar e comparar datas de forma portável

Dificuldade: Fundamental · Senioridade recomendada: Junior.

Referências curriculares: [Funções de data e hora](../../modules/m02/date-time-functions/README.pt-BR.md) · [Tipos de dados essenciais](../../modules/m01/data-types/README.pt-BR.md)

**Pergunta:** Um relatório filtra pedidos de janeiro com WHERE ordered_on LIKE '2026-01%'. Explique como datas são guardadas no SQLite e no PostgreSQL e como você escreveria o filtro.

**Resposta modelo:** O SQLite não tem tipo data: datas costumam ser texto ISO 8601 como '2026-01-05', que ordena e compara corretamente como texto, e as funções de data trabalham com esse formato. O PostgreSQL tem um tipo DATE real com validação. LIKE só funciona por acaso no texto do SQLite e não é válido sobre um DATE do PostgreSQL sem conversão. Use um intervalo semiaberto que funciona nos dois: ordered_on >= '2026-01-01' AND ordered_on < '2026-02-01'. Ele aproveita índices e serve para meses de qualquer tamanho.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Explica o texto ISO no SQLite e o tipo DATE no PostgreSQL
- J: Prefere um intervalo semiaberto portável e que aproveita índices
- V: Testa o filtro nos dois motores incluindo os limites do mês
- S: Menciona validar formatos de data quando os dados vêm de fora

**Erros comuns**

- Guardar datas como texto num formato local como 05/01/2026

**Aprofundamento:** Por que um intervalo semiaberto é mais seguro que BETWEEN para timestamps?

## Mid-level

### TM01 · Explicar quando usar uma CTE

Dificuldade: Intermediária · Senioridade recomendada: Mid-level.

Referências curriculares: [Common table expressions](../../modules/m05/common-table-expressions/README.pt-BR.md) · [Tabelas derivadas](../../modules/m05/derived-tables/README.pt-BR.md)

**Pergunta:** Uma consulta de relatório tem três subconsultas aninhadas e ninguém consegue revisá-la. Explique como CTEs podem ajudar e o que elas não mudam.

**Resposta modelo:** Uma CTE dá nome a cada etapa com WITH, então a consulta se lê de cima para baixo, cada etapa pode ser executada e conferida sozinha e uma etapa pode ser referenciada mais de uma vez. Ela não torna a consulta correta nem necessariamente mais rápida: os dois motores podem expandir a CTE ou materializá-la, e o PostgreSQL deixa escolher com MATERIALIZED ou NOT MATERIALIZED. Refatore etapa por etapa e compare o resultado final com o original antes de substituí-lo.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Explica etapas nomeadas, reutilização e que a semântica não muda
- J: Separa legibilidade de desempenho e menciona as opções de materialização
- V: Compara resultados antigos e novos preservando duplicatas, por exemplo EXCEPT ALL nos dois sentidos no PostgreSQL ou contagens agrupadas com EXCEPT em qualquer motor
- S: Propõe a refatoração numa mudança revisável em vez de reescrever no lugar

**Erros comuns**

- Afirmar que CTEs sempre melhoram o desempenho

**Aprofundamento:** Como você provaria que a consulta refatorada retorna as mesmas linhas?

### TM02 · Explicar window functions versus GROUP BY

Dificuldade: Intermediária · Senioridade recomendada: Mid-level.

Referências curriculares: [Fundamentos de window functions](../../modules/m05/window-basics/README.pt-BR.md) · [Funções de ranking](../../modules/m05/ranking-functions/README.pt-BR.md)

**Pergunta:** Explique a diferença entre GROUP BY e uma window function usando "cada produto com o preço médio da sua categoria".

**Resposta modelo:** GROUP BY colapsa as linhas em uma por grupo, então os detalhes do produto se perdem a menos que você faça join do resumo de volta. Uma window function como avg(unit_price_cents) OVER (PARTITION BY category_id) calcula o valor do grupo e mantém todas as linhas, então cada produto mostra o próprio preço e a média da categoria. Janelas rodam depois de WHERE e GROUP BY, então para filtrar pelo resultado delas você envolve a consulta numa subconsulta ou CTE.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Contrasta colapsar grupos com manter linhas mais um valor de grupo
- J: Explica a ordem de avaliação e a necessidade de envolver para filtrar
- V: Confere à mão a média de uma categoria
- S: Escolhe a forma mais clara para o leitor, não a mais engenhosa

**Erros comuns**

- Tentar usar uma window function dentro do WHERE

**Aprofundamento:** Como você manteria só os produtos acima da média da categoria?

### TM03 · Escolher entre row_number, rank e dense_rank

Dificuldade: Intermediária · Senioridade recomendada: Mid-level.

Referências curriculares: [Funções de ranking](../../modules/m05/ranking-functions/README.pt-BR.md)

**Pergunta:** Gerentes de produto querem "os 2 melhores produtos por categoria em receita". Dois produtos empatam. Explique qual função de ranking você usaria e por quê.

**Resposta modelo:** row_number dá posições únicas, então exatamente duas linhas por categoria, com empates resolvidos pelo desempate que você adicionar no ORDER BY; rank dá a mesma posição a valores iguais e pula a seguinte, então um empate pode retornar três linhas; dense_rank não pula. A escolha é uma regra de negócio: pergunte se todos os empatados devem aparecer. Com row_number, adicione um desempate único como product_id ao ORDER BY da janela para reexecuções escolherem as mesmas linhas; com rank ou dense_rank, mantenha a janela ordenada só pela receita, porque um desempate único ali desfaria os empates que você queria manter, e use product_id apenas no ORDER BY externo para uma apresentação estável.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Descreve corretamente o comportamento dos três com empates
- J: Trata a escolha como regra de negócio e a confirma
- V: Testa com um empate proposital
- S: Documenta a regra de empate no relatório

**Erros comuns**

- Escolher uma função sem perguntar como empates devem ser tratados
- Adicionar um desempate único ao ORDER BY da janela de rank ou dense_rank, o que elimina os empates

**Aprofundamento:** Que resultado cada função daria para os preços 30, 20, 20, 10?

### TM04 · Explicar totais acumulados e comparações entre períodos

Dificuldade: Intermediária · Senioridade recomendada: Mid-level.

Referências curriculares: [Totais acumulados e frames](../../modules/m05/running-totals/README.pt-BR.md) · [LAG, LEAD e comparações entre períodos](../../modules/m05/lag-lead/README.pt-BR.md)

**Pergunta:** O financeiro quer a receita diária, um total acumulado e a variação em relação ao dia anterior. Explique como você construiria isso e o que pode dar errado.

**Resposta modelo:** Agregue primeiro para uma linha por dia e depois aplique sum(revenue) OVER (ORDER BY day ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) e revenue - lag(revenue) OVER (ORDER BY day). Armadilhas: o frame RANGE padrão agrupa pares com chaves iguais, dias sem vendas ficam de fora, então lag compara com o último dia que teve vendas, e pedidos cancelados precisam ser excluídos de forma consistente. Uma CTE de calendário com LEFT JOIN preenche as lacunas quando o dia anterior do calendário é exigido.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Usa agregação, frame ROWS e lag corretamente
- J: Explica a escolha do frame e o significado das lacunas
- V: Confere que o último total acumulado é igual à soma geral
- S: Esclarece com o financeiro quais pedidos contam e como as lacunas aparecem

**Erros comuns**

- Aplicar a janela antes de agregar para uma linha por dia

**Aprofundamento:** Como você incluiria os dias sem vendas?

### TM05 · Explicar uma CTE recursiva para uma hierarquia

Dificuldade: Intermediária · Senioridade recomendada: Mid-level.

Referências curriculares: [CTEs recursivas](../../modules/m05/recursive-ctes/README.pt-BR.md)

**Pergunta:** As categorias agora têm parent_id. Explique como você listaria uma categoria e todos os descendentes, e como protegeria a consulta de dados ruins.

**Resposta modelo:** Use WITH RECURSIVE: a âncora seleciona a categoria inicial, a parte recursiva faz join das categorias cujo parent_id está na etapa anterior e UNION ALL as combina, acrescentando uma coluna de profundidade. Um ciclo em parent_id entraria em laço infinito, e só UNION não o impede aqui: ele remove apenas linhas idênticas, e a coluna de profundidade, que muda, torna cada revisita uma linha nova. Interrompa com um limite de profundidade ou uma verificação do caminho visitado (a coluna ou array de caminho não pode já conter o próximo id); o PostgreSQL também oferece a cláusula CYCLE. Adicione uma chave estrangeira em parent_id e um CHECK de que a categoria não é pai de si mesma, mas eles ainda permitem um ciclo entre duas categorias, então a consulta precisa da própria proteção de qualquer forma.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Descreve âncora, etapa recursiva e término
- J: Justifica a proteção contra ciclos e as restrições em parent_id
- V: Testa com uma árvore pequena e um ciclo proposital
- S: Mantém um limite de profundidade como rede de segurança em servidores compartilhados

**Erros comuns**

- Ignorar a possibilidade de ciclos
- Contar com UNION para parar um ciclo enquanto carrega uma coluna de profundidade ou caminho

**Aprofundamento:** Como você mostraria o caminho completo da raiz até cada categoria?

### TM06 · Adicionar uma coluna NOT NULL numa tabela com dados

Dificuldade: Intermediária · Senioridade recomendada: Mid-level.

Referências curriculares: [Fundamentos de migração de schema](../../modules/m06/schema-migrations/README.pt-BR.md) · [ALTER TABLE](../../modules/m06/alter-table/README.pt-BR.md)

**Pergunta:** Produtos precisam de uma nova coluna obrigatória weight_grams. A tabela já tem linhas. Explique uma migração segura nos dois motores.

**Resposta modelo:** Adicionar uma coluna NOT NULL sem padrão falha nas linhas existentes. Ou adicione-a com um DEFAULT razoável, ou adicione-a aceitando NULL, preencha os valores reais e só então imponha NOT NULL: o PostgreSQL permite ALTER COLUMN ... SET NOT NULL, enquanto o SQLite não consegue adicionar essa restrição depois e precisa da reconstrução de tabela documentada (criar tabela nova, copiar, remover, renomear) numa transação com as chaves estrangeiras conferidas. Rode numa cópia, verifique contagens e NULLs e mantenha um script de rollback.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Explica por que a mudança direta falha e a sequência expandir-preencher-impor
- J: Indica a limitação de reconstrução do SQLite e a alternativa do PostgreSQL
- V: Verifica que não restam NULLs e que as contagens batem
- S: Testa numa cópia e mantém um caminho de rollback

**Erros comuns**

- Usar um padrão falso como 0 que esconde pesos ausentes

**Aprofundamento:** Por que um padrão 0 pode ser pior que um NULL temporário?

### TM07 · Decidir entre uma view e uma coluna gerada

Dificuldade: Intermediária · Senioridade recomendada: Mid-level.

Referências curriculares: [Views](../../modules/m06/views/README.pt-BR.md) · [Colunas geradas](../../modules/m06/generated-columns/README.pt-BR.md)

**Pergunta:** Vários relatórios repetem quantity * unit_price_cents e os mesmos filtros. Explique quando você usaria uma view e quando uma coluna gerada.

**Resposta modelo:** Uma coluna gerada calcula um valor a partir de outras colunas da mesma linha, como line_total_cents, e o mantém consistente automaticamente; serve para uma fórmula simples por linha e pode ser indexada (o SQLite indexa colunas geradas virtuais ou armazenadas; o PostgreSQL, só as armazenadas). Uma view guarda uma consulta, então pode juntar tabelas e aplicar filtros comuns como excluir pedidos cancelados, dando aos relatórios uma definição única. Nenhuma guarda verdade extra: a view é recalculada ao ser consultada, e mudá-la pode afetar todo relatório que depende dela.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Distingue valores calculados por linha de consultas guardadas
- J: Escolhe cada um pelo escopo e custo de manutenção
- V: Compara as saídas dos relatórios antes e depois de introduzir a view
- S: Comunica a mudança da view aos donos dos relatórios dependentes

**Erros comuns**

- Achar que uma view guarda uma cópia dos dados

**Aprofundamento:** Que verificações você faria antes de mudar uma view usada por vários relatórios?

### TM08 · Explicar um upsert idempotente

Dificuldade: Intermediária · Senioridade recomendada: Mid-level.

Referências curriculares: [UPSERT com ON CONFLICT](../../modules/m07/upsert/README.pt-BR.md) · [RETURNING](../../modules/m07/returning/README.pt-BR.md)

**Pergunta:** Uma importação noturna de preços de fornecedores às vezes roda duas vezes. Explique como você carregaria os dados para uma segunda execução não causar duplicatas nem erros.

**Resposta modelo:** Dê ao destino uma chave que identifique a linha, por exemplo UNIQUE (supplier_id, sku), e use INSERT ... ON CONFLICT (supplier_id, sku) DO UPDATE SET price = excluded.price, aceito pelos dois motores. Rodar de novo atualiza as linhas para os mesmos valores em vez de inserir duplicatas. Envolva o lote numa transação, use RETURNING ou uma contagem de mudanças para registrar quantas linhas foram inseridas ou atualizadas e adicione um WHERE no update se linhas inalteradas não devem ser tocadas.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Usa uma chave única com ON CONFLICT DO UPDATE e excluded
- J: Explica a idempotência e a corrida em conferir-e-inserir
- V: Roda a importação duas vezes num teste e compara contagens
- S: Registra contagens de inseridas e atualizadas para os operadores

**Erros comuns**

- Conferir a existência com SELECT e depois INSERT, o que gera corrida sob concorrência

**Aprofundamento:** Por que SELECT-depois-INSERT é inseguro com dois importadores rodando ao mesmo tempo?

### TM09 · Explicar savepoints para recuperação parcial

Dificuldade: Intermediária · Senioridade recomendada: Mid-level.

Referências curriculares: [Savepoints e recuperação de erros](../../modules/m07/savepoints/README.pt-BR.md) · [Transações e ACID](../../modules/m07/transactions/README.pt-BR.md)

**Pergunta:** Uma importação de 1.000 linhas deve pular as inválidas, mas manter as válidas numa transação. Explique como savepoints ajudam e seus limites.

**Resposta modelo:** Dentro da transação externa, defina um SAVEPOINT antes de cada linha ou pequeno lote; num erro, ROLLBACK TO SAVEPOINT desfaz só essa parte e a transação pode continuar, o que o PostgreSQL recusaria depois de um erro. Registre cada linha rejeitada com o motivo. A importação inteira ainda é confirmada ou desfeita como uma unidade. Savepoints acrescentam custo, então validar os dados antes de inserir, ou carregar numa tabela de staging, costuma ser mais simples em lotes grandes.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Explica savepoint, rollback to savepoint e continuar a transação
- J: Pondera savepoints contra validação ou staging
- V: Confere linhas aceitas mais rejeitadas contra a entrada
- S: Reporta linhas rejeitadas com motivos em vez de descartá-las em silêncio

**Erros comuns**

- Achar que ROLLBACK TO SAVEPOINT encerra a transação

**Aprofundamento:** Quando uma tabela de staging seria o desenho melhor?

### TM10 · Explicar uma atualização perdida e como evitá-la

Dificuldade: Avançada · Senioridade recomendada: Mid-level.

Referências curriculares: [Níveis de isolamento e anomalias](../../modules/m07/isolation-levels/README.pt-BR.md) · [Bloqueios e concorrência](../../modules/m07/locking-concurrency/README.pt-BR.md)

**Pergunta:** Dois atendentes leem estoque = 10, cada um vende 3 unidades e grava estoque = 7. Explique o que deu errado e duas formas de evitar isso no PostgreSQL.

**Resposta modelo:** Isso é uma atualização perdida: os dois leram o mesmo valor e a segunda escrita sobrescreveu a primeira, então saíram 6 unidades, mas o estoque mostra 7. Evite atualizando em relação ao valor atual num único comando, UPDATE stock SET quantity = quantity - 3 WHERE ... AND quantity >= 3, conferindo as linhas afetadas; ou bloqueando a linha com SELECT ... FOR UPDATE antes de calcular; ou com verificação otimista usando uma coluna de versão. Um CHECK (quantity >= 0) sustenta qualquer abordagem.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Nomeia a atualização perdida e explica a intercalação
- J: Compara update atômico, bloqueio de linha e verificação otimista
- V: Reproduz com duas sessões num banco descartável
- S: Adiciona uma restrição no banco para erros falharem de forma visível

**Erros comuns**

- Confiar no READ COMMITTED para evitar a sobrescrita

**Aprofundamento:** Como você reproduziria o problema com duas sessões do psql?

### TM11 · Explicar normalização com uma anomalia concreta

Dificuldade: Intermediária · Senioridade recomendada: Mid-level.

Referências curriculares: [Segunda e terceira formas normais](../../modules/m08/second-third-normal-forms/README.pt-BR.md) · [BCNF e quando parar](../../modules/m08/bcnf-and-limits/README.pt-BR.md)

**Pergunta:** Uma tabela order_items também guarda customer_name e category_name. Explique as anomalias que isso causa e como a normalização as corrige.

**Resposta modelo:** customer_name é determinado pelo cliente (order_id → customer_id → customer_name) e category_name pela categoria do produto (product_id → category_id → category_name): nenhum depende da linha do pedido em si, então são dependências parciais e transitivas. Renomear um cliente exige atualizar muitas linhas (anomalia de atualização), uma categoria sem produtos não pode ser guardada (anomalia de inserção) e excluir a última linha perde informação (anomalia de exclusão). Mover cada fato para a tabela cuja chave o determina as elimina: o nome para customers, com orders guardando só customer_id, e o nome da categoria para categories, com products guardando só category_id. Mover customer_name para orders não bastaria, porque um cliente com vários pedidos ainda repetiria o nome. Os joins reconstroem o relatório.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Identifica as dependências e as três anomalias
- J: Move cada fato para a tabela cuja chave o determina
- V: Confere que o relatório com joins bate com o antigo
- S: Distingue valores históricos que devem ser copiados, como o preço de venda

**Erros comuns**

- Recitar definições de formas normais sem exemplo
- Mover customer_name para orders, o que ainda o repete em cada pedido do mesmo cliente

**Aprofundamento:** Quando você manteria um valor copiado de propósito?

### TM12 · Justificar uma desnormalização

Dificuldade: Avançada · Senioridade recomendada: Mid-level.

Referências curriculares: [Trade-offs da desnormalização](../../modules/m08/denormalization/README.pt-BR.md) · [Revisando um modelo de dados](../../modules/m08/model-review/README.pt-BR.md)

**Pergunta:** Um painel lê o estoque total por produto milhares de vezes por minuto e somar stock_movements é lento. Explique quando uma coluna de estoque desnormalizada se justifica e como mantê-la correta.

**Resposta modelo:** Primeiro meça: um índice em stock_movements(product_id) ou uma consulta de resumo podem bastar. Se não, guarde o estoque atual numa coluna ou tabela de resumo e atualize-o na mesma transação de cada movimentação, para os dois mudarem juntos; um trigger pode impor isso. As movimentações continuam sendo a fonte da verdade, então agende uma conciliação que compare o valor guardado com sum(quantity) e alerte sobre diferenças. Documente o fato duplicado e quem o mantém.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Mantém as movimentações como fonte da verdade e atualiza a cópia de forma transacional
- J: Justifica a mudança com custo medido versus alternativas
- V: Adiciona uma verificação de conciliação com alertas
- S: Documenta a responsabilidade pelo valor duplicado

**Erros comuns**

- Desnormalizar antes de medir

**Aprofundamento:** Como seria a sua consulta de conciliação?

### TM13 · Ler um plano de execução

Dificuldade: Intermediária · Senioridade recomendada: Mid-level.

Referências curriculares: [Lendo planos de execução](../../modules/m09/execution-plans/README.pt-BR.md) · [Como uma consulta é executada](../../modules/m09/query-execution/README.pt-BR.md)

**Pergunta:** Uma consulta que filtra pedidos por customer_id está lenta. Explique como você usaria EXPLAIN no SQLite e no PostgreSQL para entender por quê.

**Resposta modelo:** No SQLite, EXPLAIN QUERY PLAN mostra SCAN orders quando a tabela inteira é lida e SEARCH orders USING INDEX quando um índice é usado. No PostgreSQL, EXPLAIN mostra nós como Seq Scan ou Index Scan com linhas e custo estimados, e EXPLAIN ANALYZE executa a consulta e acrescenta linhas e tempo reais. Uma varredura completa num filtro seletivo sugere falta de índice em customer_id; uma grande diferença entre linhas estimadas e reais sugere estatísticas desatualizadas. Leia o plano dos nós mais internos para fora.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Lê nós de varredura versus índice nos dois motores
- J: Liga a evidência do plano a uma hipótese, como índice ausente ou estatísticas desatualizadas
- V: Compara linhas estimadas e reais com EXPLAIN ANALYZE numa cópia
- S: Sabe que EXPLAIN ANALYZE executa o comando e envolve escritas num rollback

**Erros comuns**

- Rodar EXPLAIN ANALYZE num DELETE em produção para medi-lo

**Aprofundamento:** Por que o planejador ainda poderia escolher varredura completa numa tabela minúscula?

### TM14 · Desenhar um índice composto

Dificuldade: Intermediária · Senioridade recomendada: Mid-level.

Referências curriculares: [Índices compostos e de cobertura](../../modules/m09/composite-indexes/README.pt-BR.md) · [Predicados compatíveis com índices](../../modules/m09/index-friendly-predicates/README.pt-BR.md)

**Pergunta:** A consulta mais frequente é WHERE customer_id = ? AND ordered_on >= ? ORDER BY ordered_on. Explique o índice que você criaria e quais consultas ele não ajudaria.

**Resposta modelo:** Crie um índice em (customer_id, ordered_on): colunas de igualdade primeiro, depois a coluna de intervalo ou ordenação, para o motor buscar um cliente e ler as datas já em ordem. Ele não ajuda um filtro só em ordered_on, porque falta a coluna inicial, nem predicados que envolvem a coluna numa função, como date(ordered_on) = ?, a menos que um índice de expressão corresponda. Confirme com EXPLAIN e remova um índice de coluna única em customer_id que se torne redundante.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Ordena as colunas com igualdade primeiro, depois intervalo ou ordenação
- J: Explica a regra do prefixo à esquerda e predicados com funções
- V: Confirma com EXPLAIN em dados representativos
- S: Considera o custo de escrita e remove índices redundantes

**Erros comuns**

- Colocar a coluna de intervalo primeiro

**Aprofundamento:** (ordered_on, customer_id) atenderia essa consulta tão bem? Por quê?

### TM15 · Diagnosticar um problema de consultas N+1

Dificuldade: Intermediária · Senioridade recomendada: Mid-level.

Referências curriculares: [Consultas N+1 e processamento em lote](../../modules/m09/n-plus-one/README.pt-BR.md)

**Pergunta:** Uma página de lista de pedidos roda uma consulta para os pedidos e depois uma consulta por pedido para os itens. Fica lenta com 500 pedidos. Explique o problema e a correção.

**Resposta modelo:** É o padrão N+1: 501 idas e voltas cujo custo por consulta domina, mesmo que cada consulta seja rápida. Busque os itens numa única consulta, com JOIN ou WHERE order_id IN (...) sobre os IDs da página, e agrupe-os na aplicação, ou agregue no SQL. Meça contando as consultas por requisição antes e depois, e mantenha a paginação para a consulta única continuar limitada.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Explica o custo das idas e voltas e o formato N+1
- J: Escolhe uma busca baseada em conjuntos e explica o trade-off com o tamanho da resposta
- V: Mede as consultas por requisição antes e depois
- S: Mantém os resultados limitados com paginação

**Erros comuns**

- Adicionar um índice e manter as 501 consultas

**Aprofundamento:** Como você detectaria padrões N+1 antes de os usuários perceberem?

### TM16 · Explicar paginação por OFFSET versus por chave

Dificuldade: Intermediária · Senioridade recomendada: Mid-level.

Referências curriculares: [Paginação por chave](../../modules/m09/keyset-pagination/README.pt-BR.md)

**Pergunta:** Um feed de atividades usa LIMIT 20 OFFSET n e a página 500 é lenta; usuários também veem linhas repetidas quando chegam pedidos novos. Explique por que e proponha uma abordagem melhor.

**Resposta modelo:** OFFSET ainda lê e descarta todas as linhas anteriores, então o custo cresce com o número da página, e inserções deslocam posições, fazendo linhas se repetirem ou serem puladas. A paginação por chave lembra a chave de ordenação da última linha e pede as linhas depois dela, por exemplo WHERE (ordered_on, order_id) < (?, ?) ORDER BY ordered_on DESC, order_id DESC LIMIT 20, apoiada num índice nessas colunas. Ela não salta para um número de página arbitrário, o que costuma ser aceitável em feeds.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Explica o custo e a instabilidade do OFFSET
- J: Desenha uma condição por chave com desempate único e índice
- V: Confere que páginas consecutivas não se sobrepõem nem pulam linhas
- S: Explica a perda do acesso aleatório à equipe de produto

**Erros comuns**

- Usar paginação por chave numa chave não única sem desempate

**Aprofundamento:** O que muda se os usuários ordenarem por preço em vez de data?

### TM17 · Desenhar roles com privilégio mínimo

Dificuldade: Intermediária · Senioridade recomendada: Mid-level.

Referências curriculares: [Roles e privilégios](../../modules/m10/roles-privileges/README.pt-BR.md)

**Pergunta:** Uma aplicação e uma ferramenta de relatórios se conectam ao PostgreSQL como dono do banco. Explique o risco e as roles que você criaria no lugar.

**Resposta modelo:** O dono pode remover ou alterar qualquer tabela, então um bug, uma senha vazada ou uma injeção em qualquer das ferramentas pode destruir o schema. Crie uma role dona usada só em migrações, uma role da aplicação com SELECT, INSERT, UPDATE e DELETE nas tabelas de que ela precisa e uma role de relatórios somente leitura com SELECT. Conceda por meio de roles de grupo, use ALTER DEFAULT PRIVILEGES para cobrir tabelas novas e verifique cada role tentando uma ação que ela não pode fazer.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Separa roles dona, da aplicação e somente leitura com concessões adequadas
- J: Explica o raio de impacto e os privilégios padrão
- V: Verifica com uma ação negada num banco descartável
- S: Mantém as senhas das roles fora do código e troca a credencial compartilhada antiga

**Erros comuns**

- Dar escrita à ferramenta de relatórios "por precaução"

**Aprofundamento:** Como você provaria que a role de relatórios não consegue escrever?

### TM18 · Rodar SQL com segurança a partir de um script

Dificuldade: Intermediária · Senioridade recomendada: Mid-level.

Referências curriculares: [Módulo sqlite3 do Python (opcional)](../../modules/m10/python-sqlite3/README.pt-BR.md) · [Scripts com psql](../../modules/m10/psql-scripting/README.pt-BR.md)

**Pergunta:** Uma tarefa agendada roda um script psql e um script Python com sqlite3. Os dois às vezes falham no meio e ainda assim reportam sucesso. Explique como você os tornaria confiáveis.

**Resposta modelo:** No psql, ative ON_ERROR_STOP para o primeiro erro parar o script com status de saída diferente de zero, use -X para ignorar configurações pessoais e envolva as mudanças numa única transação (BEGIN/COMMIT ou --single-transaction). No Python, use parâmetros, faça commit explícito ou use a conexão como gerenciador de contexto para erros fazerem rollback, ative as chaves estrangeiras e deixe as exceções saírem com status diferente de zero. O agendador deve alertar num status diferente de zero, e os logs devem registrar contagens de linhas sem segredos.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Cita ON_ERROR_STOP, transações e o comportamento de commit ou rollback no Python
- J: Explica por que o status de saída importa para o agendador
- V: Força um erro num teste e confere o status e os dados
- S: Registra contagens e erros sem expor credenciais

**Erros comuns**

- Capturar toda exceção e imprimir "concluído"

**Aprofundamento:** Como você testaria o caminho de falha?

### TM19 · Compartilhar dados parecidos com produção para testes

Dificuldade: Intermediária · Senioridade recomendada: Mid-level.

Referências curriculares: [Dados sensíveis e privacidade](../../modules/m10/data-privacy/README.pt-BR.md) · [Backup e restauração](../../modules/m10/backup-restore/README.pt-BR.md)

**Pergunta:** Um desenvolvedor pede uma cópia da tabela de clientes para depurar localmente. Explique o que você forneceria e por quê.

**Resposta modelo:** Dados pessoais reais não devem sair do ambiente controlado sem necessidade e aprovação. Prefira dados fictícios como o dataset de prática, ou um extrato reduzido com nomes e e-mails substituídos por valores sintéticos (por exemplo customer_id || '@example.com') e só as colunas necessárias. Confira o resultado em busca de dados pessoais restantes, registre quem o recebeu e quando precisa ser apagado e siga as regras de retenção da organização.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Propõe dados fictícios ou mascarados limitados às colunas necessárias
- J: Equilibra a necessidade de depuração com privacidade e retenção
- V: Verifica o extrato em busca de dados pessoais restantes
- S: Registra a entrega e a data de exclusão

**Erros comuns**

- Enviar um dump completo de produção porque é o mais rápido

**Aprofundamento:** Como você conferiria que a cópia mascarada ainda reproduz o bug?

### TM20 · Desenhar o processamento de pedidos como uma transação

Dificuldade: Intermediária · Senioridade recomendada: Mid-level.

Referências curriculares: [Processamento de pedidos com transações](../../projects/order-processing-transactions/README.pt-BR.md)

**Pergunta:** Explique como você enviaria um pedido: marcá-lo como enviado, registrar movimentações de venda e reduzir o estoque, de modo que ele nunca seja enviado duas vezes nem deixe o estoque negativo.

**Resposta modelo:** Numa transação: UPDATE orders SET status = 'shipped' WHERE order_id = ? AND status = 'pending' exigindo exatamente uma linha afetada, o que torna uma segunda tentativa inócua; insira uma movimentação de venda por item; diminua o estoque com um UPDATE atômico protegido por CHECK (quantity >= 0). Qualquer falha desfaz tudo. Teste os caminhos de envio duplo e de estoque insuficiente e confirme que movimentações e estoque batem depois de cada execução.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Usa update de status condicionado, movimentações e mudança atômica de estoque numa transação
- J: Explica idempotência e por que as restrições sustentam a lógica
- V: Testa envio duplo e estoque insuficiente
- S: Retorna um erro claro em vez de um envio parcial

**Erros comuns**

- Conferir o status na aplicação e depois atualizar sem condição

**Aprofundamento:** O que quem chamou deve ver quando o estoque é insuficiente?

### TM21 · Explicar um relatório de receita para alguém não técnico

Dificuldade: Intermediária · Senioridade recomendada: Mid-level.

Referências curriculares: [Análises com window functions](../../projects/window-analytics/README.pt-BR.md) · [Relatórios de vendas e estoque](../../projects/sales-stock-reports/README.pt-BR.md)

**Pergunta:** Seu relatório de participação na receita diz que Office Supplies representa 33,2% da receita. Um gerente pergunta por que as participações somam 99,9%. Explique sua resposta.

**Resposta modelo:** Cada participação é arredondada a uma casa decimal separadamente, então as partes arredondadas não precisam somar exatamente 100%; os valores sem arredondamento somam. Explique a regra usada (pedidos não cancelados, preços no momento da venda), ofereça valores exatos ou um método de arredondamento que preserve o total se o relatório exigir e mostre o total base para o gerente poder conferir. Evite jargão como window functions na explicação.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Explica corretamente o arredondamento independente
- J: Explicita as regras de negócio por trás dos números
- V: Fornece o total base para conciliação
- S: Comunica com clareza, sem jargão nem ajustes manuais

**Erros comuns**

- Ajustar uma categoria manualmente para o total chegar a 100%

**Aprofundamento:** Como você conferiria o relatório contra os dados brutos?

### TM22 · Conciliar duas fontes de dados com operações de conjunto

Dificuldade: Intermediária · Senioridade recomendada: Mid-level.

Referências curriculares: [UNION, INTERSECT e EXCEPT](../../modules/m04/set-operations/README.pt-BR.md) · [Semi-joins e anti-joins](../../modules/m04/semi-anti-joins/README.pt-BR.md)

**Pergunta:** Os sistemas de armazém e de vendas exportam cada um uma lista de IDs de produtos vendidos ontem. Explique como você encontraria as diferenças em SQL.

**Resposta modelo:** Carregue as duas em tabelas e rode EXCEPT nos dois sentidos: vendas EXCEPT armazém mostra produtos vendidos mas não movimentados, e armazém EXCEPT vendas mostra o inverso; INTERSECT mostra as correspondências. EXCEPT remove duplicatas, então compare quantidades com um FULL JOIN ou com contagens agregadas por produto quando as duplicatas importarem. NOT EXISTS dá o mesmo anti-join e permite retornar colunas extras.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Usa EXCEPT nos dois sentidos e INTERSECT corretamente
- J: Explica a remoção de duplicatas e quando comparar contagens
- V: Valida com uma diferença conhecida plantada nos dados de teste
- S: Reporta as diferenças aos donos dos dois sistemas em vez de corrigir um lado em silêncio

**Erros comuns**

- Conferir só um sentido da diferença

**Aprofundamento:** O que você faria se o mesmo produto aparecesse duas vezes numa exportação?

### TM23 · Montar um resumo em formato de pivô

Dificuldade: Intermediária · Senioridade recomendada: Mid-level.

Referências curriculares: [Agregação condicional](../../modules/m03/conditional-aggregation/README.pt-BR.md) · [Construindo relatórios de resumo](../../modules/m03/summary-reports/README.pt-BR.md)

**Pergunta:** Um gerente quer uma linha por cliente com colunas para as contagens de pedidos enviados, pendentes e cancelados. Explique como você escreveria isso de forma portável.

**Resposta modelo:** Agrupe por cliente e use agregação condicional: sum(CASE WHEN status = 'shipped' THEN 1 ELSE 0 END) AS shipped, e o mesmo para os outros status. Isso funciona nos dois motores; o PostgreSQL e o SQLite 3.30+ também aceitam count(*) FILTER (WHERE status = 'shipped'). Comece por customers com um LEFT JOIN para clientes sem pedidos mostrarem zeros e confira que as três colunas somam a contagem de pedidos por cliente.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Escreve a agregação condicional corretamente e menciona FILTER
- J: Escolhe a forma portável e inclui clientes sem pedidos
- V: Confere que as colunas somam o total por cliente
- S: Avisa que status novos exigem mudança no relatório

**Erros comuns**

- Rodar três consultas separadas e juntá-las manualmente

**Aprofundamento:** O que acontece com o relatório se um status novo for adicionado?

### TM24 · Comparar uma subconsulta correlacionada com um join

Dificuldade: Intermediária · Senioridade recomendada: Mid-level.

Referências curriculares: [Subqueries correlacionadas](../../modules/m05/correlated-subqueries/README.pt-BR.md) · [Joins com agregação](../../modules/m04/joins-with-aggregation/README.pt-BR.md)

**Pergunta:** Uma consulta lista cada cliente com SELECT name, (SELECT max(ordered_on) FROM orders o WHERE o.customer_id = c.customer_id) FROM customers c. Explique como funciona e quando você a reescreveria.

**Resposta modelo:** A subconsulta é correlacionada: logicamente roda uma vez por cliente usando o customer_id daquela linha e retorna NULL para clientes sem pedidos. Ela é clara e correta, e com um índice em orders(customer_id, ordered_on) cada busca é barata. Quando são necessários vários valores por cliente, ou o plano mostra varreduras repetidas, um LEFT JOIN com uma tabela derivada agregada (uma linha por cliente) calcula tudo numa passada. Reescreva só com evidência do plano e confira que os resultados batem, inclusive para clientes sem pedidos.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Explica a avaliação por linha e o NULL para clientes sem pedidos
- J: Compara legibilidade, indexação e uma reescrita em uma passada
- V: Usa o plano e uma comparação de resultados como evidência
- S: Evita reescritas prematuras de consultas claras e corretas

**Erros comuns**

- Reescrever com INNER JOIN e perder clientes sem pedidos

**Aprofundamento:** Qual índice tornaria a versão correlacionada eficiente?

## Senior

### TS01 · Escolher uma estratégia de isolamento para uma regra de reserva

Dificuldade: Avançada · Senioridade recomendada: Senior.

Referências curriculares: [Níveis de isolamento e anomalias](../../modules/m07/isolation-levels/README.pt-BR.md) · [Bloqueios e concorrência](../../modules/m07/locking-concurrency/README.pt-BR.md)

**Pergunta:** Uma regra diz que pelo menos um armazém precisa ficar aberto. Dois gerentes fecham armazéns diferentes no mesmo instante e ambos têm sucesso. Explique a anomalia e como você imporia a regra no PostgreSQL.

**Resposta modelo:** Isso é write skew: cada transação lê um snapshot com dois armazéns abertos, escreve uma linha diferente, e nenhum conflito de linha é detectado sob READ COMMITTED ou REPEATABLE READ. Opções: rodar a verificação e o update sob SERIALIZABLE e repetir em falha de serialização; bloquear as linhas de que a verificação depende com SELECT ... FOR UPDATE em todos os armazéns abertos; ou serializar a operação com um advisory lock ou uma única linha de guarda. Escolha pela contenção e complexidade e teste com duas sessões concorrentes.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Nomeia write skew e explica por que o isolamento por snapshot não o detecta
- J: Compara SERIALIZABLE com repetição, bloqueios explícitos e linha de guarda
- V: Reproduz a corrida com duas sessões antes e depois da correção
- S: Limita as repetições e informa um conflito claro ao usuário

**Erros comuns**

- Supor que REPEATABLE READ evita toda anomalia

**Aprofundamento:** O que a aplicação precisa fazer quando o SERIALIZABLE aborta uma transação?

### TS02 · Investigar uma consulta que ficou lenta de um dia para o outro

Dificuldade: Avançada · Senioridade recomendada: Senior.

Referências curriculares: [Estatísticas e manutenção](../../modules/m09/statistics-maintenance/README.pt-BR.md) · [Lendo planos de execução](../../modules/m09/execution-plans/README.pt-BR.md)

**Pergunta:** Um relatório do PostgreSQL que levava 200 ms agora leva 20 s depois de uma carga grande de dados. Nada no código mudou. Explique como você investigaria e corrigiria isso.

**Resposta modelo:** Compare o plano atual com um plano bom conhecido usando EXPLAIN (ANALYZE, BUFFERS) numa cópia ou numa consulta segura somente leitura. Depois de uma carga em massa as estatísticas costumam estar desatualizadas, então as estimativas ficam longe das linhas reais e o planejador escolhe um join ou varredura ruim; rodar ANALYZE nas tabelas afetadas costuma restaurar o plano. Confira também inchaço das tabelas e atividade do autovacuum, nova distorção nos dados e índices ausentes. Mude uma coisa por vez, meça de novo e acrescente ANALYZE ao procedimento de carga para não se repetir.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Liga erros de estimativa a estatísticas desatualizadas e mudanças de plano
- J: Prioriza hipóteses e muda uma variável por vez
- V: Mede antes e depois com a mesma consulta e os mesmos dados
- S: Corrige o processo, não só o incidente, e comunica a causa

**Erros comuns**

- Adicionar índices aleatoriamente até ficar mais rápido

**Aprofundamento:** Como você evitaria a mesma regressão depois da próxima carga?

### TS03 · Planejar uma mudança de schema sem parada

Dificuldade: Avançada · Senioridade recomendada: Senior.

Referências curriculares: [Migração e refatoração de schema](../../projects/schema-migration-refactoring/README.pt-BR.md) · [Fundamentos de migração de schema](../../modules/m06/schema-migrations/README.pt-BR.md)

**Pergunta:** Você precisa renomear customers.name para full_name no PostgreSQL enquanto duas versões da aplicação rodam durante um deploy gradual. Explique seu plano.

**Resposta modelo:** Um rename direto quebra a versão antiga na hora. Use expandir e contrair: adicione full_name e mantenha-a sincronizada com name para todos os escritores, inclusive instâncias antigas que não conhecem full_name: um trigger que copia name em inserts e updates faz isso, enquanto gravações duplas só a partir da nova versão deixam inserts e updates da versão antiga sem sincronizar. Preencha as linhas existentes em lotes, reconcilie as linhas que ainda divergem e então mude as leituras para full_name e, quando nenhuma versão antiga estiver rodando, pare de gravar name e remova-a numa release posterior. Cada etapa é compatível com a anterior e reversível, usa bloqueios curtos e é verificada comparando as duas colunas antes da etapa de contração.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Descreve as etapas de expandir, migrar, alternar e contrair
- J: Explica a compatibilidade entre versões e a duração dos bloqueios
- V: Verifica que as colunas batem antes de remover a antiga
- S: Mantém cada etapa reversível e coordenada com o deploy

**Erros comuns**

- Renomear e implantar ao mesmo tempo, aceitando erros durante a implantação
- Gravar em dobro só a partir da nova versão e mudar as leituras enquanto instâncias antigas ainda gravam

**Aprofundamento:** Como você preencheria uma tabela grande sem bloqueios longos?

### TS04 · Provar uma melhoria de desempenho

Dificuldade: Avançada · Senioridade recomendada: Senior.

Referências curriculares: [Otimização de desempenho de consultas](../../projects/query-performance-tuning/README.pt-BR.md) · [Índices compostos e de cobertura](../../modules/m09/composite-indexes/README.pt-BR.md)

**Pergunta:** Um pull request reescreve uma consulta de relatório e adiciona dois índices, afirmando que fica 10× mais rápida. Como revisor, explique que evidência você pediria antes de aprovar.

**Resposta modelo:** Primeiro, correção: a consulta nova precisa retornar exatamente as mesmas linhas em dados representativos, conferidas de um jeito que preserve duplicatas, porque o EXCEPT simples as remove e aceitaria uma reescrita que muda quantas vezes uma linha aparece: use EXCEPT ALL nos dois sentidos no PostgreSQL ou, em qualquer motor, agrupe cada resultado por todas as colunas com count(*) e compare essas linhas agrupadas com EXCEPT nos dois sentidos, ou compare as saídas completas ordenadas. Inclua casos-limite como NULLs e empates. Depois, desempenho: planos e tempos de antes e depois em volumes realistas, execuções repetidas com cache quente e frio e o custo de escrita dos índices novos nas inserções. Pergunte qual índice realmente ajuda, remova o outro e registre o método de medição para poder ser repetido.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Exige equivalência de resultados mais planos e tempos
- J: Pondera ganhos de leitura contra custo de escrita e manutenção
- V: Pede medições repetíveis com dados realistas
- S: Dá feedback de revisão acionável em vez de uma rejeição genérica

**Erros comuns**

- Aprovar com base num único tempo medido no notebook do desenvolvedor
- Provar equivalência com EXCEPT simples, que esconde uma mudança na contagem de duplicatas

**Aprofundamento:** Como você conferiria que os índices novos não deixam a tarefa de importação mais lenta?

### TS05 · Desenhar uma camada segura de acesso a dados

Dificuldade: Avançada · Senioridade recomendada: Senior.

Referências curriculares: [Camada segura de acesso a dados](../../projects/secure-data-access-layer/README.pt-BR.md) · [Roles e privilégios](../../modules/m10/roles-privileges/README.pt-BR.md)

**Pergunta:** Você está desenhando como três serviços acessam um banco PostgreSQL com dados de clientes. Explique os controles que você colocaria.

**Resposta modelo:** Uma role por serviço com só as concessões necessárias, objetos de propriedade de uma role separada de migração e nenhum superusuário compartilhado. As aplicações usam só consultas parametrizadas; identificadores dinâmicos vêm de listas permitidas. Credenciais vêm de um cofre de segredos, são trocadas e nunca aparecem em logs. Tabelas sensíveis podem usar views ou segurança em nível de linha para limitar colunas e linhas. As conexões usam TLS, os acessos são registrados, os backups são protegidos e testados, e cada controle é conferido com um teste de que uma ação negada realmente falha.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Cobre roles, parâmetros, segredos, limites de linha ou coluna e transporte
- J: Explica defesa em profundidade e privilégio mínimo
- V: Testa cada controle com uma ação que precisa ser negada
- S: Inclui auditoria, troca de credenciais e resposta a incidentes

**Erros comuns**

- Confiar no perímetro da rede e compartilhar uma role poderosa

**Aprofundamento:** Como você limitaria quais colunas o serviço de suporte pode ler?

### TS06 · Definir uma estratégia de backup e recuperação

Dificuldade: Avançada · Senioridade recomendada: Senior.

Referências curriculares: [Backup e restauração](../../modules/m10/backup-restore/README.pt-BR.md) · [Dados sensíveis e privacidade](../../modules/m10/data-privacy/README.pt-BR.md)

**Pergunta:** O negócio diz que perder mais de uma hora de pedidos é inaceitável e que o sistema precisa voltar em até quatro horas. Explique a estratégia de backup e recuperação que você proporia para o PostgreSQL.

**Resposta modelo:** Traduza os requisitos em metas: objetivo de ponto de recuperação de uma hora e objetivo de tempo de recuperação de quatro horas. Um pg_dump noturno sozinho não atende um RPO de uma hora, então acrescente backups base retidos com arquivamento contínuo de WAL para recuperação a um ponto no tempo, guardados fora do servidor e criptografados; isso permite restaurar até pouco antes de um DELETE acidental. Uma réplica por streaming ajuda o RTO de quatro horas como medida de disponibilidade, mas não é backup: ela repete o mesmo erro em segundos, então complementa o arquivo e nunca o substitui. Documente o procedimento de restauração, ensaie-o regularmente num servidor descartável e cronometre, monitore as tarefas de backup e aplique regras de retenção e privacidade às cópias.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Associa os requisitos a RPO e RTO e a técnicas adequadas
- J: Explica por que dumps, arquivamento de WAL e réplicas servem a objetivos diferentes
- V: Ensaia e cronometra restaurações para provar o RTO
- S: Protege e retém as cópias conforme a política

**Erros comuns**

- Tratar uma réplica como backup que protege contra exclusões acidentais

**Aprofundamento:** Por que uma réplica não protege você de um DELETE por engano?

### TS07 · Revisar um modelo de dados para uma funcionalidade nova

Dificuldade: Avançada · Senioridade recomendada: Senior.

Referências curriculares: [Revisando um modelo de dados](../../modules/m08/model-review/README.pt-BR.md) · [Dos requisitos às entidades](../../modules/m08/requirements-to-entities/README.pt-BR.md)

**Pergunta:** Uma equipe propõe adicionar devoluções: uma tabela returns com order_id, uma coluna de itens em texto livre e um valor de reembolso. Explique como você revisaria esse modelo.

**Resposta modelo:** Comece pelas perguntas que o negócio precisa responder: quais unidades de quais linhas de pedido foram devolvidas, por quê, quando e quanto foi reembolsado. Itens em texto livre não podem ser validados nem usados em relatórios, então modele return_items referenciando a linha do pedido (order_id, product_id) com quantidade, mais restrições de que a quantidade devolvida não excede a vendida e que reembolsos não são negativos. Decida como devoluções afetam as movimentações de estoque, registre motivos como lista controlada e teste o modelo com consultas de exemplo antes de aprovar.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Propõe itens de devolução por linha com chaves e restrições
- J: Deriva o modelo das perguntas de negócio e do impacto no estoque
- V: Testa o modelo com consultas de exemplo e inserções inválidas
- S: Dá à equipe feedback construtivo e priorizado

**Erros comuns**

- Revisar só nomes e tipos, não as perguntas que o modelo precisa responder

**Aprofundamento:** Qual regra aqui não pode ser expressa como um CHECK simples, e como você a imporia?

### TS08 · Planejar uma migração do SQLite para o PostgreSQL

Dificuldade: Avançada · Senioridade recomendada: Senior.

Referências curriculares: [SQLite e PostgreSQL](../../modules/m00/sqlite-and-postgresql/README.pt-BR.md) · [Módulo sqlite3 do Python (opcional)](../../modules/m10/python-sqlite3/README.pt-BR.md)

**Pergunta:** Uma aplicação superou o SQLite e precisa migrar para o PostgreSQL. Explique os riscos que você procuraria e como validaria a migração.

**Resposta modelo:** Procure valores que o SQLite aceitou e o PostgreSQL rejeita (afinidade de tipos, texto em colunas numéricas, datas inválidas), restrições declaradas mas não impostas, como chaves estrangeiras sem o pragma, diferenças em funções e tratamento de datas, LIKE sensível a maiúsculas e collation, divisão inteira e AUTOINCREMENT versus colunas identity. Analise os dados primeiro, converta com um script explícito, rode as consultas da aplicação nos dois motores comparando resultados, concilie contagens e checksums por tabela e planeje um ensaio e uma janela de rollback.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Lista diferenças concretas entre motores que afetam dados e consultas
- J: Planeja análise dos dados, conversão explícita e um ensaio
- V: Valida com comparação de resultados e conciliação por tabela
- S: Mantém um caminho de rollback e comunica o plano de corte

**Erros comuns**

- Supor que um dump de um motor carrega sem mudanças no outro

**Aprofundamento:** Qual consulta você rodaria primeiro para encontrar dados que o PostgreSQL vai rejeitar?

### TS09 · Tratar deadlocks em produção

Dificuldade: Avançada · Senioridade recomendada: Senior.

Referências curriculares: [Bloqueios e concorrência](../../modules/m07/locking-concurrency/README.pt-BR.md) · [Processamento de pedidos com transações](../../projects/order-processing-transactions/README.pt-BR.md)

**Pergunta:** Os logs do PostgreSQL mostram deadlocks ocasionais entre a tarefa de envio de pedidos e uma tarefa de atualização de preços. Explique como você os diagnosticaria e reduziria.

**Resposta modelo:** A entrada de deadlock no log nomeia os dois processos, os comandos e as linhas bloqueadas; use-a para descobrir quais linhas cada tarefa bloqueia e em que ordem. Deadlocks surgem ao obter os mesmos bloqueios em ordens opostas, então faça as duas tarefas bloquearem linhas numa ordem consistente, como product_id crescente, mantenha transações curtas e divida updates grandes em lotes. O PostgreSQL aborta uma das transações, então a aplicação precisa repeti-la um número limitado de vezes. Monitore a contagem de deadlocks para confirmar a correção.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Explica a ordem dos bloqueios como causa e lê o log de deadlock
- J: Propõe ordem consistente, transações curtas e lotes
- V: Monitora a taxa de deadlocks antes e depois da mudança
- S: Adiciona repetições limitadas e evita mascarar o problema

**Erros comuns**

- Aumentar os timeouts de bloqueio e esperar que os deadlocks sumam

**Aprofundamento:** Como você reproduziria o deadlock num teste?

### TS10 · Resolver números conflitantes entre dois relatórios

Dificuldade: Avançada · Senioridade recomendada: Senior.

Referências curriculares: [Armadilhas de agrupamento](../../modules/m03/grouping-pitfalls/README.pt-BR.md) · [Relatórios de vendas e estoque](../../projects/sales-stock-reports/README.pt-BR.md)

**Pergunta:** Financeiro e Vendas apresentam totais de receita diferentes para janeiro a partir do mesmo banco. Explique como você encontraria a causa e chegaria a um número único.

**Resposta modelo:** Obtenha as duas consultas e compare as definições: quais status contam, se as datas usam a data do pedido ou do envio, preço da venda versus preço atual, fuso horário e limites do período, e joins que perdem ou duplicam linhas. Concilie passo a passo a partir de um total base comum, por exemplo calculando os dois totais por pedido e listando os pedidos em que diferem. Combine uma definição documentada com as duas equipes, implemente-a uma vez, por exemplo como view, e mantenha uma verificação de conciliação.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Lista as diferenças de definição que costumam explicar as lacunas
- J: Concilia por pedido a partir de uma base comum
- V: Mantém uma verificação automática de conciliação depois do acordo
- S: Facilita o acordo e documenta a definição de forma neutra

**Erros comuns**

- Escolher o número da equipe mais sênior

**Aprofundamento:** Como você evitaria que as definições voltassem a divergir?

### TS11 · Remover com segurança uma tabela não usada

Dificuldade: Avançada · Senioridade recomendada: Senior.

Referências curriculares: [Removendo objetos com segurança](../../modules/m06/dropping-safely/README.pt-BR.md) · [Fundamentos de migração de schema](../../modules/m06/schema-migrations/README.pt-BR.md)

**Pergunta:** Uma tabela legada parece não ser usada e a equipe quer removê-la hoje. Explique o processo que você seguiria.

**Resposta modelo:** Prove que ela não é usada antes de excluir qualquer coisa: busque no código e nos scripts, confira views, chaves estrangeiras e funções dependentes (o PostgreSQL recusa DROP sem CASCADE quando há objetos dependentes) e observe estatísticas de acesso ou logs durante um ciclo completo do negócio. Depois faça backup da tabela, revogue o acesso ou renomeie-a por um período de carência para qualquer usuário oculto falhar de forma visível e remova-a numa migração revisada depois desse período. Nunca use CASCADE sem ler o que ele removeria.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Confere código, dependências e evidências de acesso antes de remover
- J: Usa um período de carência reversível em vez de remover na hora
- V: Mantém um backup e verifica que nada quebra durante a carência
- S: Questiona o prazo com um plano claro e de baixo risco

**Erros comuns**

- Remover com CASCADE para passar pelo erro de dependência

**Aprofundamento:** Que evidência convenceria você de que a tabela realmente não é usada?

### TS12 · Fazer uma busca lenta escalar

Dificuldade: Avançada · Senioridade recomendada: Senior.

Referências curriculares: [Predicados compatíveis com índices](../../modules/m09/index-friendly-predicates/README.pt-BR.md) · [Índices B-tree](../../modules/m09/btree-indexes/README.pt-BR.md)

**Pergunta:** O suporte busca produtos com WHERE lower(name) LIKE '%' || ? || '%' e a busca fica mais lenta conforme o catálogo cresce. Explique suas opções no SQLite e no PostgreSQL.

**Resposta modelo:** Um curinga no início e uma função sobre a coluna impedem um índice B-tree comum de restringir a busca, então toda linha é varrida. Se busca por prefixo for aceitável, indexe a expressão lower(name): o PostgreSQL pode usá-la em lower(name) LIKE 'abc%' quando o índice usa text_pattern_ops ou collation C, enquanto o SQLite a usa no intervalo lower(name) >= 'abc' AND lower(name) < 'abd', mas não com LIKE. Para manter o comportamento atual de substring arbitrária, use indexação por trigramas: pg_trgm com índice GIN no PostgreSQL e uma tabela FTS5 com tokenize='trigram' no SQLite (3.34+, padrões de pelo menos três caracteres). A busca de texto completo por tokens (tsvector, ou FTS5 com o tokenizador padrão) é outro comportamento: ela casa palavras, então 'abl' não encontra 'cable'; ofereça-a só se o suporte concordar que busca por palavras é o que precisa. Escolha pelo comportamento de busca de que os usuários realmente precisam e compare planos e tempos em tamanho realista.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Explica por que o predicado impede o uso de um índice B-tree
- J: Compara por motor as opções de expressão, trigramas e tokens e seu comportamento
- V: Mede planos e tempos em tamanho realista
- S: Esclarece as necessidades dos usuários e mantém a consulta parametrizada

**Erros comuns**

- Adicionar um índice simples em name e esperar que a busca por substring o use
- Trocar a busca por substring por busca de texto completo por tokens sem avisar os usuários que o comportamento muda

**Aprofundamento:** O que você perguntaria ao suporte antes de escolher entre busca por prefixo e por substring?

## Navegação

[Guia](../../docs/localized/README.pt-BR.md) · [Anterior: Exercícios SQL](../../exercises/README.pt-BR.md) · [Próximo: Simulado Junior](../../interviews/mocks/junior/README.pt-BR.md)
