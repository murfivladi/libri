#!/usr/bin/env python3
"""Versioni interattive degli esercizi del capitolo 1 di «Bottega Digitale» (stessi codici del PDF) → esercizi.json.
Si caricano sul sito da Admin → Esercizi → Importa (scegliendo il libro «Bottega Digitale»).
Codici: BD-1xx = capitolo 1 (BD-101, BD-102…), BD-12xx = capitolo 12."""
import json, os

E = []
def es(codice, pagina, titolo, consegna, tipo, dati, livello=1, extra=0):
    E.append({'codice': codice, 'pagina': pagina, 'titolo': titolo, 'consegna': consegna, 'tipo': tipo, 'dati': dati, 'livello': livello, 'extra': extra})
def S(t, opz, g, sp=''): return {'testo': t, 'opzioni': opz, 'giusta': opz.index(g), 'spiegazione': sp}
def VF(t, v, sp=''): return {'testo': t, 'vero': v, 'spiegazione': sp}

es('BD-101', 10, 'Vero o falso sugli algoritmi', 'Decidi se ogni frase è vera o falsa.', 'vf', {'domande': [
    VF('Un algoritmo può avere istruzioni infinite.', False, 'Un algoritmo è FINITO: prima o poi arriva alla fine.'),
    VF('Una ricetta di cucina è un algoritmo.', True, 'Passi precisi, in ordine, per arrivare a un risultato.'),
    VF('Il computer capisce da solo che cosa volevi dire.', False, 'Il computer fa SOLO quello che gli dici: non indovina.'),
    VF("L'esecutore può essere anche una persona.", True, 'Esecutore = chi segue le istruzioni: persona, robot o computer.'),
    VF("In un algoritmo l'ordine dei passi non conta.", False, 'Conta eccome: un buon algoritmo è ORDINATO.'),
    VF('Un bug è un errore in un algoritmo o in un programma.', True)]})

es('BD-102', 10, 'È un algoritmo?', 'Trascina ogni elemento nel gruppo giusto.', 'gruppi', {'gruppi': [
    {'nome': 'È un algoritmo', 'elementi': ['le istruzioni per montare un armadio', 'i passi per fare la divisione in colonna',
                                           'la ricetta della pasta alla Norma', 'le regole per allacciare le scarpe']},
    {'nome': 'Non è un algoritmo', 'elementi': ['una poesia sul mare', 'la foto di una granita']}]})

es('BD-103', 10, 'Metti in ordine i passi', "Metti i passi di ogni algoritmo nell'ordine giusto con le frecce ↑ ↓.", 'passi', {'sequenze': [
    {'titolo': 'Algoritmo «Lavarsi i denti»', 'passi': ['prendi lo spazzolino e il dentifricio', 'metti il dentifricio sullo spazzolino',
        'spazzola i denti per due minuti', "sciacqua la bocca con l'acqua", 'lava lo spazzolino e rimettilo a posto'], 'spiegazione': ''},
    {'titolo': 'Algoritmo «Granita con la brioche»', 'passi': ['prendi un bicchiere dalla pila', 'metti il bicchiere sotto la macchina della granita',
        'premi il pulsante per 3 secondi', 'prendi una brioche dalla vetrina', 'metti la brioche sul piattino', 'dai il bicchiere e il piattino al cliente'], 'spiegazione': ''},
    {'titolo': 'Algoritmo «Telefonare alla nonna»', 'passi': ['prendi il telefono', 'cerca il numero della nonna', 'premi il pulsante verde',
        'parla con la nonna', 'saluta e chiudi'], 'spiegazione': 'Prima si chiama, poi si parla!'}]}, livello=2)

Q = ['precisa', 'finita', 'ordinata', 'eseguibile']
es('BD-104', 10, 'Quale qualità manca?', 'Scegli la qualità che manca a ogni istruzione.', 'scelta', {'domande': [
    S('«Aggiungi zucchero quanto basta.»', Q, 'precisa', '«Quanto basta» non è preciso: quanti cucchiaini?'),
    S('«Ripeti: salta sul posto.» (senza dire quando fermarsi)', Q, 'finita', 'Non finisce mai: manca la fine.'),
    S('«Robot, prepara il caffè leggendo nel pensiero del cliente.»', Q, 'eseguibile', 'Nessun robot sa leggere nel pensiero.'),
    S('«Chiudi la porta. Esci dalla stanza.»', Q, 'ordinata', 'Prima esci, poi chiudi la porta!')]}, livello=2)

