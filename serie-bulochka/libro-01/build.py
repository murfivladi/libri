#!/usr/bin/env python3
"""Собирает PDF книги «Дед Мороз растаял» (серия «Ночь, когда Булочка говорит», книга 1).

Главы: capitoli/NN-*.md  (# название, @kto: Влад|Булочка, @dove: место, || надпись, * * * разрыв, *курсив*).
Обложка: immagini/copertina.jpg (вертикальная 2:3, без текста). Пока её нет, ставится временная.
Запуск: python3 build.py  →  build/ded-moroz-rastayal.pdf
"""
import glob
import html
import os
import re
import subprocess
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.join(QUI, "build")
LOGO = "../../../grafica/emblema-700.png"
PDF = os.path.join(BUILD, "ded-moroz-rastayal.pdf")
SERIE = "Ночь, когда Булочка говорит"
TITOLO = "Дед Мороз растаял"


def trova_chromium():
    cand = glob.glob("/opt/pw-browsers/chromium-*/chrome-linux/chrome")
    for nome in ("chromium", "chromium-browser", "google-chrome"):
        cand.append(nome)
    for c in cand:
        if os.path.isabs(c) and os.path.exists(c):
            return c
        if not os.path.isabs(c):
            r = subprocess.run(["which", c], capture_output=True, text=True)
            if r.returncode == 0:
                return r.stdout.strip()
    sys.exit("Chromium non trovato")


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\*([^*\n]+)\*", r"<em>\1</em>", t)
    return t


def capitolo(path, numero):
    righe = open(path, encoding="utf-8").read().split("\n")
    titolo, kto, dove = "", "Влад", ""
    blocchi, corrente = [], []
    for r in righe:
        if r.startswith("# "):
            titolo = r[2:].strip(); continue
        m = re.match(r"@(\w+):\s*(.*)", r)
        if m:
            if m.group(1) == "kto": kto = m.group(2).strip()
            if m.group(1) == "dove": dove = m.group(2).strip()
            continue
        if r.strip() == "":
            if corrente: blocchi.append(" ".join(corrente)); corrente = []
        elif r.startswith(("[[", "* * *", "||", ">")):
            if corrente: blocchi.append(" ".join(corrente)); corrente = []
            blocchi.append(r.strip())
        else:
            corrente.append(r.strip())
    if corrente: blocchi.append(" ".join(corrente))
    out = [f'<section class="capitolo {"bulochka" if kto == "Булочка" else "vlad"}">', '<div class="capitolo-testa">',
           f'<p class="titolo-libro">{html.escape(SERIE)}</p>', f'<p class="numero-cap">Глава {numero}</p>',
           f'<h2 class="titolo-cap">{inline(titolo)}</h2>']
    out.append(f'<p class="chi">рассказывает {kto}</p>')
    if dove: out.append(f'<p class="dove">{html.escape(dove)}</p>')
    out.append('<p class="ornamento">' + "❄ ❄ ❄" + '</p></div>')
    primo = True
    for b in blocchi:
        if b == "* * *":
            out.append('<p class="stacco">✦</p>'); primo = True; continue
        if b.startswith("||"):
            out.append(f'<p class="iscrizione">{inline(b[2:].strip())}</p>'); continue
        if b.startswith(">"):
            out.append(f'<p class="quaderno">{inline(b[1:].strip())}</p>'); continue
        cl = ' class="primo capolettera"' if primo and not b.startswith("—") else (' class="primo"' if primo else "")
        out.append(f"<p{cl}>{inline(b)}</p>"); primo = False
    out.append('<p class="fine-cap">✦ ✦ ✦</p></section>')
    return "\n".join(out)


def copertina():
    c_e = os.path.exists(os.path.join(QUI, "immagini", "copertina.jpg"))
    stile = " style=\"background-image:url('../immagini/copertina.jpg')\"" if c_e else ""
    return (f'<section class="pagina-fissa copertina{"" if c_e else " provvisoria"}"{stile}><div class="testo-copertina"><p class="serie-c">{SERIE}</p>'
            f'<h1>Дед Мороз<br>растаял</h1><p class="autore">Влад</p></div><p class="editore">Vlad Editore</p></section>')


def frontespizio():
    return (f'<section class="pagina-fissa frontespizio"><p class="serie">{SERIE}</p><h1>Дед Мороз<br>растаял<small>Книга первая</small></h1>'
            f'<p class="ornamento">❄ ❄ ❄</p><p class="autore">Влад</p><img class="emblema" src="{LOGO}" alt=""><p class="editore">Vlad Editore<span>Таормина · Сицилия</span></p></section>')


