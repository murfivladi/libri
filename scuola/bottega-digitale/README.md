# «Bottega Digitale» · informatica e programmazione per la scuola media

- `decisioni.md` le scelte di Vlad · `piano.md` il piano dei 12 capitoli
- `personaggi.json`, `riferimenti/` schede dei personaggi · `prompt-pose.md` prompt per le pose (le genera Vlad)
- `pose/*.jpg` pose di Vlad → `python3 scuola/bottega-digitale/scontorna.py` → `figure/*.png` (sfondo trasparente)
- `stile.css` stile del libro: **a colori** e **bianco e nero economico** (classe `bn` sul `<body>`: niente fondi pieni, immagini in grigio)
- `inizio/inizio.html` copertina, seconda di copertina e pagine 1–5 (frontespizio, colophon, indice, come funziona il libro, personaggi) · `fine/fine.html` terza e quarta di copertina · `inizio/copertina.css` il loro stile
- `capitolo-NN/capitolo.html` il testo · `capitolo-NN/esercizi.py` → `esercizi.json` (versioni online, codici BD-NNN)

## Creare i PDF (due versioni)
```
NODE_PATH=$(npm root -g) node scuola/bottega-digitale/build.js capitolo-02/capitolo.html [cartella-anteprime]   (un capitolo alla volta)
```
- `build/bottega-digitale-capitolo-01.pdf` a colori → per il sito (lettore online)
- `build/bottega-digitale-capitolo-01-bn.pdf` bianco e nero → per stampare a casa o a scuola
**Libro intero** (copertina + pagine iniziali + tutti i capitoli + quarta, i capitoli nuovi entrano da soli):
```
bash scuola/bottega-digitale/libro.sh
```
→ `build/bottega-digitale.pdf` (colori) e `build/bottega-digitale-bn.pdf` (B/N). Quando esce un capitolo nuovo, aggiorna anche l'indice in `inizio/inizio.html` (numero di pagina al posto di «presto»).

Lo script controlla l'impaginazione ed elenca le pose che mancano (al loro posto c'è un riquadro tratteggiato).

## Sul sito
1. Admin → Nuovo libro: titolo **Bottega Digitale** (sigla dei codici: BD), Sezione **Scuola**, PDF **a colori**; nel riquadro «🖨 PDF per la stampa» carica il PDF **bianco e nero** (`-bn.pdf`).
2. Admin → Esercizi → Importa: `capitolo-01/esercizi.json`, `capitolo-02/esercizi.json`… (uno per capitolo), scegliendo il libro.
3. Il PDF bianco e nero lo scaricano **solo i prof** (Area prof → «🖨 Stampa», cioè `stampa.php?s=slug`); studenti e visitatori ricevono 403.
4. Laboratorio di codice: `laboratorio.php` (già nel sito, link da `scuola.php`).

## Sito tutto suo
Il corso può avere un sito indipendente, su un dominio suo: vedi «Sito di un corso» in `sito/README.md`
(Admin → Impostazioni → Tipo di sito → «Sito di un corso»; deploy con il workflow `corso-bottega.yml` e la variabile `BOTTEGA_FTP_DIR`).
