# Padrão de codificação segura: sisu-prazo-api

Versão 1, 31/12/2026. Referência: NIST SP 800-218 (SSDF 1.1),
prática PW.5.1, padrão de codificação segura por linguagem.

## Python da API (src/sisu_prazo_api/, tests/)

1. Parâmetro de consulta tem teto de tamanho e conversão conferida
   na rota; edição, nota e treineiro fora da faixa viram 422 curto,
   sem eco de entrada longa.
2. Prazo publicado carrega fonte oficial e data de conferência;
   prazo não publicado sai marcado, nunca como fato.
3. Webhook valida assinatura e não chama URL de terceiro nem
   persiste assinante; corpo tem teto e JSON inválido é recusado.
4. Registro de auditoria guarda método, rota conhecida, status e
   duração, sem consulta, sem corpo e sem endereço de quem chamou.
5. Erro interno vira resposta genérica com identificador de
   requisição; pilha e caminho ficam fora da resposta.

## Ferramenta que cobra o padrão

Ruff com família S no `pyproject.toml`, `ruff check` e
`ruff format --check` no CI. O teste `tests/test_esp_2026_12_31.py`
confere a presença do padrão e da família S.
