"""Fuzzing (A46): entrada arbitrária nunca quebra prazos nem elegibilidade."""

import sys
from datetime import date, timedelta

import atheris

sys.path.insert(0, "src")

from sisu_prazo_api.core.prazos import (  # noqa: E402
    EntradaInvalida,
    elegibilidade_sisu,
    listar_prazos,
    proximos,
)

PROGRAMAS = [None, "enem", "sisu", "prouni", "fies", "vestibular", ""]


def testar(dados: bytes) -> None:
    if len(dados) < 8:
        return
    referencia = date(2026, 1, 1) + timedelta(days=dados[0] % 700)
    programa = PROGRAMAS[dados[1] % len(PROGRAMAS)]
    try:
        resultado = listar_prazos(programa or None, referencia=referencia)
    except EntradaInvalida:
        resultado = None
    if resultado is not None:
        for prazo in resultado["prazos"]:
            assert prazo["fonte"]["data_conferencia"]
            if prazo["status"] == "nao_publicado":
                assert prazo["inicio"] is None and prazo["fim"] is None
            else:
                assert prazo["inicio"] <= prazo["fim"]
    edicao = 2018 + dados[2] % 16
    nota = int.from_bytes(dados[3:5], "big") % 1400 - 100
    try:
        eleg = elegibilidade_sisu(edicao, nota, bool(dados[5] % 2))
    except EntradaInvalida:
        eleg = None
    if eleg is not None and eleg["elegivel"]:
        assert edicao in (2024, 2025, 2026) and nota > 0
    try:
        prox = proximos(referencia, dados[6] % 60)
    except EntradaInvalida:
        return
    for prazo in prox["prazos"]:
        assert prazo["status"] == "publicado" and prazo["fim"] >= referencia.isoformat()


if __name__ == "__main__":
    atheris.Setup(sys.argv, testar)
    atheris.Fuzz()
