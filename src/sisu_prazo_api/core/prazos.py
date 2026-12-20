"""Núcleo de prazos Enem, Sisu, Prouni e Fies de 2027.

Regra central: só existe data quando a fonte oficial publicou. Prazo
nao_publicado devolve inicio e fim nulos e situação própria, para o
integrador nunca exibir data inferida do ano anterior como se fosse
oficial. A situação é calculada contra uma data de referência
explícita (padrão: hoje), o que torna cada resposta reproduzível.
"""

from __future__ import annotations

from datetime import date
from typing import Any

from .dados import buscar_fonte, fontes, metadados, prazos_brutos, programas_brutos

AVISO = (
    "Prazos com fonte oficial e data de conferência. Prazo nao_publicado "
    "significa que o MEC ainda não publicou o edital de candidatos na "
    "data da conferência: não use data do ano anterior como previsão. "
    "Confirme sempre no Portal Único de Acesso ao Ensino Superior."
)
PROGRAMAS = ("enem", "sisu", "prouni", "fies")
STATUS = ("publicado", "nao_publicado")
EDICOES_SISU_2027 = (2024, 2025, 2026)
DIAS_PROXIMO = 30


class EntradaInvalida(ValueError):
    """Entrada do usuário fora do domínio (vira 422 sem eco)."""


def _referencia(referencia: date | None) -> date:
    return referencia or date.today()


def situacao(prazo: dict[str, Any], referencia: date) -> str:
    """Situação do prazo na referência: nao_publicado, encerrado,
    em_andamento, proximo (começa em até 30 dias) ou futuro."""
    if prazo["status"] == "nao_publicado":
        return "nao_publicado"
    inicio = date.fromisoformat(prazo["inicio"])
    fim = date.fromisoformat(prazo["fim"])
    if referencia > fim:
        return "encerrado"
    if inicio <= referencia <= fim:
        return "em_andamento"
    if (inicio - referencia).days <= DIAS_PROXIMO:
        return "proximo"
    return "futuro"


def _enriquecer(prazo: dict[str, Any], referencia: date) -> dict[str, Any]:
    fonte = buscar_fonte(prazo["fonte_id"])
    item = dict(prazo)
    item["situacao"] = situacao(prazo, referencia)
    item["referencia"] = referencia.isoformat()
    if prazo["status"] == "publicado":
        inicio = date.fromisoformat(prazo["inicio"])
        fim = date.fromisoformat(prazo["fim"])
        item["duracao_dias"] = (fim - inicio).days + 1
        item["dias_para_inicio"] = (inicio - referencia).days
        item["dias_para_fim"] = (fim - referencia).days
    else:
        item["duracao_dias"] = None
        item["dias_para_inicio"] = None
        item["dias_para_fim"] = None
    item["fonte"] = {
        "id": fonte["id"],
        "nome": fonte["nome"],
        "fonte": fonte["fonte"],
        "data_fonte": fonte["data_fonte"],
        "data_conferencia": prazo["data_conferencia"],
    }
    return item


def _ordenar(prazos: list[dict[str, Any]]) -> list[dict[str, Any]]:
    publicados = sorted(
        (p for p in prazos if p["status"] == "publicado"),
        key=lambda p: (p["inicio"], p["id"]),
    )
    nao_publicados = sorted(
        (p for p in prazos if p["status"] == "nao_publicado"),
        key=lambda p: (p["programa"], p["id"]),
    )
    return publicados + nao_publicados


def listar_prazos(
    programa: str | None = None,
    status: str | None = None,
    referencia: date | None = None,
) -> dict[str, Any]:
    """Lista prazos, com filtro opcional por programa e status."""
    ref = _referencia(referencia)
    if programa is not None and programa not in PROGRAMAS:
        raise EntradaInvalida("programa inválido: use enem, sisu, prouni ou fies")
    if status is not None and status not in STATUS:
        raise EntradaInvalida("status inválido: use publicado ou nao_publicado")
    selecionados = [
        p
        for p in prazos_brutos()
        if (programa is None or p["programa"] == programa)
        and (status is None or p["status"] == status)
    ]
    meta = metadados()
    return {
        "ano": meta["ano"],
        "versao_dados": meta["versao_dados"],
        "atualizado_em": meta["atualizado_em"],
        "referencia": ref.isoformat(),
        "programa": programa,
        "status": status,
        "total": len(selecionados),
        "prazos": [_enriquecer(p, ref) for p in _ordenar(selecionados)],
        "aviso": AVISO,
    }


def buscar_prazo(prazo_id: str, referencia: date | None = None) -> dict[str, Any]:
    ref = _referencia(referencia)
    for prazo in prazos_brutos():
        if prazo["id"] == prazo_id:
            meta = metadados()
            return {
                "versao_dados": meta["versao_dados"],
                "prazo": _enriquecer(prazo, ref),
                "aviso": AVISO,
            }
    raise EntradaInvalida("prazo não encontrado: confira o id em /v1/prazos")


