# Simulado Senior

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

- Concluir um simulado Senior de 60 minutos com autoavaliação
- Conduzir decisões sobre concorrência, acesso a dados e recuperação de incidentes num simulado de 60 minutos

## Pré-requisitos

[Quizzes Senior](../../../quizzes/senior/README.pt-BR.md) · [Perguntas de entrevista técnica](../../../interviews/questions/README.pt-BR.md)

## Instruções

Faça o simulado sozinho ou com uma pessoa como entrevistadora e respeite a agenda. Responda em voz alta ou por escrito usando só o cenário e o dataset fictício de prática; se testar SQL, use um banco descartável, nunca um real. Leia só o cenário e as rodadas antes de responder; as notas abaixo são para a pessoa entrevistadora, ou para você depois de responder. Quem entrevista faz a pergunta de cada rodada e o aprofundamento dentro do tempo da rodada, esclarece sem dar a resposta nem mudar os fatos e registra evidências para cada nota. Quando o tempo de uma rodada acabar, siga em frente; o que ficar sem resposta vale 0.

[Catálogo canônico](../../../curriculum/mock-catalog.json) · [Especificação técnica](../../../docs/specs/mock-interviews/README.pt-BR.md)

## Cenário

Você é a pessoa sênior responsável pelo banco PostgreSQL de produção da loja fictícia, com arquivamento contínuo de WAL e backups base. Vários serviços e uma equipe de análise dependem dele; explique decisões, riscos e evidências como faria para sua equipe.

Dificuldade: Avançada · Senioridade recomendada: Senior.

## Agenda

- Abertura · 5 min
- MS01-R1 · Vender a última unidade · 15 min
- MS01-R2 · Acesso SQL direto para analistas · 15 min
- MS01-R3 · Recuperar de um update em massa errado · 20 min
- Encerramento · 5 min

**Total: 60 min**

## Rodadas

### MS01-R1 · Vender a última unidade (15 min)

Referências curriculares: [Níveis de isolamento e anomalias](../../../modules/m07/isolation-levels/README.pt-BR.md) · [Bloqueios e concorrência](../../../modules/m07/locking-concurrency/README.pt-BR.md) · [Processamento de pedidos com transações](../../../projects/order-processing-transactions/README.pt-BR.md) · [Trade-offs da desnormalização](../../../modules/m08/denormalization/README.pt-BR.md)

**Pergunta:** O estoque é a soma de stock_movements por produto e armazém. O serviço de envio confere que a soma é pelo menos a quantidade e então insere um movimento de venda negativo, em READ COMMITTED. Dois pedidos da última unidade são enviados no mesmo instante e o estoque fica em -1. Explique por que e como você corrigiria.

**Aprofundamento:** Você escolhe SERIALIZABLE. O que o serviço de envio precisa fazer agora?

### MS01-R2 · Acesso SQL direto para analistas (15 min)

Referências curriculares: [Roles e privilégios](../../../modules/m10/roles-privileges/README.pt-BR.md) · [Dados sensíveis e privacidade](../../../modules/m10/data-privacy/README.pt-BR.md) · [Views](../../../modules/m06/views/README.pt-BR.md) · [Como uma consulta é executada](../../../modules/m09/query-execution/README.pt-BR.md)

**Pergunta:** A equipe de análise pede acesso SQL direto à produção para montar relatórios ad hoc, incluindo e-mails de clientes. Explique o que você forneceria e o que recusaria.

**Aprofundamento:** O marketing precisa dos e-mails dos clientes que compraram cabos para uma campanha. Como você lida com isso?

### MS01-R3 · Recuperar de um update em massa errado (20 min)

Referências curriculares: [Backup e restauração](../../../modules/m10/backup-restore/README.pt-BR.md) · [Transações e ACID](../../../modules/m07/transactions/README.pt-BR.md) · [Fundamentos de migração de schema](../../../modules/m06/schema-migrations/README.pt-BR.md) · [Migração e refatoração de schema](../../../projects/schema-migration-refactoring/README.pt-BR.md)

