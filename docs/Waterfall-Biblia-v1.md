# BÍBLIA WATERFALL
## Engenharia de ponta a ponta
Guia operacional de projetos de software, automação industrial e robótica

**Edição 1.0 | Dezembro de 2026**

Método de trabalho independente, baseado em princípios de engenharia, gestão da qualidade e segurança. Material original para estudo e adaptação. Não constitui reprodução de uma norma, certificação de conformidade ou habilitação para operar sistemas críticos.

**Princípio central:** uma fase termina quando suas saídas satisfazem os critérios definidos na entrada. O avanço é demonstrado por evidências, não pelo número de arquivos, horas ou testes simulados.

<!-- PAGE -->
# 01 | A escolha do ciclo de vida
Waterfall organiza a execução predominantemente em sequência: requisitos, design, construção, verificação, validação, entrega e operação. A baselining evita que a equipe construa antes de entender o problema. Isso não significa proibir o aprendizado: uma descoberta pode exigir retorno controlado, revisão das decisões e nova aprovação.
## Quando escolher cada abordagem
| Critério | Waterfall | Agile | Híbrido |
|---|---|---|---|
| Incerteza de requisitos | Baixa, escopo verificável | Alta, aprendizado frequente | Núcleo estável, periferia incerta |
| Custo de mudança | Alto; interfaces difíceis de rever | Reversível e incremental | Gate para alterações de alto impacto |
| Feedback de usuários | Marcos de validação | Recorrente, ao fim dos incrementos | Revisões periódicas dentro dos gates |
| Dependências | Entregáveis sequenciados | Fatias verticais entregáveis | Planejamento macro e sprints internos |
| Governança | Aprovação de baselines | Evidência por incremento | Gates e trilha de decisão contínua |
Complexidade ou regulação sozinhas não determinam uma metodologia. Agile pode produzir documentação, rastreabilidade e controles rigorosos; Waterfall pode usar protótipos, testes contínuos e integração frequente. Royce (1970) criticou o perigo de deixar verificação apenas para o final e previu realimentação e prototipagem. A representação estritamente linear é uma simplificação.
## Princípios comuns
- Escolher o ciclo de vida explicitamente; registrar premissas, riscos, capacidade, custo da mudança e disponibilidade de interessados.
- Não dispensar segurança, documentação necessária e critérios de aceite por preferência metodológica.
- Manter o mesmo indicador de resultado quando comparar métodos.
- Em híbridos, permitir sprints de DEV e integração contínua dentro de uma baseline; alteração de requisito obrigatório ainda requer análise de impacto.
> REGRA: Metodologia é um mecanismo de gestão de risco e aprendizagem, não um rótulo de superioridade.

<!-- PAGE -->
# 02 | Fases e portas de decisão
| Fase | Entregável de referência | Gate |
|---|---|---|
| 0. Iniciação | Abertura, valor, limites | G0: estudo autorizado |
| 1. Requisitos | Matriz de requisitos e aceite | G1: baseline de escopo |
| 2. Design | Arquitetura, interfaces e riscos | G2: solução aprovada |
| 3. Implementação | Código, build, componentes | G3: candidato reproduzível |
| 4. Integração e verificação | Matriz executada, defeitos | G4: elegível para aceite |
| 5. Validação e Release | Aceite, pacote, rollback | G5: liberação autorizada |
| 6. Operação e evolução | Indicadores, incidente, mudança | G6: ciclo encerrado ou reaberto |
## Contratos de trabalho
- Definir responsáveis pela saída, aprovador e evidências mínimas antes de começar cada fase.
- Baseline = conjunto identificado por versão e revisão, não documentação imutável. Mudança consciente pode produzir nova baseline.
- Separar intenção de implementação, verificação de especificação e aceitação pelo usuário.
- Em automação, simulador não substitui bancada física; bancada não substitui comissionamento autorizado. O ambiente declarado determina a força da prova.
- Ajustar rigor à criticidade: protótipo educativo exige menos controles que produto clínico ou industrial crítico; nenhum merece evidência inventada.
## Decisão registrada
| Estado | Consequência |
|---|---|
| Aprovado | Próxima fase autorizada |
| Condicionado | Apenas atividades explicitamente permitidas |
| Rejeitado | Corrigir e reavaliar o gate |
| Bloqueado | Resolver dependência; continuar tarefas independentes |
> Nenhuma condição elimina requisito obrigatório crítico, obrigação legal ou autorização necessária. A pessoa que aprova deve ter autoridade sobre o escopo.

