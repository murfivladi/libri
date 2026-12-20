# Sito di Vlad Editore (PHP + MySQL o SQLite)

Catalogo, lettore online (PDF) e area admin. Serve PHP 8.0+ con `pdo_sqlite` (o `pdo_mysql`) e `fileinfo`; consigliate `gd` (miniature) e `curl` (download da URL e collegamento tra i due siti).
L'elenco di tutte le funzioni dell'admin è in [`ADMIN.md`](ADMIN.md).

## Due indirizzi, stessi dati
Il sito può girare **due volte** con lo stesso codice e gli stessi dati:

| | Sito principale | Sito secondario |
|---|---|---|
| Indirizzo | `https://vladinc.ru/libri` | `https://libri.vladinc.ru` |
| Cartella FTP | `./vladinc.ru/www/libri` | `./libri.vladinc.ru/www` |
| Ruolo | ospita i file (`uploads/`) | usa i file del principale |
| Database | lo stesso MySQL (sul tuo VPS) | lo stesso MySQL |
| Admin | sì | sì (i file caricati finiscono sul principale) |

- Nel database copertine, PDF, banner e logo sono **indirizzi interi** (`https://vladinc.ru/libri/uploads/pdf/abc.pdf`), così entrambi i siti li mostrano.
- L'indirizzo **ufficiale** (`vladinc.ru/libri`) compare in `canonical`, anteprime sui social, sitemap e feed: Google considera l'altro una copia.
- Le miniature delle copertine le crea il principale (`img.php`); il PDF si legge da `pdf.php` del principale (permesso CORS e lettura a pezzi garantiti anche senza `.htaccess`).
- Dal secondario i file arrivano al principale **scrivendo direttamente** nella sua cartella `uploads` (se il server lo permette: la procedura guidata la suggerisce) oppure con l'**API** `api.php`, firmata con una chiave condivisa nel database.

### Messa in funzione (una volta)
1. **VPS**: crea il database e un utente che possa collegarsi dall'IP dell'hosting (`CREATE USER 'libri'@'IP_HOSTING' IDENTIFIED BY '…'; GRANT ALL ON nomedb.* TO 'libri'@'IP_HOSTING';`), apri la porta 3306 solo a quell'IP e attiva il TLS di MySQL (`ssl-cert`, `ssl-key`).
   Se il DNS dei due siti dà IP diversi (`dig +short vladinc.ru libri.vladinc.ru`), autorizza **tutti e due** gli IP.
2. **Deploy**: il push sul branch carica il codice nelle due cartelle (vedi sotto).
3. **Sito principale**: apri `https://vladinc.ru/libri/admin/login.php` → «collega il database MySQL condiviso» → inserisci server, database, utente, password; lascia «connessione cifrata»; scegli **sito principale**; indirizzo dei file `https://vladinc.ru/libri`. Premi *Prova la connessione* e poi *Salva e collega*. Poi crea la password admin e **salva il codice di recupero**.
4. **Sito secondario**: `https://libri.vladinc.ru/admin/login.php` → stessa procedura con gli **stessi dati del database**, ruolo **secondario**, indirizzo dei file `https://vladinc.ru/libri`. Accedi con la password creata sul principale. In *Admin → Database e file* premi *Prova il salvataggio dei file*.
5. Carica i libri dall'admin (da uno qualsiasi dei due siti).

`data/config.php` (dati del database e ruolo) si crea dalla procedura guidata: non va su GitHub e il deploy non lo tocca. Se un giorno non riesci più a entrare, **cancellalo via FTP**: il sito torna a SQLite.
Senza `data/config.php` il sito usa SQLite (un solo sito, tutto in locale: va bene per provare).

## Struttura
- `index.php` catalogo, `libro.php` scheda, `leggi.php` lettore (PDF.js incluso in `assets/vendor/`), `collane.php`/`collana.php`, `account.php` area lettore, `privacy.php`, `pagina.php` pagine, `sitemap.php`, `feed.php`
- `img.php` miniature, `pdf.php` PDF per il lettore, `api.php` API tra i siti (solo sul principale)
- `admin/` area riservata; `inc/` funzioni (`db.php` = database e schema, `file.php` = file); `assets/` grafica e script; `tests/` test automatici
- `inc/` e `data/` sono protetti da `.htaccess` (Apache). Su Nginx va bloccato l'accesso a mano.
- Backup: Admin → Strumenti (SQLite: copia del file; MySQL: file JSON con tutte le tabelle). I file stanno in `uploads/` del principale: copiali via FTP.

