# Produto: sisu-prazo-api

## Dor real

O edital do Sisu 2027 saiu em 18/12/2026 com calendário novo (resultado do
Enem 2026 em 18/01/2027, inscrições de 19 a 23/01/2027, chamada regular em
29/01/2027, lista de espera até 02/02/2027) e aplicativo, escola e portal
continuam informando a data inferida do ano passado, sem fonte nem data de
conferência. Aluno que perde a janela de cinco dias perde a vaga do ano; para
o aplicativo, é a reclamação que mata a nota na loja. Prouni e Fies ainda sem
edital de candidatos na conferência de 20/12/2026 agravam o risco de data
inventada circulando como previsão.

## Persona e tarefa principal

Desenvolvedor de aplicativo de estudo, escola, cursinho e portal de educação
integrando prazo versionado; aluno conferindo a janela com a fonte ao lado.
Tarefa principal: consultar o prazo do programa e ver janela, situação, fonte
oficial e data de conferência em menos de um minuto, com não publicado
explícito quando o edital ainda não saiu.

## Critério de aceite

- Todo prazo com programa, etapa, status, fonte https e data de conferência;
  não publicado com datas nulas.
- Situação calculada contra referência explícita; edições do Enem de 2024,
  2025 e 2026 na regra de elegibilidade do Sisu 2027.
- Erro padronizado sem eco; OpenAPI; ETag; rate limit; webhook assinado.
- Demo testável no Pages com o mesmo núcleo; nenhum dado pessoal pedido.

## Métrica

Uso da demo e da API local, issues de prazo divergente com fonte, e frescor
cumprido (Prouni e Fies conferidos dentro da validade de 14 dias).

## Limites

Não inscreve ninguém, não usa conta gov.br, não substitui o edital do MEC nem
o Portal Único, não prevê data de programa sem edital publicado.

## Produto, persona e métricas (ESP-01)

Jobs-to-be-done (JTBD): Quando integro ou confiro um prazo de Enem, Sisu, Prouni ou Fies, quero janela, fonte oficial e data de conferência juntas, para nunca publicar data inventada.

Métrica North Star: Consultas de prazo respondidas com fonte e data de conferência presentes.

Métrica de guarda: Prazo sem edital continua não publicado, com datas nulas, nunca estimado.

