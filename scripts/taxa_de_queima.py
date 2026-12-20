"""Taxa de queima do orçamento de erro (Google SRE Workbook, capítulo 5).

Queima é a taxa de erro observada dividida pela taxa permitida.
Uso: python scripts/taxa_de_queima.py <erros> <total> [orcamento]
Exemplo: 3 erros em 720 verificações com orçamento de 1% queima 0,42.
"""

import json
import sys


def main() -> int:
    if len(sys.argv) < 3:
        print("uso: python scripts/taxa_de_queima.py <erros> <total> [orcamento]")
        return 2
    erros = float(sys.argv[1])
    total = float(sys.argv[2])
    orcamento = float(sys.argv[3]) if len(sys.argv) > 3 else 0.01
    if total <= 0 or orcamento <= 0:
        print("total e orçamento precisam ser positivos", file=sys.stderr)
        return 2
    queima = erros / total / orcamento
    print(
        json.dumps(
            {
                "erros": erros,
                "total": total,
                "orcamento": orcamento,
                "taxaDeQueima": round(queima, 2),
            }
        )
    )
    return 1 if queima >= 6 else 0


if __name__ == "__main__":
    raise SystemExit(main())
