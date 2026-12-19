#!/usr/bin/env python3
"""Versioni interattive degli esercizi del capitolo 2 di «Bottega Digitale» (stessi codici del PDF) → esercizi.json.
Si caricano sul sito da Admin → Esercizi → Importa (scegliendo il libro «Bottega Digitale»)."""
import json, os

E = []
def es(codice, pagina, titolo, consegna, tipo, dati, livello=1, extra=0):
    E.append({'codice': codice, 'pagina': pagina, 'titolo': titolo, 'consegna': consegna, 'tipo': tipo, 'dati': dati, 'livello': livello, 'extra': extra})
def S(t, opz, g, sp=''): return {'testo': t, 'opzioni': opz, 'giusta': opz.index(g), 'spiegazione': sp}
def VF(t, v, sp=''): return {'testo': t, 'vero': v, 'spiegazione': sp}

es('BD-201', 21, 'Vero o falso su sequenze e cicli', 'Decidi se ogni frase è vera o falsa.', 'vf', {'domande': [
    VF("In una sequenza i passi si eseguono uno dopo l'altro.", True),
    VF('Un ciclo serve a scegliere tra due strade.', False, 'Il ciclo RIPETE. Per scegliere serve la condizione.'),
    VF("Il corpo del ciclo è l'insieme delle istruzioni che si ripetono.", True),
    VF("Un'istruzione scritta dopo il ciclo si ripete anche lei.", False, 'Quello che sta fuori dal ciclo si fa una volta sola.'),
    VF('In inglese il ciclo si chiama «loop».', True)]})

es('BD-202', 21, 'Conta le ripetizioni', 'RIPETI 4 VOLTE [ batti le mani, batti le mani, salta ], poi di\' «Fatto!». Rispondi.', 'scelta', {'domande': [
    S('Quante volte batti le mani?', ['2', '4', '8', '12'], '8', '2 volte a ogni giro × 4 giri = 8.'),
    S('Quante volte salti?', ['1', '4', '8'], '4', 'Una volta a ogni giro.'),
    S('Quante volte dici «Fatto!»?', ['1', '4', '5'], '1', '«Fatto!» sta fuori dal ciclo: si dice una volta sola.')]})

es('BD-203', 21, 'Accorcia con un ciclo', 'Quale ciclo fa le stesse cose della sequenza AVANTI, AVANTI, DESTRA ripetuta 4 volte?', 'scelta', {'domande': [
    S('AVANTI, AVANTI, DESTRA, AVANTI, AVANTI, DESTRA, AVANTI, AVANTI, DESTRA, AVANTI, AVANTI, DESTRA',
      ['RIPETI 4 VOLTE [ AVANTI, DESTRA ]', 'RIPETI 4 VOLTE [ AVANTI, AVANTI, DESTRA ]', 'RIPETI 2 VOLTE [ AVANTI, AVANTI, DESTRA ]'],
      'RIPETI 4 VOLTE [ AVANTI, AVANTI, DESTRA ]', 'Lo schema che si ripete è AVANTI, AVANTI, DESTRA, e si ripete 4 volte.')]}, livello=2)

es('BD-204', 21, 'Dove arriva Granitino?', 'Granitino parte in basso a sinistra e guarda a destra. Esegue: RIPETI 2 VOLTE [ AVANTI, AVANTI, SINISTRA, AVANTI ].', 'scelta', {'domande': [
    S('In quale casella arriva? (guarda la griglia a pagina 21)', ['A', 'B', 'C'], 'B',
      'Primo giro: due a destra, gira verso l\'alto, uno su. Secondo giro: guarda in alto, quindi sale di due, gira a sinistra e fa un passo: casella B.')]}, livello=3)

es('BD-205', 24, 'Sequenza, ciclo o condizione?', 'Trascina ogni frase nel gruppo giusto.', 'gruppi', {'gruppi': [
    {'nome': 'Sequenza', 'elementi': ['Apri il quaderno, scrivi la data, scrivi il titolo.', 'Accendi il computer, poi apri il browser.']},
    {'nome': 'Ciclo', 'elementi': ['Fai 10 piegamenti.', 'Mescola finché lo zucchero si scioglie.']},
    {'nome': 'Condizione', 'elementi': ["Se piove, prendi l'ombrello.", 'Se il semaforo è rosso fermati, altrimenti attraversa.']}]})

G = ['granita al limone', 'granita alla mandorla', 'niente']
es('BD-206', 24, 'Segui la condizione', 'SE il gusto è limone ALLORA granita al limone, ALTRIMENTI granita alla mandorla. Che cosa riceve ogni cliente?', 'scelta', {'domande': [
    S('Sara chiede «limone».', G, 'granita al limone'),
    S('Marco chiede «mandorla».', G, 'granita alla mandorla'),
    S('Giulia chiede «gelsi».', G, 'granita alla mandorla', 'ALTRIMENTI prende TUTTO quello che non è limone: Giulia riceve la mandorla. Un bug! Serve un altro SE.')]}, livello=2)

es('BD-207', 24, 'Fino al muro', 'Granitino parte dalla freccia e guarda a destra. Esegue: RIPETI FINO A QUANDO c\'è un muro davanti [ AVANTI ].', 'scelta', {'domande': [
    S('Quanti passi AVANTI fa? (guarda la griglia a pagina 24)', ['3', '4', '5'], '3', 'Dopo 3 passi il muro è proprio davanti: il ciclo si ferma.')]}, livello=2)