def listar_programas(referencia: date | None = None) -> dict[str, Any]:
    """Programas com contagem de prazos publicados e não publicados."""
    ref = _referencia(referencia)
    programas = []
    for programa in programas_brutos():
        prazos = [p for p in prazos_brutos() if p["programa"] == programa["id"]]
        fonte = buscar_fonte(programa["fonte_id"])
        programas.append(
            {
                **programa,
                "total_prazos": len(prazos),
                "publicados": sum(1 for p in prazos if p["status"] == "publicado"),
                "nao_publicados": sum(1 for p in prazos if p["status"] == "nao_publicado"),
                "fonte": fonte["fonte"],
                "data_conferencia": fonte["data_conferencia"],
            }
        )
    meta = metadados()
    return {
        "ano": meta["ano"],
        "versao_dados": meta["versao_dados"],
        "referencia": ref.isoformat(),
        "programas": programas,
        "aviso": AVISO,
    }


def buscar_programa(programa_id: str, referencia: date | None = None) -> dict[str, Any]:
    if programa_id not in PROGRAMAS:
        raise EntradaInvalida("programa inválido: use enem, sisu, prouni ou fies")
    ref = _referencia(referencia)
    programa = next(p for p in listar_programas(ref)["programas"] if p["id"] == programa_id)
    return {
        "versao_dados": metadados()["versao_dados"],
        "programa": programa,
        "prazos": listar_prazos(programa_id, referencia=ref)["prazos"],
        "aviso": AVISO,
    }


def proximos(referencia: date | None = None, limite: int = 5) -> dict[str, Any]:
    """Próximos prazos publicados que ainda não encerraram, em ordem."""
    ref = _referencia(referencia)
    if not isinstance(limite, int) or isinstance(limite, bool) or not 1 <= limite <= 50:
        raise EntradaInvalida("limite deve ser um inteiro de 1 a 50")
    futuros = [
        p
        for p in _ordenar(prazos_brutos())
        if p["status"] == "publicado" and date.fromisoformat(p["fim"]) >= ref
    ]
    return {
        "versao_dados": metadados()["versao_dados"],
        "referencia": ref.isoformat(),
        "total": min(len(futuros), limite),
        "prazos": [_enriquecer(p, ref) for p in futuros[:limite]],
        "nao_publicados": [p["id"] for p in prazos_brutos() if p["status"] == "nao_publicado"],
        "aviso": AVISO,
    }


def elegibilidade_sisu(edicao_enem: int, nota_redacao: float, treineiro: bool) -> dict[str, Any]:
    """Regra do edital do Sisu 2027 para a edição do Enem usada.

    Valem 2024, 2025 e 2026, com nota da redação maior que zero e sem
    participação como treineiro na edição usada (MEC, 18/12/2026).
    """
    if not isinstance(edicao_enem, int) or isinstance(edicao_enem, bool):
        raise EntradaInvalida("edicao_enem deve ser um ano inteiro")
    if not isinstance(nota_redacao, (int, float)) or isinstance(nota_redacao, bool):
        raise EntradaInvalida("nota_redacao deve ser um número")
    if not 0 <= float(nota_redacao) <= 1000:
        raise EntradaInvalida("nota_redacao deve ficar entre 0 e 1000")
    if not isinstance(treineiro, bool):
        raise EntradaInvalida("treineiro deve ser verdadeiro ou falso")
    motivos: list[str] = []
    if edicao_enem not in EDICOES_SISU_2027:
        motivos.append(f"edição {edicao_enem} não vale para o Sisu 2027: valem 2024, 2025 e 2026")
    if float(nota_redacao) <= 0:
        motivos.append("nota da redação precisa ser maior que zero")
    if treineiro:
        motivos.append("participação como treineiro não vale para o Sisu 2027")
    return {
        "elegivel": not motivos,
        "edicao_enem": edicao_enem,
        "edicoes_aceitas": list(EDICOES_SISU_2027),
        "motivos": motivos,
        "fonte_id": "mec-sisu-2027",
        "data_conferencia": "2026-12-20",
        "aviso": AVISO,
    }


def listar_fontes() -> dict[str, Any]:
    meta = metadados()
    return {
        "versao_dados": meta["versao_dados"],
        "atualizado_em": meta["atualizado_em"],
        "fontes": fontes(),
        "aviso": AVISO,
    }


def metodologia() -> dict[str, Any]:
    meta = metadados()
    return {
        "versao_dados": meta["versao_dados"],
        "atualizado_em": meta["atualizado_em"],
        "resumo": meta["metodologia_resumo"],
        "fonte_dor": meta["fonte_dor"],
        "status": {
            "publicado": "data oficial no edital ou no canal oficial, com fonte e conferência",
            "nao_publicado": "edital de candidatos não publicado: datas nulas",
        },
        "situacoes": {
            "nao_publicado": "sem data oficial para exibir",
            "encerrado": "referência depois do fim",
            "em_andamento": "referência dentro da janela",
            "proximo": "começa em até 30 dias da referência",
            "futuro": "começa depois de 30 dias da referência",
        },
        "edicoes_enem_sisu_2027": list(EDICOES_SISU_2027),
        "fuso": "America/Sao_Paulo (horário de Brasília), quando a fonte declara horário",
        "frescor": "data/frescor.json com validade de 14 dias: vencido, o CI reprova",
        "aviso": AVISO,
    }
