#!/usr/bin/env bash
# Libro intero di «Bottega Digitale» in un solo PDF, a colori e in bianco e nero:
#   copertina + pagine iniziali (inizio/) + tutti i capitoli (capitolo-XX/) + terza e quarta (fine/)
#   → build/bottega-digitale.pdf e build/bottega-digitale-bn.pdf
# Uso (dalla radice del repo):  bash scuola/bottega-digitale/libro.sh
# Serve pdfunite (poppler-utils). I capitoli nuovi entrano da soli, in ordine di cartella.
set -euo pipefail
cd "$(dirname "$0")"
export NODE_PATH="${NODE_PATH:-$(npm root -g)}"
parti=(inizio/inizio.html)
for c in capitolo-*/capitolo.html; do parti+=("$c"); done
parti+=(fine/fine.html)
colori=(); bn=()
for p in "${parti[@]}"; do
  node build.js "$p" || [ $? -eq 2 ]          # 2 = solo avvisi di impaginazione: continua
  n=$( [ "$(basename "$p")" = capitolo.html ] && basename "$(dirname "$p")" || basename "$p" .html )
  colori+=("build/bottega-digitale-$n.pdf"); bn+=("build/bottega-digitale-$n-bn.pdf")
done
pdfunite "${colori[@]}" build/bottega-digitale.pdf
pdfunite "${bn[@]}" build/bottega-digitale-bn.pdf
for f in build/bottega-digitale.pdf build/bottega-digitale-bn.pdf; do
  echo "$f · $(pdfinfo "$f" | awk '/^Pages/{print $2}') pagine · $(du -h "$f" | cut -f1)"
done