<!-- PAGE -->
# 03 | Design / DEV / Release e 5S
A descoberta, implementação e entrega têm espaços de aprovação distintos.
## Estrutura de referência
    projeto/
      README.md
      Design/
        00-iniciacao/       abertura, partes interessadas
        01-requisitos/      escopo, matriz, critérios
        02-arquitetura/      ADR, interfaces, modelos
        03-riscos-seguranca/ controles e decisões
        04-validacao/       estratégia e evidência esperada
        05-decisoes/        alterações e aprovações
      DEV/
        src/                implementação versionada
        tests/              unitários a E2E
        infra/              Docker, lockfiles, scripts
        evidence/           relatórios sem segredos
      Release/
        README.md           política de publicação
        vX.Y.Z/              pacote aprovado, manifesto
## 5S digital adaptado
| Senso | Ação prática | Evidência |
|---|---|---|
| Seiri - Utilização | Inventariar ativos, separar úteis/obsoletos | Retenção decidida |
| Seiton - Ordenação | Pastas, nomes, IDs e owners | Mapa e busca |
| Seiso - Limpeza | Limpar temporários autorizados e segredos | Relatório |
| Seiketsu - Padronização | Templates, revisão e CI | Regras e logs |
| Shitsuke - Disciplina | Repetir auditoria e corrigir | Indicadores |
## Regras
Design guarda decisões e baseline; DEV guarda trabalho em progresso; Release exclusivamente entrega autorizada. Código e dados privados não passam ao público por mudança indiscriminada de visibilidade. Logs brutos, dumps, credenciais e chaves ficam fora do Git. Para arquivos grandes, usar armazenamento adequado, manifesto e retenção.
> Indicadores periódicos: documentos com owner e revisão / ativos; evidências localizáveis / amostradas; segredos expostos confirmados; restaurações aprovadas / tentadas. Nunca apagar histórico necessário apenas para parecer organizado.

<!-- PAGE -->
# 04 | G0: iniciação e viabilidade
Antes do código, declare por que o projeto existe e qual resultado justifica o investimento. Exemplo fictício usado neste guia: projeto de monitoramento somente leitura de uma linha industrial simulada, sem comandos para equipamento real.
## Termo de abertura
| Campo | Exemplo fictício |
|---|---|
| Problema observável | Manutenção recebe alerta tardio de sensor |
| Beneficiário | Operador e responsável de manutenção |
| Objetivo | Exibir medições e registrar alertas rastreáveis |
| Dentro do escopo | Simulador, ingestão, painel, histórico |
| Fora do escopo | Atuação física, controle de PLC, produção |
| Restrição | Rede isolada e sinais sintéticos |
| Critério de valor | Localizar histórico de alerta em até 30 s |
| Responsável | Sponsor aprova; líder técnico executa |
## Viabilidade antes da promessa
- Técnica: existem interface, biblioteca, simulador e documentação compatíveis? Há ambiente disponível?
- Econômica: estime investimento, operação, suporte e custo de troca. Declare hipóteses e faça cenário pessimista.
- Operacional: as pessoas conseguem utilizar sem treinamento desproporcional? Quem atende incidentes?
- Jurídica/segurança: há autorização de integração e tratamento legítimo de dados? Avaliar obrigações específicas.
- Cronograma: estime entregáveis, dependências e capacidade líquida; inclua contingência distinta da estimativa.
## Gate G0
Aprovar estudo e levantamento, não produção. Exigir problema validado, limites, riscos preliminares, dono, orçamento e decisão registrada. Se faltar uma premissa vital, criar pesquisa com prazo e critério explícito.

<!-- PAGE -->
# 05 | SWOT / FOFA e brainstorm
FOFA organiza hipóteses internas e externas. Sua utilidade depende da passagem de opinião para evidência e ação.
| Dimensão | Evidência ou hipótese | Ação |
|---|---|---|
| Força interna | Equipe conhece sensores | Validar eventos com operador |
| Fraqueza interna | Histórico inconsistente | Definir schema e qualidade |
| Oportunidade externa | Simuladores disponíveis | Comparar interfaces |
| Ameaça externa | Perda de rede durante turno | Definir modo de falha |
- Classificar cada item como fato comprovado, inferência ou hipótese; registrar fonte, data e grau de confiança.
- Cruzar forças e oportunidades para acelerar valor; fraquezas e ameaças para reduzir exposição.
- Priorizar pelo impacto no objetivo, urgência, dependência e custo. Atribuir dono e resposta.
## Brainstorm em quatro passos
1. Definir o desafio: "Como mostrar frescor de medições mesmo quando a comunicação falhar?"
2. Gerar opções sem julgar: polling, streaming, cache com timestamps, alertas de indisponibilidade.
3. Triar critérios eliminatórios: autorização, segurança, compatibilidade, orçamento e requisitos obrigatórios.
4. Comparar alternativas sobreviventes e documentar decisão (ADR).
## Modelo de comparação (notas fictícias de 1 a 5)
| Critério | Peso | Polling | Streaming |
|---|---|---|---|
| Integridade | 35% | 5 | 4 |
| Resiliência | 30% | 3 | 5 |
| Manutenção | 20% | 5 | 3 |
| Custo | 15% | 4 | 3 |
| Resultado | 100% | 4,25 | 3,95 |
Nota ponderada = soma de nota × peso (fração). Não é medida objetiva de risco. Ajuste pesos antes de escolher e declare evidências; se algum requisito eliminatório falhar, a nota sequer se aplica.
> POC: experimento pequeno para matar uma dúvida. Um POC justifica uma decisão, mas não equivale a produto homologado.

