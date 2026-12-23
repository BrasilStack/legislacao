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

## Licença

Código aberto sob a [Apache License 2.0](LICENSE). A licença não concede direito de uso das marcas BrasilStack; materiais de terceiros seguem as próprias licenças.
