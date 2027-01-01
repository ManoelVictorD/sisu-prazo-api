# SLO

- Disponibilidade da demo no Pages: monitoramento horário (uptime.yml) com
  issue automática em falha.
- Latência local: budget p95 do núcleo e da API em `scripts/perf_budget.py`,
  reprova o CI ao estourar; k6 em `tests/carga.k6.js` com p95 menor que
  500ms e erro menor que 1 por cento.
- Frescor: dado dentro da validade de 14 dias ou CI vermelho, sem exceção.
- Erro: respostas 5xx são defeito; erro do cliente é 422 padronizado.

## Alerta por taxa de queima

Objetivo de disponibilidade da demonstração: 99% das verificações
horárias no mês, orçamento de erro de 1%. Queima de 6 ou mais em
janela longa de 24 h com janela curta de 1 h é incidente; 3 ou mais
em 72 h com 6 h é correção priorizada; 1 ou mais em 30 dias com 72 h
revisa o orçamento. Cálculo executável em `scripts/taxa_de_queima.py` e regra completa
em `docs/RUNBOOK.md`.

## Caixa-preta combinada à caixa-branca: 31/12/2026 (ESP-10)

Inventário na leitura do capítulo Monitoring Distributed Systems do
Google SRE Book. Sintoma de fora: `/health` sem resposta, prazo
errado para quem consulta ou erro 5xx na rota de prazos. Causa por
dentro: `/metrics` com requisições, erros e duração, identificador
de requisição em cada resposta e auditoria de método, rota, status
e duração sem dado de quem chamou. Chamado imediato só para sintoma
ativo: health fora do ar ou erro subindo na janela de inscrição.
Detalhe interno sem sintoma, como fonte aguardando conferência,
fica registrado nos dados, sem chamado. Prova executável:
`tests/test_esp_2026_12_31.py` sonda health e metrics juntos.

## Quando chamar uma pessoa (ESP-20, 2027-01-01)

Chamar quando prazo errado estiver no ar perto de marco do Sisu ou a rota de prazos responder erro para quem consulta, com correcao possivel na hora (republicar o dado conferido ou voltar a release anterior) e candidato podendo perder data por confiar na resposta. Aviso de frescor fora de janela e erro isolado de cliente viram painel e registro.