**Pergunta:** Um script de migração definiu category_id = 1 em todos os produtos em produção há 40 minutos. Os pedidos continuam chegando e as páginas de produtos estão erradas. Conduza a resposta: o que você faz primeiro, como repara os dados e o que muda depois?

**Aprofundamento:** Suponha que não há arquivo de WAL, só o pg_dump da noite passada. O que muda?

## Notas para a pessoa entrevistadora

Leia depois de responder. A resposta modelo é uma boa resposta, não a única: aceite raciocínios tecnicamente equivalentes e justificados.

### MS01-R1 · Vender a última unidade

**Resposta modelo:** As duas transações leem a soma 1 antes que qualquer uma faça commit, e cada uma insere uma linha nova, então não há conflito de linha para o banco detectar; REPEATABLE READ também não ajuda, porque cada transação mantém o próprio snapshot. O CHECK quantity <> 0 restringe linhas isoladas, não o total. Opções: serializar os escritores de um produto bloqueando sua linha em products com SELECT ... FROM products WHERE product_id = ? FOR UPDATE antes de ler a soma, o que é mais grosso que por armazém e só funciona se todo escritor de movimentos fizer o mesmo; rodar a checagem e o insert em SERIALIZABLE e repetir em falhas de serialização; ou manter uma tabela de saldo por produto e armazém atualizada de forma atômica com UPDATE ... SET quantity = quantity - ? WHERE ... AND quantity >= ?, conferindo a quantidade de linhas afetadas, com um CHECK (quantity >= 0) e uma reconciliação com os movimentos. Escolha pela contenção e por quantos caminhos de código gravam estoque, e prove a correção com duas sessões concorrentes.

**Resposta esperada ao aprofundamento:** Repetir a transação inteira no SQLSTATE 40001 um número limitado de vezes, mantê-la curta e sem efeitos externos, como e-mails, até o commit, e monitorar a taxa de repetições.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Explica a corrida como uma leitura seguida de insert sem conflito de linha
- J: Compara bloqueio, SERIALIZABLE e tabela de saldo por contenção e caminhos de código
- V: Reproduz a corrida com duas sessões e acrescenta uma checagem de invariante do estoque
- S: Planeja repetições e monitoramento e mantém efeitos colaterais fora da transação

**Erros comuns**

- Subir o nível de isolamento para REPEATABLE READ, ou contar com um CHECK em stock_movements, e supor que a corrida acabou

### MS01-R2 · Acesso SQL direto para analistas

**Resposta modelo:** Recuse credenciais compartilhadas da aplicação, posse dos objetos e privilégios de escrita. Forneça um role dedicado somente leitura, um login por analista, concedido por meio de um role de grupo, de preferência numa réplica de leitura ou cópia de relatórios para que consultas pesadas não deixem a loja lenta; uma réplica serve aqui porque o objetivo é isolar carga, não fazer backup. Conceda SELECT em views de relatório em vez das tabelas base, e deixe o e-mail fora dessas views, expondo customer_id como chave pseudônima, para que os dados pessoais fiquem na origem. Defina um statement_timeout para o role, registre os acessos e combine definições compartilhadas, como quais status contam como receita, nas views. Verifique entrando como o role e mostrando que escritas, leituras das tabelas base e acesso ao e-mail falham.

**Resposta esperada ao aprofundamento:** Confirmar o propósito, a aprovação e as regras de consentimento, entregar só as colunas necessárias por meio de uma extração ou acesso revisado e com prazo, registrar e combinar quando será excluído.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Projeta um role somente leitura, views de relatório e isolamento de carga
- J: Justifica privilégio mínimo, minimização de dados e por que uma réplica serve a essa necessidade
- V: Prova que ações negadas falham ao entrar como o role
- S: Mantém os dados pessoais fora de alcance e explica os limites aos analistas

