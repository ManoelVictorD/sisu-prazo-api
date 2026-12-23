# sisu-prazo-api: plantão da API de prazos

Quem consome esta API é aplicativo, escola e portal que não podem
mostrar a data inferida do ano passado. O edital do Sisu 2027 saiu em
18/12/2026: Enem em 18/01/2027, inscrições de 19 a 23/01 até 23h59 de
Brasília, chamada regular em 29/01 e lista de espera até 02/02. Prazo
errado aqui faz aluno perder a janela, então o plantão trata dado
como serviço crítico e disponibilidade como segunda prioridade.

## Primeiros comandos num incidente

Suba local com `python -m sisu_prazo_api servidor --porta 8000` e
pergunte à própria API: `curl http://127.0.0.1:8000/health` diz se o
processo vive; `curl http://127.0.0.1:8000/v1/proximos` mostra o que
o consumidor enxerga. Para conferir sem servidor,
`python -m sisu_prazo_api prazos --programa sisu --referencia 2026-12-20`
imprime o calendário com fonte e data de conferência de cada prazo.

## Sintomas por camada

- Data divergindo do edital: o defeito está em
  `data/prazos-2027.json` ou na leitura em
  `src/sisu_prazo_api/core/prazos.py`. Corrija o JSON citando o
  edital, nunca ajuste a resposta na camada HTTP.
- Prouni ou Fies exibindo data sem edital publicado: proibido neste
  projeto. Sem fonte oficial, o campo é ausência declarada; data
  inventada é incidente grave mesmo se depois se confirmar.
- Resposta 5xx: defeito nosso, sempre. Erro do cliente é 422
  padronizado; 5xx em `/v1/prazos` ou `/v1/elegibilidade/sisu` pede
  log estruturado pelo request-id antes de qualquer reinício.
- Webhook de mudança recusando assinatura válida: confira o segredo
  configurado e o relógio da máquina; `POST /v1/webhook/validar`
  existe para testar a assinatura sem disparar mudança real.
- Latência subindo: `scripts/perf_budget.py` cobra o orçamento p95
  no CI e `tests/carga.k6.js` mede sob carga; estouro reprova a
  subida, não vira observação.

## Saúde e frescor

`GET /health` para o processo, `/metrics` para contadores, e o
`uptime.yml` horário vigiando a demonstração no Pages com orçamento
de erro de 1% ao mês. O sinal que manda é o frescor: dado dentro da
validade de 14 dias ou CI vermelho, sem exceção, porque prazo com
conferência velha é prazo não confirmado. `atualiza-dados.yml`
propõe atualização; quem aprova é gente conferindo a fonte.

## Subida e volta

A API não guarda estado: subir é publicar a versão nova e confirmar
`/health` e `/v1/proximos` na sequência. Rollback é voltar o commit na
main pelo fluxo normal, com CI verde, ou republicar o Pages do commit
anterior. Dado errado não se corrige com rollback silencioso:
corrige-se o JSON com fonte nova, versão de dados nova e registro no
changelog, como manda `docs/ROLLBACK.md`. Segredo comprometido não
volta: rotaciona, conforme `docs/INCIDENT-RESPONSE.md`.

## Quem acionar e quando

Mantenedor: Manoel Victor Duarte. Divergência de prazo contra o MEC
escala na hora, com link do edital na issue, em qualquer dia da
semana durante a janela de inscrições. Fora da janela, entra na fila
do dia. Relato de segurança segue o canal privado do `SECURITY.md`.
