# sisu-prazo-api

![Tela inicial em desktop, baseline visual versionada](tests/visual-baselines/desktop.png)

**Qual é o prazo do Sisu 2027, e quem confirmou?**

O MEC publicou o edital do **Sisu 2027** em **18/12/2026** com calendário novo:
resultado do Enem 2026 em **18/01/2027**, inscrições de **19 a 23/01/2027** até
as 23h59 de Brasília, chamada regular em **29/01/2027** e manifestação de
interesse na lista de espera de **29/01 a 02/02/2027**. Aplicativo, escola e
portal que continuam mostrando a data inferida do ano passado fazem o aluno
perder a janela. Esta API livre entrega cada prazo com **fonte oficial e data
de conferência**, local e documentada.

Prouni e Fies de 2027 ainda não tinham edital de candidatos publicado na
conferência de **20/12/2026**. Aqui eles entram como **nao_publicado**, com
datas nulas: sem edital, sem data inventada.

Demonstração no navegador (trilho de prazos, roda só no seu aparelho):
https://manoelvictord.github.io/sisu-prazo-api/

## Prazos de 2027

| Prazo | Janela oficial | Status | Fonte e conferência |
|---|---|---|---|
| Edital do Sisu 2027 | 18/12/2026 | publicado | MEC, 18/12/2026, conferido em 20/12/2026 |
| Resultado do Enem 2026 | 18/01/2027 | publicado | MEC, edital do Sisu 2027 |
| Inscrições do Sisu 2027 | 19 a 23/01/2027, até as 23h59 de Brasília | publicado | MEC, edital do Sisu 2027 |
| Chamada regular do Sisu 2027 | 29/01/2027 | publicado | MEC, edital do Sisu 2027 |
| Lista de espera do Sisu 2027 | 29/01 a 02/02/2027, até as 23h59 de Brasília | publicado | MEC, edital do Sisu 2027 |
| Inscrições e chamadas do Prouni 2027 | sem data oficial | nao_publicado | Portal Único, conferido em 20/12/2026 |
| Inscrições e resultado do Fies 2027 | sem data oficial | nao_publicado | Portal Único, conferido em 20/12/2026 |

Valem para o Sisu 2027 as edições do Enem de **2024, 2025 e 2026**, com nota
da redação maior que zero e sem participação como treineiro na edição usada.
A inscrição é gratuita e feita só no Portal Único de Acesso ao Ensino
Superior, com conta gov.br.

Cada prazo carrega programa, etapa, status, início e fim quando publicados,
horário de Brasília quando a fonte declara, edições do Enem aceitas, fonte
com URL https e data de conferência. A situação (encerrado, em andamento,
próximo, futuro, não publicado) é calculada contra uma data de referência
explícita, então a mesma consulta devolve sempre a mesma resposta.

## Como rodar

```bash
pip install -r requirements.txt
python -m sisu_prazo_api prazos --programa sisu --referencia 2026-12-20
python -m sisu_prazo_api proximos --referencia 2026-12-20
python -m sisu_prazo_api servidor --porta 8000
```

## Endpoints

| Rota | O que devolve |
|---|---|
| `GET /v1/prazos?programa=sisu` | prazos do programa com fonte e conferência |
| `GET /v1/prazos/sisu-inscricoes-2027` | um prazo pelo id |
| `GET /v1/programas` | Enem, Sisu, Prouni e Fies com o status de 2027 |
| `GET /v1/programas/sisu` | um programa com os prazos dele |
| `GET /v1/proximos?referencia=2026-12-20&limite=5` | próximos prazos publicados |
| `GET /v1/elegibilidade/sisu?edicao_enem=2026&nota_redacao=800&treineiro=false` | regra da edição do Enem |
| `GET /v1/fontes` | fontes embarcadas com URL e data |
| `GET /v1/metodologia` | método, status, situações e limites |
| `POST /v1/webhook/mudanca` | eventos de abertura, fechamento e revisão assinados (HMAC) |
| `POST /v1/webhook/validar` | valida `X-Sisu-Prazo-Assinatura` |
| `GET /openapi.json` | contrato OpenAPI (só em desenvolvimento) |
| `GET /health` | saúde do processo |

Exemplo:

```bash
curl "http://127.0.0.1:8000/v1/prazos?programa=sisu&referencia=2026-12-20"
```

Erros são padronizados: `{"erro": {"codigo": "parametros_invalidos",
"mensagem": "..."}, "detail": "..."}`, sem eco da entrada. GET público usa
cache com ETag forte (304 em `If-None-Match`). Rate limit local por IP,
headers de segurança e auditoria JSON sem dado pessoal.

## Webhook de mudança

`POST /v1/webhook/mudanca` monta os eventos de abertura e fechamento de cada
prazo publicado (30, 7, 1 e 0 dias antes) e um evento de revisão para cada
prazo não publicado, cada um com corpo canônico e assinatura HMAC-SHA256
para o cabeçalho `X-Sisu-Prazo-Assinatura` (`t=<unix>,v1=<hmac>` sobre
`t.corpo`, tolerância de 5 minutos contra replay). A API não chama URL de
terceiro: quem integra agenda o disparo e confere a fonte oficial ao receber
revisão. Sem `SISU_PRAZO_WEBHOOK_SECRET` configurado a rota recusa (503); em
produção, sem chave e sem segredo a API nem sobe.

## Configuração

Variáveis em `.env.example`: `SISU_PRAZO_ENV`, `SISU_PRAZO_API_KEY`,
`SISU_PRAZO_WEBHOOK_SECRET`, `SISU_PRAZO_RATE_LIMIT_PER_MINUTE`,
`SISU_PRAZO_MAX_BODY_BYTES`, `SISU_PRAZO_DOCS`. Segredo nunca no código.

## Frescor dos dados

Os dados têm validade curta (14 dias a partir de 20/12/2026) porque Prouni e
Fies aguardam edital de candidatos: `scripts/frescor_check.py` falha no CI
quando a validade vence, forçando nova conferência na fonte oficial antes do
resultado do Enem. Prazo vencido nunca é exibido como atual em silêncio, e
prazo não publicado nunca ganha data por inferência: a validação dos dados
reprova registro nao_publicado com data.

## Aviso

Conteúdo educativo com fonte e data. Não substitui o edital do MEC nem o
Portal Único de Acesso ao Ensino Superior. Nenhum dado pessoal é pedido nem
gravado: a consulta de elegibilidade usa só edição, nota da redação e
condição de treineiro informados na hora, sem identificação.

## Segurança e qualidade

Threat model em `THREAT-MODEL.md`, matriz de testes em
`docs/MATRIZ-TESTES.md`, design em `docs/DESIGN.md`, auditoria de nascimento
em `docs/AUDITORIA-NASCIMENTO.md`. CI bloqueante com testes, cobertura com
limiar, mutação dirigida, axe, regressão visual em 3 viewports, console
silencioso, CodeQL, Semgrep, Trivy, Gitleaks, TruffleHog, pip-audit,
Scorecard, zizmor, SBOM e ZAP.

Token de detecção (canário A49), plantado em 20/12/2026. Nunca acesse: o
acesso dispara o alarme.
https://canarytokens.com/tags/about/articles/2p5r7svg0zmib4lq9x1cxp18n/submit.aspx

## Licença

MIT. Veja `LICENSE`.

## Documentação

[como a documentação se organiza](docs/DOCUMENTACAO.md), [performance e orçamento](docs/PERFORMANCE.md), [runbook de operação](docs/RUNBOOK.md), [release e verificação de atestação](docs/RELEASE.md) e [cartão do conjunto de dados](docs/DATASET-CARD.md).