<!-- PAGE -->
# 06 | G1: requisitos e baseline
Requisito descreve comportamento observável e restrição. Evite "seguro", "rápido" ou "fácil" sem teste definido.
## Tipos
Funcional: comportamento, regra e estados. Não funcional: desempenho, disponibilidade, ergonomia e manutenção. Interface: protocolo, contrato, unidade, formato, limite e erro. Segurança e privacidade: identidade, autoridade, auditoria, retenção e dados mínimos. Industrial: sinais, dispositivos, estado seguro e manutenção.
## Exemplo de matriz de requisitos
| ID | Requisito verificável | Aceite |
|---|---|---|
| RF-01 | Ingerir medição sintética válida | Aceita unidade/valor/timestamp, persiste exatamente uma vez |
| RF-02 | Painel exibe valor e frescor | Consulta persistida; atraso > limite sinalizado |
| RF-03 | Registrar alerta de limite | Histórico vinculado à medição e ao instante |
| RS-01 | Perfil leitura sem poder de mutação | 403; nenhum efeito |
| RNF-01 | Consulta p95 ≤ 500 ms | 10 usuários durante 5 min, perfil fixado |
| RD-01 | Backup restaura catálogo e eventos | Ensaio isolado, contagem e integridade |
| RI-01 | Nenhum comando de atuação física | Contrato e rede sem caminho de escrita para controle |
## Cenários e aceite
Dado sensor sintético conhecido, quando enviar medição válida, então persistir um registro e exibir valor com timestamp. Dado perfil somente leitura, quando tentar cadastrar medição, então receber 403 e nenhum efeito. Dada ausência de atualização superior ao limiar aprovado, o painel deve distinguir dado antigo de valor atual.
## Gate G1
Todos os requisitos obrigatórios têm ID, fonte, prioridade, responsável, critério, dependências e hipóteses. Resolver conflitos e declarar escopo excluído. Definir unidades, limites, critérios negativos e condições de ensaio. Alterações posteriores entram por controle de mudanças.

<!-- PAGE -->
# 07 | G2: arquitetura, interfaces e riscos
A arquitetura torna decisões caras explícitas antes de construir. Escolher o detalhe suficiente para reduzir risco, sem fazer diagramas ou CAD por vaidade.
## Vistas recomendadas
- Contexto: usuários, sistemas externos, sensores e fronteiras de confiança.
- Containers: interface, serviços, bancos, broker, redes e comunicação.
- Componentes: módulos, responsabilidades, dependências e contratos versionados.
- Dados: entidades, chaves, estados, retenção, backup e migrações.
- Implantação: nós, rede, recursos, observabilidade e segredos.
- Automação: I/O, unidades, amostragem, tolerâncias e respostas a falha. Não inferir segurança física de software comum.
## Contrato de exemplo
| Campo | Recepção de medição sintética |
|---|---|
| Operação | POST /api/v1/measurements |
| Identidade | Emissor autorizado; sessão conforme política |
| Entrada | Sensor ID, unidade, medida, timestamp, ID evento |
| Saída | ID persistido e instante |
| Falha | 400, 401, 403, 409; sem dados sensíveis |
| Concorrência | Uma operação efetiva por ID válido |
| Observação | Evento estruturado e correlation ID |
## Modelo ADR
ID, contexto, opções, critérios, decisão, consequências, risco residual, responsável, data, status e condições para reavaliar. Vincular requisito e teste de aceitação.
## G2
Revisar diagramas, contratos, modelo de dados, migrações, ameaças, protótipos, estimativas e critérios de teste. Registrar decisões em ADR e divergências em issues. Nenhuma senha, chave ou token em frontend ou artefatos públicos.
> Integração física exige avaliação qualificada e autorização; exemplo deste guia é exclusivamente monitoramento de dados sintéticos e não possui comandos para equipamentos.

