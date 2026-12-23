<!-- brasilstack-brand:start -->
<p align="center">
  <img src="assets/branding/header.svg" alt="Legislação | BrasilStack" width="100%">
</p>
<p align="center">
  <img src="assets/branding/badge-projeto.svg" alt="Projeto: BrasilStack">
  <img src="assets/branding/badge-idioma.svg" alt="Idioma: PT-BR">
  <img src="assets/branding/badge-area.svg" alt="Domínio: Regulatório">
  <img src="assets/branding/badge-tipo.svg" alt="Tipo: Produto">
  <img src="assets/branding/badge-open-source.svg" alt="Open source: Apache-2.0">
</p>
<!-- brasilstack-brand:end -->

# legislacao

Catálogo de fontes oficiais, vigência e evidências.

Projeto em planejamento; não utilizar como fonte oficial ou em produção.

## Modelo de proveniência em proposta

`docs/schemas/fonte-evidencia.v1.schema.json` define metadados de origem, jurisdição, versão, consulta, vigência, hash, licença e estado de verificação. `examples/fonte-sintetica.json` é fictício e não descreve ato ou fonte real. O schema não valida autenticidade, interpretação ou vigência jurídica.

Para executar os testes offline do schema:

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements-dev.txt
python -m unittest discover -s tests -v
```

## Pacote de transição RTC em rascunho

[`data/transicao-rtc/0.1.0-draft.1/pacote.json`](data/transicao-rtc/0.1.0-draft.1/pacote.json) registra fontes primárias e uma amostra de dados de referência para revisão. Os hashes identificam os bytes dos PDFs consultados; não redistribuímos os PDFs. Os registros usam `revisao_especialista` ou `bloqueado` e **não devem ser consumidos como regra validada nem para cálculo/obrigação real**.

A cobertura de obrigações por tipo de documento está explicitamente incompleta. O pacote separa alíquota de referência, redutor, obrigação documental e prazo; não calcula alíquota aplicada nem datas de vencimento. O índice CGIBS consultado já listava atos posteriores ao nº 15/2026, ainda não avaliados neste pacote. A [proposta de acordo ao STF divulgada pelo governo](https://www.gov.br/fazenda/pt-br/canais_atendimento/imprensa/notas-conjuntas/fazenda-agu-e-o-comite-gestor-do-ibs-acolhem-pedidos-de-setores-economicos-para-propor-ao-STF-prorrogacao-inicio-da-reforma-tributaria/) não é codificada como alteração vigente; atualizar o pacote após confirmação em fonte judicial/normativa. A licença/reutilização dos documentos de origem e toda interpretação dependem de revisão humana.

O contrato `docs/schemas/pacote-transicao-rtc.v1.schema.json` valida estrutura, estado e proveniência. Uma validação de schema não confirma autenticidade, vigência, interpretação ou aplicação da norma.

## Licença

Código aberto sob a [Apache License 2.0](LICENSE). A licença não concede direito de uso das marcas BrasilStack; materiais de terceiros seguem as próprias licenças.
