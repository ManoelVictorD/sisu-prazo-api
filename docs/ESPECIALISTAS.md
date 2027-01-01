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

## Práticas itemizadas ESP-15 a ESP-21 (baseline A129/A130, 2026-12-20)

Veredito prática a prática, aplicável onde a superfície existe e N/A
só por superfície inexistente, conferido ao vivo nesta passada.

- ESP-15 Performance: aplicado. Orçamento medido no CI e
  `lighthouserc.json` com LCP até 2,5 s, CLS até 0,1, bloqueio até
  200 ms e teto de JavaScript e CSS do resumo de recursos.
  Core Web Vitals de campo medidos no aparelho por
  `observabilidade-ui.js`, com diagnóstico de INP por Long Animation
  Frames: quadro acima de 50 ms com bloqueio e script causador.
  RAIL, CSS crítico, preload, cache e perfil antes de otimizar
  declarados em `docs/PERFORMANCE.md`; teste de carga com p95 e p99 além do erro em `tests/carga.k6.js`. HTTP/2 ou superior é o
  do GitHub Pages onde a demonstração mora, sem servidor próprio
  para declarar; índice de banco e N+1 são N/A sem banco próprio.
- ESP-16 Acessibilidade: aplicado e verificado. Skip link com âncora
  real, landmarks, rótulos e regiões vivas nomeados, foco visível,
  alvo de toque de 44 por 44 px e linguagem simples. Critérios novos
  da WCAG 2.2 conferidos um a um: foco não obscurecido (2.4.11) sem
  elemento fixo cobrindo o foco e com margem de rolagem nos alvos,
  arrastar com alternativa de toque simples (2.5.7) sem gesto de
  arrastar obrigatório, alvo mínimo (2.5.8) acima do piso interno de
  44, ajuda consistente (3.2.6) no mesmo lugar em toda tela, entrada
  redundante evitada (3.3.7) sem pedir de novo o que já foi dado e
  autenticação acessível (3.3.8) sem teste de memória onde houver
  entrada. Axe executável e teclado conferidos no CI.
- ESP-17 Código limpo: aplicado. `.editorconfig` e `.gitattributes`
  presentes, lint, formato e typecheck reais reprovando no CI,
  cache e artefato gerado fora do versionamento, conventional
  commits declarados no `CONTRIBUTING.md`, refatoração protegida por
  teste de caracterização antes de mexer no comportamento. Knip é superfície inexistente sem `package.json` de produto; código morto em Python é cobrado por ruff (regras F) no CI e os scripts avulsos são entradas nomeadas do CI.
- ESP-18 Documentação e DX: aplicado. README com o que é, por que,
  como usar e captura da interface; `CONTRIBUTING.md`,
  `CODE_OF_CONDUCT.md`, templates de issue e de pull request,
  `CHANGELOG.md` no formato Keep a Changelog e `SUPPORT.md`.
  Documentação nos quatro modos do Diátaxis declarada em
  `docs/DOCUMENTACAO.md`, exemplo executável como está escrito,
  link relativo quebrado zero conferido por ferramenta no CI e
  onboarding pelo caminho do README em minutos. Documentação
  versionada separada é N/A sem versão pública paralela: o documento
  acompanha a release.
- ESP-19 Release e supply chain: aplicado. Tag SemVer com release e
  notas por versão, SBOM anexado e atestação de proveniência do
  workflow de release. Canal estável e de prévia declarados em
  `docs/RELEASE.md`, com verificação da atestação por quem consome
  em `scripts/verificar-atestacao.sh`, identidade do assinante
  conferida e caminho offline com bundle registrado.
- ESP-20 Observabilidade: aplicado. Fronteira de erro acessível na
  interface por `observabilidade-ui.js`, sem vazar dado pessoal.
  Runbook em `docs/RUNBOOK.md` com sinais, recuperação, postmortem
  sem culpa, painel de operação e custo de observabilidade zero
  declarado. Alerta de uptime que fecha só na recuperação e alerta
  por taxa de queima do orçamento de erro em janelas múltiplas no
  runbook e em `docs/SLO.md`, com calculadora executável. Métricas
  RED em serviço e USE em recurso declaradas por superfície no
  runbook; tracing OpenTelemetry com span por pedido no middleware de
  observabilidade, sem exportador nem coletor por padrão, e log
  estruturado JSON com request-id, sem dado pessoal.
