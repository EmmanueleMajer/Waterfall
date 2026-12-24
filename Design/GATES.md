# Gates, baselines, evidência e mudança

Cada gate possui identificador, escopo/revisão, critérios, evidências, responsável e decisão explícita.

Valores: **PLANEJADO, EM EXECUÇÃO, BLOQUEADO, ACEITO, REJEITADO, ACEITO COM CONDIÇÃO**. Não autorize etapa crítica se bloqueante estiver aberto. Aceite condicional inclui risco, prazo, ação e autoridade apropriada; jamais supera uma proibição legal ou de segurança.

Baseline é a versão aprovada de um artefato, registrada com revisão e hash quando aplicável. Novo requisito → solicitação de mudança → análise de impacto (requisitos, risco, custo, evidência, compatibilidade, release) → decisão → atualização de baseline e rastreabilidade → verificação.

| Gate | Bloqueantes típicos |
|---|---|
| G0 | Problema/escopo incerto, restrição externa não avaliada |
| G1 | Requisito crítico sem critério/teste |
| G2 | Fronteira de confiança indefinida, dependência crítica sem alternativa |
| G3 | Build falho, defeito crítico, segredo exposto |
| G4 | Aceite real não executado, desvio crítico |
| G5 | Ausência de autorização, restauração/rollback não demonstrados |
| G6 | Incidente crítico aberto sem controle |

Use [template de mudança](templates/08-change-request.md) e [rastreabilidade](templates/09-trace.csv). Para uma alteração independente, não espere gate de outra linha de trabalho sem razão: mantenha a dependência explícita.
