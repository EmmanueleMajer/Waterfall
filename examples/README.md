# Exemplo preenchido — monitor ambiental sintético

Pequeno utilitário que lê CSV de temperaturas fictícias e calcula quantidade, média e alertas de limite. Não é automação de processo real, instrumento clínico ou sistema de proteção física.

## Design baseline
[Termo de abertura](design/termo.md) · [SWOT](design/swot.md) · [Requisitos](design/requisitos.csv) · [Riscos](design/riscos.csv) · [ADR](design/adr.md) · [WBS](design/wbs.csv) · [Rastreabilidade](design/trace.csv)

## DEV
[Implementação](src/telemetry.py) · [Dados fictícios](data/measurements.csv) · [Testes](tests/test_telemetry.py) · [Evidência de execução](evidence/TEST-RESULT.txt)

## Release candidato de demonstração
[Decisões de gates](release/gates.json) · [Aceite e rollback](release/aceite-rollback.md)

Rode pelo terminal:
```bash
python examples/src/telemetry.py examples/data/measurements.csv
python -m unittest discover -s examples/tests -v
python tools/validate.py
```
Resultados esperados: 3 linhas, média 23.33, 1 alerta acima de 30. O script rejeita CSV inválido, valores não finitos, cabeçalho incorreto, arquivo vazio e timestamps duplicados. O release é apenas candidato educacional, sem deploy real.
