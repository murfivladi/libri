<?php
// Laboratorio di codice («Bottega Digitale»): palestra libera per Python e per HTML/CSS/JavaScript, tutto nel browser.
// Niente account e niente server: il codice resta salvato sul dispositivo (localStorage). ?l=web apre la scheda web.
require __DIR__ . '/inc/pubblico.php';

$scheda = ($_GET['l'] ?? '') === 'web' ? 'web' : 'python';
intestazione('Laboratorio di codice', '', 'Scrivi e prova programmi in Python e pagine web in HTML, CSS e JavaScript direttamente nel browser. Gratis, senza installare niente.',
    ['css' => ['assets/scuola.css'], 'canonico' => 'laboratorio.php']);

// Esempi pronti (gli stessi del libro «Bottega Digitale»)
$esempi = [
    'python' => [
        'Ciao!' => "print(\"Ciao, sono Granitino!\")\nprint(\"Oggi servo granite al limone.\")\n",
        'Granitino' => "# Algoritmo di Granitino\nprint(\"Prendo un bicchiere\")\nprint(\"Riempio il bicchiere di granita\")\nprint(\"Metto la brioche sul piattino\")\nprint(\"Buona colazione!\")\n",
        'Come ti chiami?' => "nome = input(\"Come ti chiami? \")\nprint(\"Ciao\", nome, \"benvenuto nella Bottega Digitale!\")\n",
        'Conto alla rovescia' => "for numero in range(10, 0, -1):\n    print(numero)\nprint(\"Via! 🚀\")\n",
    ],
    'web' => [
        'Prima pagina' => "<h1>La Festa della Bottega</h1>\n<p>Sabato in piazza, a Taormina.</p>\n<ul>\n  <li>Granite</li>\n  <li>Musica</li>\n  <li>Giochi</li>\n</ul>\n",
        'Con lo stile' => "<style>\n  body { font-family: sans-serif; background: #fff7d6; }\n  h1 { color: #6c4bd8; }\n  .bottone { background: #f0782a; color: white; padding: 10px 20px; border-radius: 10px; }\n</style>\n\n<h1>Granite di Turi</h1>\n<p class=\"bottone\">Limone · Mandorla · Gelsi</p>\n",
        'Pulsante' => "<h1 id=\"titolo\">Premi il pulsante</h1>\n<button id=\"bottone\">Cliccami</button>\n\n<script>\n  let volte = 0;\n  document.getElementById(\"bottone\").addEventListener(\"click\", function () {\n    volte = volte + 1;\n    document.getElementById(\"titolo\").textContent = \"Hai cliccato \" + volte + \" volte\";\n  });\n</script>\n",
    ],
];
$json = fn($v) => json_encode($v, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES | JSON_HEX_TAG | JSON_HEX_AMP | JSON_HEX_APOS | JSON_HEX_QUOT);
?>
<div class="contenuto-apri">
  <div class="lab-testata">
    <img src="assets/personaggi/bottega/amira.png" alt="Amira della Bottega Digitale" width="160" height="360">
    <div>
      <h1>Laboratorio di codice</h1>
      <p>Scrivi il tuo codice e premi <b>▶ Esegui</b> (oppure <kbd>Ctrl</kbd> + <kbd>Invio</kbd>). Tutto gira nel tuo browser: non serve installare niente e il codice resta salvato su questo dispositivo.</p>
      <div class="box-codice" style="margin:8px 0 0"><b>Un codice dal libro?</b>
        <form action="apri.php" method="get"><input type="text" name="c" placeholder="es. BD-108" aria-label="Codice dell'esercizio" required maxlength="12" autocomplete="off" autocapitalize="characters"><button class="bottone arancio">Apri</button></form></div>
    </div>
  </div>

  <div class="lab-schede" role="tablist">
    <button type="button" role="tab" data-l="python" aria-selected="<?= $scheda === 'python' ? 'true' : 'false' ?>">🐍 Python</button>
    <button type="button" role="tab" data-l="web" aria-selected="<?= $scheda === 'web' ? 'true' : 'false' ?>">🌐 HTML · CSS · JavaScript</button>
  </div>
  <?php foreach (['python', 'web'] as $l): ?>
  <section class="lab-pannello" data-l="<?= $l ?>" <?= $scheda === $l ? '' : 'hidden' ?>>
    <div class="lab-esempi"><span class="meta">Esempi:</span>
      <?php foreach (array_keys($esempi[$l]) as $nome): ?><button type="button" data-esempio="<?= e($nome) ?>"><?= e($nome) ?></button><?php endforeach; ?>
    </div>
    <div class="lab-editor"></div>
  </section>
  <?php endforeach; ?>
  <p class="meta">Il Python del laboratorio è <a href="https://pyodide.org" rel="noopener" target="_blank">Pyodide</a>: la prima volta si scarica (qualche MB), poi parte subito. Un programma che dura più di 8 secondi viene fermato (ciclo infinito?).</p>
</div>
<script src="assets/codice.js"></script>
<script>
(function () {
  var esempi = <?= $json($esempi) ?>, editori = {};
  document.querySelectorAll('.lab-pannello').forEach(function (p) {
    var l = p.dataset.l, primo = Object.keys(esempi[l])[0];
    editori[l] = VSCodice.editor(p.querySelector('.lab-editor'), { linguaggio: l, codice: esempi[l][primo], chiave: 'vs-laboratorio-' + l });
    p.querySelectorAll('[data-esempio]').forEach(function (b) {
      b.addEventListener('click', function () {
        var ed = editori[l];
        if (ed.valore().trim() && !confirm('Sostituire il tuo codice con l\'esempio «' + b.dataset.esempio + '»?')) return;
        ed.imposta(esempi[l][b.dataset.esempio]); if (l === 'web') ed.esegui();
      });
    });
  });
  document.querySelectorAll('.lab-schede [data-l]').forEach(function (t) {
    t.addEventListener('click', function () {
      document.querySelectorAll('.lab-schede [data-l]').forEach(function (x) { x.setAttribute('aria-selected', x === t ? 'true' : 'false'); });
      document.querySelectorAll('.lab-pannello').forEach(function (p) { p.hidden = p.dataset.l !== t.dataset.l; });
      history.replaceState(null, '', t.dataset.l === 'web' ? '?l=web' : location.pathname);
    });
  });
})();
</script>
<?php piede();
