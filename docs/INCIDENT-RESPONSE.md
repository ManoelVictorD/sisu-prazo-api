# Resposta a incidente

## Cenários exercitados

1. Prazo vencido ou edital novo sem atualização: frescor falha no CI;
   corrigir `data/prazos-2027.json` com o edital novo, nova data e versão,
   testes e snapshot atualizados na mesma passada.
2. Data errada publicada: corrigir dado e teste, changelog, e avisar na
   issue ou release a data antiga, a correta e a fonte.
3. Segredo vazado: revogar a chave e o segredo de webhook no ambiente,
   rotacionar, varrer histórico com Gitleaks e TruffleHog, registrar o
   ocorrido sem expor o valor.
4. Pages fora do ar: workflow de uptime abre issue; conferir Deploy Pages e
   republicar a partir da main verde.
5. Dependência vulnerável: Dependabot e pip-audit reprovam; atualizar com
   lock regenerado e CI verde antes do merge.

## Regras

Nunca apagar histórico para esconder incidente. Correção com evidência,
segunda verificação e registro no changelog. Contato de segurança em
`SECURITY.md` e `demo/.well-known/security.txt`.
