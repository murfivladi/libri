// Test nel browser degli esercizi «passi» e «codice» (Bottega Digitale) e del laboratorio.
// Uso: BASE=http://127.0.0.1:8097 node sito/tests/codice-browser.js   (SENZA_PYTHON=1 salta le prove che scaricano Pyodide)
const { chromium } = require('playwright');
const B = process.env.BASE;
let ok = 0, ko = 0;
const chk = (nome, v) => { if (v) ok++; else { ko++; console.log('FAIL: ' + nome); } };

(async () => {
  const browser = await chromium.launch({ executablePath: process.env.CHROMIUM || undefined });
  const p = await browser.newPage();
  const errori = [];
  p.on('pageerror', e => errori.push(e.message));
  p.on('dialog', d => d.accept());

  // ---- passi: le frecce riordinano, «Mostra le soluzioni» mette l'ordine giusto
  await p.goto(`${B}/apri.php?c=BD-103`);
  chk('passi: tre sequenze', await p.locator('.lista-passi').count() === 3);
  chk('passi: cinque passi nella prima', await p.locator('.lista-passi').first().locator('.passo-es').count() === 5);
  const primo = await p.locator('.lista-passi').first().locator('.passo-es').nth(1).getAttribute('data-testo');
  await p.locator('.lista-passi').first().locator('.passo-es').nth(1).locator('.sposta').first().click();
  chk('passi: ↑ sposta su', await p.locator('.lista-passi').first().locator('.passo-es').first().getAttribute('data-testo') === primo);
  await p.click('button:has-text("Controlla")');
  chk('passi: esito con punteggio', /su 3/.test(await p.locator('.esito').textContent()));
  if (await p.locator('button:has-text("Mostra le soluzioni")').isVisible()) {
    await p.click('button:has-text("Mostra le soluzioni")');
    const ordine = await p.locator('.lista-passi').first().locator('.passo-es').evaluateAll(l => l.map(x => x.dataset.testo));
    chk('passi: soluzione in ordine', ordine[0] === 'prendi lo spazzolino e il dentifricio' && ordine[4] === 'lava lo spazzolino e rimettilo a posto');
  }

  // ---- laboratorio web: anteprima dal vivo nell'iframe isolato
  await p.goto(`${B}/laboratorio.php?l=web`);
  const fr = p.frameLocator('.lab-pannello[data-l="web"] iframe.anteprima-web');
  await fr.locator('h1').waitFor({ timeout: 10000 });
  chk('laboratorio web: anteprima', (await fr.locator('h1').textContent()).includes('Festa'));
  await p.click('.lab-pannello[data-l="web"] [data-esempio="Pulsante"]');
  await fr.locator('#bottone').click();
  chk('laboratorio web: JavaScript nell\'anteprima', (await fr.locator('#titolo').textContent()).includes('1 volte'));
  chk('laboratorio web: iframe senza accesso al sito', await p.locator('iframe.anteprima-web').first().getAttribute('sandbox') === 'allow-scripts allow-modals');

  // ---- Python (Pyodide dal CDN)
  if (!process.env.SENZA_PYTHON) {
    await p.goto(`${B}/apri.php?c=BD-108`);
    await p.evaluate(() => localStorage.clear());
    await p.reload();
    await p.click('button:has-text("▶ Esegui")');
    await p.waitForFunction(() => /Buona colazione/.test(document.querySelector('.uscita-codice').textContent), null, { timeout: 90000 });
    await p.click('button:has-text("Controlla")');
    chk('python: 1 su 2 senza la riga nuova', /1 su 2/.test(await p.locator('.esito').textContent()));
    await p.click('button:has-text("Riprova")');
    const ta = p.locator('.testo-codice');
    await ta.click(); await p.keyboard.press('Control+End'); await p.keyboard.type('print("Torno al lavoro")');
    await p.click('button:has-text("▶ Esegui")');
    await p.waitForFunction(() => /Torno al lavoro/.test(document.querySelector('.uscita-codice').textContent), null, { timeout: 30000 });
    await p.click('button:has-text("Controlla")');
    chk('python: 2 su 2 con la riga nuova', /2 su 2/.test(await p.locator('.esito').textContent()));
    await p.reload();
    chk('python: il codice resta salvato', (await p.locator('.testo-codice').inputValue()).includes('Torno al lavoro'));

    // errori spiegati, input() e ciclo infinito fermato
    await p.goto(`${B}/laboratorio.php`);
    await p.locator('.lab-pannello[data-l="python"] .testo-codice').fill('print("ciao"\n');
    await p.click('.lab-pannello[data-l="python"] button:has-text("▶ Esegui")');
    await p.waitForSelector('.lab-pannello[data-l="python"] .errore-py', { timeout: 90000 });
    chk('python: errore di sintassi spiegato', /sintassi|parentesi/.test(await p.locator('.lab-pannello[data-l="python"] .errore-py').textContent()));
    await p.locator('.lab-pannello[data-l="python"] .testo-codice').fill('nome = input("Nome? ")\nprint("Ciao", nome)\n');
    await p.locator('.lab-pannello[data-l="python"] .ingresso-box summary').click();
    await p.locator('.lab-pannello[data-l="python"] .ingresso').fill('Turi');
    await p.click('.lab-pannello[data-l="python"] button:has-text("▶ Esegui")');
    await p.waitForFunction(() => /Ciao Turi/.test(document.querySelector('.lab-pannello[data-l="python"] .uscita-codice').textContent), null, { timeout: 30000 });
    chk('python: input() dal riquadro', true);
    await p.locator('.lab-pannello[data-l="python"] .testo-codice').fill('while True:\n    pass\n');
    await p.click('.lab-pannello[data-l="python"] button:has-text("▶ Esegui")');
    await p.waitForFunction(() => /ciclo infinito/.test(document.querySelector('.lab-pannello[data-l="python"] .uscita-codice').textContent), null, { timeout: 30000 });
    await p.locator('.lab-pannello[data-l="python"] .testo-codice').fill('print(2 + 3)\n');
    await p.click('.lab-pannello[data-l="python"] button:has-text("▶ Esegui")');
    await p.waitForFunction(() => /^5/.test(document.querySelector('.lab-pannello[data-l="python"] .uscita-codice').textContent.trim()), null, { timeout: 90000 });
    chk('python: dopo il ciclo infinito riparte', true);
  }

  chk('nessun errore JavaScript nella pagina', errori.length === 0);
  if (errori.length) console.log(errori.slice(0, 5).join('\n'));
  await browser.close();
  console.log(`codice-browser: OK=${ok} KO=${ko}`);
  process.exit(ko ? 1 : 0);
})().catch(e => { console.log('FAIL: ' + e.message); process.exit(1); });
