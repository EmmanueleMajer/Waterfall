# Guia mestre — aplicação prática da abordagem Waterfall

## 1. Princípio

A abordagem organiza a entrega em fases sequenciais com marcos de decisão. A saída de uma fase alimenta a seguinte. Não significa proibir retorno: descobertas tardias exigem revisão controlada do escopo, requisitos, riscos e testes afetados. Em sistemas com inovação incerta, protótipos descartáveis e experimentos reduzem dúvidas antes de congelar decisões.

O modelo em V relaciona definição e decomposição do problema à integração e confirmação do sistema. Exemplo: requisitos de usuário correspondem ao aceite; requisitos de sistema a testes de sistema; interfaces a testes de integração; componentes a testes de unidade. Utilize essa correspondência para definir testes cedo.

## 2. Sequência operacional

### F0 — Visão e viabilidade (Design)
- Entrada: demanda, restrições conhecidas, partes interessadas.
- Levantar estado atual, dor, impacto e alternativas (inclusive nada fazer).
- Verificar restrições legais, informação pessoal, infraestrutura, orçamento e capacidade.
- Aplicar FOFA e brainstorm, depois filtrar alternativas por valor, risco e viabilidade.
- Saída: termo de abertura, escopo inicial, métricas de sucesso, riscos e responsável.
- Gate: sponsor decide se autoriza investimento, adia ou cancela com justificativa.

### F1 — Requisitos (Design)
- Elicitar cenários normais, exceções, acessibilidade, dados, retenção e limites.
- Distinguir funcional, qualidade, restrição técnica e obrigação externa.
- Dar ID e critério mensurável a cada requisito; resolver conflitos antes da baseline.
- Desenhar casos de aceite e vincular aos requisitos.
- Gate: concordância de negócio e engenharia; itens indefinidos viram questão aberta, não falsa aprovação.

### F2 — Arquitetura e design (Design)
- Modelar componentes, interfaces, fronteiras de confiança, fluxos de dados e falhas.
- Selecionar dependências e versões conforme requisitos; registrar alternativas em ADR.
- Projetar migração, isolamento, credenciais, backup, rollback e observabilidade desde o início.
- Planejar WBS, dependências, recursos e critérios de verificação; revisar protótipo.
- Gate: design baseline, riscos críticos tratados ou escalados, testes planejados, ambiente reproduzível especificado.

### F3 — Implementação (DEV)
- Copiar ou criar ambiente isolado, conferir pré-voo e lockfiles.
- Trabalhar em cartões com entrada, dependências, saída e critérios objetivos.
- Realizar unidade, integração e revisão; controlar mudanças e manter logs sem segredos.
- Ao bloquear, registrar hipótese/erro/evidência, não repetir cegamente; seguir cartões independentes.
- Gate: código revisado e construível, testes exigidos executados, defeitos bloqueantes não abertos.

### F4 — Verificação e validação (DEV)
- Verificação: produto atende às especificações? Validação: atende à necessidade de uso?
- Executar testes no ambiente representativo; distinguir simulado, integração e aceite real.
- Confirmar segurança, desempenho e acessibilidade conforme riscos e requisitos.
- Evidenciar data, versão, ambiente, comando, resultado esperado/observado e arquivo de prova.
- Gate: responsável homologa critérios rastreáveis; ressalvas possuem prazo/dono.

### F5 — Release (Release)
- Congelar candidato e hash, release notes, dependências e manifesto.
- Verificar autorização explícita de implantação e acesso; snapshot/backup restaurável.
- Preparar rollback por cenário, não apenas comando de reinício.
- Realizar deploy controlado e smoke em ambiente autorizado; aceite operacional.
- Gate: liberar, adiar ou reverter; nunca confundir pacote candidato com sistema em produção.

### F6 — Operação, manutenção, retirada
- Verificar métricas, incidentes, dependências vulneráveis, capacidade e SLA.
- Aplicar mudanças através do fluxo de mudança, com nova versão e testes.
- Revisar retenção, revogação de acessos e descarte seguro ao desativar.
- Gate periódico: continuar, corrigir, substituir ou retirar.

## 3. Tailoring e proporcionalidade

| Contexto | Aplicação |
|---|---|
| Estudo/PoC | Fases curtas, artefatos mínimos; sem alegar prontidão comercial |
| Produto privado | Baselines e revisão, segurança, testes ponta a ponta e rollback |
| Dados sensíveis / OT | Revisões independentes, autorização explícita, segregação e análise de impacto |
| Integração incerta | Experimento separado, hipótese e métrica; só promove após evidência |

Não inventar percentuais. Reportar métricas por universo definido: requisitos aceitos/total, testes aprovados/executados, gates aceitos/total; distinguir bloqueado, não executado e falhou.

## 4. Referências de alinhamento

Use edições vigentes e cópias licenciadas quando necessárias. Referências para aprofundamento: processos de ciclo de vida de software/sistemas, sistemas de gestão da qualidade e segurança, qualidade de produto, gestão de risco, teste e desenvolvimento seguro. Consulte o catálogo oficial [ISO](https://www.iso.org/standards.html) e o [NIST SSDF](https://csrc.nist.gov/Projects/ssdf). Não existe uma norma única que certifique automaticamente um projeto por usar estas pastas.

