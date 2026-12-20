"""Webhook de mudança de prazo: evento pronto, assinado e validável.

A API não persiste nada nem chama URL de terceiro (sem SSRF por
desenho): ela monta os eventos de abertura e fechamento de cada prazo
publicado (30, 7, 1 e 0 dias antes) e um evento de revisão para cada
prazo nao_publicado, assina o payload com HMAC-SHA256 quando há
segredo configurado e oferece a validação da assinatura com
tolerância anti-replay. Quem integra agenda o disparo no próprio
sistema e, ao receber revisão, confere a fonte oficial de novo.
"""

from __future__ import annotations

import hashlib
import hmac
import json
from datetime import date, timedelta
from typing import Any

MARCOS_DIAS = (30, 7, 1, 0)
TOLERANCIA_REPLAY_SEGUNDOS = 300


def _chave_idempotencia(prazo_id: str, tipo: str, data_evento: str, marco: int) -> str:
    bruto = f"{prazo_id}|{tipo}|{data_evento}|{marco}"
    return hashlib.sha256(bruto.encode("utf-8")).hexdigest()


def montar_eventos(prazos: list[dict[str, Any]], referencia: date) -> list[dict[str, Any]]:
    """Eventos futuros de abertura, fechamento e revisão, em ordem."""
    eventos: list[dict[str, Any]] = []
    for prazo in prazos:
        if prazo["status"] == "nao_publicado":
            eventos.append(
                {
                    "evento": "prazo.nao_publicado.revisao",
                    "versao": "1",
                    "idempotencia": _chave_idempotencia(
                        prazo["id"], "revisao", referencia.isoformat(), 0
                    ),
                    "disparar_em": referencia.isoformat(),
                    "dias_para_o_evento": 0,
                    "prazo_id": prazo["id"],
                    "programa": prazo["programa"],
                    "titulo": prazo["titulo"],
                    "status": prazo["status"],
                    "data_evento": None,
                    "acao": (
                        f"{prazo['titulo']} segue sem edital de candidatos "
                        f"publicado; confira a fonte oficial antes de exibir "
                        "qualquer data."
                    ),
                }
            )
            continue
        for tipo, bruto in (("abertura", prazo["inicio"]), ("fechamento", prazo["fim"])):
            data_evento = date.fromisoformat(bruto)
            for marco in MARCOS_DIAS:
                disparar_em = data_evento - timedelta(days=marco)
                if disparar_em < referencia:
                    continue
                if tipo == "abertura":
                    nome_evento = "prazo.aberto" if marco == 0 else "prazo.abertura"
                    acao = (
                        f"{prazo['titulo']} começa hoje; atualize o aplicativo."
                        if marco == 0
                        else f"Faltam {marco} dia(s) para {prazo['titulo']}; "
                        "prepare o aviso aos alunos."
                    )
                else:
                    nome_evento = "prazo.fechamento"
                    acao = (
                        f"{prazo['titulo']} termina hoje; confira o horário de Brasília."
                        if marco == 0
                        else f"Faltam {marco} dia(s) para fechar {prazo['titulo']}; "
                        "reforce o aviso aos alunos."
                    )
                eventos.append(
                    {
                        "evento": nome_evento,
                        "versao": "1",
                        "idempotencia": _chave_idempotencia(prazo["id"], tipo, bruto, marco),
                        "disparar_em": disparar_em.isoformat(),
                        "dias_para_o_evento": marco,
                        "prazo_id": prazo["id"],
                        "programa": prazo["programa"],
                        "titulo": prazo["titulo"],
                        "status": prazo["status"],
                        "data_evento": bruto,
                        "acao": acao,
                    }
                )
    eventos.sort(key=lambda e: (e["disparar_em"], e["prazo_id"], e["evento"]))
    return eventos


def serializar(payload: dict[str, Any]) -> bytes:
    return json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode(
        "utf-8"
    )


def assinar(payload: dict[str, Any], segredo: str, timestamp: int) -> str:
    """Cabeçalho ``t=<unix>,v1=<hmac-sha256 hex>`` sobre ``t.payload``."""
    corpo = serializar(payload)
    mac = hmac.new(
        segredo.encode("utf-8"), f"{timestamp}.".encode() + corpo, hashlib.sha256
    ).hexdigest()
    return f"t={timestamp},v1={mac}"


def validar_assinatura(
    corpo: bytes,
    cabecalho: str,
    segredo: str,
    agora: int,
    tolerancia: int = TOLERANCIA_REPLAY_SEGUNDOS,
) -> bool:
    """Valida HMAC + tolerância de tempo (anti-replay), em tempo constante."""
    if not segredo or not cabecalho or len(cabecalho) > 200:
        return False
    partes: dict[str, str] = {}
    for pedaco in cabecalho.split(","):
        if "=" not in pedaco:
            return False
        chave, valor = pedaco.split("=", 1)
        partes[chave.strip()] = valor.strip()
    try:
        timestamp = int(partes.get("t", ""))
    except ValueError:
        return False
    recebido = partes.get("v1", "")
    if not recebido or abs(agora - timestamp) > tolerancia:
        return False
    esperado = hmac.new(
        segredo.encode("utf-8"), f"{timestamp}.".encode() + corpo, hashlib.sha256
    ).hexdigest()
    return hmac.compare_digest(recebido, esperado)