<!-- PAGE -->
# 08 | V-model e rastreabilidade
Uma forma de tornar Waterfall verificável é associar especificações às respectivas atividades de verificação e validação. O V-model é representação útil, não exigência universal.
| Definição (descida do V) | Verificação (subida do V) |
|---|---|
| Necessidade e resultado esperado | Aceite com interessado |
| Requisitos de sistema | Teste de sistema ponta a ponta |
| Arquitetura e interfaces | Teste de integração |
| Design de componentes | Teste unitário e componente |
| Implementação | Build, revisão e análise estática |
## Matriz viva
| Requisito | ADR/Componente | Teste | Evidência |
|---|---|---|---|
| RF-01 | ADR-01; API/DB | IT-01 | HTTP + DB |
| RF-02 | Painel/query | E2E-01 | Browser + DB |
| RF-03 | Motor de alerta | IT-02 | Evento persistido |
| RS-01 | ADR-02; autorização | SEC-01 | 403, DB intacto |
| RNF-01 | ADR-03; índice DB | PERF-01 | p95 e carga |
| RD-01 | ADR-04; backup | OPS-01 | Log restore |
| RI-01 | ADR-05; fronteira | SEC-02 | Contratos/rede |
## Regras
Cada requisito obrigatório aponta para ao menos um teste; cada teste tem expectativa e ambiente. Teste simulado prova uma unidade de comportamento, não persistência, navegador ou equipamento. Alteração de requisito invalida evidências dependentes até reavaliação. Verificação pergunta se o produto corresponde à especificação; validação pergunta se atende à necessidade real.
> Requisito sem teste é intenção. Teste sem requisito ou risco rastreável é evidência sem contexto. Ambos podem existir em pesquisa, mas não justificam aceite.

<!-- PAGE -->
# 09 | G3: Docker primeiro, código e CI
Infraestrutura é um entregável, não improvisação tardia. Conteinerizar só o banco deixa o restante exposto a versões incompatíveis. Definir app, banco, frontend, ferramentas de teste e dependências no projeto reproduzível, isolado por serviço.
## Pré-voo
- Manifesto de base, CPU, Docker/Compose e imagens de versões fixadas (digest para rastreabilidade).
- Lockfiles e runtimes; instalar ferramentas necessárias dentro do build, não depender de PATH global do host.
- Rede dedicada; banco sem publicação externa salvo necessidade documentada; binds locais e portas configuráveis.
- Runtime sem superusuário; segredos via mecanismo autorizado, nunca em build args, logs ou imagem.
- Healthchecks, ordem das migrações, prontidão, dependências e volumes.
## Fluxo ilustrativo
    docker compose config --quiet
    docker compose build
    docker compose up -d
    docker compose ps
    docker compose logs --tail=80 app
    docker compose run --rm test
Depende dos serviços do Compose. Conferir contexto Docker e destino antes de executar; não apontar para infraestrutura existente nem publicar portas sem aprovação. Nunca executar down -v sobre dados que precisam ser mantidos.
## Git e definição de pronto
| Objeto | Política |
|---|---|
| main | Protegida; revisão e CI |
| branch/commit | ID de tarefa; intenção e teste |
| tag | Referência imutável à versão liberada |
| versão | SemVer para API pública aplicável |
| changelog | Alterações, risco, migração |
Cada tarefa exige escopo, diff revisado, contratos, testes focados/negativos e documentação. Ambiente G3 deve partir de cópia limpa e dados sintéticos. Se porta mudar, resolver bind real e validar alvo; não remover guardas. Docker reduz deriva de ambiente; não elimina bugs, supply chain ou diferenças entre navegador e hardware.

<!-- PAGE -->
# 10 | G4: testes e prova integrada
| Nível | Prova mínima | Não prova |
|---|---|---|
| Unitário | Função isolada e limites | Integração real |
| Componente | Módulo e contratos locais | Topologia completa |
| Integração | API + DB/broker real isolado | Aceite |
| Sistema / E2E | Fluxo por interface de uso | Todo cenário operacional |
| Desempenho | Carga, percentis, erros | Todos perfis de produção |
| Segurança | Controles, negativas autorizadas | Ausência universal de falhas |
| Comissionamento | Bancada/equipamento autorizado | Todos estados possíveis |
## Registro mínimo por execução
ID de teste, requisito, revisão/build/digest, data/hora/fuso, executor, ambiente, população e fixtures, comando/roteiro, saída, exit code, esperado, observado, status, evidência, defeito associado.
## Roteiro E2E de exemplo
1. Iniciar stack descartável, migrar banco e preparar identidade sintética por processo aprovado.
2. Enviar medição pelo simulador. Abrir aplicação em navegador real; autenticar; consultar; sair; autenticar novamente; reconsultar.
3. Enviar medição de alerta e validar histórico. Testar perfil sem autorização; confirmar negativa e ausência de efeitos. Verificar banco por conexão somente leitura apropriada.
4. Exportar evidência redigida, limpar dados sintéticos conforme política, salvar hashes e registrar resultado.
## Desempenho e acessibilidade
Definir carga, duração, dataset, limites de CPU/memória, warm-up e tolerância. Reportar p50/p95/p99, taxa de erro e throughput. Testar teclado, contraste, foco, leitores de tela quando aplicável, responsividade e redução de movimento.
> Nunca somar testes mockados, HTTP, navegador e hardware como se todos representassem a mesma confiança. G4 exige as provas definidas na baseline, com desvios e defeitos registrados.