**Erros comuns**

- Compartilhar as credenciais da aplicação ou conceder SELECT em todas as tabelas, incluindo e-mails de clientes

### MS01-R3 · Recuperar de um update em massa errado

**Resposta modelo:** Primeiro contenha o dano: interrompa o deploy e qualquer tarefa que possa rodar o script de novo e avise as pessoas afetadas, sem improvisar mais escritas. Avalie o escopo: só products.category_id mudou, enquanto os pedidos novos estão corretos e precisam ser mantidos. Restaurar o banco inteiro para antes do script perderia 40 minutos de pedidos, então não restaure por cima da produção. Em vez disso, use a recuperação a um ponto no tempo para restaurar o arquivo num servidor separado num momento logo antes do comando errado, extraia (product_id, category_id) e compare com a produção: só category_id deve diferir, e produtos criados ou alterados legitimamente desde então exigem uma decisão. Carregue a extração numa tabela de staging e aplique um UPDATE ... FROM revisado a partir dela numa transação, confira que a quantidade de linhas afetadas bate com o número esperado e que as contagens por categoria batem com um relatório de antes do incidente, e então faça commit. Depois, faça uma revisão sem culpados: migrações testadas numa cópia, rodadas numa transação com checagem da quantidade esperada de linhas, revisadas, e ensaios de restauração em dia.

**Resposta esperada ao aprofundamento:** Restaurar o dump num servidor separado e usá-lo do mesmo jeito, mas produtos criados ou recategorizados desde a noite passada não estão nele; reconcilie-os com logs da aplicação, o histórico de migrações ou o time de produto, e declare abertamente a incerteza restante.

**Âncoras de avaliação (0–2 pontos cada)**

- C: Contém o dano, delimita o escopo e repara só a coluna afetada
- J: Explica por que uma restauração a um ponto no tempo separada é melhor que restaurar por cima da produção
- V: Confere as linhas afetadas e as contagens por categoria antes de confirmar o reparo
- S: Comunica durante o incidente e conduz uma revisão sem culpados com mudanças concretas

**Erros comuns**

- Restaurar o banco inteiro por cima da produção, perdendo os pedidos feitos desde que o script rodou

## Avaliação humana

Avaliação apenas humana. Em cada rodada, pontue C correção técnica, J justificativa e trade-offs, V verificação e evidências, e S segurança e comunicação com 0 (ausente ou errado), 1 (parcialmente correto, com uma lacuna relevante) ou 2 (completo e fundamentado), usando as âncoras da rodada. Cada rodada vale 0–8 e a sessão 0–24: 21–24 satisfatório, 15–20 revisar, 0–14 insuficiente. Uma proposta criticamente insegura, como uma escrita não testada ou sem proteção em dados de produção, restaurar por cima da produção perdendo dados, expor dados pessoais ou um segredo, conceder posse ou direitos de superusuário, ou apresentar evidências que não foram coletadas, torna a sessão insuficiente qualquer que seja a nota; registre o motivo e a alternativa segura e mantenha a nota bruta. Abertura, encerramento e aprofundamentos não somam pontos. É prática, não um corretor automático, uma certificação nem uma promessa de contratação.

### Folha de pontuação

| Rodada | C | J | V | S | Total |
| --- | --- | --- | --- | --- | --- |
| MS01-R1 |  |  |  |  | /8 |
| MS01-R2 |  |  |  |  | /8 |
| MS01-R3 |  |  |  |  | /8 |
| Total |  |  |  |  | /24 |

## Feedback

Nos minutos de encerramento, registre um ponto forte e uma lacuna, cada um com a rodada e a âncora como evidência; uma melhoria concreta ligada a uma referência curricular acima; as notas C/J/V/S, o total e qualquer veto com sua alternativa segura; e uma data para repetir o simulado com a mesma rubrica e conferir o progresso.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: Simulado Mid-level](../../../interviews/mocks/mid/README.pt-BR.md)
