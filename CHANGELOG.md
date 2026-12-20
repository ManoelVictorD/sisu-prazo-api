# Changelog

Formato baseado em Keep a Changelog e versionamento SemVer. Mudança sem registro aqui é defeito.

## [Não lançado]

### Adicionado

- Performance de campo e quadros longos, fronteira de erro acessível, runbook com alerta por taxa de queima, documentação nos quatro modos, canal de release com verificação de atestação e conferência de links no CI.

## 1.0.0 (2026-12-20)

- Nascimento do sisu-prazo-api no lote de 20/12/2026 (ideia aprovada em
  19/12/2026): prazos de Enem, Sisu, Prouni e Fies de 2027 com fonte oficial
  e data de conferência; Sisu 2027 com edital de 18/12/2026 e Prouni e Fies
  como nao_publicado, sem data inventada.
- Situação contra data de referência explícita e regra de elegibilidade das
  edições do Enem de 2024, 2025 e 2026.
- API FastAPI com OpenAPI, ETag e cache, rate limit local, erros
  padronizados sem eco, webhook de mudança assinado com HMAC e validação
  anti-replay, auditoria sem dado pessoal.
- Demo trilho de prazos no GitHub Pages, identidade própria, estados
  completos, axe e regressão visual em 3 viewports.
- Nascimento completo: cobertura com limiar medido, mutação dirigida com
  break, fuzz, frescor que falha ao vencer, canário A49 plantado.