<!-- PAGE -->
# 11 | Segurança, privacidade e engenharia industrial
Segurança começa no requisito. Modelar ativos, fronteiras, ameaças, vulnerabilidades, impacto e controles. O risco é contexto, não um número de CVEs.
## Ciclo defensivo
- Identificar dados e ativos críticos; minimizar coleta; declarar finalidade, retenção, acesso e eliminação.
- Autenticar usuários e serviços; autorizar cada operação no backend; menor privilégio; revogar acessos; auditar decisões.
- Proteger transporte, sessões, chaves e backups; separar infraestrutura de teste e produção.
- Analisar dependências e artefatos, SBOM, vulnerabilidades relevantes e cadeia de fornecimento; fixar e verificar versões.
- Testar abuso autorizado: identidade negativa, inputs inválidos, concorrência, isolamento, repetição e logs sem conteúdo sensível.
- Preparar resposta a incidente: contato, classificação, contenção, preservação, recuperação, comunicação aplicável e revisão.
## Automação e redes OT
Segmente laboratório e produção. Trabalhe inicialmente com simuladores e sinais fictícios; alteração em equipamento real exige autorização e condições de segurança. Defina intertravamentos e estado seguro com responsáveis qualificados, considerando energia residual, falhas de sensores e comunicações. Segurança cibernética não substitui segurança funcional.
| Risco hipotético | Controle | Evidência |
|---|---|---|
| Operador sem autoridade | RBAC no servidor | Negativa + DB intacto |
| Dependência comprometida | Lock, SBOM, revisão | Manifesto e análise |
| Perda de dados | Backup isolado e restore | Ensaio |
| Acesso à rede de controle | Separação e fronteira aprovada | Revisão qualificada |
Priorizar risco por critérios previamente descritos, por exemplo impacto e probabilidade em escala ordinal 1 a 5. A pontuação auxilia ordem de tratamento; não representa probabilidade estatística. Obrigações legais e de segurança humana devem ser tratadas independentemente do produto de notas.

<!-- PAGE -->
# 12 | G5: Release autorizada e rollback
G4 verifica elegibilidade. G5 autoriza formalmente a liberação para o público ou operação definidos no termo de abertura.
| G4 - elegibilidade | G5 - publicação |
|---|---|
| Requisitos obrigatórios executados | Aceite formal |
| Defeitos classificados e tratados | Versão, commit, artefatos, hashes |
| Negativas e recuperação | Plano de migração e rollback |
| Evidência alinhada à baseline | Runbook e owner |
| Segurança e riscos revistos | Dados e licenças autorizados |
| Ambiente declarado | Janela e comunicação |
## Manifesto de Release (modelo)
    Versão: v1.0.0
    Commit: <hash Git real>
    Data UTC: <instante>
    Artefato: <nome, SHA-256>
    Baseline: REQ-v1.0 / Design-v1.0
    Testes: <IDs e resultado>
    Migrações: <origem> -> <destino>
    SBOM: <arquivo e hash>
    Riscos: <aceitos e responsáveis>
    Rollback: <runbook ensaiado>
    Aprovador: <responsável e registro>
## Plano de rollback
Antes de liberar, avaliar dependências, dados e migrações irreversíveis; definir janela e parada; verificar backup e versão anterior. Monitorar disponibilidade, latência, erros e integridade. Se atingir critério de falha, congelar mudanças, recuperar pela estratégia aprovada, confirmar estado e registrar incidente. RPO é perda de dados tolerável expressa em tempo; RTO é tempo objetivo de recuperação; ambos precisam de ensaio.
> Uma release não é DEV. Aprovação em laboratório não equivale a produção. Não converter repo privado em público; revisar inclusive histórico, imagens e metadados. Rollback de aplicação não garante reversão de dados.

<!-- PAGE -->
# 13 | G6: operação, mudanças e falhas sem loop
Operação começa antes da liberação: owner, monitoração, backup, recuperação, suporte e comunicação. Registrar resultado operacional, incidentes, custos, feedback e oportunidades; decidir encerrar ciclo ou abrir mudança.
## Modelo CR (Change Request)
| Campo | Conteúdo |
|---|---|
| ID / motivo | CR-007 / necessidade ou defeito |
| Baseline afetada | Requisito, ADR, código, release |
| Impacto | Custo, dados, riscos, prazo, testes |
| Alternativas | Rejeitar, adiar, corrigir, redesenhar |
| Aprovação | Responsável e data |
| Verificação | Evidências novas e invalidadas |
## Regra de falha em execução
- Primeira falha: capturar etapa, comando exato, código de saída, mensagem sanitizada, alvo e escopo; conservar logs autorizados.
- Investigar causa por evidência; distinguir sintaxe, ambiente, conexão, contrato, dados ou autorização.
- Não repetir mesma ação sem alteração de hipótese. Corrigir a causa, não retirar guardas por conveniência.
- Classificar dependência bloqueada; seguir cartões independentes, registrar retorno e responsável.
- Se risco irreversível ou alteração de produção não autorizada, parar a ação; solicitar decisão quando necessária.
## Checkpoint padrão
    Objetivo / baseline / revisão
    Feito: <entrega + prova>
    Falha: <etapa + comando + exit + mensagem>
    Hipótese sustentada: <evidência>
    Bloqueia: <IDs dependentes>
    Independentes: <IDs que ainda avançam>
    Próxima tentativa: <correção diferenciada>
