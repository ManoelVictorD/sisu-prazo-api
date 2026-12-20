# ADR 0001: decisões do nascimento

Data: 2026-12-20. Estado: aceito.

1. Sem edital, sem data: prazo nao_publicado tem início e fim nulos e a
   validação reprova data inventada; previsão disfarçada é defeito.
2. Status declarado por prazo (publicado, nao_publicado) com fonte oficial
   https e data de conferência em cada registro.
3. Situação calculada contra data de referência explícita: resposta
   reproduzível e testável em qualquer dia, sem relógio escondido.
4. Webhook sem chamada a terceiro: a API devolve evento assinado e o
   integrador agenda; SSRF fora por desenho.
5. Frescor curto de 14 dias enquanto Prouni e Fies aguardam edital de
   candidatos: vencido falha alto.
6. Demo estática espelhando o núcleo, travada por teste de contrato de
   prazos: vitrine testável sem servidor e sem dado pessoal.
