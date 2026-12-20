# Modelo de ameaças: sisu-prazo-api

Superfície: API HTTP local (FastAPI) + demo estática no GitHub Pages. Sem
conta, sem dado pessoal, sem persistência, sem chamada a URL de terceiro.

## Ativos e fronteiras

- Respostas de prazos (integridade da data e da fonte citada).
- Segredos de ambiente: `SISU_PRAZO_API_KEY`, `SISU_PRAZO_WEBHOOK_SECRET`
  (nunca no código, nunca na imagem, nunca em log).
- Disponibilidade local do processo; reputação do repositório e do Pages.

## Ameaças e controles

| Ameaça | Controle | Evidência |
|---|---|---|
| Entrada hostil (tipos, faixas, texto longo) | Validação estrita no núcleo + teto por parâmetro; 422 padronizado sem eco | `tests/test_api.py`, `tests/test_prazos.py`, fuzz A46 |
| Corpo gigante ou chunked (DoS) | Teto em fluxo (`SISU_PRAZO_MAX_BODY_BYTES`), 413 | teste adversarial de corpo |
| Abuso por volume | Rate limit token bucket O(1), balde coletivo anti-rotação de IP, `/health` fora do limite | testes de rate limit |
| XSS na demo | Sem HTML injetado (só `textContent`), CSP `default-src 'self'`, lint no CI | `tests/test_cli_demo.py`, CI |
| Clickjacking | `X-Frame-Options: DENY` + CSP `frame-ancestors 'none'` na API; frame-buster na demo | testes de headers |
| SSRF pelo webhook | A API nunca chama URL de terceiro; devolve evento assinado para o integrador agendar | `core/webhook.py` |
| Replay ou adulteração de webhook | HMAC-SHA256 sobre `t.corpo`, tolerância de 5 minutos, comparação em tempo constante | testes de assinatura |
| Webhook sem assinatura em produção | Produção exige `SISU_PRAZO_WEBHOOK_SECRET` para subir e rota sem segredo recusa 503 | `config.py`, `app.py`, testes |
| Vazamento em log | Auditoria só com método, rota conhecida, status e duração; sem query, corpo ou IP | teste de auditoria |
| Segredo no repositório | Gitleaks com `[extend] useDefault = true`, TruffleHog `--verify`, push protection, `.env` fora do git | CI |
| Dependência vulnerável | Lock pinado, pip-audit, Trivy, dependency-review, Dependabot com cooldown, Scorecard | CI |
| Workflow comprometido | Actions por SHA + `actions.lock`, permissões mínimas, `persist-credentials: false`, zizmor | CI |
| Prazo vencido ou não publicado exibido com data | Frescor de 14 dias que falha no CI; status declarado em cada prazo; validação reprova nao_publicado com data | `scripts/frescor_check.py`, testes |
| TOCTOU na leitura dos dados | Descritor aberto + `fstat` + leitura pelo descritor, teto de tamanho | `core/dados.py` |
| Ambiente de produção inseguro | Fail-closed: apelido de produção exige chave e segredo e nasce sem `/docs`; ambiente desconhecido não sobe | `config.py`, testes |
| Informação errada a quem depende do prazo | Cada prazo com fonte oficial e data de conferência; aviso educativo; situação contra referência explícita | testes de prazos |
| Pedido de senha gov.br ou documento (golpe) | A API e a demo não pedem conta, senha nem documento; aviso explícito de que nenhum dado pessoal é pedido | README, demo, testes |

## Cobertura por catálogo (A57 a A64)

- **A57 catálogo de ameaças:** superfície = API HTTP sem conta nem dado
  pessoal + demo estática no Pages. Linhas aplicáveis na tabela acima
  (entrada hostil, DoS, XSS, SSRF, replay, log, supply chain, workflow,
  frescor, TOCTOU, ambiente, golpe da senha gov.br); linhas de banco,
  autenticação de usuário, pagamento e upload = N/A por superfície
  inexistente. Cobertura absoluta não é declarada; gap nomeado vira correção
  na mesma passada.
- **A58 ASVS:** L1 aplicável a API pública sem autenticação de usuário final
  nem dado sensível (validação, headers, rate limit, erro sem eco); L2 e L3
  de sessão e conta = N/A por superfície inexistente. Chave de API opcional
  e HMAC de webhook seguem a mesma régua de segredo de ambiente.
- **A59 LLM, agente e MCP:** N/A, sem IA, agente ou MCP; a resposta é regra
  determinística sobre dados versionados, auditável linha a linha.
- **A60 KEV e inventário:** lock pinado + pip-audit, Trivy, Dependabot e
  dependency-review no CI cobrem o inventário; alerta aberto reprova a
  auditoria recorrente.
- **A61 SLSA e proveniência:** sem release binária pública (API roda do
  código-fonte; demo via Pages a partir do commit); SBOM gerado no CI e
  atestação no workflow de release.
- **A62 cloud, K8s, IoT, mobile e desktop:** N/A, só HTTP + web estática; o
  Dockerfile é empacotamento local com usuário sem privilégio e filesystem
  read-only, sem orquestrador nem superfície nativa.
- **A63 humano:** quem depende do prazo sob pressão do calendário:
  linguagem simples, janela e situação claras, aviso educativo, nenhum
  pedido de senha, documento ou conta gov.br; engenharia social contra o
  mantenedor entra no plano de incidentes (`docs/INCIDENT-RESPONSE.md`).
- **A64 detecção e resposta exercitada:** `docs/INCIDENT-RESPONSE.md`,
  uptime agendado, canário A49 plantado com trava de leitura e frescor que
  falha no CI; prazo não publicado exibido com data inventada é o cenário exercitado
  número 1.

## Canário A49: plantado

Token de detecção plantado em 20/12/2026 pela rota padrão do programa
(geração web do canarytokens.org, sem navegador):
https://canarytokens.com/tags/about/articles/2p5r7svg0zmib4lq9x1cxp18n/submit.aspx
A mesma URL https está no README. Nunca acesse: o acesso dispara o alarme.
A trava `canary-trava` confere só por leitura dos arquivos.

## Fora de escopo (superfície inexistente)

Banco de dados, autenticação de usuário final, pagamento, upload, e-mail e
integração com o Portal Único ou conta gov.br não existem neste projeto: controles dessas
superfícies são N/A por inexistência, não por improbabilidade.
