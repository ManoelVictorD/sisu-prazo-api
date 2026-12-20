#!/usr/bin/env bash
# Verifica a atestação de proveniência de um artefato antes do uso,
# conferindo dono, repositório e workflow assinante (GitHub Docs,
# artifact attestations). Uso: scripts/verificar-atestacao.sh ARQUIVO
set -euo pipefail
if [ "$#" -ne 1 ]; then
  echo "uso: $0 ARQUIVO" >&2
  exit 2
fi
gh attestation verify "$1" \
  --repo ManoelVictorD/sisu-prazo-api \
  --signer-workflow ManoelVictorD/sisu-prazo-api/.github/workflows/release.yml
echo "atestação conferida: $1"