- ESP-21 Dados, ML e IA Aplicada: aplicado: cartão do conjunto de dados em `docs/DATASET-CARD.md` com origem, cobertura e viés declarado, precisão medida por teste e deriva por frescor; sem modelo de ML, cartão de modelo é N/A por superfície inexistente. Avaliação humana amostral com rubrica e avaliador independente declarada no cartão.

- ESP-20 Observabilidade e incidente, 2026-12-23: PASSA, `docs/RUNBOOK.md` reescrito por camada da API, com `/health`, frescor de 14 dias e proibição de data sem edital; a versão anterior reprovou na re-auditoria por similaridade.

## Calendário do Sisu sob auditoria de especialistas: 31/12/2026

Commit de partida `90ab4ed6478589b04b80cd8cd1f9785034e8a723`. A API que responde prazo oficial com
fonte e data de conferência recebeu os sete vereditos:

**ESP-08 Desktop: N/A.** Electron e BrowserWindow foram buscados e
não existem; quem responde é HTTP, quem mostra é página estática.

**ESP-09 IoT/embarcado: N/A.** Sem firmware, sem ESP32, sem MQTT;
nenhum aparelho conversa com esta API.

**ESP-10 Cloud/DevOps/SRE: PASSA.** Health calado ou prazo errado
é o sintoma de fora; metrics, identificador de requisição e
auditoria de rota são a causa por dentro. O par está inventariado
em docs/SLO.md e sondado junto no teste novo, na leitura do Google
SRE Book.

**ESP-11 Segurança ofensiva: N/A.** Não há conta para enumerar;
prazo_id e programa_id nomeiam item de calendário público.

**ESP-12 Defensiva/AppSec: PASSA.** Padrão de codificação segura
da API em docs/CODIFICACAO-SEGURA.md, PW.5.1 do SSDF, cobrado pelo
Ruff com família S.

**ESP-13 Privacidade/LGPD: N/A.** Consulta sem identificação e sem
gravação; artigo 39 não encontra operador nem controlador.

**ESP-14 QA: PASSA.** MC/DC da elegibilidade: edição, redação e
treineiro derrubando a elegibilidade um por vez.

## ESP-15 a ESP-21 (2027-01-01)

| Pratica | Veredito | Evidencia nesta passada |
|---|---|---|
| ESP-15 imagem responsiva | N/A | Demonstracao sem imagem de conteudo; favicon SVG, quadros de prazo em texto e PNG apenas em baseline. Nada para srcset ou sizes apos a busca. |
| ESP-16 titulo da pagina | PASSA | Titulo unico da demonstracao nomeia prazos do Sisu 2027 com fonte; escolher programa ou conferir elegibilidade acontece na mesma pagina, sem dado de candidato no titulo. |
| ESP-17 excecao nao ignorada | PASSA | Limpeza de rotas simuladas da QA visual deixou de engolir erro e avisa com nome; arquivo ilegivel do check-links justificado. |
| ESP-18 ambiente documentado | PASSA | .env.example existente completado com SISU_PRAZO_DADOS, ferramentas de QA e BASE_URL do k6, sem valor real; protecao de .env ja existia. |
| ESP-19 dependency review | PASSA | Workflow proprio restrito a pull_request, fail-on-severity high e action fixada por SHA completo, relidos no conteudo. |
| ESP-20 alerta acionavel | PASSA | Regra de chamado sobre prazo errado ou API fora no docs/SLO.md. |
| ESP-21 esquema de modelo | N/A | Prazos servidos de dado versionado com fonte e conferencia; busca sem treino, inferencia, embedding ou biblioteca de modelo. |