> O KPI não é quantidade de tentativas. É redução de incerteza, correção verificada e entrega funcional.

<!-- PAGE -->
# 14 | Métricas que não mentem
Separar implementação estimada, verificação técnica e aceite homologado. Percentuais com denominadores diferentes não são intercambiáveis.
| Medida | Fórmula operacional |
|---|---|
| Cobertura de requisitos | Com teste / Total no escopo |
| Aceite | Critérios aprovados / Obrigatórios |
| Execução de testes | Executados / Planejados |
| Taxa de aprovação | Passaram / Executados com resultado |
| Defeitos abertos | Contagem por criticidade e idade |
| Reprodutibilidade | Builds limpos aprovados / Tentados |
| Recuperabilidade | Restaurações aprovadas / Tentadas |
14 critérios de aceite; 4 aprovados; 2 falharam; 8 não executados: aceite 4/14 = 28,6%; execução 6/14 = 42,9%; aprovação entre executados 4/6 = 66,7%. Não dizer que a entrega está 66,7% pronta.
## Estimativa de implementação
Se necessário, decompor trabalho em entregáveis ponderados antes da execução; somar peso de itens concluídos conforme definição de pronto. Registrar pesos, data e versão. Uma estimativa não mede funcionamento diretamente, nem substitui critérios obrigatórios.
## Painel de decisão
| Estado | Significado |
|---|---|
| Não iniciado | Nenhuma prova executada |
| Bloqueado | Dependência ativa; sem evidência de aceite |
| Falhou | Teste executado; expectativa não cumprida |
| Passou | Expectativa cumprida no ambiente declarado |
| Homologado | Evidência aceita pelo responsável autorizado |
> Dado ausente não é zero. Status histórico não é resultado atual. Requisito obrigatório bloqueante não se dilui em uma média elevada.

<!-- PAGE -->
# 15 | Caso integrado: monitoramento fictício
Projeto educacional: monitoramento somente leitura de linha industrial simulada, sem vínculo à linha produtiva, com alertas e histórico. Dados sintéticos. Este exemplo mostra uma trilha de decisão, não testes realizados.
## Waterfall
- G0: operador recebe alertas tardios; objetivo é localizar histórico em até 30 s.
- G1: RF-01 a RI-01, requisitos e critérios da página 06. Escopo explícito: sem atuação física.
- G2: arquitetura de simulador, ingestão, DB, painel; contratos, fronteiras e ameaças; ADR-01 escolhe polling conforme pesos prévios.
- G3: serviços e runner em Docker, migrar banco sintético, construir código e publicar candidato.
- G4: executar testes vinculados; um defeito em recuperação bloqueia o aceite, não a preparação de desempenho.
- G5: somente após critérios obrigatórios e aceite, liberar pacote, manifesto, backup e rollback.
## Exemplo de evidência (estados fictícios)
| Teste | Ensaio | Status ilustrativo |
|---|---|---|
| IT-01 | Ingestão e persistência | Passou |
| E2E-01 | Painel e frescor | Passou |
| IT-02 | Histórico alerta | Passou |
| SEC-01 | Negativa de escrita | Passou |
| PERF-01 | 10 usuários / 5 min | Não executado |
| OPS-01 | Restauração | Bloqueado |
| SEC-02 | Sem caminho de atuação | Passou |
5/7 = 71,4% de critérios ilustrativos aprovados; G4 ainda não passaria porque faltam desempenho e recuperação obrigatórios. Registre hipóteses e resolva dependências. Nenhuma homologação real é alegada.
## Agile com a mesma matriz
Sprint 1: ingestão, consulta e contrato (RF-01/02). Sprint 2: alertas e autorização (RF-03/RS-01), revisão com operador. Sprint 3: desempenho, recuperação e fronteira (RNF-01/RD-01/RI-01), aceite. Backlog, testabilidade, riscos, revisão e definição de pronto continuam rastreáveis. Comparar tempo até primeiro incremento, retrabalho, defeitos, risco residual e aceite final sob os mesmos critérios; não confundir velocidade com completude.

