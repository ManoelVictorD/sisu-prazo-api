# Cartão do conjunto de dados: sisu-prazo-api

Conjunto: prazos oficiais com fonte, data de conferência e validade. O dicionário campo a campo mora em
`docs/DICIONARIO-DE-DADOS.md`; este cartão declara origem, limite e
conferência, no espírito dos datasheets for datasets.

## Origem e finalidade

Fonte nomeada com data no próprio dado e no dicionário. A finalidade
é a do produto: responder com a fonte ao lado, nunca com número sem
procedência. Dado pessoal não entra no conjunto publicado.

## Cobertura e viés declarado

O recorte é o da fonte oficial publicada. O que a fonte não publica
fica declarado como ausência, nunca preenchido por estimativa.
Viés conhecido é o da cobertura da fonte: quem está fora do recorte
oficial não aparece, e a interface diz isso em vez de esconder.

## Precisão medida, nunca afirmada

A conferência é por teste executável no CI: frescor dentro da
validade, reconciliação do número publicado com a fonte e contrato
de forma do dado. Número que não reconcilia reprova a publicação.

## Deriva e frescor

Validade declarada e workflow de frescor que falha quando vence.
Fonte que muda de forma, volume ou domínio quebra o contrato e
aparece como CI vermelho, não como dado velho silencioso.

## Avaliação humana amostral

Antes de publicar mudança de regra ou de recorte, uma amostra é
conferida por rubrica escrita: fonte certa, data certa, recorte
declarado e texto em linguagem simples. Quem confere não é quem
montou a mudança, e a incerteza fica registrada.
