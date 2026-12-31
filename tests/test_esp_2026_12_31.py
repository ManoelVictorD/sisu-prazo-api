"""Passada ESP-08 a ESP-14 de 31/12/2026 (baseline A200).

ESP-14 (MC/DC, NPR 7150.2D): decisão crítica ``elegibilidade_sisu``:
elegível = edição aceita E redação maior que zero E não treineiro.
Caso base elegível e um par por condição tornando inelegível
sozinha: 3 de 3 condições provadas.

ESP-10 (SRE caixa-preta e caixa-branca): sintoma de fora em
/health e causa por dentro em /metrics, na mesma instância.

ESP-12 (SSDF PW.5.1): padrão versionado e família S do Ruff presentes.
"""

from pathlib import Path

from fastapi.testclient import TestClient

from sisu_prazo_api.app import create_app
from sisu_prazo_api.config import Config
from sisu_prazo_api.core.prazos import elegibilidade_sisu

RAIZ = Path(__file__).resolve().parents[1]


def test_mcdc_caso_base_elegivel() -> None:
    assert elegibilidade_sisu(2026, 700.0, False)["elegivel"] is True


def test_mcdc_so_edicao_fora_da_lista_inelegivel() -> None:
    resultado = elegibilidade_sisu(2023, 700.0, False)
    assert resultado["elegivel"] is False
    assert len(resultado["motivos"]) == 1


def test_mcdc_so_redacao_zerada_inelegivel() -> None:
    resultado = elegibilidade_sisu(2026, 0.0, False)
    assert resultado["elegivel"] is False
    assert len(resultado["motivos"]) == 1


def test_mcdc_so_treineiro_inelegivel() -> None:
    resultado = elegibilidade_sisu(2026, 700.0, True)
    assert resultado["elegivel"] is False
    assert len(resultado["motivos"]) == 1


def test_caixa_preta_health_e_caixa_branca_metrics() -> None:
    cliente = TestClient(create_app(Config()))
    saude = cliente.get("/health")
    assert saude.status_code == 200
    metricas = cliente.get("/metrics")
    assert metricas.status_code == 200
    assert metricas.json()["requisicoes"] >= 1


def test_padrao_codificacao_segura_cobrado() -> None:
    padrao = (RAIZ / "docs" / "CODIFICACAO-SEGURA.md").read_text(encoding="utf-8")
    assert "PW.5.1" in padrao
    assert "webhook" in padrao
    pyproject = (RAIZ / "pyproject.toml").read_text(encoding="utf-8")
    assert '"S"' in pyproject
