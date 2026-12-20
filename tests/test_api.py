"""Integração HTTP: rotas, ETag, erros padronizados, rate limit, webhook."""

import pytest
from fastapi.testclient import TestClient

from sisu_prazo_api.app import create_app
from sisu_prazo_api.config import Config


def cliente(**kwargs):
    return TestClient(create_app(Config(**kwargs)))


def test_raiz_e_health():
    c = cliente()
    raiz = c.get("/")
    assert raiz.status_code == 200
    assert raiz.json()["nome"] == "sisu-prazo-api"
    assert c.get("/health").json()["status"] == "ok"


def test_prazos_rota_e_alias():
    c = cliente()
    for rota in ("/v1/prazos?programa=sisu&referencia=2026-12-20", "/prazos", "/v1/prazos"):
        resposta = c.get(rota)
        assert resposta.status_code == 200
        corpo = resposta.json()
        assert corpo["ano"] == 2027
        assert corpo["total"] >= 4


def test_um_prazo_e_programas():
    c = cliente()
    resposta = c.get("/v1/prazos/sisu-inscricoes-2027?referencia=2026-12-20")
    assert resposta.status_code == 200
    assert resposta.json()["prazo"]["inicio"] == "2027-01-19"
    programas = c.get("/v1/programas").json()["programas"]
    assert {p["id"] for p in programas} == {"enem", "sisu", "prouni", "fies"}
    detalhe = c.get("/v1/programas/prouni").json()
    assert all(p["inicio"] is None for p in detalhe["prazos"])


def test_proximos_e_elegibilidade():
    c = cliente()
    proximos = c.get("/v1/proximos", params={"referencia": "2026-12-20", "limite": 2})
    assert proximos.status_code == 200
    assert proximos.json()["prazos"][0]["id"] == "enem-resultado-2026"
    eleg = c.get(
        "/v1/elegibilidade/sisu",
        params={"edicao_enem": 2025, "nota_redacao": 800, "treineiro": "false"},
    )
    assert eleg.json()["elegivel"] is True
    eleg2 = c.get(
        "/v1/elegibilidade/sisu",
        params={"edicao_enem": 2023, "nota_redacao": 0, "treineiro": "true"},
    )
    assert eleg2.json()["elegivel"] is False
    assert len(eleg2.json()["motivos"]) == 3


def test_fontes_e_metodologia():
    c = cliente()
    assert c.get("/v1/fontes").status_code == 200
    metodo = c.get("/v1/metodologia").json()
    assert metodo["edicoes_enem_sisu_2027"] == [2024, 2025, 2026]


def test_etag_304_e_cache():
    c = cliente()
    primeira = c.get("/v1/prazos")
    etag = primeira.headers["ETag"]
    assert "public" in primeira.headers["Cache-Control"]
    segunda = c.get("/v1/prazos", headers={"If-None-Match": etag})
    assert segunda.status_code == 304
    assert segunda.content == b""


def test_headers_de_seguranca():
    resposta = cliente().get("/v1/prazos")
    assert resposta.headers["X-Content-Type-Options"] == "nosniff"
    assert resposta.headers["X-Frame-Options"] == "DENY"
    assert "frame-ancestors 'none'" in resposta.headers["Content-Security-Policy"]


@pytest.mark.parametrize(
    "rota",
    [
        "/v1/prazos?programa=vestibular",
        "/v1/prazos?status=previsto",
        "/v1/prazos?referencia=20/12/2026",
        "/v1/prazos/inexistente",
        "/v1/programas/enade",
        "/v1/proximos?limite=0",
        "/v1/proximos?limite=abc",
        "/v1/elegibilidade/sisu?edicao_enem=2026&nota_redacao=abc&treineiro=false",
        "/v1/elegibilidade/sisu?edicao_enem=2026&nota_redacao=800",
        "/v1/elegibilidade/sisu?nota_redacao=800&treineiro=false",
        "/v1/elegibilidade/sisu?edicao_enem=2026&treineiro=false",
    ],
)
def test_erros_padronizados_422_sem_eco(rota):
    resposta = cliente().get(rota)
    assert resposta.status_code == 422
    corpo = resposta.json()
    assert corpo["erro"]["codigo"] == "parametros_invalidos"
    assert corpo["erro"]["mensagem"] == corpo["detail"]


