# Plano BS-002 — catálogo de fontes e evidências

## Escopo
Definir metadados auditáveis para fontes e vigência, estado de verificação e licença; fornecer somente fixture sintética e testes offline.

## Evidências
- `docs/schemas/fonte-evidencia.v1.schema.json`
- `examples/fonte-sintetica.json`
- `tests/test_source_schema.py`
- `requirements-dev.txt` fixa o validador Draft 2020-12 de desenvolvimento.

## Ciclo proposto
1. Registrar URL primária exata e instante de consulta sem inferir vigência.
2. Registrar jurisdição, versão e período efetivo apenas após inspeção da fonte.
3. Registrar hash somente do artefato efetivamente obtido e permitido; não baixar por padrão.
4. Manter licença como `unreviewed`/`unknown` até verificar condições de redistribuição.
5. Exigir revisão humana qualificada para alterar `verificationStatus` de `unverified`.
6. Conflito, revogação ou falta de prova bloqueiam uso regulatório e mantêm histórico.

## Limites
A fixture usa `example.invalid` e país fictício `ZZ`; não é fonte regulatória. Schema descreve metadados e não valida conteúdo jurídico, autenticidade do host, cálculo de hash nem a correção de períodos.

## Verificação
Instalar `requirements-dev.txt` em ambiente isolado e executar `python3 -m unittest discover -s tests -v`.
