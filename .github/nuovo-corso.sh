#!/bin/bash
# Crea il workflow di un nuovo sito di corso copiando corso-bottega.yml.
# Uso (dalla radice del repository):  bash .github/nuovo-corso.sh SIGLA "Nome del sito"
#   es.  bash .github/nuovo-corso.sh MATEMATICA "Matematica facile"   →  .github/workflows/corso-matematica.yml
set -eu
SIGLA="${1:-}"; NOME="${2:-}"
if ! [[ "$SIGLA" =~ ^[A-Z][A-Z0-9_]{1,30}$ ]] || [ -z "$NOME" ]; then
  echo 'Uso: bash .github/nuovo-corso.sh SIGLA "Nome del sito"   (SIGLA in MAIUSCOLO: lettere, cifre, _)'; exit 1
fi
case "$NOME" in *"'"*|*'"'*|*'\'*) echo 'Il nome non può contenere virgolette o \'; exit 1;; esac
DIR="$(cd "$(dirname "$0")" && pwd)/workflows"
F="$DIR/corso-$(echo "$SIGLA" | tr 'A-Z_' 'a-z-').yml"
[ -e "$F" ] && { echo "Esiste già: $F"; exit 1; }
sed -e "s/^name: 'Corso · Bottega Digitale'/name: 'Corso · $NOME'/" \
    -e "s/      sigla: BOTTEGA  /      sigla: $SIGLA  /" -e "s/BOTTEGA_FTP_DIR, BOTTEGA_FTP_HOST/${SIGLA}_FTP_DIR, ${SIGLA}_FTP_HOST/" \
    -e "s/      nome: Bottega Digitale/      nome: $NOME/" "$DIR/corso-bottega.yml" > "$F"
echo "Creato $F"
echo "Ora nel repository (Settings → Secrets and variables → Actions):"
echo "  variabile ${SIGLA}_FTP_DIR = cartella del sito sull'hosting (es. ./miodominio.it/www/)"
echo "  (se è su un altro hosting) segreti ${SIGLA}_FTP_HOST, ${SIGLA}_FTP_PORT, ${SIGLA}_FTP_USER, ${SIGLA}_FTP_PASS"
