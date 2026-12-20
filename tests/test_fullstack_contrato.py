"""Contrato full-stack: API, CLI e demo dizem o mesmo prazo."""

import json
from datetime import date
from pathlib import Path

from fastapi.testclient import TestClient

from sisu_prazo_api.app import create_app
from sisu_prazo_api.cli import main
from sisu_prazo_api.config import Config
from sisu_prazo_api.core.prazos import listar_prazos, proximos

RAIZ = Path(__file__).resolve().parent.parent
REF = date(2026, 12, 20)


def test_api_e_nucleo_iguais():
    cliente = TestClient(create_app(Config()))
    resposta = cliente.get("/v1/prazos", params={"referencia": "2026-12-20"})
    assert resposta.json() == listar_prazos(referencia=REF)
    resposta = cliente.get("/v1/proximos", params={"referencia": "2026-12-20"})
    assert resposta.json() == proximos(REF, 5)


def test_cli_e_api_iguais(capsys):
    assert main(["prazos", "--referencia", "2026-12-20", "--json"]) == 0
    cli = json.loads(capsys.readouterr().out)
    cliente = TestClient(create_app(Config()))
    assert cli == cliente.get("/v1/prazos", params={"referencia": "2026-12-20"}).json()


def test_demo_e_api_mesmos_prazos():
    js = (RAIZ / "demo" / "app.js").read_text(encoding="utf-8")
    cliente = TestClient(create_app(Config()))
    corpo = cliente.get("/v1/prazos", params={"referencia": "2026-12-20"}).json()
    for prazo in corpo["prazos"]:
        assert prazo["id"] in js
        assert prazo["titulo"] in js
