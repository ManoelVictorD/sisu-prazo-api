# Arquitetura

Núcleo puro sem I/O de rede, API fina, CLI e demo consumindo o mesmo núcleo.

- `src/sisu_prazo_api/core/dados.py`: leitura validada de
  `data/prazos-2027.json` (descritor + fstat, sem TOCTOU), fontes, programas
  e prazos; nao_publicado com data reprova.
- `core/prazos.py`: situação contra referência, próximos, elegibilidade do
  Sisu 2027, fontes e metodologia.
- `core/webhook.py`: eventos de abertura, fechamento e revisão,
  HMAC-SHA256, validação anti-replay.
- `app.py`: FastAPI, rate limit token bucket O(1) com transbordo, teto de
  corpo em fluxo, ETag e cache, erros padronizados, headers, auditoria e
  métricas sem dado pessoal, gzip, request-id.
- `cli.py`: prazos, programas, próximos, elegibilidade, fontes, metodologia,
  servidor.
- `demo/`: trilho de prazos estático que espelha o núcleo no navegador
  (mesmos prazos e mesma regra, travado por teste de contrato).
- `data/frescor.json`: validade de 14 dias que falha no CI ao vencer.

Contrato versionado em `/v1` + OpenAPI. Sem banco, sem fila, sem chamada a
terceiro: escalar é rodar mais processos atrás de proxy com rate limit
próprio (o limite local é por processo, documentado no código).
