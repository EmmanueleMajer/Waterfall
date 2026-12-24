<p align="center">
  <img src="assets/banner.svg" width="100%" alt="WATERFALL — Engenharia com evidências">
</p>
<p align="center"><strong>PORTUGUÊS</strong> · <a href="README.en.md">English summary</a> · Edição 1.0 · revisão 3</p>

# Waterfall — Bíblia de engenharia

> Planejar com rigor. Construir com controle. Entregar com evidências.

Um modelo **original, operacional e adaptável** para conduzir projetos de software, automação e sistemas digitais da ideia até a entrega, com responsabilidades, requisitos rastreáveis, decisões técnicas, testes reais e autorização de release.

**Natureza:** guia educacional e modelo de trabalho, não norma, certificação, parecer jurídico ou substituto das normas originais. Aplique controles proporcionais ao risco, à escala e ao contrato.

## Comece por aqui

| Etapa | Pergunta principal | Resultado verificável |
|---|---|---|
| G0 — Viabilidade | O problema vale resolver? | Termo de abertura, SWOT e risco inicial |
| G1 — Requisitos | O que precisa ser verdadeiro? | Requisitos verificáveis e baseline aprovada |
| G2 — Design | Como sabemos que a arquitetura atende? | ADRs, interfaces, modelo de riscos e plano de verificação |
| G3 — Desenvolvimento | O produto corresponde ao design? | Código, revisão e testes de unidade/integração |
| G4 — Validação | O produto resolve o problema no ambiente pretendido? | Evidências e critérios de aceite |
| G5 — Release | É seguro e reversível liberar? | Manifesto, aprovações, rollback e monitoramento |
| G6 — Operação | Continua funcionando e atendendo à necessidade? | Indicadores, incidentes, manutenção e retirada |

> Cada gate aceita, rejeita ou aceita com condição documentada. Não transforme gate em cerimônia: use evidência. Um defeito bloqueante impede somente cartões dependentes; os independentes continuam.

## Mapa do repositório

```text
Design/  # escopo, requisitos, decisões, riscos, planejamento
DEV/     # implementação, testes, documentação técnica, evidências
Release/ # candidatos revisados, aceite, manifesto, rollback
docs/    # referências públicas e índice
tools/   # verificações automatizadas locais
examples/  # mini projeto preenchido com dados sintéticos
```

- [Manual completo (Markdown)](docs/Waterfall-Biblia-v1.md) · [PDF para impressão](docs/Waterfall-Biblia-v1.pdf)
- [Documentação e referências](docs/README.md)
- [Proposta de licenciamento](LICENCIAMENTO-PROPOSTA.md)
- [Guia mestre e fases](Design/GUIA-MESTRE.md)
- [Métodos de qualidade, 5S, SWOT, brainstorming](Design/METODOS.md)
- [Controle de mudança e gates](Design/GATES.md)
- [Índice dos templates Design](Design/README.md)
- [Estrutura DEV](DEV/README.md)
- [Estrutura Release](Release/README.md)
- [Módulo opcional CAD/mecânica](modules/cad-mecanica/README.md)
- [Exemplo completo e reproduzível](examples/README.md)
- [Política de segurança e informação](SECURITY.md)

## Execução local

Requer Python 3.10+; não instala bibliotecas de terceiros.
```bash
python tools/validate.py
python -m unittest discover -s examples/tests -v
python -m unittest discover -s tools/tests -v
python examples/src/telemetry.py examples/data/measurements.csv
```

No Windows, use PowerShell normal dentro da pasta extraída. Se `python` não estiver disponível e o launcher estiver instalado, use `py -3` em seu lugar. Nenhum acesso externo é necessário.

O validador verifica estrutura, links Markdown relativos, manifesto SHA-256, IDs e rastreabilidade do exemplo, resultados e gates. Links simbólicos são recusados antes da leitura e a evidência deve permanecer no repositório. Isso é uma proteção de consistência, não um sandbox para arquivos não confiáveis. **Ele não certifica o projeto, não verifica normas pagas, não valida ambientes reais, não substitui julgamento técnico.**

## Verificação contínua (CI)

O [workflow Waterfall validation](.github/workflows/validate.yml) executa os mesmos comandos de verificação em pull requests direcionados à `main` e em pushes na `main`. Usa o runner padrão Ubuntu 24.04, Python já instalado, permissões somente de leitura e sem credenciais persistidas. Não instala dependências de terceiros, não publica releases e não substitui a homologação de produção.

Confira o resultado efetivo na [aba Actions do projeto](https://github.com/EmmanueleMajer/Waterfall/actions). Uma execução ainda inexistente ou pendente não é evidência de aprovação.

## Publicação responsável

Não copiar normas proprietárias, segredos, documentos de clientes ou dados pessoais. Licenças de código, documentação e dependências devem ser escolhidas conscientemente antes da publicação. Este pacote contém modelo original e dados sintéticos. Este conteúdo foi publicado na branch main do repositório, com o histórico anterior preservado.

