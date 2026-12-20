# Contribuindo

Obrigado pelo interesse. Este projeto segue um padrão alto de qualidade e
segurança; contribuição boa é a que mantém esse padrão.

## Antes de abrir PR

1. Rode a suíte completa: `python -m pytest -q --cov=src`.
2. Rode `ruff check .`, `ruff format --check .` e `mypy src`.
3. Rode `python scripts/mutation_check.py` e `python scripts/frescor_check.py`.
4. Mudou a demo? Rode `python scripts/console_check.py` e
   `node scripts/qa-visual.mjs` (baseline visual só muda com revisão visual
   registrada, nunca atualização cega).
5. Prazo novo ou corrigido entra em `data/prazos-2027.json` com programa,
   etapa, status, fonte com URL https, data da fonte e data de conferência,
   e com teste da janela oficial. Sem edital publicado, o registro fica
   nao_publicado com datas nulas: previsão nunca se disfarça de oficial.
6. Data sempre em ISO (AAAA-MM-DD) e horário de Brasília quando a fonte
   declara. Nada de data inferida do ano anterior.
7. Português do Brasil impecável, sem travessão nos materiais.

## Segurança

Nunca commite segredo, `.env` ou dado pessoal. Vulnerabilidade vai pelo canal
de `SECURITY.md`, não por issue pública.

## Mensagens de commit

Conventional Commits em português: `feat:`, `fix:`, `docs:`,
`test:`, `refactor:`, `chore:` e `perf:`, com escopo quando ajudar,
por exemplo `fix(interface): foco visível no botão principal`.
Mudança que quebra compatibilidade marca `!` e explica no corpo.
Refatoração de comportamento existente nasce protegida por teste de
caracterização que fixa o comportamento atual antes da mudança.
