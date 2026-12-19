<?php
// PDF per la stampa (bianco e nero economico) di un libro scolastico: lo scaricano SOLO i prof registrati (e l'admin).
// stampa.php?s=SLUG → download del file. Sul sito secondario il file sta sul principale: lo prende da pdf.php (lato server) e lo passa.
require __DIR__ . '/inc/pubblico.php';
require_once __DIR__ . '/inc/classi.php';

$p = prof_corrente();
if (!$p && empty($_SESSION['admin'])) {
    http_response_code(403);
    exit('<!doctype html><meta charset="utf-8"><title>Solo per i prof</title><p>Il PDF per la stampa è riservato ai prof. <a href="prof.php">Entra nell\'area prof</a>.</p>');
}

$st = db()->prepare("SELECT id, slug, titolo, pdf_stampa FROM libri WHERE slug = ? AND sezione = 'scuola' AND " . sql_visibile());
$st->execute([(string)($_GET['s'] ?? '')]);
$l = $st->fetch();
if (!$l || (string)$l['pdf_stampa'] === '') { http_response_code(404); exit('PDF per la stampa non disponibile.'); }

$nome = $l['slug'] . '-stampa-bianco-nero.pdf';
header('Content-Type: application/pdf');
header('Content-Disposition: attachment; filename="' . $nome . '"');
header('X-Content-Type-Options: nosniff');
header('Cache-Control: private, no-store');

if ($f = file_locale($l['pdf_stampa'], 'pdf')) {
    header('Content-Length: ' . filesize($f));
    readfile($f);
    exit;
}
// file sul sito principale (o su un indirizzo esterno): lo leggiamo noi e lo passiamo, senza rivelare l'indirizzo
$url = e_nostro($l['pdf_stampa']) ? url_pdf_lettore($l['pdf_stampa']) : $l['pdf_stampa'];
if (!e_assoluto($url)) { http_response_code(404); exit; }
$ch = curl_init($url);
curl_setopt_array($ch, [CURLOPT_FOLLOWLOCATION => true, CURLOPT_TIMEOUT => 120, CURLOPT_HEADER => false,
    CURLOPT_WRITEFUNCTION => function ($c, $dati) { echo $dati; return strlen($dati); }]);
if (!curl_exec($ch) || curl_getinfo($ch, CURLINFO_HTTP_CODE) >= 400) registra('PDF per la stampa non scaricato dal sito principale', $l['titolo']);
curl_close($ch);
