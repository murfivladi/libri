#!/bin/bash
# Test del «sito di un corso» (es. Bottega Digitale su un dominio suo): database nuovo, tipo di sito scelto dall'admin,
# home del corso, solo italiano, niente collane; poi si torna «casa editrice» e il catalogo riappare.
# Uso (dalla radice del repository):  bash sito/tests/corso.sh
set -u
REPO="$(cd "$(dirname "$0")/../.." && pwd)"
T="$(mktemp -d)"
S="$T/sito"
cp -r "$REPO/sito" "$S"
rm -rf "$S/data/"*.sqlite "$S/data/config.php" "$S/uploads/pdf/"*.pdf "$S/uploads/cover/"* "$S/uploads/media/"* "$S/uploads/thumb" "$S/tests"
PORT=${PORT:-8098}
B="http://127.0.0.1:$PORT"
J="$T/cookie"; touch "$J"
ok=0; ko=0
cd "$S" || exit 1
python3 "$REPO/sito/tests/pdf_scuola.py" "$T/libro.pdf" "$T/voce.wav" || { echo "serve python3 con reportlab"; exit 1; }
php -r 'require "inc/bootstrap.php"; db()->prepare("INSERT INTO admin (id, password) VALUES (1, ?)")->execute([password_hash("provaprova12", PASSWORD_DEFAULT)]);'
php -d post_max_size=100M -d upload_max_filesize=100M -S 127.0.0.1:$PORT >"$T/server.log" 2>&1 &
PID=$!
trap 'kill $PID 2>/dev/null; rm -rf "$T"' EXIT
for i in $(seq 1 30); do curl -s -o /dev/null "$B/robots.txt" && break; sleep 0.2; done

chk()  { if [ "$2" = "$3" ]; then ok=$((ok+1)); else ko=$((ko+1)); echo "FAIL: $1 (atteso '$3', ottenuto '$2')"; fi; }
tok()  { curl -s -b "$J" -c "$J" "$B/$1" | grep -o 'name="csrf" value="[^"]*"' | head -1 | cut -d'"' -f4; }
post() { local p=$1; shift; curl -s -b "$J" -c "$J" -o "$T/post.html" -w "%{http_code}" "$@" "$B/$p"; }
code() { curl -s -b "$J" -c "$J" -o "$T/out.html" -w "%{http_code}" "$B/$1"; }
anon() { curl -s -o "$T/anon.html" -w "%{http_code}" "$B/$1"; }
vedi() { curl -s -o "$T/anon.html" "$B/$1"; }
vediadm() { curl -s -b "$J" -c "$J" -o "$T/out.html" "$B/$1"; }
conta() { grep -o "$1" | wc -l | tr -d ' '; }
sql()  { php -r 'require "inc/bootstrap.php"; echo db()->query($argv[1])->fetchColumn();' "$1"; }
senza_errori() { if grep -qE "Warning|Notice|Fatal error|Deprecated|Parse error" "$1"; then ko=$((ko+1)); echo "FAIL: errori PHP in $2"; else ok=$((ok+1)); fi; }

Tk=$(tok admin/login.php)
chk "accesso admin" "$(post admin/login.php -d "csrf=$Tk&password=provaprova12")" 302

# ---------- prima: casa editrice (predefinito) ----------
chk "home editore" "$(anon index.php)" 200
chk "home editore: catalogo" "$(conta 'class="ricerca-pub"' < "$T/anon.html")" 1

# ---------- diventa il sito di un corso ----------
chk "admin impostazioni" "$(code admin/impostazioni.php)" 200
chk "scelta del tipo di sito" "$(conta 'name="tipo_sito"' < "$T/out.html")" 1
Tk=$(tok admin/impostazioni.php)
chk "salva tipo corso" "$(post admin/impostazioni.php --data-urlencode "csrf=$Tk" -d tipo_sito=corso --data-urlencode "nome_sito=Vlad Editore" -d per_pagina=12 -d ordine_catalogo=numero)" 302
chk "tipo salvato" "$(sql "SELECT valore FROM impostazioni WHERE chiave = 'tipo_sito'")" corso
chk "«Chi siamo» parla del corso" "$(vedi 'pagina.php?s=chi-siamo'; conta 'è un corso di informatica' < "$T/anon.html")" 1
chk "il nome vecchio non viene salvato insieme al cambio di tipo" "$(sql "SELECT COUNT(*) FROM impostazioni WHERE chiave = 'nome_sito'")" 0

