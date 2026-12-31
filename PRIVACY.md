# Privacidade

O sisu-prazo-api não coleta dado pessoal.

- A API não tem conta, não pede documento e não grava nada: as respostas são
  prazos públicos com fonte oficial e data de conferência.
- A consulta de elegibilidade usa só edição do Enem, nota da redação e
  condição de treineiro informados na hora, sem identificação. Quem pedir
  senha gov.br ou documento em nome deste projeto está aplicando golpe.
- A auditoria registra método, rota conhecida, status e duração, sem query
  string, sem corpo e sem IP.
- A demo no GitHub Pages roda só no navegador: nada é enviado nem gravado.
- O webhook não chama URL de terceiro nem persiste assinante.

Base legal: não há tratamento de dado pessoal; se um dia houver, este
documento e o threat model são atualizados antes da mudança subir.

## Operador e instrução do controlador: fronteira de 31/12/2026

A API não tem conta, não pede documento e não grava nada de quem
consulta; a elegibilidade usa edição, nota e treineiro informados
na hora, sem identificação. Sem dado pessoal, não há controlador
nem operador, e o artigo 39 da LGPD não incide. Se uma rota futura
identificar o estudante, o registro de instrução do controlador
nasce antes dessa rota.
