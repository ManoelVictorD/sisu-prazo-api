# Matriz de testes: sisu-prazo-api

| Camada | Onde | O que prova |
|---|---|---|
| Unidade | `tests/test_prazos.py` | janela oficial do Sisu, não publicado sem data, situação em todas as fases, elegibilidade 2024 a 2026, próximos, webhook |
| Integração HTTP | `tests/test_api.py` | app real via TestClient: rotas, ETag/304, headers, rate limit 429, chave de API, webhook assinado e validado, corpo gigante 413, erros padronizados |
| Contrato | `test_openapi_contrato` + `tests/test_fullstack_contrato.py` | OpenAPI lista rotas e parâmetros; API, CLI e demo dizem o mesmo prazo |
| Adversarial | parametrizados 422 e hostil | tipos errados, faixas, texto com script sem eco, JSON quebrado, replay de webhook |
| Fuzz | `fuzz/fuzz_target.py` (Atheris, workflow agendado) | entrada arbitrária nunca quebra prazos nem elegibilidade |
| Snapshot | `tests/snapshots/prazos.json` | resposta completa de prazos travada na referência |
| CLI | `tests/test_cli_demo.py` | prazos, programas, próximos, elegibilidade, fontes, metodologia, erro com código 2 |
| Demo estática | `tests/test_cli_demo.py` + CI | sem HTML injetado, sem console, sem recurso externo, CSP, identidade própria, UI até 800 linhas, sem resíduo do modelo |
| Cobertura | pytest-cov, `fail_under` no `pyproject.toml` | limiar medido no nascimento (ratchet) |
| Mutação | `scripts/mutation_check.py` + `mutation.config.json` | 4 mutantes dirigidos, break 100 |
| Acessibilidade | axe via `scripts/visual_regression.py` e `scripts/qa-visual.mjs` | 0 violações critical/serious nos 3 viewports |
| Regressão visual | baselines em `tests/visual-baselines/` | 1440x900, 768x1024, 390x844 dentro do teto; screenshots olhados |
| Console silencioso | `scripts/console_check.py` | 0 mensagens no Chromium real, com interação |
| Performance | `scripts/perf_budget.py` + `tests/carga.k6.js` | budget p95 do núcleo, da API e tamanho da demo; k6 p95 menor que 500ms |
| Frescor | `scripts/frescor_check.py` | falha quando a validade dos dados vence |
| Segurança (CI) | CodeQL, Semgrep, Trivy, Gitleaks, TruffleHog, pip-audit, Scorecard, dependency-review, zizmor, SBOM, ZAP, secret-scan | bloqueante em achado |
| N/A por superfície inexistente | não se aplica | banco, pagamento, upload, e-mail, hardware/HIL, IA/ML: não existem neste projeto |

Comandos: `python -m pytest -q --cov=src`, `python scripts/mutation_check.py`,
`python scripts/frescor_check.py`, `python scripts/perf_budget.py`,
`python scripts/console_check.py`, `python scripts/visual_regression.py`,
`node scripts/qa-visual.mjs`.