## Collane, lettori registrati, privacy
- **Collane pubbliche**: `collane.php` (elenco) e `collana.php?s=…` (immagine, descrizione, libri in ordine, «Inizia dal libro 1»), con dati strutturati schema.org.
- **I PDF non si scaricano**: si leggono solo online. Non c'è pulsante, `scarica.php` risponde 410, `uploads/*.pdf` è negato da `.htaccess` e `pdf.php` rifiuta le richieste che il browser fa per aprire il PDF in una scheda/frame. *Onestamente*: chi legge nel browser riceve comunque le pagine, quindi uno screenshot o uno strumento tecnico può sempre copiarle; qui si tolgono solo le strade comode.
- **Lettori registrati** (`account.php`, `api-lettore.php`): registrazione con email, nome pubblico e password; due crocette obbligatorie (informativa privacy letta + 14 anni o consenso di un genitore, entrambe **non pre-spuntate** e registrate con data e versione); conferma dell'email con link a uso singolo (si apre una pagina con pulsante, così gli antispam non consumano il link), accesso con «ricordami» facoltativo, password dimenticata, cambio nome/email/password, **scarica i miei dati (JSON)**, **cancella il mio account** (sparisce tutto). Protezioni: password salvate con `password_hash`, token salvati solo come hash, limiti di tentativi, trappola per i bot e tempo minimo, nessuna informazione a chi prova email altrui, account non confermati cancellati dopo 7 giorni.
- **Cosa fa l'account**: pagina e segnalibri del lettore sincronizzati su tutti i dispositivi, preferiti, «da leggere», «continua a leggere», voti a stelle e recensioni (moderate: compaiono dopo la tua approvazione; il voto medio entra nei dati strutturati del libro).
- **Email**: server SMTP configurato in Admin → Email (libreria PHPMailer inclusa in `inc/vendor/phpmailer/`, nessun Composer). Solo email di servizio, nessuna newsletter.
- **Privacy e titolare**: la registrazione si apre solo se in Admin → Privacy e registrazione ci sono **un titolare del trattamento maggiorenne** e le email funzionano. L'informativa (`privacy.php`) è un modello GDPR in italiano: va fatto leggere a un adulto. Se la cambi in modo importante, «Pubblica una nuova versione» fa riaccettare l'informativa a tutti.
- I lettori vivono nel database condiviso (stessi account sui due siti), ma l'accesso è **per sito**: chi entra su un sito deve entrare anche sull'altro. I link nelle email puntano sempre all'indirizzo ufficiale.
- La password SMTP sta nel database (serve per spedire) ed è esclusa dal backup JSON di MySQL; la copia del file SQLite la contiene: tienila privata.

