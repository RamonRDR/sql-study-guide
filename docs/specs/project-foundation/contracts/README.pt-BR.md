# Contratos preliminares da fundação

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Status: 0.1.0 aceito na Sprint 01D (PR #2); 0.2.0 aceito na Sprint 02 (PR #3); inalterado nas Sprints 03 a 05. Sem integração ativa. As seções 1–8 mantêm o desenho 0.1.0; as mudanças 0.2.0 abaixo prevalecem onde divergirem.

## 1. Manifesto curricular
Inventário planejado canônico: [manifesto](../../../../curriculum/manifest.json) e [schema](../../../../schemas/curriculum-manifest.schema.json). IDs de módulo M00–M13, IDs estáveis de entrada `mNN.slug-semantico` (substitui o formato `SQL-Mnn-nn` esboçado no discovery da Sprint 00), ordens explícitas iniciando em um. IDs são independentes dos títulos traduzidos; mudar um ID exige migração revisada. A ordem das entradas é de navegação, não afirmação de que toda entrada anterior é obrigatória. Pré-requisitos de módulo são dependências mínimas; os das entradas são IDs anteriores explícitos, podem cruzar módulos e não podem formar ciclos. Títulos e listas de objetivos exigem en, pt-BR e es. Dificuldade e senioridade recomendada são campos independentes. 14 módulos, 122 entradas: 94 aulas (M00–M10), 8 projetos (M11), 12 categorias de referência (M12), 8 entradas de avaliação (M13). Caminhos planejados são reservados, não documentos existentes; nenhum placeholder ou aula é entregue na 01D. O schema 0.1.0 aceita apenas status planejado; uma evolução revisada é necessária antes de materializar aulas.

## 2. Localização
Uma entrada semântica, três caminhos reservados; idiomas e dialetos SQL não multiplicam contagens. Inglês é canônico para identificadores estruturais, não substitui o conteúdo traduzido. Preservar significado e ordem, usar títulos e objetivos próprios de cada idioma e verificar os arquivos reais antes de marcá-los como disponíveis. Caminhos são relativos, canônicos e POSIX. Exigem-se títulos não vazios e a mesma quantidade de objetivos em todos os idiomas; a equivalência semântica ainda exige revisão humana. Colisões sem distinção de maiúsculas, conflitos de prefixo arquivo/diretório e nomes reservados do Windows são rejeitados. Sem links privados do Drive em arquivos públicos.

## 3. Referência SQL
12 categorias de referência com orçamento provisório de 100 operações lógicas (12, 8, 10, 8, 10, 6, 8, 10, 6, 10, 6, 6); o orçamento é planejamento, não 100 operações implementadas. Os registros futuros usarão IDs estáveis de intenção com variantes SQL padrão, SQLite e PostgreSQL, sintaxe, parâmetros, efeitos, formato do resultado, erros, notas de segurança e evidência de compatibilidade. Comportamento não suportado ou divergente entre dialetos é declarado explicitamente; sintaxe parecida não basta para afirmar equivalência. IDs concretos das operações ficam para a sprint de referência.

## 4. Avaliação
Inventário Extended: quizzes 64/64/32, exercícios SQL 12/12/6, perguntas técnicas 24/24/12, projetos 3/3/2, simulados 1/1/1 de 30/45/60 minutos, na ordem Junior/Mid-level/Senior. 253 registros de avaliação mais oito projetos, distintos das oito entradas de navegação de avaliação. Os exercícios serão corrigidos por comparação determinística de resultados em bancos descartáveis; a ordem das linhas só importa quando o enunciado define `ORDER BY`. Bancos de questões, tarefas e rubricas são entregas futuras.

## 5. Dataset de prática
Um único dataset de estoque, fictício e determinístico (categorias, fornecedores, produtos, armazéns, movimentações, clientes, pedidos e itens), apresentado em `m00.inventory-dataset`. Sem pessoas, empresas, dados pessoais ou credenciais reais. Os scripts de schema e carga devem rodar do zero em um arquivo SQLite vazio ou banco em memória e em um banco PostgreSQL descartável, ser idempotentes por recriação e produzir resultados idênticos nos dois motores quando a aula afirmar portabilidade. DDL concreto, tamanho da carga e checksums ficam para a sprint do dataset.

## 6. Compatibilidade
SQLite 3.35 ou superior é principal; PostgreSQL 16 ou superior é secundário. A evidência de smoke registra SO, Python, versão do motor, executável e os comandos fixos exatos. O CI roda SQLite no Ubuntu, Windows e macOS; PostgreSQL no Ubuntu contra um container de serviço 16.x fixado por digest com verificação exata da versão major (`SQL_GUIDE_EXPECT_PG_MAJOR`), além do servidor pré-instalado do runner como ponto de dados adicional de versão mais nova. Rótulo de runner ou sonda de versão não certifica todos os recursos; combinações não testadas continuam não verificadas.

## 7. Limites de execução
Praticar localmente em bancos descartáveis com dados fictícios; sem permissões elevadas obrigatórias, credenciais reais, serviço pago, Docker, SQL do estudante executado em servidor, simulador no navegador, correção ou entrevistador por IA. Python, Git e Terminal não são pré-requisitos do estudante. Os validadores de mantenedor usam apenas a biblioteca padrão do Python e executam comandos fixos. O avaliador do schema curricular implementa apenas o subconjunto de palavras-chave documentado e falha de forma fechada diante de palavras-chave desconhecidas. Não se alega varredura completa de segredos nem certificação de segurança.

## 8. Integração com o Learning Hub
Consumidor confiável independente, contrato versionado e pin/lock exato aprovado; staging e rejeição de IDs inválidos, chaves JSON duplicadas, caminhos inseguros, symlinks/submódulos, conteúdo faltante/extra/alterado, versões não suportadas e referências quebradas. Nunca executar código de um snapshot. Manter o último pin aceito e testar o rollback. Schema final, consumidor, lock por hash e ativação pertencem à Sprint 18 ou posterior; nenhuma alteração no registry, em outros guias, no site ou em releases aqui.

## Verificação
Os três jobs de runner acrescentam o passo de contrato curricular e todos os testes; o job PostgreSQL acrescenta o smoke 16.x fixado. Fixtures negativas são casos sintéticos de mutação, não currículo publicado. Revisão no HEAD exato, auditoria separada, autorização explícita de squash, verificação pós-merge. Nenhum encerramento sem evidência.

## Evolução do contrato 0.2.0

O status do guia é planned com zero entradas publicadas, in-progress com parte delas e published com todas; o status da entrada é planned ou published. Uma entrada publicada exige arquivos UTF-8 exatos, versionados, regulares e não vazios nos três idiomas; uma aula publicada exige também a estrutura controlada descrita na [especificação da Sprint 02](../../getting-started/README.pt-BR.md): título, linha de idiomas, dez seções localizadas isoladas, objetivos iguais aos do manifest e uma linha de navegação. Caminhos planejados devem continuar ausentes, inclusive colisões sem distinção de maiúsculas. Entradas publicadas só podem depender de entradas publicadas. IDs, caminhos, dependências e o inventário Extended não mudam. O dataset de prática v1.0.0 está em `dataset/inventory/`; mudanças posteriores exigem nova versão revisada. Publicado descreve disponibilidade no repositório, não uma release.
