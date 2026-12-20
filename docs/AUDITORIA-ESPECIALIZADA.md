# Auditoria especializada: sisu-prazo-api (20/12/2026)

Gate dos 9 auditores especializados (A98 a A106) no nascimento. Veredito
por auditor com evidência; reprovar corrigiria na mesma passada até PASSA.
O SHA do HEAD conferido está no relatório do lote; push novo invalida o
veredito afetado e exige re-QA.

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-01 Design e personalidade | PASSA | trilho de prazos com marca-texto (papel #fff8e7, roxo #2a1454, marca #ffd23f, coral #d63a2a, trilho de marcos); vizinhos do lote são de outros tipos e identidades; sem paleta Armadaine nem modelo repetido, tokens em demo/styles.css e docs/DESIGN.md |
| AUD-02 Layout visual | PASSA | screenshots desktop, tablet e mobile olhados com rubrica: zero sobreposição, corte ou overflow; trilho e cartões íntegros nos 3 viewports |
| AUD-03 UX, navegação e responsivo | PASSA | tarefa principal executada nos 3 viewports: escolher programa e referência, ver o prazo com fonte e conferência; exemplos rápidos e limpar sem beco sem saída |
| AUD-04 Acessibilidade e performance visual | PASSA | axe 0 critical/serious, foco visível, skip link, aria-busy e status, contraste AA, alvo de 44px, budget de performance executável |
| AUD-05 Front-end | PASSA | demo só com textContent, sem HTML injetado, console zero com interação, estados completos, arquivos de UI abaixo de 800 linhas |
| AUD-06 Back-end | PASSA | validação estrita no núcleo, erro padronizado sem eco, rate limit, teto de corpo, chave e segredo fail-closed, webhook HMAC anti-replay, testes adversariais contra a app real |
| AUD-07 Full-stack | PASSA | contrato OpenAPI mais teste API igual CLI igual demo nos prazos; erro de integração não vira tela branca |
| AUD-08 Arsenal e referências | PASSA | tabela referência, decisão e evidência em docs/ARSENAL-2026-12-20.md, sem bolha de tema |
| AUD-09 Cético independente | PASSA | tentativa de desprovar cada PASSA sobre a evidência bruta: janelas conferidas no edital de 18/12/2026, não publicado sem data, frescor curto; nenhum achado aberto |

## Matriz de cobertura

Contemplado: prazos com fonte oficial e conferência, API com OpenAPI, ETag,
rate limit, erros padronizados, webhook assinado, demo com identidade e
estados, testes em todas as camadas aplicáveis, CI de segurança completo,
frescor, canário A49. Não contemplado por superfície inexistente: banco,
conta de usuário, pagamento, upload, e-mail, hardware, IA e ML. Inserido
neste nascimento: tudo o que está acima, no primeiro commit.

