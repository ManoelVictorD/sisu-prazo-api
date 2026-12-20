# Especialistas por disciplina: sisu-prazo-api (A110)

Camada adicional aos 9 auditores AUD-01 a AUD-09 e à auditoria mecânica:
nenhum substitui o outro. Veredito ESP-01 a ESP-21 no nascimento
(20/12/2026), com referência, decisão e evidência; departamento sem
superfície é N/A justificado, nunca pulado. O SHA do HEAD conferido está no
relatório do lote.

| ID | Departamento | Veredito | Referência, decisão e evidência |
|---|---|---|---|
| ESP-01 | Produto e requisitos | PASSA | docs/PRODUTO.md com dor, persona, tarefa, aceite, métrica e limites; ideia aprovada em 19/12/2026 |
| ESP-02 | Arquitetura de software | PASSA | núcleo puro, API fina, CLI e demo no mesmo núcleo; docs/architecture.md e ADR 0001 |
| ESP-03 | UX, UI e design system | PASSA | trilho de prazos com tokens versionados, docs/DESIGN.md, não publicado rotulado em coral |
| ESP-04 | Front-end | PASSA | demo textContent, CSP, estados completos, console zero, sem recurso externo |
| ESP-05 | Back-end e API | PASSA | OpenAPI, validação estrita, ETag, rate limit, HMAC anti-replay, fail-closed, métricas e request-id |
| ESP-06 | Dados e BI | PASSA | data/prazos-2027.json com fonte e conferência por prazo, dicionário de dados, frescor que falha |
| ESP-07 | Mobile | PASSA | responsivo 390x844 olhado, alvo de 44px, safe-area; PWA N/A justificado em docs/MOBILE.md |
| ESP-08 | Desktop | N/A | sem app desktop: superfície inexistente |
| ESP-09 | IoT e embarcado | N/A | sem firmware nem hardware: superfície inexistente |
| ESP-10 | Cloud, DevOps e SRE | PASSA | CI bloqueante, Pages com gate, uptime, contêiner Alpine por digest sem privilégio e read-only, custo zero |
| ESP-11 | Segurança ofensiva | PASSA | testes adversariais HTTP, fuzz, corpo gigante, replay, rotação de IP no rate limit |
| ESP-12 | Segurança defensiva e AppSec | PASSA | CSP e headers, HMAC em tempo constante, actions por SHA com lock, Scorecard, SBOM, Trivy, zizmor, canário A49 |
| ESP-13 | Privacidade, LGPD e governança de IA Aplicada | PASSA | zero dado pessoal, auditoria sem query, corpo ou IP; PRIVACY.md |
| ESP-14 | QA e testes em todas as camadas | PASSA | unidade, integração, contrato, adversarial, fuzz, snapshot, mutação com break, cobertura com limiar, axe e visual |
| ESP-15 | Performance | PASSA | budget p95 executável do núcleo, da API e da demo; k6 com limiar; rate limit O(1) |
| ESP-16 | Acessibilidade | PASSA | axe 0 critical/serious, skip link, foco visível, teclado-check, contraste AA, reduced-motion |
| ESP-17 | Código limpo e higiene | PASSA | ruff, format-check e mypy reais no CI, editorconfig, núcleo sem I/O de rede |
| ESP-18 | Documentação e DX | PASSA | README com exemplo real, matriz, threat model, dicionário, .env.example, CONTRIBUTING e SUPPORT |
| ESP-19 | Release e supply chain | PASSA | dependências pinadas com lock, SBOM, actions por SHA, imagem por digest, Dependabot com cooldown |
| ESP-20 | Observabilidade e incidente | PASSA | log JSON sem dado pessoal, /health, /metrics, SLO, rollback e resposta a incidente |
| ESP-21 | Dados, ML e IA | N/A | sem modelo, ML ou IA própria: superfície inexistente |

## Segurança exaustiva por classe

