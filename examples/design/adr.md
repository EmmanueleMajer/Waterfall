# ADR-001 — CLI e biblioteca padrão
Contexto: REQ-001 a REQ-004. Alternativas: aplicação web, planilha, CLI.
Decisão: entrada CSV local e saída JSON, biblioteca padrão Python. Sem rede, sem armazenamento ou automação real.
Consequências: simplicidade e testes reproduzíveis; limite 10000 registros deliberado; não processa stream.
