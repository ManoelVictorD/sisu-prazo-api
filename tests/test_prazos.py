"""Testes do núcleo de prazos: datas oficiais, não publicado, situação,
elegibilidade e webhook assinado."""

from datetime import date

import pytest

from sisu_prazo_api.core.dados import prazos_brutos
from sisu_prazo_api.core.prazos import (
    EntradaInvalida,
    buscar_prazo,
    buscar_programa,
    elegibilidade_sisu,
    listar_fontes,
    listar_prazos,
    listar_programas,
    metodologia,
    proximos,
    situacao,
)
from sisu_prazo_api.core.webhook import assinar, montar_eventos, serializar, validar_assinatura

REF = date(2026, 12, 20)


def test_sisu_inscricoes_janela_oficial():
    prazo = buscar_prazo("sisu-inscricoes-2027", REF)["prazo"]
    assert prazo["inicio"] == "2027-01-19"
    assert prazo["fim"] == "2027-01-23"
    assert prazo["horario_fim"] == "23:59"
    assert prazo["fuso"] == "America/Sao_Paulo"
    assert prazo["duracao_dias"] == 5
    assert prazo["edicoes_enem"] == [2024, 2025, 2026]
    assert prazo["situacao"] == "proximo"
    assert prazo["dias_para_inicio"] == 30
    assert prazo["fonte"]["data_conferencia"] == "2026-12-20"
    assert "gov.br" in prazo["fonte"]["fonte"]


def test_calendario_sisu_completo():
    prazos = {p["id"]: p for p in listar_prazos("sisu", referencia=REF)["prazos"]}
    assert prazos["sisu-edital-2027"]["inicio"] == "2026-12-18"
    assert prazos["sisu-chamada-regular-2027"]["inicio"] == "2027-01-29"
    assert prazos["sisu-lista-espera-2027"]["inicio"] == "2027-01-29"
    assert prazos["sisu-lista-espera-2027"]["fim"] == "2027-02-02"
    enem = buscar_prazo("enem-resultado-2026", REF)["prazo"]
    assert enem["inicio"] == "2027-01-18"
    assert enem["horario_fim"] is None


def test_nao_publicado_sem_data_inventada():
    for programa in ("prouni", "fies"):
        resultado = listar_prazos(programa, referencia=REF)
        assert resultado["total"] == 2
        for prazo in resultado["prazos"]:
            assert prazo["status"] == "nao_publicado"
            assert prazo["inicio"] is None
            assert prazo["fim"] is None
            assert prazo["horario_fim"] is None
            assert prazo["duracao_dias"] is None
            assert prazo["situacao"] == "nao_publicado"


def test_filtro_status_e_programa_invalido():
    assert listar_prazos(status="publicado", referencia=REF)["total"] == 5
    assert listar_prazos(status="nao_publicado", referencia=REF)["total"] == 4
    with pytest.raises(EntradaInvalida):
        listar_prazos("vestibular", referencia=REF)
    with pytest.raises(EntradaInvalida):
        listar_prazos(status="previsto", referencia=REF)
    with pytest.raises(EntradaInvalida):
        buscar_prazo("sisu-2028", REF)


def test_situacao_todas_as_fases():
    prazo = next(p for p in prazos_brutos() if p["id"] == "sisu-inscricoes-2027")
    assert situacao(prazo, date(2026, 12, 1)) == "futuro"
    assert situacao(prazo, date(2026, 12, 19)) == "futuro"
    assert situacao(prazo, date(2026, 12, 20)) == "proximo"
    assert situacao(prazo, date(2027, 1, 19)) == "em_andamento"
    assert situacao(prazo, date(2027, 1, 23)) == "em_andamento"
    assert situacao(prazo, date(2027, 1, 24)) == "encerrado"


