# BS-045 — Pacote versionado de fontes e transição RTC

Status: implementação parcial em revisão; dados jurídicos não validados

## Objetivo

Definir um formato versionado para registros de alíquotas, obrigações por documento fiscal e prazos, sempre vinculados à fonte primária, artigo, jurisdição, período, hash e estado de revisão.

## O que foi criado

- `docs/schemas/pacote-transicao-rtc.v1.schema.json`: contrato de pacote com estado explícito.
- `data/transicao-rtc/0.1.0-draft.1/pacote.json`: amostra de registros sobre Resolução SF 61/2026 e Ato Conjunto RFB/CGIBS 15/2026, fontes dos Atos 4, 7 e 12, e snapshot do índice CGIBS.
- `.github/workflows/validate.yml`: testes offline no PR e em push para `main`, permissões de leitura e actions fixadas por SHA.
- O registro de obrigação por documento permanece `bloqueado`, porque a matriz documento/perfil/data ainda não foi extraída e revisada.
- A taxa CBS de referência e o redutor constam como strings e `revisao_especialista`; nenhuma taxa aplicada é calculada.
- Os prazos do Ato 15 são fórmulas textuais, sem geração de datas-calendário ou cálculo de saldo.
- Ato 12 não foi tratado como revogação automática de Atos 4/7. Atos posteriores listados no índice consultado não foram avaliados.

## Proveniência e limites

Os SHA-256 identificam os bytes dos PDFs consultados em 2026-12-23; os PDFs não foram copiados para este repositório. A data do ato não foi presumida como data de publicação/vigência quando esta não estava confirmada. Licença/reutilização dos documentos e interpretação estão pendentes.

A proposta de acordo judicial sobre o cronograma foi encontrada em comunicado oficial, mas não está no pacote como norma. O pacote inteiro é rascunho e não serve para cálculo, apuração ou cumprimento de obrigação.

## Testes

Com `jsonschema==4.26.0` instalado:

```sh
python -m unittest discover -s tests -v
```

Resultado local: 12 testes passaram, cobrindo schema de fontes, estrutura do pacote, referências de fonte, uso de valores como texto, estado bloqueado para cobertura documental incompleta, conflitos, períodos desconhecidos e proibição de estado validado na versão do contrato. `git diff --check` passou.

Revisão automática independente recalculou os hashes dos cinco PDFs (Resolução 61 e Atos 4, 7, 12 e 15); os valores coincidiram. O índice HTML é mutável: não é norma e não tem hash reproduzível porque o snapshot não foi preservado.

## Bloqueios para aceite

- Revisão tributária humana dos registros materiais.
- Mapeamento por documento/perfil de obrigação de destaque e reconciliação dos Atos 4, 7 e 12.
- Análise de licença/reutilização dos documentos de origem.
- Avaliação dos Atos 16–23 e demais publicações recentes antes de ampliar cobertura.
