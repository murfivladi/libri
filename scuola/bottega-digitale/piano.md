# «Bottega Digitale» · piano del libro (bozza dell'AI, da approvare)

*Informatica e programmazione per la scuola media.*

## L'idea
A Taormina, in una vecchia bottega di ceramiche in via Teatro Greco, quattro ragazzi aprono
**la Bottega Digitale**: uno studio dove si costruiscono siti, giochi e programmi su ordinazione.
Ogni capitolo comincia con una **commissione** (un cliente chiede qualcosa) e finisce con il
progetto consegnato. Così chi legge impara facendo un lavoro vero, insieme allo studio.

Il filo di tutto il libro: la scuola affida alla Bottega **la Festa di fine anno**. Servono un
sito con il programma, un quiz e un gioco. Ogni parte aggiunge un pezzo; al capitolo 12 la festa è pronta.

## Personaggi (proposta)
| Chi | Età | Ruolo nello studio | Guida il box |
|-----|-----|--------------------|--------------|
| **Nina** | 12 | designer: disegna tutto, ama i colori → HTML e CSS | «Occhio al design» |
| **Rocco** | 13 | il logico: enigmi, scacchi, regole → algoritmi | «Pensa come un computer» |
| **Amira** | 12 | la programmatrice: scrive codice veloce, a volte troppo → Python e JS | «PER approfondire» |
| **Leo** | 11 | il tecnico: smonta computer vecchi, sa come funziona la rete | «Lo sapevi?» |
| **Zia Pina** | 68 | ex programmatrice, proprietaria della bottega, fa da mentore | «Definizione» |
| **Bug** | — | una coccinella-robot di latta, la mascotte: trova gli errori | «Trova il bug!» |

## Struttura del libro

### Parte 1 · Pensare come un computer (logica e algoritmi)
1. **Che cos'è un algoritmo** · istruzioni precise, ricette, la «macchina stupida» che fa solo quello che dici. Commissione: le istruzioni per il robot che serve le granite.
2. **Sequenze, cicli e condizioni** · ripetere, scegliere, diagrammi di flusso, attività unplugged sul pavimento a quadretti. Commissione: il percorso del robot nella bottega.
3. **Dati, numeri e logica** · bit e byte, sistema binario, vero/falso, E/O/NON. Commissione: il messaggio segreto in binario per la festa.

### Parte 2 · Dentro il computer e la rete
4. **Com'è fatto un computer** · hardware e software, CPU, memoria, file e cartelle, sistema operativo. Commissione: rimettere in vita il vecchio PC della bottega.
5. **Internet e il web** · come viaggia un messaggio, pacchetti, indirizzi, server, browser, URL. Commissione: spiegare alla nonna come arriva un video sul telefono.
6. **Cittadini digitali** · password, privacy, fake news, rispetto online, che cos'è l'intelligenza artificiale e come usarla bene. Commissione: il regolamento digitale della festa.

### Parte 3 · Costruire il web (HTML, CSS, JavaScript)
7. **HTML: la prima pagina** · tag, titoli, paragrafi, liste, link, immagini. Commissione: la pagina con il programma della festa.
8. **CSS: dare stile** · colori, caratteri, margini, box, layout semplice. Commissione: rendere bella la pagina della festa.
9. **JavaScript: pagine che rispondono** · variabili, eventi, pulsanti, un piccolo quiz. Commissione: il quiz «Quanto conosci Taormina?».

### Parte 4 · Programmare con Python
10. **Primi passi in Python** · print, variabili, input, numeri e testi. Commissione: il generatore di nomi per le squadre.
11. **Decisioni e cicli** · if/else, for, while, liste. Commissione: il gioco «Indovina il numero».
12. **Funzioni e progetto finale** · funzioni, organizzare il codice, mettere tutto insieme. Commissione: il gioco della festa + consegna finale.

## Com'è fatto ogni capitolo (12–16 pagine)
1. **Apertura su doppia pagina**: fumetto con la commissione del cliente + mappa del capitolo.
2. **per COMINCIARE**: domanda o attività senza computer.
3. **Unità di teoria** (numero + titolo), con testo semplice ed esempi di codice veri.
4. **Box**: Definizione (Zia Pina), Trova il bug! (Bug), PER approfondire (Amira), Lo sapevi? (Leo), Occhio al design (Nina), Pensa come un computer (Rocco).
5. **ESERCIZI** dopo ogni unità, con livelli a pallini; quelli al computer con **QR al sito**.
6. **Laboratorio**: un passo alla volta, il pezzo di progetto del capitolo.
7. **Verifica finale** + **mappa da completare**.
8. **La commissione è consegnata**: il compito di realtà.

## Grafica (stile nuovo)
- Colore diverso per ogni parte: Parte 1 viola, Parte 2 blu, Parte 3 arancione, Parte 4 verde.
- Codice in blocchi scuri con carattere monospazio e colori della sintassi, numeri di riga.
- Piccoli dettagli in pixel (angoli, icone, Bug in pixel-art nei margini).
- Testo di teoria con grazie, consegne e codice senza grazie, come in «Chi fa cosa?».
- Illustrazioni con Polza, set di pose dei personaggi su sfondo trasparente (come «Chi fa cosa?»).

## Sul sito di Vlad Editore
- Una pagina «Bottega Digitale» con un editor per HTML/CSS/JS (anteprima dal vivo) e uno per Python (Pyodide, gira nel browser).
- Ogni esercizio online ha un codice breve **BD-<capitolo><numero>** (es. **BD-703** = capitolo 7, esercizio 3; **BD-1201** = capitolo 12) e un QR che apre l'esercizio già pronto.
- Palestra libera: `laboratorio.php` (Python e HTML/CSS/JS).

## Prossimi passi
1. ✅ Piano approvato da Vlad.
2. ✅ Schede dei personaggi (`riferimenti/`); le pose le genera Vlad dai prompt in `prompt-pose.md`.
3. ✅ Capitolo 1 completo, a colori e in bianco e nero.
4. ✅ Sul sito: esercizi «passi» e «codice», laboratorio di codice.
5. ✅ Capitolo 2 «Sequenze, cicli e condizioni» (pagine 17–28, esercizi BD-201…BD-212).
6. ✅ Sito indipendente del corso: modalità «Sito di un corso» (dominio e database propri, deploy con `corso-bottega.yml` e `BOTTEGA_FTP_DIR`).
7. ✅ Libro intero in un PDF: copertina, pagine iniziali 1–5, capitoli, quarta (`libro.sh`).
8. Capitolo 3 «Dati, numeri e logica».