def test_programas_contagens():
    programas = {p["id"]: p for p in listar_programas(REF)["programas"]}
    assert programas["sisu"]["publicados"] == 4
    assert programas["enem"]["publicados"] == 1
    assert programas["prouni"]["nao_publicados"] == 2
    assert programas["fies"]["nao_publicados"] == 2
    detalhe = buscar_programa("sisu", REF)
    assert detalhe["programa"]["id"] == "sisu"
    assert len(detalhe["prazos"]) == 4
    with pytest.raises(EntradaInvalida):
        buscar_programa("enade", REF)


def test_proximos_ordenados_e_limite():
    resultado = proximos(REF, 3)
    assert [p["id"] for p in resultado["prazos"]] == [
        "enem-resultado-2026",
        "sisu-inscricoes-2027",
        "sisu-chamada-regular-2027",
    ]
    assert "prouni-inscricoes-2027" in resultado["nao_publicados"]
    assert proximos(date(2027, 2, 3), 5)["prazos"] == []
    with pytest.raises(EntradaInvalida):
        proximos(REF, 0)
    with pytest.raises(EntradaInvalida):
        proximos(REF, 51)


def test_elegibilidade_edicoes_2024_2025_2026():
    for edicao in (2024, 2025, 2026):
        assert elegibilidade_sisu(edicao, 800, False)["elegivel"] is True
    assert elegibilidade_sisu(2023, 800, False)["elegivel"] is False
    assert elegibilidade_sisu(2026, 0, False)["elegivel"] is False
    assert elegibilidade_sisu(2026, 800, True)["elegivel"] is False
    motivos = elegibilidade_sisu(2023, 0, True)["motivos"]
    assert len(motivos) == 3


def test_elegibilidade_entrada_invalida():
    with pytest.raises(EntradaInvalida):
        elegibilidade_sisu(2026, 1001, False)
    with pytest.raises(EntradaInvalida):
        elegibilidade_sisu(2026, -1, False)
    with pytest.raises(EntradaInvalida):
        elegibilidade_sisu("2026", 800, False)  # type: ignore[arg-type]
    with pytest.raises(EntradaInvalida):
        elegibilidade_sisu(2026, 800, "nao")  # type: ignore[arg-type]


def test_fontes_e_metodologia():
    fontes = listar_fontes()["fontes"]
    assert {f["id"] for f in fontes} == {"mec-sisu-2027", "portal-unico"}
    assert all("https://" in f["fonte"] for f in fontes)
    meta = metodologia()
    assert meta["edicoes_enem_sisu_2027"] == [2024, 2025, 2026]
    assert "nao_publicado" in meta["status"]


def test_webhook_eventos_e_assinatura():
    eventos = montar_eventos(prazos_brutos(), REF)
    assert eventos
    assert eventos == sorted(eventos, key=lambda e: (e["disparar_em"], e["prazo_id"], e["evento"]))
    revisoes = [e for e in eventos if e["evento"] == "prazo.nao_publicado.revisao"]
    assert len(revisoes) == 4
    abertura = [
        e
        for e in eventos
        if e["prazo_id"] == "sisu-inscricoes-2027" and e["evento"] == "prazo.abertura"
    ]
    assert {e["dias_para_o_evento"] for e in abertura} == {30, 7, 1}
    assert any(e["evento"] == "prazo.aberto" and e["disparar_em"] == "2027-01-19" for e in eventos)
    evento = eventos[0]
    cabecalho = assinar(evento, "segredo-de-teste", 1_700_000_000)
    assert validar_assinatura(serializar(evento), cabecalho, "segredo-de-teste", 1_700_000_100)
    assert not validar_assinatura(serializar(evento), cabecalho, "segredo-de-teste", 1_700_001_000)
    assert not validar_assinatura(b"{}", cabecalho, "segredo-de-teste", 1_700_000_100)
    assert not validar_assinatura(serializar(evento), "lixo", "segredo", 1_700_000_000)
    assert not validar_assinatura(serializar(evento), cabecalho, "", 1_700_000_000)