## Vlad Editore Scuola
- I libri con **Sezione: Scuola** stanno in `scuola.php` (non nel catalogo dei romanzi). La sezione scolastica è solo in italiano.
- Ogni esercizio o contenuto (audio, video, immagine) ha un **codice breve** (es. `CFC-12`, dalle iniziali del titolo). Nel PDF il codice va stampato accanto al simbolo, insieme al QR code che porta a `apri.php?c=CFC-12`.
- Nel lettore (`leggi.php`) `assets/scuola-lettore.js` cerca i codici nel testo di ogni pagina e li rende cliccabili; le zone disegnate a mano (tabella `zone`) si aggiungono. Un clic apre `apri.php?embed=1` in una finestra sopra il libro.
- Esercizi: motore unico `assets/esercizi.js` (studenti, anteprima dell'admin). Correzione subito, spiegazioni, «7 su 8», miglior risultato salvato sul dispositivo.
- Tipi per l'informatica («Bottega Digitale»): **Metti in ordine i passi** (`passi`, un punto per sequenza) e **Scrivi il codice** (`codice`, un punto per controllo automatico; senza controlli è una palestra libera). L'editor è `assets/codice.js`: HTML/CSS/JS con anteprima in un iframe isolato (`sandbox`), Python con **Pyodide** dal CDN jsdelivr in un Web Worker (fermato dopo 8 secondi: ciclo infinito), `input()` legge dal riquadro «Dati da tastiera», errori spiegati in italiano, codice salvato sul dispositivo. Niente server.
- **Laboratorio di codice** (`laboratorio.php`, link da `scuola.php`): palestra libera Python e web con esempi; `?l=web` apre la scheda web.
- File audio/video/immagini in `uploads/media/` (sul sito principale; il deploy non la tocca). Studio AI (immagini, voci, musica, video): Polza.ai (chiave in Admin → Scuola → Polza.ai).
- **Classi**: i prof si registrano con il codice segreto (Admin → Scuola) in `prof.php`; gli studenti entrano in `studente.php` con codice classe + nickname + PIN, senza email né dati personali (cookie tecnico `studente` per restare entrati). I risultati arrivano con `api-scuola.php` (il punteggio massimo lo calcola il server).
- **PDF per la stampa** (campo `pdf_stampa`, Admin → libro → «🖨 PDF per la stampa»): versione economica in bianco e nero. Si scarica solo da `stampa.php?s=slug`, riservato ai prof registrati e all'admin (Area prof → «🖨 Stampa»); nessun link pubblico. Sul sito secondario `stampa.php` lo prende dal `pdf.php` del principale.
- **Lavagna** (`assets/lavagna.js`, `lavagna-api.php`): editor video per admin e prof, vedi `ADMIN.md`. Il video si registra nel browser (MediaRecorder: MP4 dove il browser lo supporta, altrimenti WebM).
- **Privacy**: se apri le classi aggiorna il testo della pagina Privacy (dati dei prof: nome ed email; studenti: nickname e risultati; cookie `studente`).
- Test: `bash sito/tests/scuola.sh` (con Playwright prova anche lettore, finestra, trascinamento, editor e `codice-browser.js`, che scarica Pyodide: `SENZA_PYTHON=1` per saltarlo; `SENZA_BROWSER=1` per saltarli; serve `python3-reportlab` per il PDF di prova).

## Sito di un corso (es. «Bottega Digitale» su un dominio suo)
Lo stesso codice fa anche da sito **indipendente** di un corso: dominio suo, database suo, file suoi, admin, prof e studenti suoi.
- **Admin → Impostazioni → Tipo di sito → «Sito di un corso»** (oppure `'tipo_sito' => 'corso'` in `data/config.php`): la home diventa il corso (personaggi, «Hai un codice dal libro?», studenti, prof, laboratorio, il libro); niente catalogo dei romanzi, niente collane (`collane.php` e `scuola.php` portano alla home), solo italiano. Nome, titoli e colori predefiniti sono quelli di Bottega Digitale e si cambiano in Impostazioni e Aspetto. I libri nuovi sono già in Sezione «Scuola».
- Messa online: crea il dominio e la cartella sull'hosting, poi nel repository la variabile **`BOTTEGA_FTP_DIR`** (es. `./bottegadigitale.it/www/`). Il workflow **`corso-bottega.yml`** («Corso · Bottega Digitale») usa il modello **`modello-sito.yml`**: fa i test e carica lì lo stesso codice, da solo a ogni push sul ramo di pubblicazione o a mano da Actions → Run workflow. Su un altro hosting aggiungi i segreti `BOTTEGA_FTP_HOST`, `BOTTEGA_FTP_PORT`, `BOTTEGA_FTP_USER`, `BOTTEGA_FTP_PASS` (e se serve la variabile `BOTTEGA_FTP_PROTOCOL` = `ftp`); senza, usa gli `FTP_*` della casa editrice.
- **Altri siti, quanti vuoi**: `bash .github/nuovo-corso.sh SIGLA "Nome del sito"` crea `.github/workflows/corso-sigla.yml` (o copia `corso-bottega.yml` e cambia nome e sigla), poi crea la variabile `SIGLA_FTP_DIR`. Ogni sito ha database, file e admin suoi.
- Primo avvio: apri `https://dominio/admin/` e crea la password (database SQLite nuovo, oppure MySQL da Admin → Database con un database **diverso** da quello della casa editrice), scegli «Sito di un corso», crea il codice per i prof (Admin → Scuola), aggiungi il libro (PDF a colori + PDF bianco e nero per la stampa) e importa gli `esercizi.json` dei capitoli.
- Test: `bash sito/tests/corso.sh`.

## Italiano e russo
- Tutto il sito pubblico è bilingue: **menu, pagine, lettore, account, errori, email e privacy**. La lingua si sceglie con l'interruttore **IT | RU** in alto (`?lang=ru`), si ricorda in un cookie (`lingua`, un anno) e, alla prima visita, segue la lingua del browser. Le pagine hanno `hreflang` e indirizzo canonico per lingua.
- Testi dell'interfaccia: `t('testo italiano')` in `inc/lingua.php`; le traduzioni russe stanno in `inc/ru.php` (la chiave è il testo italiano). `php sito/tests/chiavi_ru.php` (e `unit.php`) controllano che non ne manchi nessuna.
- Contenuti: ogni libro (titolo, sottotitolo, genere, trama, descrizione SEO), collana (nome, descrizione), pagina (titolo, testo), frase in home, piede e privacy hanno il campo «in russo» nell'admin. Dove manca la traduzione il sito mostra l'italiano. Le traduzioni russe iniziali dei 5 libri, della collana e di «Chi siamo» (`inc/contenuti_ru.php`) si applicano da sole, solo ai campi ancora vuoti.
- PDF: ogni libro può avere il PDF italiano e/o quello russo; con il sito in russo si apre il PDF russo se c'è.
- I lettori ricevono le email nella lingua con cui si sono registrati. **L'admin resta in italiano.**
- Le **trame russe** sono sintesi brevi scritte sui piani dei libri: correggile se vuoi un altro testo. **I PDF dei libri non sono tradotti**: la versione russa va caricata a parte.

## Messa online di un sito singolo (senza MySQL)
1. Carica la cartella `sito/` (o lascia fare al deploy). Controlla che `data/` e `uploads/` siano scrivibili.
2. Apri `/admin/login.php`: crea la password (min. 10 caratteri) e **salva il codice di recupero**. In Admin → Sicurezza puoi attivare la verifica in due passaggi.
3. Da «Nuovo libro» carica titolo, trama, copertina e PDF, poi spunta «Pubblicato». Se il PDF non si carica, alza `upload_max_filesize` e `post_max_size` in PHP (sul secondario valgono anche per il passaggio al principale).
4. `php sito/importa.php` (in locale, sul sito che ha i file) importa i 5 libri già pronti.

## Se perdi la password
1. Dalla pagina di accesso: «Password dimenticata?» e il codice di recupero.
2. Senza codice: crea via FTP nella cartella `data/` un file `reset-password.txt` con dentro la nuova password (almeno 10 caratteri), poi apri la pagina di accesso. Per spegnere il 2FA: file `reset-2fa.txt` (anche vuoto).

## Test
```
php sito/tests/unit.php                       # funzioni, TOTP (vettori ufficiali), indirizzi dei file, schema per i due database
bash sito/tests/e2e.sh                        # admin e sito pubblico con curl (SQLite)
E2E_DB=mysql E2E_MYSQL_USER=… E2E_MYSQL_PASS=… bash sito/tests/e2e.sh     # lo stesso su MySQL/MariaDB
E2E_MYSQL_USER=… E2E_MYSQL_PASS=… bash sito/tests/duesiti.sh              # due siti con un solo database, API e scrittura diretta
bash sito/tests/browser.sh                    # lettore, trascinamento con mouse e dita, telefono, area lettore (Node + Playwright)
# e2e.sh avvia anche tests/smtp_sink.py: un server SMTP finto (Python) che salva le email, per provare registrazione e reset
CON_BROWSER=1 … bash sito/tests/duesiti.sh    # in più: il secondario apre PDF e copertine del principale nel browser
```
Su GitHub li esegue `.github/workflows/test-sito.yml` (PHP 8.3 e 8.0, MySQL 8 come servizio); il deploy parte solo se unit, end-to-end e due siti passano.

## Deploy automatico
Tutti i siti usano un solo modello, **`.github/workflows/modello-sito.yml`** (test, poi caricamento via FTP). Ogni sito ha un file corto che lo chiama, con una **SIGLA**:
- `sito-vlad-editore.yml` («Sito · Vlad Editore»): `PRINCIPALE` (vladinc.ru/libri, ha i file) e poi `SECONDARIO` (libri.vladinc.ru);
- `corso-bottega.yml` («Corso · Bottega Digitale»): `BOTTEGA`; altri corsi con `bash .github/nuovo-corso.sh SIGLA "Nome"`.

Partono a ogni push sul branch `claude/laughing-hamilton-4o6jud` che cambia `sito/`, o a mano da Actions → Run workflow.
Per ogni SIGLA il modello cerca (Settings → Secrets and variables → Actions): variabile `<SIGLA>_FTP_DIR` (cartella sull'hosting), variabile `<SIGLA>_FTP_PROTOCOL` (`ftps` o `ftp`), segreti `<SIGLA>_FTP_HOST`, `<SIGLA>_FTP_PORT`, `<SIGLA>_FTP_USER`, `<SIGLA>_FTP_PASS`. Se mancano usa quelli comuni: segreti `FTP_HOST`, `FTP_PORT`, `FTP_USER`, `FTP_PASS` e variabile `FTP_PROTOCOL`; per la casa editrice anche le vecchie variabili `FTP_DIR_PRINCIPALE` (default `./vladinc.ru/www/libri/`) e `FTP_DIR_SECONDARIO` (default `./libri.vladinc.ru/www/`).

## Trasloco su un altro hosting
Esempio: il sito principale va su un hosting nuovo. Il codice non cambia: cambiano solo le impostazioni su GitHub.
1. **Prima, sul sito vecchio**: Admin → Strumenti → 💾 backup; con un programma FTP (es. FileZilla) scarica la cartella `uploads/` e il file `data/config.php` (e `data/sito.sqlite` se il sito usa SQLite).
2. **Sul nuovo hosting** crea la cartella del sito (PHP 8 con pdo_sqlite o pdo_mysql, gd, curl).
3. **Su GitHub** crea i segreti `PRINCIPALE_FTP_HOST`, `PRINCIPALE_FTP_PORT`, `PRINCIPALE_FTP_USER`, `PRINCIPALE_FTP_PASS` e la variabile `PRINCIPALE_FTP_DIR` (es. `./nuovodominio.it/www/`). Poi Actions → «Sito · Vlad Editore» → Run workflow: il codice va sul nuovo hosting. Il secondario resta dov'è (o si sposta allo stesso modo con `SECONDARIO_…`).
4. **Carica via FTP** sul nuovo hosting `uploads/` e `data/` (config e database). Il database MySQL sul VPS non si sposta: basta che il nuovo hosting possa collegarsi (controlla in Admin → Database → Prova la connessione).
5. **Se cambia anche l'indirizzo** (dominio): sul nuovo sito Admin → Database → aggiorna «indirizzo dei file» e «indirizzo ufficiale»; poi Admin → Strumenti → 🚚 Trasloco: vecchio indirizzo → nuovo (cambia copertine, PDF, audio, video e logo in tutto il database). Sul sito secondario aggiorna l'indirizzo dei file in Admin → Database.
6. Punta il dominio al nuovo hosting. Quando tutto va, cancella i vecchi segreti `FTP_*` se non servono più a nessun sito.
Un sito di corso trasloca allo stesso modo, con la sua SIGLA (es. `BOTTEGA_FTP_…`).

Il deploy non tocca mai `data/config.php`, i database SQLite e la cartella `uploads/`.
`.htaccess` usa `ErrorDocument 404 /404.php`, che funziona se il sito sta nella radice del dominio o sottodominio (per vladinc.ru/libri Apache mostra la sua pagina 404 per gli indirizzi non-PHP).
