"""CLI, demo estática, snapshot e identidade."""

import json
from datetime import date
from pathlib import Path

from sisu_prazo_api.cli import main
from sisu_prazo_api.core.prazos import listar_prazos

RAIZ = Path(__file__).resolve().parent.parent
REF = date(2026, 12, 20)


def test_cli_prazos(capsys):
    assert main(["prazos", "--programa", "sisu", "--referencia", "2026-12-20"]) == 0
    saida = capsys.readouterr().out
    assert "Inscrições do Sisu 2027" in saida
    assert "2027-01-19 a 2027-01-23" in saida


def test_cli_prazos_json_e_nao_publicado(capsys):
    assert main(["prazos", "--programa", "prouni", "--json"]) == 0
    corpo = json.loads(capsys.readouterr().out)
    assert all(p["inicio"] is None for p in corpo["prazos"])


def test_cli_programas_proximos_elegibilidade(capsys):
    assert main(["programas"]) == 0
    assert "sisu" in capsys.readouterr().out
    assert main(["proximos", "--referencia", "2026-12-20"]) == 0
    assert "Resultado do Enem 2026" in capsys.readouterr().out
    assert main(["proximos", "--referencia", "2026-12-20", "--json"]) == 0
    assert json.loads(capsys.readouterr().out)["prazos"]
    assert main(["elegibilidade", "--edicao-enem", "2026", "--nota-redacao", "800"]) == 0
    assert json.loads(capsys.readouterr().out)["elegivel"] is True


def test_cli_fontes_e_metodologia(capsys):
    assert main(["fontes"]) == 0
    assert "MEC" in capsys.readouterr().out
    assert main(["metodologia"]) == 0
    assert "nao_publicado" in capsys.readouterr().out


def test_cli_erro_codigo_2(capsys):
    assert main(["prazos", "--referencia", "20/12/2026"]) == 2
    assert "Erro" in capsys.readouterr().err
    assert main(["proximos", "--limite", "0"]) == 2


def test_cli_sem_comando_mostra_ajuda(capsys):
    assert main([]) == 0
    assert "prazos" in capsys.readouterr().out


def test_snapshot_prazos():
    esperado = json.loads(
        (RAIZ / "tests" / "snapshots" / "prazos.json").read_text(encoding="utf-8")
    )
    assert listar_prazos(referencia=REF) == esperado


def test_demo_sem_html_injetado_nem_console_nem_externo():
    html = (RAIZ / "demo" / "index.html").read_text(encoding="utf-8")
    js = (RAIZ / "demo" / "app.js").read_text(encoding="utf-8")
    assert "innerHTML" not in js
    assert "console." not in js
    assert "http://" not in html and "http://" not in js
    assert 'src="http' not in html and 'href="http' not in html
    assert "Content-Security-Policy" in html
    assert "frame-ancestors" not in html


def test_demo_identidade_trilho_marca_texto():
    css = (RAIZ / "demo" / "styles.css").read_text(encoding="utf-8").lower()
    for cor in ("#fff8e7", "#2a1454", "#ffd23f", "#d63a2a"):
        assert cor in css
    # Nunca a paleta Armadaine nem a do modelo beneficio-2027-api.
    for cor in ("#0a1628", "#00d4b8", "#ffb020", "#fdf6ec", "#14456e", "#d96c1e"):
        assert cor not in css
    html = (RAIZ / "demo" / "index.html").read_text(encoding="utf-8")
    assert "19 a 23/01/2027" in html
    assert "sem data" in html


def test_demo_estados_e_ui_limitada():
    html = (RAIZ / "demo" / "index.html").read_text(encoding="utf-8")
    for estado in ("carregando", "vazio"):
        assert f'data-estado="{estado}"' in html
    assert 'role="alert"' in html
    assert 'aria-busy="true"' in html
    for arquivo in ("index.html", "app.js", "styles.css"):
        linhas = (RAIZ / "demo" / arquivo).read_text(encoding="utf-8").splitlines()
        assert len(linhas) <= 800, arquivo


def test_demo_espelha_prazos_do_nucleo():
    js = (RAIZ / "demo" / "app.js").read_text(encoding="utf-8")
    for prazo in listar_prazos(referencia=REF)["prazos"]:
        assert prazo["id"] in js, prazo["id"]
        if prazo["inicio"]:
            assert prazo["inicio"] in js, prazo["id"]


def test_sem_residuo_do_modelo_nem_travessao():
    proibidos = [
        "beneficio-2027",
        "salario minimo",
        "salário mínimo",
        "inss",
        "bpc",
        "calendario de parede",
        "calendário de parede",
        "\u2014",
    ]
    for caminho in RAIZ.rglob("*"):
        sufixos = {".py", ".js", ".html", ".css", ".md", ".json", ".yml", ".toml", ".txt"}
        if caminho.is_file() and caminho.suffix in sufixos:
            if "visual-baselines" in str(caminho) or "package-lock" in caminho.name:
                continue
            if caminho.name == "test_cli_demo.py":
                continue
            texto = caminho.read_text(encoding="utf-8", errors="ignore").lower()
            for termo in proibidos:
                assert termo not in texto, f"{termo} em {caminho.relative_to(RAIZ)}"


def test_cli_servidor_mock(monkeypatch):
    import uvicorn

    chamadas = []
    monkeypatch.setattr(uvicorn, "run", lambda *a, **k: chamadas.append((a, k)))
    assert main(["servidor", "--porta", "8123"]) == 0
    assert chamadas and chamadas[0][1]["port"] == 8123


def test_modulo_main(monkeypatch):
    import runpy
    import sys

    monkeypatch.setattr(sys, "argv", ["sisu-prazo-api", "prazos", "--programa", "sisu"])
    try:
        runpy.run_module("sisu_prazo_api", run_name="__main__")
    except SystemExit as exc:
        assert exc.code == 0


def test_workflows_yaml_valido():
    import yaml

    arquivos = sorted((RAIZ / ".github" / "workflows").glob("*.yml"))
    assert arquivos
    for arquivo in arquivos:
        yaml.safe_load(arquivo.read_text(encoding="utf-8"))
