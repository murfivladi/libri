import json
def ex(c,p,t,cons,tipo,dati,liv=1): return dict(codice=f"CFC-1-{c:02d}",pagina=p,titolo=t,consegna=cons,tipo=tipo,dati=dati,livello=liv,extra=0)
N={"nome":"nome","colore":"#1565c0"}; V={"nome":"verbo","colore":"#c62828"}
def segni(frase,mappa):
    w=frase.split(); return {str(i):mappa[x.strip('.,!')] for i,x in enumerate(w) if x.strip('.,!') in mappa}
def tocca(frasi,cats):
    return {"categorie":cats,"frasi":[{"testo":f,"segni":segni(f,m),"spiegazione":s} for f,m,s in frasi]}
E1=[("Mia canta una canzone nella palestra della scuola.",{"Mia":"nome","canzone":"nome","palestra":"nome","scuola":"nome"},"«Mia» è un nome proprio di persona."),
("Virgola dorme sui vocabolari della biblioteca.",{"Virgola":"nome","vocabolari":"nome","biblioteca":"nome"},""),
("A Taormina il teatro antico guarda il mare e il vulcano.",{"Taormina":"nome","teatro":"nome","mare":"nome","vulcano":"nome"},"«antico» dice com'è il teatro: è un aggettivo.")]
es=[
ex(1,9,"Cerchia i nomi","Scegli «nome» e tocca tutti i nomi.","tocca",tocca(E1,[N])),
ex(2,9,"Trova l'intruso","In ogni gruppo una parola fa un lavoro diverso: quale?","scelta",{"domande":[
 {"testo":"banco · zaino · corre · lavagna","opzioni":["banco","zaino","corre","lavagna"],"giusta":2,"spiegazione":"«corre» è un verbo, le altre sono nomi."},
 {"testo":"rosso · allegro · Etna · piccolo","opzioni":["rosso","allegro","Etna","piccolo"],"giusta":2,"spiegazione":"«Etna» è un nome proprio, le altre sono aggettivi."},
 {"testo":"il · una · gli · sopra","opzioni":["il","una","gli","sopra"],"giusta":3,"spiegazione":"«sopra» è una preposizione (o un avverbio), le altre sono articoli."},
 {"testo":"ieri · bene · sempre · io","opzioni":["ieri","bene","sempre","io"],"giusta":3,"spiegazione":"«io» è un pronome, le altre sono avverbi."}]}),
ex(3,11,"Colapesce: nomi e verbi","Tocca i nomi in blu e i verbi in rosso.","tocca",tocca([
 ("Conosceva ogni grotta e ogni corrente, e tornava a riva con conchiglie, coralli e storie incredibili.",{"Conosceva":"verbo","grotta":"nome","corrente":"nome","tornava":"verbo","riva":"nome","conchiglie":"nome","coralli":"nome","storie":"nome"},"«incredibili» dice come sono le storie: è un aggettivo."),
 ("Un giorno il re volle metterlo alla prova.",{"giorno":"nome","re":"nome","volle":"verbo","metterlo":"verbo","prova":"nome"},"«metterlo» = mettere + lo: un verbo con un pronome attaccato. Il verbo è «mettere».")],[N,V]),2),
ex(4,13,"Variabile o invariabile?","Trascina ogni parola nel gruppo giusto.","gruppi",{"gruppi":[
 {"nome":"variabile","elementi":["ragazzo","allegro","noi","canta","la"]},
 {"nome":"invariabile","elementi":["sotto","perché","uffa!","sempre","e"]}]}),
ex(5,14,"Chi ha mangiato la merenda?","Scegli la parte del discorso giusta per ogni indizio.","scelta",{"domande":[
 {"testo":"Il colpevole ha quattro zampe: «zampe» è un…","opzioni":["nome","verbo","aggettivo"],"giusta":0},
 {"testo":"Porta gli occhiali rotondi: «rotondi» è un…","opzioni":["avverbio","aggettivo","nome"],"giusta":1},
 {"testo":"Abbaia forte: «forte» qui è un…","opzioni":["aggettivo","avverbio","verbo"],"giusta":1,"spiegazione":"Dice come abbaia: accompagna il verbo, quindi è un avverbio."},
 {"testo":"Allora il colpevole è…","opzioni":["Virgola","Salvatore","Luce"],"giusta":2,"spiegazione":"Quattro zampe, occhiali, abbaia: è Luce!"}]},2),
ex(6,16,"Comune o proprio?","Trascina ogni nome nel gruppo giusto.","gruppi",{"gruppi":[
 {"nome":"comune","elementi":["vulcano","compagno","città","gatto"]},
 {"nome":"proprio","elementi":["Riccardo","Messina","Virgola","Etna"]}]}),
ex(7,16,"Aggettivi e nomi","Vero o falso?","vf",{"domande":[
 {"testo":"In «un sorriso allegro» l'aggettivo è «allegro».","vero":True},
 {"testo":"In «due occhi curiosi» l'aggettivo «curiosi» si riferisce a «due».","vero":False,"spiegazione":"Si riferisce a «occhi»: per questo è maschile plurale."},
 {"testo":"«vecchia» e «rosso» sono aggettivi qualificativi.","vero":True},
 {"testo":"In «Questo arancino» la parola «questo» è un pronome.","vero":False,"spiegazione":"Accompagna il nome: è un aggettivo dimostrativo."}]}),
ex(8,17,"Cerchia i verbi","Tocca i verbi: attenzione a quelli fatti di due parole, toccali tutte e due!","tocca",tocca([
 ("Luce ha mangiato la merenda e poi è scappata.",{"ha":"verbo","mangiato":"verbo","è":"verbo","scappata":"verbo"},"«ha mangiato» e «è scappata» sono verbi di due parole."),
 ("La prof spiega e noi scriviamo sul quaderno.",{"spiega":"verbo","scriviamo":"verbo"},"")],[V]),2),
ex(9,19,"P, C o A?","Che cosa è la parola evidenziata?","scelta",{"domande":[
 {"testo":"Reyana va A danza il martedì.","opzioni":["preposizione","congiunzione","avverbio"],"giusta":0},
 {"testo":"Simone fa domande PERCHÉ è curioso.","opzioni":["preposizione","congiunzione","avverbio"],"giusta":1},
 {"testo":"Alice alza SEMPRE la mano per prima.","opzioni":["preposizione","congiunzione","avverbio"],"giusta":2},
 {"testo":"Il quaderno DI Manuela è ordinatissimo.","opzioni":["preposizione","congiunzione","avverbio"],"giusta":0},
 {"testo":"Aurora disegna E Matilde colora.","opzioni":["preposizione","congiunzione","avverbio"],"giusta":1}]}),
ex(10,19,"Analisi grammaticale","Trascina ogni parola sotto la sua parte del discorso.","gruppi",{"gruppi":[
 {"nome":"interiezione","elementi":["Oh"]},{"nome":"articolo","elementi":["il"]},{"nome":"aggettivo","elementi":["mio"]},
 {"nome":"nome","elementi":["gatto","divano"]},{"nome":"verbo","elementi":["dorme"]},{"nome":"avverbio","elementi":["tranquillamente"]},
 {"nome":"preposizione","elementi":["sul"]}]},3),
ex(11,21,"Il mistero della biblioteca","Rispondi e scopri chi ha scritto il messaggio.","scelta",{"domande":[
 {"testo":"«Ho dormito qui tutta la notte. Sono rosso, ho la coda a virgola e conosco tutti gli errori.» Quanti verbi ci sono?","opzioni":["3","4","5"],"giusta":1,"spiegazione":"ho dormito (un solo verbo!) · sono · ho · conosco."},
 {"testo":"«qui» è un…","opzioni":["avverbio di luogo","pronome","nome"],"giusta":0},
 {"testo":"«rosso» è un…","opzioni":["aggettivo qualificativo","nome","avverbio"],"giusta":0},
 {"testo":"Chi ha scritto il messaggio?","opzioni":["Vlad","Virgola","Luce"],"giusta":1}]},2),
]
json.dump({"versione":1,"esercizi":es},open("capitolo-01/esercizi.json","w"),ensure_ascii=False,indent=1)
print(len(es))