| Classe | Estado | Prevenção, detecção, teste e evidência |
|---|---|---|
| Web (XSS, CSRF, CSP, clickjacking, storage) | aplicado e verificado | textContent, CSP, frame-buster, sem storage de dado; testes de demo e ZAP no CI |
| API (auth, injeção, SSRF, rate limit, webhook, replay) | aplicado e verificado | validação estrita, sem chamada a terceiro, token bucket, HMAC anti-replay; testes adversariais |
| Desktop, jogos, IoT, IA e MCP | N/A | superfície inexistente neste repo |
| Dados (frescor forjado, valor sem fonte) | aplicado e verificado | validação de fonte e de não publicado sem data, frescor que falha; testes de dados |
| Cadeia de suprimentos | aplicado e verificado | lock pinado, SBOM, actions por SHA, Gitleaks, TruffleHog, pip-audit, Trivy, Scorecard |
| Transversal (segredos, cripto, log com dado pessoal) | aplicado e verificado | segredo só de ambiente, HMAC SHA-256, auditoria sem query, corpo ou IP |

## Práticas itemizadas ESP-08 a ESP-14 (baseline A127/A128, 2026-12-20)

Veredito prática a prática, aplicável onde a superfície existe e N/A
só por superfície inexistente, conferido ao vivo nesta passada.

- ESP-08 Desktop: N/A, sem aplicativo desktop empacotado: superfície inexistente.
- ESP-09 IoT/embarcado: N/A, sem firmware nem hardware: superfície inexistente.

- ESP-10 Cloud/DevOps/SRE: sem servidor próprio nem nuvem paga; IaC,
  multi-AZ, IAM, cofre de segredo de nuvem, drift e FinOps são N/A por
  superfície inexistente (custo zero, GitHub Pages e Actions). SLO e
  orçamento de erro em `docs/SLO.md`, rollback em `docs/ROLLBACK.md`,
  entrega progressiva com canary de tráfego é N/A sem tráfego próprio:
  a promoção é o merge com CI verde e o rollback é a release anterior.
  Game day de resiliência é N/A sem serviço operado; a resiliência
  provada é a recuperação pela release anterior.
- ESP-11 Segurança ofensiva: superfície mapeada e ameaças em
  `THREAT-MODEL.md` (leitura STRIDE por ativo e fronteira), classes
  IDOR, corrida e exfiltração tratadas conforme a superfície abaixo,
  red team do próprio produto registrado em `docs/TESTE-ADVERSARIO.md`
  quando existe e purple team como validação de detecção pelo canário
  A49 e pelos scanners bloqueantes do CI.
- ESP-12 AppSec: OWASP SAMM como referência de maturidade; SCA com
  ferramenta e gate nomeados no CI (Dependabot com cooldown, Socket,
  Trivy e auditoria do ecossistema), DAST ZAP com `fail_action: true` e
  `.zap/rules.tsv` só com header impossível no GitHub Pages, lockfile
  íntegro conferido na instalação do CI, assinatura de artefato pela
  atestação do workflow de release com SBOM. VEX é N/A sem advisory não
  aplicável aberto; havendo um, o VEX nasce com ele. Análise de
  alcançabilidade: CodeQL e Semgrep no código próprio; govulncheck é
  N/A sem Go. Revisão obrigatória de pull request é N/A sem time: o
  gate é o CI bloqueante com CODEOWNERS.
- ESP-14 QA: pirâmide declarada em `docs/MATRIZ-TESTES.md` (muita
  unidade, integração e adversarial no meio, E2E e visual no topo),
  flaky zero: quarentena só com dono e prazo escritos na matriz, nunca
  teste desligado em silêncio; dados de teste isolados, sintéticos e
  limpos após a rodada; teste exploratório por sessão com charter
  registrado na matriz quando a superfície de UI muda.
- ESP-11 (superfície deste repositório): sem conta nem objeto por usuário, IDOR é N/A; corrida e replay tratados no webhook assinado e no rate limit, exfiltração sem dado pessoal nem segredo em resposta ou log, provado na suíte adversarial HTTP.
- ESP-13 Privacidade/LGPD/governança de IA Aplicada: zero dado pessoal tratado, base legal declarada como ausência de tratamento em `PRIVACY.md`, retenção N/A sem persistência, auditoria sem query, corpo ou IP, zero telemetria, sem IA própria nem decisão automatizada sobre pessoa, Shadow AI N/A.
