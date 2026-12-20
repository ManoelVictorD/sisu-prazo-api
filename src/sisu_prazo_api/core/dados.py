"""Dados embarcados dos prazos de 2027 (``data/prazos-2027.json``).

Cada prazo carrega programa, etapa, status de publicação, fonte oficial
e data de conferência; prazo não publicado tem datas nulas por
construção (a validação reprova data em registro nao_publicado e
reprova registro publicado sem datas). A leitura usa descritor aberto
+ fstat (sem TOCTOU entre conferir e ler o arquivo).
"""

from __future__ import annotations

import json
import os
import stat
from datetime import date
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

_CACHE: dict[str, Any] | None = None
_TAMANHO_MAXIMO = 1_048_576
STATUS = frozenset({"publicado", "nao_publicado"})
PROGRAMAS = frozenset({"enem", "sisu", "prouni", "fies"})


def _caminho_dados() -> Path:
    explicito = os.environ.get("SISU_PRAZO_DADOS", "").strip()
    if explicito:
        return Path(explicito)
    return Path(__file__).resolve().parents[3] / "data" / "prazos-2027.json"


def _ler_sem_toctou(caminho: Path) -> bytes:
    fd = os.open(caminho, os.O_RDONLY)
    try:
        info = os.fstat(fd)
        if not stat.S_ISREG(info.st_mode) or info.st_size > _TAMANHO_MAXIMO:
            raise ValueError("arquivo de dados inválido ou grande demais")
        partes: list[bytes] = []
        restante = info.st_size
        while restante > 0:
            pedaco = os.read(fd, min(65_536, restante))
            if not pedaco:
                break
            partes.append(pedaco)
            restante -= len(pedaco)
        return b"".join(partes)
    finally:
        os.close(fd)


def _validar_fonte(fonte: Any) -> None:
    if not isinstance(fonte, dict):
        raise ValueError("fonte não é um objeto")
    for campo in (
        "id",
        "nome",
        "assunto",
        "vigencia_desde",
        "fonte",
        "data_fonte",
        "data_conferencia",
    ):
        if not isinstance(fonte.get(campo), str) or not fonte[campo].strip():
            raise ValueError(f"fonte {fonte.get('id')} sem {campo}")
    urls = [t.strip("()[]<>\"',;") for t in fonte["fonte"].split() if "://" in t]
    if not any(
        (u := urlparse(t)).scheme == "https" and bool(u.hostname) and "." in u.hostname
        for t in urls
    ):
        raise ValueError(f"fonte {fonte['id']} sem URL https")
    date.fromisoformat(fonte["vigencia_desde"])
    date.fromisoformat(fonte["data_fonte"])
    date.fromisoformat(fonte["data_conferencia"])


def _validar_prazo(prazo: Any, fontes: set[str]) -> None:
    if not isinstance(prazo, dict):
        raise ValueError("prazo não é um objeto")
    for campo in (
        "id",
        "programa",
        "etapa",
        "titulo",
        "status",
        "fuso",
        "fonte_id",
        "data_conferencia",
        "observacao",
    ):
        if not isinstance(prazo.get(campo), str) or not prazo[campo].strip():
            raise ValueError(f"prazo {prazo.get('id')} sem {campo}")
    if prazo["programa"] not in PROGRAMAS:
        raise ValueError(f"prazo {prazo['id']} com programa desconhecido")
    if prazo["status"] not in STATUS:
        raise ValueError(f"prazo {prazo['id']} com status desconhecido")
    if prazo["fonte_id"] not in fontes:
        raise ValueError(f"prazo {prazo['id']} sem fonte conhecida")
    date.fromisoformat(prazo["data_conferencia"])
    edicoes = prazo.get("edicoes_enem")
    if not isinstance(edicoes, list) or not all(
        isinstance(e, int) and not isinstance(e, bool) and 2000 <= e <= 2100 for e in edicoes
    ):
        raise ValueError(f"prazo {prazo['id']} com edicoes_enem inválidas")
    if prazo["status"] == "publicado":
        inicio = date.fromisoformat(prazo["inicio"])
        fim = date.fromisoformat(prazo["fim"])
        if fim < inicio:
            raise ValueError(f"prazo {prazo['id']} com fim anterior ao início")
    else:
        if prazo.get("inicio") is not None or prazo.get("fim") is not None:
            raise ValueError(
                f"prazo {prazo['id']} nao_publicado com data: data inventada é proibida"
            )
        if prazo.get("horario_fim") is not None:
            raise ValueError(f"prazo {prazo['id']} nao_publicado com horário")


def carregar_dados() -> dict[str, Any]:
    """Lê e valida o arquivo de dados (cache em memória)."""
    global _CACHE
    if _CACHE is None:
        bruto = json.loads(_ler_sem_toctou(_caminho_dados()).decode("utf-8"))
        if not isinstance(bruto, dict):
            raise ValueError("data/prazos-2027.json inválido: não é um objeto")
        for chave in ("fontes", "programas", "prazos"):
            if not isinstance(bruto.get(chave), list) or not bruto[chave]:
                raise ValueError(f"data/prazos-2027.json inválido: faltam {chave}")
        vistos: set[str] = set()
        for fonte in bruto["fontes"]:
            _validar_fonte(fonte)
            if fonte["id"] in vistos:
                raise ValueError(f"fonte duplicada: {fonte['id']!r}")
            vistos.add(fonte["id"])
        ids: set[str] = set()
        for prazo in bruto["prazos"]:
            _validar_prazo(prazo, vistos)
            if prazo["id"] in ids:
                raise ValueError(f"prazo duplicado: {prazo['id']!r}")
            ids.add(prazo["id"])
        programas = {p.get("id") for p in bruto["programas"] if isinstance(p, dict)}
        if programas != set(PROGRAMAS):
            raise ValueError("data/prazos-2027.json inválido: programas incompletos")
        _CACHE = bruto
    return _CACHE


def fontes() -> list[dict[str, Any]]:
    return list(carregar_dados()["fontes"])


def buscar_fonte(fonte_id: str) -> dict[str, Any]:
    for fonte in fontes():
        if fonte["id"] == fonte_id:
            return fonte
    raise KeyError(fonte_id)


def programas_brutos() -> list[dict[str, Any]]:
    return list(carregar_dados()["programas"])


def prazos_brutos() -> list[dict[str, Any]]:
    return list(carregar_dados()["prazos"])


def metadados() -> dict[str, Any]:
    dados = carregar_dados()
    return {
        "versao_dados": dados.get("versao_dados"),
        "atualizado_em": dados.get("atualizado_em"),
        "ano": dados.get("ano"),
        "natureza": dados.get("natureza"),
        "fonte_dor": dados.get("fonte_dor"),
        "metodologia_resumo": dados.get("metodologia_resumo"),
        "total_prazos": len(prazos_brutos()),
        "prazos": [p["id"] for p in prazos_brutos()],
        "total_fontes": len(fontes()),
        "fontes": [f["id"] for f in fontes()],
    }