def colophon():
    return (f'<section class="pagina-fissa colophon"><p class="titolo-col">{TITOLO}</p><p>Книга 1 серии «{SERIE}».</p>'
            '<p>Первое издание, Рождество 2026.</p><p>© 2026 Влад.</p><p>Vlad Editore, Таормина (Сицилия).</p>'
            '<p>Идея и герои Влада, текст и обложка сделаны с помощью искусственного интеллекта.</p>'
            '<p>Семья в этой книге настоящая. Приключения выдуманы. Почти все.</p>'
            f'<img class="emblema-piccolo" src="{LOGO}" alt=""></section>')


def dedica():
    return ('<section class="pagina-fissa dedica"><p>Маме, папе, бабушке Тане,<br>бабушке Оле и дедушке Игорю.</p>'
            '<p>И Булочке,<br>которая и так всё знает.</p></section>')


def ultima():
    return (f'<section class="pagina-fissa nella-collana"><p class="titolo-libro">{SERIE}</p><h2>Четыре ночи одной зимы</h2>'
            '<p><b>1.</b> Дед Мороз растаял</p><p><b>2.</b> Тринадцатый удар</p><p><b>3.</b> Метла Бефаны</p><p><b>4.</b> Один стол</p>'
            f'<p style="color:#a07424;margin-top:6mm"><em>Продолжение следует…</em></p><img class="emblema" src="{LOGO}" alt=""><p class="editore">Vlad Editore</p></section>')


def segmento(html_corpo, nome, fisso, pagina_iniziale=1):
    """Stampa un pezzo di libro in un PDF a parte. Le pagine fisse (copertina, tavole…) sono a margini zero;
    il testo ha i margini e il numero di pagina, che parte da pagina_iniziale."""
    if fisso:
        regole = "@page { size: A5; margin: 0; } html, body { height: 210mm; overflow: hidden; }"
    else:
        regole = ("@page { size: A5; margin: 17mm 16mm 20mm; @bottom-center { content: counter(page); font-family: Georgia, serif; font-size: 9pt; color: #a07424; } }"
                  f" html {{ counter-reset: page {pagina_iniziale - 1}; }}")
    doc = (f'<!doctype html>\n<html lang="ru">\n<head>\n<meta charset="utf-8">\n<link rel="stylesheet" href="../stile.css">\n'
           f"<style>{regole}</style>\n</head>\n<body>\n{html_corpo}\n</body>\n</html>\n")
    f_html = os.path.join(BUILD, nome + ".html")
    f_pdf = os.path.join(BUILD, nome + ".pdf")
    with open(f_html, "w", encoding="utf-8") as fh:
        fh.write(doc)
    subprocess.run([trova_chromium(), "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    "--print-to-pdf=" + f_pdf, "file://" + f_html], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if fisso:        # una sola pagina: scarta un'eventuale pagina vuota in più
        sola = os.path.join(BUILD, nome + "-1.pdf")
        subprocess.run(["pdfseparate", "-f", "1", "-l", "1", f_pdf, sola], check=True)
        return sola
    return f_pdf


def pagine(pdf):
    r = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True, check=True).stdout
    return int(re.search(r"Pages:\s+(\d+)", r).group(1))


def main():
    os.makedirs(BUILD, exist_ok=True)
    for vecchio in glob.glob(os.path.join(BUILD, "seg-*")):
        os.remove(vecchio)
    pezzi = []                                  # (html, fisso)
    pezzi += [(copertina(), True), (frontespizio(), True), (colophon(), True), (dedica(), True)]
    files = sorted(glob.glob(os.path.join(QUI, "capitoli", "*.md")))
    if not files:
        sys.exit("Nessun capitolo in " + "capitoli")
    for i, f in enumerate(files, 1):
        pezzi.append((capitolo(f, i), False))
    app = os.path.join(QUI, "appendice.html")
    if os.path.exists(app):
        pezzi.append((open(app, encoding="utf-8").read(), False))
    pezzi.append((ultima(), True))

    segmenti, totale = [], 0
    for n, (corpo_html, fisso) in enumerate(pezzi, 1):
        pdf = segmento(corpo_html, f"seg-{n:02d}", fisso, totale + 1)
        segmenti.append(pdf)
        totale += pagine(pdf)
    subprocess.run(["pdfunite"] + segmenti + [PDF], check=True)
    print("Capitoli:", len(files), "| pagine:", totale, "| PDF creato:", PDF)


if __name__ == "__main__":
    main()
