"""CLI do sisu-prazo-api: prazos, programas, próximos, fontes e servidor."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date

from .core.dados import fontes, metadados
from .core.prazos import (
    EntradaInvalida,
    elegibilidade_sisu,
    listar_prazos,
    listar_programas,
    metodologia,
    proximos,
)


def _data(valor: str | None) -> date | None:
    if valor is None:
        return None
    try:
        return date.fromisoformat(valor)
    except ValueError:
        raise EntradaInvalida("referencia inválida (use AAAA-MM-DD)") from None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="sisu-prazo-api",
        description="Prazos de Enem, Sisu, Prouni e Fies de 2027 com fonte e conferência.",
    )
    sub = parser.add_subparsers(dest="comando")
    p_prazos = sub.add_parser("prazos", help="lista os prazos de 2027 com fonte e situação")
    p_prazos.add_argument("--programa", choices=["enem", "sisu", "prouni", "fies"])
    p_prazos.add_argument("--status", choices=["publicado", "nao_publicado"])
    p_prazos.add_argument("--referencia", help="data de referência AAAA-MM-DD")
    p_prazos.add_argument("--json", action="store_true", help="saída em JSON")
    sub.add_parser("programas", help="lista os programas e o status de 2027")
    p_prox = sub.add_parser("proximos", help="próximos prazos publicados")
    p_prox.add_argument("--referencia", help="data de referência AAAA-MM-DD")
    p_prox.add_argument("--limite", type=int, default=5)
    p_prox.add_argument("--json", action="store_true", help="saída em JSON")
    p_eleg = sub.add_parser("elegibilidade", help="regra de edição do Enem no Sisu 2027")
    p_eleg.add_argument("--edicao-enem", type=int, required=True)
    p_eleg.add_argument("--nota-redacao", type=float, required=True)
    p_eleg.add_argument("--treineiro", action="store_true")
    sub.add_parser("fontes", help="lista as fontes embarcadas e a data de cada uma")
    sub.add_parser("metodologia", help="metodologia, status, situações e versão dos dados")
    p_srv = sub.add_parser("servidor", help="sobe a API HTTP")
    p_srv.add_argument("--porta", type=int, default=8000)
    args = parser.parse_args(argv)

    try:
        if args.comando == "prazos":
            resultado = listar_prazos(args.programa, args.status, _data(args.referencia))
            if args.json:
                print(json.dumps(resultado, ensure_ascii=False, indent=2))
            else:
                print(f"Prazos de {resultado['ano']} (dados {resultado['versao_dados']})")
                for prazo in resultado["prazos"]:
                    janela = (
                        f"{prazo['inicio']} a {prazo['fim']}"
                        if prazo["status"] == "publicado"
                        else "sem data oficial publicada"
                    )
                    print(
                        f"  {prazo['titulo']}: {janela} "
                        f"({prazo['situacao']}, conferido em {prazo['data_conferencia']})"
                    )
                print(resultado["aviso"])
            return 0
        if args.comando == "programas":
            print(json.dumps(listar_programas(), ensure_ascii=False, indent=2))
            return 0
        if args.comando == "proximos":
            resultado = proximos(_data(args.referencia), args.limite)
            if args.json:
                print(json.dumps(resultado, ensure_ascii=False, indent=2))
            else:
                for prazo in resultado["prazos"]:
                    print(
                        f"{prazo['inicio']}  {prazo['titulo']} "
                        f"(faltam {prazo['dias_para_inicio']} dia(s) do início)"
                    )
                print(resultado["aviso"])
            return 0
        if args.comando == "elegibilidade":
            resultado = elegibilidade_sisu(args.edicao_enem, args.nota_redacao, args.treineiro)
            print(json.dumps(resultado, ensure_ascii=False, indent=2))
            return 0
        if args.comando == "fontes":
            meta = metadados()
            print(f"Base embarcada {meta['versao_dados']} ({meta['atualizado_em']})")
            for fonte in fontes():
                print(f"{fonte['nome']}  fonte de {fonte['data_fonte']}  {fonte['assunto']}")
            return 0
        if args.comando == "metodologia":
            print(json.dumps(metodologia(), ensure_ascii=False, indent=2))
            return 0
    except EntradaInvalida as exc:
        print(f"Erro: {exc}", file=sys.stderr)
        return 2
    if args.comando == "servidor":
        import uvicorn

        uvicorn.run(
            "sisu_prazo_api.app:create_app", factory=True, host="127.0.0.1", port=args.porta
        )
        return 0
    parser.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