<!-- PAGE -->
# 16 | RACI, checklist e decisão final
RACI: R executa, A responde pela aprovação, C consultado, I informado. Adaptar às pessoas reais; evitar aprovadores inexistentes ou responsabilidades difusas.
| Atividade | Sponsor | Líder técnico | QA | Segurança/Ops |
|---|---|---|---|---|
| Escopo e G1 | A | R | C | C |
| Arquitetura G2 | I | A/R | C | C |
| Implementação G3 | I | A/R | C | C |
| Verificação G4 | I | C | A/R | R |
| Aceite e G5 | A | C | R | C |
| Operação G6 | I | C | C | A/R |
## Checklist reutilizável de gate
- [ ] Baseline e escopo identificados; entrada do gate completa.
- [ ] Responsáveis definidos e aprovador autorizado.
- [ ] Artefatos obrigatórios entregues e revisados.
- [ ] Requisitos, testes e evidências rastreáveis e atualizados.
- [ ] Ambiente reproduzível, versão/commit/hash verificáveis.
- [ ] Segurança, privacidade, licenças e riscos revistos.
- [ ] Bloqueios, exceções e risco residual explícitos.
- [ ] Aprovação ou rejeição registrada, com data e próxima ação.
## Ata de decisão
Gate: ____  Versão: ____  Data UTC: ____  Responsável: ____  
Entregáveis avaliados: ____  
Evidências e limites: ____  
Decisão: aprovado / aprovado com condições permitidas / rejeitado  
Condições, prazo e owner: ____  
Revalidar após: ____  
> Condições não eliminam obrigação legal, requisito crítico obrigatório ou autorização necessária. A exceção deve estar dentro da autoridade do aprovador.

<!-- PAGE -->
# 17 | CAD, mecânica e WBS de engenharia
Design, DEV e Release são comuns também a projetos mecânicos. O projeto de referência é genérico, sem arquivos privados. Montagens e peças pertencem ao Design enquanto estão em evolução; arquivos de fabricação só são promovidos após revisão.
## Estrutura complementar
    Design/
      CAD/
        Assemblies/      conjunto principal / subconjuntos
        Suppliers/       componentes catalogados e origem
        References/      imagens e referências licenciadas
        Archive/         revisões obsoletas, somente leitura
        Parts/native/    peças nativas
        Drawings/        desenhos e tolerâncias
        BOM/             lista de materiais e revisão
      Electrical/        esquemas elétricos, revisões
      Hydraulic/         esquemas hidráulicos, revisões
      Documentation/     cálculos, manuais, especificações
      Interfaces/        dimensões e restrições acordadas
    DEV/
      prototypes/        experimentos, modelos, fixtures
      simulations/       premissas, resultados, limites
      tests/             procedimentos e evidências
    Release/
      vX.Y.Z/            desenhos, STEP, STL, BOM, manifesto
## WBS: decomposição do trabalho por entregável
| WBS | Entregável | Depende de | Evidência |
|---|---|---|---|
| 1.1 | Requisitos e interfaces | G0 | Baseline G1 |
| 2.1 | Montagem e partes | G1 | Revisão CAD/BOM |
| 2.2 | Contrato dados/API | G1 | ADR e schema |
| 3.1 | Protótipo simulado | G2 | Teste de integração |
| 4.1 | Validação independente | G3 | Evidência G4 |
| 5.1 | Pacote aprovado | G4 | Manifesto G5 |
<!-- PAGE -->
# 18 | Controle de configuração e emissão técnica
Cada componente deve ter ID e revisão coerentes entre CAD, desenho, BOM, interface de software e manual. Congelar tolerâncias críticas, materiais e interfaces antes de fabricar; qualquer alteração exige análise de impacto e reaprovação. Arquivos neutros (como STEP e STL), desenhos DWG/PDF, imagens e BOM devem refletir exatamente a revisão aprovada. Arquivos de manufatura, quando aplicáveis, exigem identificação, revisão, verificação por profissional competente e autorização antes de uso. Não publicar modelos proprietários sem autorização.
## Pacote de engenharia
| Artefato | Controle antes de liberar |
|---|---|
| Montagem principal e subconjuntos | Dependências, revisão e interfaces consistentes |
| Peças próprias | Material, tolerância e revisão definidos |
| Peças de fornecedores | Origem, licença, versão e compatibilidade confirmadas |
| Esquemas elétricos/hidráulicos | Interfaces e revisões alinhadas ao projeto |
| Desenhos, STL, STEP e BOM | Versões correspondentes e aprovadas |
| G-code quando aplicável | Verificação e autorização específica de manufatura |
| Manuais e imagens | Conteúdo e direitos revisados |
Revisões antigas ficam arquivadas, somente leitura e com status explícito de obsoletas; nenhum item obsoleto no pacote vigente. O manifesto liga cada item à revisão e à aprovação.
## Identificação compacta
Pasta Design pode ser flexível e editável; não numere cada subpasta quando o nome já é claro. Para itens sob configuração, proponha identificadores estáveis, por exemplo PRJ-001-0001-REV-A.ext, com projeto, item e revisão definidos em registro próprio. Release exige nomenclatura, versão, assinatura/aprovação e manifesto mais rigorosos. ID permanece estável; revisão muda; nomes e formatos não substituem a trilha de decisão.
> Simulação comprova apenas as premissas modeladas. Validação física e segurança funcional exigem avaliação competente, ensaios autorizados e procedimentos específicos. Nunca usar artefatos educativos como planos de fabricação certificados.

