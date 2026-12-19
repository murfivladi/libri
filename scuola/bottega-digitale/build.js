#!/usr/bin/env node
// Crea i PDF di un capitolo di «Bottega Digitale» con Chromium (Playwright), in DUE versioni dallo stesso HTML:
//   build/bottega-digitale-<capitolo>.pdf        a colori (sito, lettore online)
//   build/bottega-digitale-<capitolo>-bn.pdf     bianco e nero economica (stampa a casa o a scuola)
// Uso:  NODE_PATH=$(npm root -g) node scuola/bottega-digitale/build.js capitolo-01/capitolo.html [cartella-anteprime]
// Controlla anche l'impaginazione (testo che esce dalla pagina, immagini o QR mancanti) ed elenca le pose ancora da fare.
const path = require('path'), fs = require('fs');
const { chromium } = require('playwright');
const rel = process.argv[2], anteprime = process.argv[3] || '';
if (!rel) { console.error('Uso: node build.js <file.html> [cartella-anteprime]'); process.exit(1); }
const html = path.resolve(__dirname, rel), out = path.join(__dirname, 'build');
const nome = 'bottega-digitale-' + (path.basename(html) === 'capitolo.html' ? path.basename(path.dirname(html)) : path.basename(html, '.html'));

(async () => {
  const browser = await chromium.launch({ executablePath: process.env.CHROMIUM || undefined });
  let problemi = 0;
  for (const bn of [false, true]) {
    const page = await browser.newPage({ viewport: { width: 900, height: 1200 }, deviceScaleFactor: 2 });
    const errori = [];
    page.on('pageerror', e => errori.push(e.message));
    page.on('requestfailed', r => { if (!/\/figure\/[^/]+\.png$/.test(r.url())) errori.push('manca: ' + r.url()); });
    await page.goto('file://' + html, { waitUntil: 'networkidle' });
    await page.evaluate(b => { if (b) document.body.classList.add('bn'); if (window.segnaposti) window.segnaposti(); }, bn);
    await page.evaluate(() => document.fonts.ready);
    const c = await page.evaluate(() => {
      const prob = [], mancano = [];
      document.querySelectorAll('.pagina').forEach((p, i) => {
        const r = p.getBoundingClientRect(), piede = p.querySelector('.piede');
        const limite = piede ? piede.getBoundingClientRect().top - 2 : r.bottom;
        p.querySelectorAll('.es, .box, table, .codice, .pseudo, p, .mappa, .intro, .obiettivi, .lab, .consegna').forEach(el => {
          if (el.closest('.piede')) return;
          const b = el.getBoundingClientRect();
          if (b.bottom > limite + 0.5) prob.push(`pagina ${i + 1}: «${(el.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 40)}» esce di ${Math.round(b.bottom - limite)}px`);
          if (b.right > r.right + 0.5) prob.push(`pagina ${i + 1}: «${(el.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 40)}» esce a destra`);
        });
      });
      document.querySelectorAll('img').forEach(im => { if (!im.complete || !im.naturalWidth) prob.push('immagine non caricata: ' + im.getAttribute('src')); });
      document.querySelectorAll('.manca-posa').forEach(d => mancano.push(d.textContent.replace('posa da fare: ', '')));
      document.querySelectorAll('[data-qr]').forEach(q => { if (!q.querySelector('canvas, img')) prob.push('QR mancante: ' + q.dataset.qr); });
      return { pagine: document.querySelectorAll('.pagina').length, prob, mancano };
    });
    fs.mkdirSync(out, { recursive: true });
    const pdf = path.join(out, nome + (bn ? '-bn' : '') + '.pdf');
    await page.pdf({ path: pdf, format: 'A4', printBackground: true, preferCSSPageSize: true });
    if (anteprime) {
      const dir = path.join(anteprime, bn ? 'bn' : 'colori');
      fs.mkdirSync(dir, { recursive: true });
      await page.emulateMedia({ media: 'print' });
      const pagine = await page.$$('.pagina');
      for (let i = 0; i < pagine.length; i++) await pagine[i].screenshot({ path: path.join(dir, `pagina-${String(i + 1).padStart(2, '0')}.png`) });
    }
    await page.close();
    console.log(`${bn ? 'B/N   ' : 'colori'} ${c.pagine} pagine → ${path.relative(process.cwd(), pdf)}`);
    if (!bn && c.mancano.length) console.log('Pose ancora da fare (segnaposto): ' + c.mancano.join(', '));
    c.prob.concat(errori).forEach(p => console.log('ATTENZIONE: ' + p));
    problemi += c.prob.length + errori.length;
  }
  await browser.close();
  process.exit(problemi ? 2 : 0);
})();