es('BD-105', 13, 'Dove arriva Granitino?', 'Granitino parte dalla freccia (in basso a sinistra) e guarda a destra. Segui i comandi: AVANTI, AVANTI, AVANTI, SINISTRA, AVANTI, AVANTI, AVANTI.', 'scelta', {'domande': [
    S('In quale casella arriva? (guarda la griglia a pagina 13)', ['A', 'B', 'C'], 'C', 'Tre caselle a destra, poi gira verso l\'alto e sale di tre: casella C.')]})

F = ['inizio o fine', "un'azione da fare", 'una domanda (sì / no)', 'dati che entrano o escono']
es('BD-106', 13, 'Le forme del diagramma di flusso', 'Che cosa vuol dire ogni forma?', 'scelta', {'domande': [
    S('ovale', F, 'inizio o fine'), S('rettangolo', F, "un'azione da fare"),
    S('rombo', F, 'una domanda (sì / no)', 'Il rombo lo usi nel capitolo 2.'), S('parallelogramma', F, 'dati che entrano o escono')]})

es('BD-107', 13, 'Il comando nuovo', 'Quale algoritmo riporta Granitino nella casella di partenza, guardando ancora a destra?', 'scelta', {'domande': [
    S('Scegli l\'algoritmo giusto.', ['AVANTI, AVANTI, DESTRA, DESTRA, AVANTI, AVANTI', 'AVANTI, AVANTI, INDIETRO, INDIETRO', 'AVANTI, DESTRA, AVANTI, DESTRA'],
      'AVANTI, AVANTI, INDIETRO, INDIETRO', 'Con DESTRA, DESTRA torna al posto giusto ma guarda a sinistra!')]}, livello=2)

es('BD-108', 14, 'Il programma di Amira', 'Premi ▶ Esegui. Poi aggiungi alla fine una riga che fa dire a Granitino "Torno al lavoro" e premi di nuovo ▶ Esegui. Quando funziona, premi Controlla.', 'codice', {
    'linguaggio': 'python',
    'iniziale': '# Algoritmo di Granitino\nprint("Prendo un bicchiere")\nprint("Riempio il bicchiere di granita")\nprint("Metto la brioche sul piattino")\nprint("Buona colazione!")\n',
    'soluzione': '# Algoritmo di Granitino\nprint("Prendo un bicchiere")\nprint("Riempio il bicchiere di granita")\nprint("Metto la brioche sul piattino")\nprint("Buona colazione!")\nprint("Torno al lavoro")\n',
    'controlli': [
        {'tipo': 'uscita_contiene', 'valore': 'Buona colazione!', 'messaggio': 'Granitino serve ancora la colazione (le righe di Amira ci sono ancora).', 'aiuto': 'Non cancellare le righe di Amira: aggiungi la tua alla fine.'},
        {'tipo': 'uscita_contiene', 'valore': 'Torno al lavoro', 'messaggio': 'Alla fine Granitino dice «Torno al lavoro».', 'aiuto': 'Scrivi print("Torno al lavoro") in una riga nuova, con le virgolette e le parentesi.'},
    ]}, livello=2)

es('BD-109', 15, 'Verifica: scegli la risposta giusta', 'Scegli la risposta giusta.', 'scelta', {'domande': [
    S('Un algoritmo è…', ['un tipo di computer', 'una sequenza di istruzioni per risolvere un problema', 'un gioco'], 'una sequenza di istruzioni per risolvere un problema'),
    S('Chi esegue un algoritmo si chiama…', ['esecutore', 'programmatore', 'input'], 'esecutore'),
    S("Nel diagramma di flusso l'azione si disegna con…", ["l'ovale", 'il rombo', 'il rettangolo'], 'il rettangolo'),
    S('I dati che entrano in un algoritmo sono…', ["l'output", "l'input", 'il bug'], "l'input"),
    S("«Metti un po' di sale» non va bene perché l'istruzione non è…", ['precisa', 'finita', 'eseguibile'], 'precisa'),
    S('Un programma è…', ['un disegno', 'un algoritmo scritto in un linguaggio per computer', 'un errore'], 'un algoritmo scritto in un linguaggio per computer')]})

# Solo online (non nel PDF): palestre di codice per chi vuole provare di più.
es('BD-110', 14, 'Palestra: inventa il tuo algoritmo', 'Scrivi in Python il tuo algoritmo per Granitino: una riga print() per ogni passo. Premi ▶ Esegui per vederlo.', 'codice', {
    'linguaggio': 'python', 'iniziale': '# Il mio algoritmo per Granitino\nprint("Passo 1: ...")\n', 'controlli': []}, livello=3, extra=1)

QUI = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(QUI, 'esercizi.json'), 'w', encoding='utf-8') as f:
    json.dump({'versione': 1, 'esercizi': E}, f, ensure_ascii=False, indent=1)
print(len(E), 'esercizi →', os.path.join(QUI, 'esercizi.json'))