es('BD-208', 24, 'Attraversare sulle strisce', "Metti i passi nell'ordine giusto con le frecce ↑ ↓.", 'passi', {'sequenze': [
    {'titolo': 'Algoritmo «Attraversare sulle strisce»', 'passi': ['arriva sul marciapiede davanti alle strisce',
        'aspetta fino a quando il semaforo dei pedoni è verde', 'controlla che le auto siano ferme', 'attraversa sulle strisce',
        "sei dall'altra parte: continua a camminare"], 'spiegazione': 'Prima aspetti il verde, poi controlli le auto, e solo allora attraversi.'}]}, livello=2)

DIECI = '\n'.join('Ecco la granita numero %d' % i for i in range(1, 11)) + '\nFinito!'
es('BD-209', 26, 'Dieci granite', 'Premi ▶ Esegui. Poi cambia UN SOLO numero perché Granitino serva 10 granite (numero 1 … numero 10). Esegui di nuovo e premi Controlla.', 'codice', {
    'linguaggio': 'python',
    'iniziale': '# Granitino serve 3 granite\nfor numero in range(1, 4):\n    print("Ecco la granita numero", numero)\nprint("Finito!")\n',
    'soluzione': '# Granitino serve 10 granite\nfor numero in range(1, 11):\n    print("Ecco la granita numero", numero)\nprint("Finito!")\n',
    'controlli': [
        {'tipo': 'contiene_codice', 'valore': 'for', 'messaggio': 'Usi ancora il ciclo for.', 'aiuto': 'Non scrivere dieci print: cambia il numero dentro range().'},
        {'tipo': 'uscita_uguale', 'valore': DIECI, 'messaggio': 'Granitino serve le granite da 1 a 10, poi dice «Finito!».',
         'aiuto': 'range(1, 4) conta 1, 2, 3: si ferma PRIMA del secondo numero. Per arrivare a 10 che numero ti serve?'},
    ]})

es('BD-210', 26, 'La granita ai gelsi', 'Nei «Dati da tastiera» c\'è già «gelsi». Premi ▶ Esegui: Giulia riceve la mandorla! Aggiungi prima di else:\nelif gusto == "gelsi":\n    print("Ecco la granita ai gelsi!")\nEsegui di nuovo e premi Controlla.', 'codice', {
    'linguaggio': 'python', 'ingresso': 'gelsi',
    'iniziale': 'gusto = input("Che gusto vuoi? ")\nif gusto == "limone":\n    print("Ecco la granita al limone!")\nelse:\n    print("Ecco la granita alla mandorla!")\n',
    'soluzione': 'gusto = input("Che gusto vuoi? ")\nif gusto == "limone":\n    print("Ecco la granita al limone!")\nelif gusto == "gelsi":\n    print("Ecco la granita ai gelsi!")\nelse:\n    print("Ecco la granita alla mandorla!")\n',
    'controlli': [
        {'tipo': 'uscita_contiene', 'valore': 'Ecco la granita ai gelsi!', 'messaggio': 'Chi chiede «gelsi» riceve la granita ai gelsi.',
         'aiuto': 'Controlla che nei «Dati da tastiera» ci sia gelsi, e che print sia spostato a destra di 4 spazi sotto elif.'},
        {'tipo': 'contiene_codice', 'valore': '"limone"', 'messaggio': 'Il limone c\'è ancora.', 'aiuto': 'Non cancellare il caso del limone: aggiungi il tuo.'},
        {'tipo': 'contiene_codice', 'valore': 'else', 'messaggio': 'La mandorla (else) c\'è ancora.', 'aiuto': 'Lascia else alla fine: serve per tutti gli altri gusti.'},
    ]}, livello=3)

es('BD-211', 27, 'Verifica: scegli la risposta giusta', 'Scegli la risposta giusta.', 'scelta', {'domande': [
    S('Un ciclo serve a…', ['ripetere delle istruzioni', 'scegliere tra due strade', "finire l'algoritmo"], 'ripetere delle istruzioni'),
    S('Una condizione è…', ['una domanda con risposta sì o no', 'un comando del robot', 'un errore'], 'una domanda con risposta sì o no'),
    S('Nel diagramma di flusso la condizione si disegna con…', ['il rettangolo', 'il rombo', "l'ovale"], 'il rombo'),
    S('«RIPETI 5 VOLTE [ AVANTI ]» fa fare…', ['5 passi avanti', '1 passo avanti', '6 passi avanti'], '5 passi avanti'),
    S("«SE piove ALLORA prendi l'ombrello». Se non piove…", ["prendi l'ombrello lo stesso", "non prendi l'ombrello", 'ti fermi per sempre'], "non prendi l'ombrello"),
    S('Un ciclo che non finisce mai si chiama…', ['ciclo infinito', 'ciclo perfetto', 'condizione'], 'ciclo infinito')]})

# Solo online (non nel PDF): palestra libera.
es('BD-212', 26, 'Palestra: disegna con i cicli', 'Esegui il programma: disegna una scala di stelle. Prova a cambiare i numeri o il carattere "*" e inventa il tuo disegno.', 'codice', {
    'linguaggio': 'python', 'iniziale': '# Una scala di stelle\nfor riga in range(1, 6):\n    print("*" * riga)\n', 'controlli': []}, livello=3, extra=1)

QUI = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(QUI, 'esercizi.json'), 'w', encoding='utf-8') as f:
    json.dump({'versione': 1, 'esercizi': E}, f, ensure_ascii=False, indent=1)
print(len(E), 'esercizi →', os.path.join(QUI, 'esercizi.json'))
