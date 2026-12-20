"""Conferência de links relativos da documentação: link quebrado reprova.

Links externos não são buscados aqui (rede no CI gera falso positivo);
o alvo relativo precisa existir no repositório.
"""

import re
import sys
from pathlib import Path
from urllib.parse import unquote

PULAR = {"node_modules", ".git", "coverage", "dist", "__pycache__", ".venv"}


def main() -> int:
    arquivos = [
        p
        for p in Path(".").rglob("*.md")
        if not any(parte in PULAR for parte in p.parts)
    ]
    erros = 0
    conferidos = 0
    for arquivo in arquivos:
        texto = arquivo.read_text(encoding="utf-8", errors="ignore")
        for alvo in re.findall(r"\]\(([^)\s]+)\)", texto):
            alvo = alvo.strip("<>")
            if re.match(r"^(https?:|mailto:|#|data:)", alvo):
                continue
            sem_ancora = unquote(alvo.split("#")[0])
            if not sem_ancora:
                continue
            conferidos += 1
            if not (arquivo.parent / sem_ancora).exists():
                print(f"link quebrado em {arquivo}: {alvo}", file=sys.stderr)
                erros += 1
    if erros:
        return 1
    print(f"links relativos ok: {conferidos} conferidos em {len(arquivos)} arquivos")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
