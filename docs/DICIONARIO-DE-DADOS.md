# Dicionário de dados

Fonte única: `data/prazos-2027.json` (versão em `versao_dados`).

| Campo | Tipo | Significado |
|---|---|---|
| programas[].id | enem, sisu, prouni ou fies | programa do prazo |
| programas[].status_2027 | texto | situação do edital de 2027 |
| prazos[].id | texto kebab | identificador estável do prazo |
| prazos[].etapa / titulo | texto | etapa e nome exibido |
| prazos[].status | publicado ou nao_publicado | grau de oficialidade declarado |
| prazos[].inicio / fim | data ISO ou nulo | janela oficial; nulo quando não publicado |
| prazos[].horario_fim | HH:MM ou nulo | horário de Brasília quando a fonte declara |
| prazos[].fuso | America/Sao_Paulo | fuso dos horários declarados |
| prazos[].edicoes_enem | lista de anos | edições aceitas na etapa |
| prazos[].fonte_id | texto | aponta para fontes[] |
| prazos[].data_conferencia | data ISO | quando a fonte foi conferida |
| fontes[].nome / assunto | texto | órgão e o que ele sustenta |
| fontes[].fonte | texto com URL https | fonte conferível |
| fontes[].data_fonte | data ISO | data da fonte ou da coleta |
| situacao | calculado | nao_publicado, encerrado, em_andamento, proximo ou futuro |
| referencia | data ISO | data contra a qual a situação é calculada |

Frescor: `data/frescor.json` com atualizado_em, validade_dias, fonte e
natureza; vencido falha no CI. Registro nao_publicado com data reprova a
validação: data inventada é proibida por construção.
