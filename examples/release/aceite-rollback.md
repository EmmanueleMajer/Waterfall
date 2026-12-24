# Aceite e rollback — candidato sintético R1
O código local e critérios de entrada foram verificados; não houve deploy, sensor real ou aceite de produção. G0–G4 aceitos somente no escopo educacional. G5/G6 bloqueados para produção por ausência de implantação autorizada e operação real.

Rollback: preservar versão anterior e copiar os arquivos novos para pasta independente; interromper execução da CLI candidata. Como a CLI não escreve dados nem modifica ambiente, nenhum estado externo precisa ser revertido. Para produto real, validar restauração de estado e migrações separadamente.
