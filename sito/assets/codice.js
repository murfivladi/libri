// Vlad Editore Scuola · editor del codice per «Bottega Digitale» (esercizi di tipo «codice» e pagina laboratorio.php).
// VSCodice.editor(contenitore, { linguaggio: 'web'|'python', codice, ingresso, chiave, selettori }) → { valore, imposta, esegui, ultimo }
//  - web: HTML con <style> e <script> dentro; anteprima in un iframe isolato (sandbox, senza accesso al sito).
//  - python: Pyodide in un Web Worker (il sito non si blocca; dopo 8 secondi il programma viene fermato: ciclo infinito?).
//    input() legge dalle righe del riquadro «Dati da tastiera».
// Nessun server: tutto gira nel browser dello studente. Il codice scritto resta salvato sul dispositivo (localStorage, chiave).
(function () {
  'use strict';
  var PYODIDE = 'https://cdn.jsdelivr.net/pyodide/v314.0.8/full/';
  var LIMITE_MS = 8000;

  function el(tag, cls, testo) { var x = document.createElement(tag); if (cls) x.className = cls; if (testo !== undefined && testo !== null) x.textContent = testo; return x; }
  function leggi(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function scrivi(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }

  // ---------- Python in un worker ----------
  var worker = null, pronto = null, attesa = null;
  function nuovoWorker() {
    var src = [
      'import { loadPyodide } from "' + PYODIDE + 'pyodide.mjs";',
      'const py = loadPyodide({ indexURL: "' + PYODIDE + '" });',
      'self.postMessage({ caricato: true });',
      'py.then(() => self.postMessage({ pronto: true }), e => self.postMessage({ pronto: false, errore: String(e) }));',
      'self.onmessage = async (ev) => {',
      '  const p = await py; const out = []; const righe = String(ev.data.ingresso || "").split("\\n"); let i = 0;',
      '  p.setStdout({ batched: s => out.push(s) }); p.setStderr({ batched: s => out.push(s) });',
      '  p.setStdin({ stdin: () => { if (i < righe.length) { const r = righe[i++]; out.push(r); return r; } return null; } });',
      '  const ns = p.globals.get("dict")();',
      '  try { await p.runPythonAsync(ev.data.codice, { globals: ns }); self.postMessage({ uscita: out.join("\\n") }); }',
      '  catch (e) { self.postMessage({ uscita: out.join("\\n"), errore: String(e && e.message || e) }); }',
      '  finally { ns.destroy(); }',
      '};'
    ].join('\n');
    var url = URL.createObjectURL(new Blob([src], { type: 'text/javascript' }));
    worker = new Worker(url, { type: 'module' });
    pronto = new Promise(function (ok, ko) {
      worker.addEventListener('message', function primo(e) {
        if (e.data && 'pronto' in e.data) { worker.removeEventListener('message', primo); e.data.pronto ? ok() : ko(new Error(e.data.errore)); }
      });
      worker.addEventListener('error', function (e) { ko(new Error(e.message || 'Python non si carica')); });
    });
    worker.addEventListener('message', function (e) { if (attesa && e.data && 'uscita' in e.data) { var a = attesa; attesa = null; a(e.data); } });
  }
  function eseguiPython(codice, ingresso) {
    if (!worker) nuovoWorker();
    return pronto.then(function () {
      return new Promise(function (ok) {
        var t = setTimeout(function () {
          // il programma non finisce: fermiamo il worker e ne prepariamo uno nuovo
          attesa = null; worker.terminate(); worker = null;
          ok({ uscita: '', errore: 'TEMPO_SCADUTO' });
        }, LIMITE_MS);
        attesa = function (r) { clearTimeout(t); ok(r); };
        worker.postMessage({ codice: codice, ingresso: ingresso });
      });
    });
  }

  // Errore di Python → una riga chiara in italiano (+ la riga originale)
  function spiegaErrore(msg) {
    if (msg === 'TEMPO_SCADUTO') return 'Il programma non finisce mai (più di ' + LIMITE_MS / 1000 + ' secondi): forse c\'è un ciclo infinito? L\'ho fermato io.';
    var righe = String(msg).trim().split('\n'), ultima = righe[righe.length - 1], n = null;
    for (var i = righe.length - 1; i >= 0; i--) { var m = /File "<exec>", line (\d+)/.exec(righe[i]); if (m) { n = m[1]; break; } }
    var tipi = {
      SyntaxError: 'Errore di scrittura (sintassi): manca una parentesi, le virgolette o i due punti?',
      IndentationError: 'Errore di rientro: controlla gli spazi all\'inizio della riga.',
      NameError: 'Usi un nome che Python non conosce: hai scritto bene il nome della variabile o della funzione?',
      TypeError: 'Tipi diversi mescolati (per esempio testo + numero): usa str() o int().',
      ValueError: 'Valore non valido: per esempio int() su un testo che non è un numero.',
      ZeroDivisionError: 'Divisione per zero: non si può!',
      EOFError: 'Il programma chiede un input(), ma nel riquadro «Dati da tastiera» non ci sono più righe.',
      IndexError: 'Posizione che non esiste nella lista.',
    };
    var tipo = (/^(\w+Error)/.exec(ultima) || [])[1];
    return (n ? 'Riga ' + n + ': ' : '') + (tipi[tipo] || 'Errore.') + '\n' + ultima;
  }

  // ---------- anteprima web ----------
  // Nell'iframe aggiungiamo un piccolo script che manda indietro il testo della pagina, i selettori trovati e gli errori JS.
  function documentoWeb(codice, selettori, id) {
    var spia = '<script>(function(){var E=[];window.addEventListener("error",function(e){E.push((e.lineno?"Riga "+e.lineno+": ":"")+e.message)});' +
      'function manda(){var s={};' + JSON.stringify(selettori || []) + '.forEach(function(q){try{s[q]=!!document.querySelector(q)}catch(x){s[q]=false}});' +
      'parent.postMessage({vsCodice:' + JSON.stringify(id) + ',testo:document.body?document.body.innerText:"",selettori:s,errori:E},"*")}' +
      'window.addEventListener("load",function(){setTimeout(manda,60)});document.addEventListener("click",function(){setTimeout(manda,60)},true);' +
      'document.addEventListener("input",function(){setTimeout(manda,60)},true)})();<\/script>';
    return /<head[^>]*>/i.test(codice) ? codice.replace(/<head[^>]*>/i, function (m) { return m + spia; }) : spia + codice;
  }

  // ---------- editor ----------
  var contatore = 0;
  function editor(cont, opz) {
    var ling = opz.linguaggio === 'python' ? 'python' : 'web', id = 'vsc' + (++contatore) + Math.random().toString(36).slice(2, 6);
    var salvato = opz.chiave ? leggi(opz.chiave) : null;
    var box = el('div', 'vs-codice ling-' + ling);
    var barra = el('div', 'barra-codice');
    barra.appendChild(el('span', 'etichetta-ling', ling === 'python' ? 'Python' : 'HTML · CSS · JavaScript'));
    var bEsegui = el('button', 'bottone-es esegui', '▶ Esegui'); bEsegui.type = 'button';
    var bReset = el('button', 'bottone-es sec piccolo', '↺ Ricomincia'); bReset.type = 'button'; bReset.title = 'Torna al codice di partenza';
    barra.appendChild(bReset); barra.appendChild(bEsegui);
    var area = el('div', 'area-codice'), numeri = el('pre', 'numeri-righe'), ta = el('textarea', 'testo-codice');
    ta.spellcheck = false; ta.setAttribute('autocapitalize', 'off'); ta.setAttribute('autocomplete', 'off'); ta.setAttribute('aria-label', 'Il tuo codice');
    ta.value = salvato !== null ? salvato : (opz.codice || '');
    area.appendChild(numeri); area.appendChild(ta);
    box.appendChild(barra); box.appendChild(area);
    var ingresso = null;
    if (ling === 'python') {
      var det = el('details', 'ingresso-box'); det.appendChild(el('summary', '', 'Dati da tastiera per input() (uno per riga)'));
      ingresso = el('textarea', 'ingresso'); ingresso.rows = 2; ingresso.value = opz.ingresso || ''; det.appendChild(ingresso);
      if (opz.ingresso) det.open = true;
      box.appendChild(det);
    }
    var uscita, frame;
    if (ling === 'python') { uscita = el('pre', 'uscita-codice', 'Premi ▶ Esegui per vedere che cosa scrive il programma.'); box.appendChild(uscita); }
    else {
      frame = el('iframe', 'anteprima-web'); frame.setAttribute('sandbox', 'allow-scripts allow-modals'); frame.title = 'Anteprima della pagina';
      uscita = el('pre', 'uscita-codice errori-web'); uscita.hidden = true;
      box.appendChild(el('div', 'titolo-anteprima', 'Anteprima')); box.appendChild(frame); box.appendChild(uscita);
    }
    cont.appendChild(box);

    function righe() { var n = ta.value.split('\n').length, s = ''; for (var i = 1; i <= n; i++) s += i + '\n'; numeri.textContent = s; }
    ta.addEventListener('scroll', function () { numeri.scrollTop = ta.scrollTop; });
    ta.addEventListener('input', function () { righe(); if (opz.chiave) scrivi(opz.chiave, ta.value); });
    // Tab = 4 spazi (Python vuole i rientri); Invio mantiene il rientro e lo aumenta dopo i «:»; Ctrl+Invio esegue
    ta.addEventListener('keydown', function (e) {
      var a = ta.selectionStart, b = ta.selectionEnd, v = ta.value;
      if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') { e.preventDefault(); esegui(); return; }
      if (e.key === 'Tab' && !e.shiftKey) { e.preventDefault(); ta.setRangeText('    ', a, b, 'end'); ta.dispatchEvent(new Event('input')); return; }
      if (e.key === 'Tab' && e.shiftKey) {
        e.preventDefault(); var ini = v.lastIndexOf('\n', a - 1) + 1, tolti = (/^ {1,4}/.exec(v.slice(ini)) || [''])[0].length;
        if (tolti) { ta.setRangeText('', ini, ini + tolti, 'preserve'); ta.selectionStart = ta.selectionEnd = Math.max(ini, a - tolti); ta.dispatchEvent(new Event('input')); }
        return;
      }
      if (e.key === 'Enter' && a === b) {
        var inizio = v.lastIndexOf('\n', a - 1) + 1, riga = v.slice(inizio, a), rientro = (/^\s*/.exec(riga) || [''])[0];
        if (ling === 'python' && /:\s*$/.test(riga)) rientro += '    ';
        if (ling === 'web' && /\{\s*$/.test(riga)) rientro += '  ';
        e.preventDefault(); ta.setRangeText('\n' + rientro, a, b, 'end'); ta.dispatchEvent(new Event('input'));
      }
    });
    righe();

    var ultimo = null, inCorso = false;
    function esegui() {
      if (inCorso) return Promise.resolve(ultimo);
      var codice = ta.value;
      if (ling === 'python') {
        inCorso = true; bEsegui.disabled = true; uscita.className = 'uscita-codice in-corso';
        uscita.textContent = worker ? 'Il programma è in esecuzione…' : 'Preparo Python (la prima volta ci vuole qualche secondo)…';
        return eseguiPython(codice, ingresso ? ingresso.value : '').then(function (r) {
          ultimo = { codice: codice, uscita: r.uscita || '', errore: r.errore ? spiegaErrore(r.errore) : '' };
          uscita.className = 'uscita-codice' + (ultimo.errore ? ' con-errore' : '');
          uscita.textContent = '';
          if (ultimo.uscita) uscita.appendChild(document.createTextNode(ultimo.uscita + (ultimo.errore ? '\n' : '')));
          if (ultimo.errore) uscita.appendChild(el('span', 'errore-py', '⚠ ' + ultimo.errore));
          if (!ultimo.uscita && !ultimo.errore) uscita.appendChild(el('span', 'muto', '(il programma non ha scritto niente: manca un print?)'));
          return ultimo;
        }, function (err) {
          ultimo = null; uscita.className = 'uscita-codice con-errore';
          uscita.textContent = 'Non riesco a caricare Python: serve la connessione a internet. (' + err.message + ')';
          return null;
        }).then(function (r) { inCorso = false; bEsegui.disabled = false; cont.dispatchEvent(new CustomEvent('vs-eseguito', { bubbles: true, detail: r })); return r; });
      }
      return new Promise(function (ok) {
        function ricevi(e) {
          if (!e.data || e.data.vsCodice !== id || e.source !== frame.contentWindow) return;
          ultimo = { codice: ta.value, testo: e.data.testo || '', selettori: e.data.selettori || {}, errore: (e.data.errori || []).join('\n'), uscita: '' };
          uscita.hidden = !ultimo.errore; uscita.textContent = ultimo.errore ? '⚠ JavaScript: ' + ultimo.errore : '';
          if (ok) { ok(ultimo); ok = null; cont.dispatchEvent(new CustomEvent('vs-eseguito', { bubbles: true, detail: ultimo })); }
        }
        window.removeEventListener('message', frame._ricevi || function () {});
        frame._ricevi = ricevi; window.addEventListener('message', ricevi);
        frame.srcdoc = documentoWeb(codice, opz.selettori, id);
      });
    }
    bEsegui.addEventListener('click', function () { esegui(); });
    bReset.addEventListener('click', function () {
      if (ta.value !== (opz.codice || '') && !confirm('Tornare al codice di partenza? Le tue modifiche si perdono.')) return;
      ta.value = opz.codice || ''; ta.dispatchEvent(new Event('input')); ultimo = null;
    });
    if (ling === 'web') setTimeout(esegui, 0);       // l'anteprima si vede subito
    return {
      valore: function () { return ta.value; },
      imposta: function (v) { ta.value = v; ta.dispatchEvent(new Event('input')); },
      esegui: esegui,
      ultimo: function () { return ultimo; },
      textarea: ta,
    };
  }

  window.VSCodice = { editor: editor, spiegaErrore: spiegaErrore, PYODIDE: PYODIDE };
})();