def test_404_padronizado():
    resposta = cliente().get("/rota-que-nao-existe")
    assert resposta.status_code == 404
    assert resposta.json()["erro"]["codigo"] == "nao_encontrado"


def test_entrada_hostil_sem_eco():
    resposta = cliente().get("/v1/prazos/<script>alert(1)</script>")
    assert resposta.status_code in (404, 422)
    assert "<script>" not in resposta.text


def test_rate_limit_429():
    c = cliente(rate_limit_por_minuto=3)
    codigos = [c.get("/v1/prazos").status_code for _ in range(6)]
    assert 429 in codigos
    assert c.get("/health").status_code == 200


def test_webhook_sem_segredo_recusa_503():
    c = cliente()
    resposta = c.post("/v1/webhook/mudanca", json={})
    assert resposta.status_code == 503
    assert resposta.json()["erro"]["codigo"] == "servico_indisponivel"
    assert c.post("/v1/webhook/validar", json={}).status_code == 503


def test_webhook_assinado_e_validado():
    c = cliente(webhook_secret="segredo-teste")
    resposta = c.post("/v1/webhook/mudanca", json={"referencia": "2026-12-20"})
    assert resposta.status_code == 200
    corpo = resposta.json()
    assert corpo["assinado"] is True
    assert corpo["eventos"]
    item = corpo["eventos"][0]
    validacao = c.post(
        "/v1/webhook/validar",
        json={
            "corpo": item["corpo_canonico"],
            "assinatura": item["cabecalho_x_sisu_prazo_assinatura"],
        },
    )
    assert validacao.json()["valido"] is True
    adulterado = c.post(
        "/v1/webhook/validar",
        json={
            "corpo": item["corpo_canonico"] + "x",
            "assinatura": item["cabecalho_x_sisu_prazo_assinatura"],
        },
    )
    assert adulterado.json()["valido"] is False


def test_webhook_chave_de_api():
    c = cliente(api_key="chave-teste", webhook_secret="segredo-teste")
    assert c.post("/v1/webhook/mudanca", json={}).status_code == 401
    assert (
        c.post("/v1/webhook/mudanca", json={}, headers={"X-Api-Key": "errada"}).status_code == 401
    )
    assert (
        c.post("/v1/webhook/mudanca", json={}, headers={"X-Api-Key": "chave-teste"}).status_code
        == 200
    )


def test_webhook_json_invalido_e_tipos():
    c = cliente(webhook_secret="segredo-teste")
    resposta = c.post(
        "/v1/webhook/mudanca", content=b"{quebrado", headers={"Content-Type": "application/json"}
    )
    assert resposta.status_code == 422
    assert c.post("/v1/webhook/mudanca", json={"referencia": 123}).status_code == 422
    assert c.post("/v1/webhook/mudanca", json={"referencia": "20/12/2026"}).status_code == 422
    assert c.post("/v1/webhook/validar", json={"corpo": 1}).status_code == 422


def test_corpo_grande_demais_413():
    c = cliente(webhook_secret="segredo-teste", max_body_bytes=1024)
    resposta = c.post(
        "/v1/webhook/mudanca", content=b"x" * 5000, headers={"Content-Type": "application/json"}
    )
    assert resposta.status_code == 413
    assert resposta.json()["erro"]["codigo"] == "corpo_grande_demais"


def test_openapi_contrato():
    c = cliente()
    spec = c.get("/openapi.json").json()
    rotas = set(spec["paths"])
    for rota in (
        "/v1/prazos",
        "/v1/prazos/{prazo_id}",
        "/v1/programas",
        "/v1/programas/{programa_id}",
        "/v1/proximos",
        "/v1/elegibilidade/sisu",
        "/v1/fontes",
        "/v1/metodologia",
        "/v1/webhook/mudanca",
        "/v1/webhook/validar",
        "/health",
    ):
        assert rota in rotas
    parametros = {p["name"] for p in spec["paths"]["/v1/prazos"]["get"]["parameters"]}
    assert {"programa", "status", "referencia"} <= parametros


def test_docs_desligado_em_producao():
    c = cliente(ambiente="prod", api_key="chave", webhook_secret="segredo")
    assert c.get("/openapi.json").status_code == 404
    assert c.get("/docs").status_code == 404
    assert c.get("/v1/prazos").status_code == 200
