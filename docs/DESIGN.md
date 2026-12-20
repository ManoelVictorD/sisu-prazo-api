# Design: trilho de prazos com marca-texto

Identidade própria, nunca genérica, nunca paleta Armadaine, nunca repetição
de outro projeto do programa. A metáfora é o trilho de prazos riscado com
marca-texto no mural do cursinho: fundo roxo tinta quadriculado, datas em
amarelo marca-texto, coral para o que ainda não foi publicado.

## Tokens (versionados em demo/styles.css)

| Token | Valor | Uso |
|---|---|---|
| --papel | #fff8e7 | fundo da página |
| --folha | #fffdf4 | cartões e formulários |
| --roxo | #2a1454 | topo, títulos e bordas |
| --roxo-suave | #4b3480 | bordas de campo |
| --texto | #241a3d | texto principal |
| --texto-suave | #554a73 | texto secundário |
| --marca | #ffd23f | marca-texto, datas do trilho |
| --coral | #d63a2a | borda de não publicado, botão principal, foco |
| --coral-texto | #a82318 | coral em texto pequeno (contraste AA) |
| --verde | #1e6b4f | selo publicado e resumo |
| --linha | #d9cdea | bordas suaves |
| --raio | 16px | raio dos cartões |
| --fonte-titulo | Trebuchet MS, Segoe UI | títulos e janelas |
| --fonte-texto | Segoe UI, system-ui | corpo |

## Componentes

- Topo roxo quadriculado com selo do edital, título com marca-texto e trilho
  de 4 marcos (18/01, 19 a 23/01, 29/01, até 02/02) com ponto coral.
- Cartão de prazo com selo de programa e situação: verde para publicado,
  coral tracejado para não publicado (cor nunca é o único sinal, o texto diz
  sem data oficial publicada).
- Estados: carregando (skeleton + aria-busy), vazio (sem programa escolhido
  ou busca sem resultado), erro (role alert), sucesso (resumo + cartões),
  hover, focus visível, active e disabled. Alvo de toque mínimo de 44px,
  zoom 200% sem perda, prefers-reduced-motion respeitado.
- Responsivo conferido em 1440x900, 768x1024 e 390x844 com screenshot
  olhado, zero sobreposição, corte ou overflow (scripts/qa-visual.mjs e
  scripts/visual_regression.py, baselines versionadas).