chk "home del corso" "$(anon index.php)" 200
senza_errori "$T/anon.html" "home del corso"
H="$T/anon.html"
chk "nome predefinito del corso" "$(conta '<h1>Bottega Digitale</h1>' < "$H")" 1
chk "immagine dei personaggi" "$(conta 'assets/corso/gruppo.webp' < "$H")" 1
chk "emblema del corso" "$(conta 'assets/corso/emblema.png' < "$H")" 2
chk "og:image del corso" "$(conta 'og:image" content="[^"]*assets/corso/banner.jpg' < "$H")" 1
chk "menu: laboratorio, studenti, prof" "$(grep -o 'href="\(laboratorio\|studente\|prof\).php"' "$H" | sort -u | wc -l | tr -d ' ')" 3
chk "menu: niente collane né lingue" "$(grep -c 'collane.php\|class="lingue"' "$H")" 0
chk "niente catalogo dei romanzi" "$(conta 'class="ricerca-pub"' < "$H")" 0
chk "senza libro: avviso" "$(conta 'sarà online molto presto' < "$H")" 1
chk "niente alternate in russo" "$(conta 'hreflang="ru"' < "$H")" 0
chk "solo italiano anche con ?lang=ru" "$(vedi 'index.php?lang=ru'; conta '<html lang="it"' < "$T/anon.html")" 1
chk "scuola.php → home (301)" "$(anon scuola.php)" 301
chk "collane.php → home (301)" "$(anon collane.php)" 301
chk "collana.php → home (301)" "$(anon 'collana.php?s=x')" 301
for pg in laboratorio.php studente.php prof.php privacy.php sitemap.php; do chk "$pg" "$(anon $pg)" 200; senza_errori "$T/anon.html" "$pg"; done
chk "prof: il codice lo dà il corso" "$(vedi 'prof.php?a=registrati'; conta 'che ti ha dato Bottega Digitale' < "$T/anon.html")" 1

# ---------- nome personalizzato ----------
Tk=$(tok admin/impostazioni.php)
post admin/impostazioni.php --data-urlencode "csrf=$Tk" -d tipo_sito=corso --data-urlencode "nome_sito=Bottega Digitale Prova" --data-urlencode "slogan=Il mio corso" -d per_pagina=12 -d ordine_catalogo=numero >/dev/null
chk "nome del corso cambiato" "$(vedi index.php; conta '<h1>Bottega Digitale Prova</h1>' < "$T/anon.html")" 1

# ---------- il libro del corso ----------
chk "nuovo libro: Scuola già scelta" "$(vediadm admin/libro.php; grep -c '<option value="scuola" selected' "$T/out.html")" 1
Tk=$(tok admin/libro.php)
chk "nuovo libro" "$(post admin/libro.php -F csrf=$Tk -F "titolo=Bottega Digitale" -F sezione=scuola -F stato=pubblicato -F "pdf=@$T/libro.pdf;type=application/pdf" -F "pdf_stampa=@$T/libro.pdf;type=application/pdf" -F dopo=resta)" 302
LID=$(sql "SELECT id FROM libri WHERE titolo = 'Bottega Digitale'")
Tk=$(tok admin/esercizi.php)
post admin/esercizi.php -F csrf=$Tk -F azione=importa -F libro_id=$LID -F "file=@$REPO/scuola/bottega-digitale/capitolo-01/esercizi.json" >/dev/null
post admin/esercizi.php -F csrf=$Tk -F azione=importa -F libro_id=$LID -F "file=@$REPO/scuola/bottega-digitale/capitolo-02/esercizi.json" >/dev/null
chk "esercizi dei capitoli 1 e 2" "$(sql "SELECT COUNT(*) FROM esercizi WHERE codice LIKE 'BD-%'")" 22
chk "home: il libro c'è" "$(vedi index.php; conta 'class="scheda"' < "$T/anon.html")" 1
SLUG=$(sql "SELECT slug FROM libri WHERE id = $LID")
chk "scheda del libro" "$(anon "libro.php?s=$SLUG")" 200
senza_errori "$T/anon.html" "scheda del libro"
chk "apri BD-209" "$(anon 'apri.php?c=BD-209')" 200
chk "PDF per la stampa: non per tutti" "$(anon "stampa.php?s=$SLUG")" 403

# ---------- di nuovo casa editrice ----------
Tk=$(tok admin/impostazioni.php)
post admin/impostazioni.php --data-urlencode "csrf=$Tk" -d tipo_sito=editore -d per_pagina=12 -d ordine_catalogo=numero >/dev/null
chk "torna casa editrice: catalogo" "$(vedi index.php; conta 'class="ricerca-pub"' < "$T/anon.html")" 1
chk "scuola.php di nuovo raggiungibile" "$(anon scuola.php)" 200

# ---------- tipo deciso in data/config.php ----------
echo "<?php return ['tipo_sito' => 'corso'];" > data/config.php
chk "config.php: corso anche se l'admin dice editore" "$(vedi index.php; conta 'corso-hero' < "$T/anon.html")" 1
chk "config.php: l'admin non mostra la scelta" "$(vediadm admin/impostazioni.php; conta 'name="tipo_sito"' < "$T/out.html")" 0
rm data/config.php

grep -E "Fatal|Warning|Notice|Deprecated" "$T/server.log" | head -5
echo "corso: OK=$ok KO=$ko"
[ "$ko" = 0 ]
