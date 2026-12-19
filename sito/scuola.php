<?php
// Vlad Editore Scuola: libri scolastici, e un campo per aprire un esercizio o un audio dal codice stampato nel libro.
// La sezione scolastica è solo in italiano.
require_once __DIR__ . '/inc/pubblico.php';
require_once __DIR__ . '/inc/classi.php';

$corso = sito_corso();
if ($corso && basename($_SERVER['SCRIPT_NAME']) === 'scuola.php') { header('Location: index.php', true, 301); exit; }
$libri = db()->query("SELECT l.*, c.nome AS nome_collana, c.nome_ru AS nome_collana_ru FROM libri l LEFT JOIN collane c ON c.id = l.collana_id WHERE l.sezione = 'scuola' AND " . sql_visibile('l') . ' ORDER BY ' . ordine_catalogo())->fetchAll();
if (!$libri && !$corso) pagina_non_trovata();

$stud = studente_corrente();
if ($corso) intestazione(impost('slogan'), '', impost('sottoslogan'), ['css' => ['assets/scuola.css'], 'canonico' => '']);
else intestazione('Scuola', '', 'Vlad Editore Scuola: libri scolastici gratuiti con esercizi interattivi, audio e video.', ['css' => ['assets/scuola.css'], 'canonico' => 'scuola.php']);
?>
<?php if ($corso): ?>
<section class="scuola-hero corso-hero">
  <div>
    <h1><?= e(impost('nome_sito')) ?></h1>
    <p class="corso-slogan"><?= e(impost('slogan')) ?></p>
    <p><?= e(impost('sottoslogan')) ?></p>
  </div>
  <img src="assets/corso/gruppo.webp" alt="Nina, Rocco, Amira, Leo, Zia Pina e Bug, la Bottega Digitale" width="1012" height="600">
</section>
<?php else: ?>
<section class="scuola-hero">
  <img src="assets/scuola-vlad-luce.png" alt="Vlad e Luce, la sua Shiba Inu" width="459" height="600">
  <div>
    <h1><?= e(impost('nome_sito')) ?> <span>Scuola</span></h1>
    <p>Libri scolastici gratuiti, spiegati da un ragazzo ai ragazzi. Leggi il libro online e tocca i simboli sulle pagine: si aprono esercizi interattivi, audio e video.</p>
  </div>
</section>
<?php endif; ?>

<?php foreach ($_SESSION['flash'] ?? [] as [$tipo, $msg]) echo '<p class="' . ($tipo === 'ok' ? 'ok-pub' : 'errore') . '">' . e($msg) . '</p>'; unset($_SESSION['flash']); ?>
<?php if ($stud): ?><p class="banner-studente">👤 Sei nella classe <b><?= e($stud['classe']) ?></b> come <b><?= e($stud['nick']) ?></b> · <a href="studente.php">i tuoi compiti</a></p><?php endif; ?>
<div class="box-codice">
  <b>Hai un codice dal libro?</b>
  <form action="apri.php" method="get"><input type="text" name="c" placeholder="es. <?= $corso ? 'BD-101' : 'CFC-12' ?>" aria-label="Codice dell'esercizio" required maxlength="12" autocomplete="off" autocapitalize="characters"><button class="bottone arancio">Apri</button></form>
</div>

<div class="griglia-classi">
  <a class="carta-classe" href="studente.php"><b>🎒 Sono uno studente</b><small class="meta">Entra nella tua classe con il codice del prof: i compiti e i tuoi risultati.</small></a>
  <a class="carta-classe" href="prof.php"><b>🍎 Sono un prof</b><small class="meta">Crea le classi, assegna i compiti, guarda risultati, errori comuni e progressi.</small></a>
  <a class="carta-classe" href="laboratorio.php"><b>⌨ Laboratorio di codice</b><small class="meta">Scrivi e prova programmi in Python e pagine in HTML, CSS e JavaScript, direttamente nel browser.</small></a>
</div>

<h2 class="sezione"><?= $corso ? 'Il libro' : 'I libri' ?></h2>
<?php if (!$libri): ?><p>Il libro sarà online molto presto.</p><?php endif; ?>
<div class="griglia"><?php foreach ($libri as $l) scheda_libro($l); ?></div>
<?php piede();
