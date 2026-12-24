# Módulo opcional — CAD, mecânica e fabricação

Aplicar quando houver projeto mecânico/físico. A estrutura adapta o ciclo de vida ao domínio, sem impor pastas vazias a todo projeto.

## Estrutura sugerida

```text
Projeto/
├── Design/                 # fonte editável, revisão e validação
│   ├── CAD/
│   │   ├── Assembly/        # montagens, dependências e referências
│   │   │   ├── Assembly_Principal/
│   │   │   ├── Assembly_Sub/
│   │   │   └── Fornecedor/
│   │   ├── Parts/
│   │   │   ├── Nativas/
│   │   │   └── Fornecedor/
│   │   ├── Imagens/
│   │   └── OLD_VERSIONS/     # arquivo, não fonte vigente
│   ├── Documentacao/
│   │   ├── Minutas/
│   │   ├── Relatorios/
│   │   ├── TODO/
│   │   └── Metodologia/
│   ├── Eletrica/
│   │   ├── Configuracoes_Apoio/
│   │   ├── Comando/
│   │   └── Potencia/
│   ├── Hidraulica/
│   │   ├── Esquemas/
│   │   └── Simulacao/
│   └── Manuais/
│       ├── Datasheets/
│       ├── Tecnico/
│       └── Usuario/
├── DEV/                    # somente quando aplicável: software, automação, testes
└── Release/                # somente artefatos identificados e aprovados
    ├── Desenhos/           # DWG/PDF derivados da revisão aprovada
    ├── Fabricacao/         # programas CNC/G-code quando aplicável
    ├── STL/                # malhas liberadas quando aplicável
    ├── Imagens/            # representações liberadas
    ├── BOM/                # lista de materiais identificada
    ├── DXF/                # exportação aprovada quando aplicável
    ├── Datasheets/         # documentação com direitos de redistribuição
    ├── Documentacao_Tecnica/
    ├── Manuais/
    └── MANIFESTO.csv        # ID, revisão, estado, origem, hash e aprovador
```

Não é obrigatório ter todos os formatos nem exportar programas de fabricação quando o projeto não os exige. Nomear pastas pelo significado, não por numeração arbitrária. Não transferir arquivos pessoais ou restritos para a versão pública.

Use a taxonomia conforme necessidade. Para conjuntos e peças do fornecedor, registrar fabricante, referência externa, versão, origem, data, licença/permissão de redistribuição e alterações locais. Não republicar catálogos ou geometrias terceirizadas sem direitos confirmados. OLD_VERSIONS guarda versões superadas, identificadas e segregadas; o manifesto de release vigente não inclui obsoletos.

## Convenção proposta de identificação

IDs curtos identificam o artefato; revisões identificam alterações. Exemplos fictícios: `001-Suporte-R01.SLDPRT`, `0001-Conjunto-R02.SLDASM`, `001-Suporte-R01.pdf`, `001-Suporte-R01.dwg`, `001-Suporte-R01.stl`. A extensão CAD depende da ferramenta escolhida. Os números 001/0001 são exemplos de identificadores locais e não recebem significado histórico universal neste guia. Defina em cada projeto uma regra de unicidade e cadastro de IDs; se houver colisão, use família/domínio no ID ou registro de controle. Evite substituir edição liberada; mantenha revisão e status explícitos.

Vincule cada desenho, exportação e arquivo de fabricação à origem editável da mesma revisão. Um arquivo de fabricação precisa ainda indicar máquina, pós-processador, matéria-prima, configuração e evidência de verificação/simulação aprovada para o uso específico. Nunca considere um G-code liberado apenas por existir. Separe as fontes de esquemas das simulações e da documentação de apoio; bibliotecas e folhas de dados recebidas requerem verificação de direitos. Toda publicação usa nomes normalizados e inequívocos, por exemplo Release. As categorias são opcionais, não uma exigência de pastas vazias.

## Gates para projeto físico

| Gate | Evidência proporcional ao risco |
|---|---|
| G0 | Problema, restrições, ambiente, viabilidade e riscos. |
| G1 | Requisitos, tolerâncias, interfaces, materiais e critérios verificáveis. |
| G2 | Revisão das peças e conjuntos editáveis, esquemas, análise, resolução de interferências e plano de ensaio. |
| G3 | Implementação e protótipo controlados; registrar parâmetros, mudanças e testes. |
| G4 | Inspeção dimensional, verificação de BOM, resultados de ensaio e aceite do responsável. Sem alegar validação física sem ensaio. |
| G5 | Revisão e manifesto fechados; aprovações, instruções, formatos e arquivos de fabricação conferidos antes de liberar. |
| G6 | Registro de instalação, manutenção, não conformidade e alterações com nova revisão. |

### Segurança e integridade

A liberação necessita da autoridade definida no projeto. Checagens de arquivos e hashes não substituem validação técnica, avaliação de risco ou qualificação para fabricação. Schematics, CAD e G-code não são reproduzidos como conteúdo operacional no exemplo.

[Exemplo fictício e exclusivamente documental](example/README.md) · [Gate geral](../../Design/GATES.md) · [Release](../../Release/README.md)