<!-- PAGE -->
# 19 | Referências normativas
Referências para estudo e mapeamento. Esta Bíblia é síntese original e não reproduz cláusulas, tabelas ou requisitos proprietários. Consultar edições licenciadas e determinar requisitos aplicáveis antes de alegar conformidade. Edições conferidas em 24/12/2026.
- ISO/IEC/IEEE 12207:2026 - processos do ciclo de vida de software. https://www.iso.org/standard/90219.html
- ISO/IEC/IEEE 15288:2023 - processos do ciclo de vida de sistemas. https://www.iso.org/standard/81702.html
- ISO/IEC/IEEE 24748-1:2024 - orientação para gestão de ciclo de vida. https://www.iso.org/standard/84709.html
- ISO/IEC/IEEE 29148:2018 - engenharia de requisitos. https://www.iso.org/standard/72089.html
- ISO/IEC/IEEE 15289:2019 - documentação do ciclo de vida. https://www.iso.org/standard/74909.html
- ISO/IEC/IEEE 29119-2:2021 - processos de teste. https://committee.iso.org/standard/79428.html
- ISO/IEC/IEEE 29119-3:2021 - documentação de teste. https://committee.iso.org/standard/79429.html
- ISO/IEC 25010:2023 - modelo de qualidade do produto. https://www.iso.org/standard/78176.html
- ISO 9001:2026 - gestão da qualidade. https://www.iso.org/standard/9001
- ISO/IEC 27001:2022 + Amd 1:2024 - gestão de segurança da informação. https://www.iso.org/standard/27001 e https://www.iso.org/standard/88435.html
- ISO/IEC 27002:2022 - controles de segurança da informação. https://www.iso.org/standard/75652.html
- ISO/IEC 27005:2022 - gestão de riscos de segurança da informação. https://www.iso.org/standard/80585.html
- ISO 31000:2018 - gestão de riscos. https://www.iso.org/standard/31000
- ISA/IEC 62443 - família de normas de segurança da automação e controle industrial. https://www.isa.org/standards/isa-62443-series-of-standards
> Nenhuma referência obriga universalmente adoção de Waterfall. A organização seleciona e adapta seu ciclo de vida; este material propõe disciplina de execução e evidência.

<!-- PAGE -->
# 20 | Guias públicos e próximos passos
- NIST SP 800-218 SSDF v1.1 - práticas de desenvolvimento seguro. https://csrc.nist.gov/Pubs/sp/800/218/Final
- NASA Systems Engineering Handbook - princípios e atividades de engenharia de sistemas. https://www.nasa.gov/reference/systems-engineering-handbook/
- ASQ 5S - conceitos de organização. https://asq.org/quality-resources/five-s-tutorial
- ASQ Brainstorming - técnica de geração de ideias. https://asq.org/quality-resources/brainstorming
- ASQ Quality glossary - terminologia, incluindo SWOT. https://asq.org/quality-resources/quality-glossary/
- W3C WCAG 2.2 - acessibilidade de conteúdo web. https://www.w3.org/TR/WCAG22/
- Docker Compose - documentação do ambiente. https://docs.docker.com/compose/
- Semantic Versioning - especificação pública. https://semver.org/
- Royce, W. W. (1970), Managing the Development of Large Software Systems - reimpressão. https://holub.com/goodies/royce.waterfall.pdf
- ISO - orientações autorais. https://www.iso.org/copyright.html
## Roteiro de adoção
Primeiro: inventário 5S e termo de abertura. Depois: requisitos com critérios de aceite e decisões de escopo. Em seguida: arquitetura, riscos e pré-voo Docker. A partir da baseline: tarefas independentes, testes contínuos, controle de mudança, evidência e revisão. O ritmo concreto depende da capacidade e da complexidade; esta sequência não promete prazos.
## Manutenção desta Bíblia
Revisar fontes primárias periodicamente; manter changelog, issues e versões. Não adicionar normas completas ao repositório, e não confundir referência normativa com auditoria. Para projetos regulados, contratar avaliação qualificada e identificar normas, leis e requisitos contratuais aplicáveis antes de liberar. Contribuições públicas devem usar exemplos autorizados, fictícios e licenciados.
> O objetivo final é permitir que outra pessoa entenda, reproduza, critique e melhore o projeto sem depender de conhecimento oculto.
