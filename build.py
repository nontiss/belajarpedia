#!/usr/bin/env python3
import html
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
ART = os.path.join(ROOT, "articles")
OUT = os.path.join(ROOT, "artikel")
L = chr(60)
G = chr(62)


def t(name, inner="", attrs=""):
    a = (" " + attrs) if attrs else ""
    return L + name + a + G + inner + L + "/" + name + G


def v(name, attrs=""):
    a = (" " + attrs) if attrs else ""
    return L + name + a + G


def esc(s):
    return html.escape(s, quote=True)


def inline(s):
    s = esc(s)
    return re.sub(r"\*\*(.+?)\*\*", lambda m: t("strong", m.group(1)), s)


def body_html(md):
    parts = []
    items = []

    def flush():
        if items:
            parts.append(t("ul", "".join(items)))
            items.clear()

    for raw in md.splitlines():
        line = raw.strip()
        if not line:
            flush()
            continue
        if line.startswith("## "):
            flush()
            parts.append(t("h2", inline(line[3:])))
        elif line.startswith("# "):
            flush()
            parts.append(t("h1", inline(line[2:])))
        elif line.startswith("- "):
            items.append(t("li", inline(line[2:])))
        else:
            flush()
            parts.append(t("p", inline(line)))
    flush()
    return "\n".join(parts)


def parse(text):
    meta = {}
    body = text
    if text.startswith("---"):
        idx = text.find("\n---", 3)
        if idx != -1:
            block = text[3:idx]
            body = text[idx + 4:]
            for line in block.splitlines():
                if ":" in line:
                    k, val = line.split(":", 1)
                    meta[k.strip()] = val.strip()
    return meta, body.strip()


def header_html(prefix):
    nav_inner = (
        t("a", "Beranda", 'href="' + prefix + 'index.html"')
        + t("a", "Kirim Artikel", 'href="' + prefix + 'kirim.html"')
        + t("a", "GitHub", 'href="https://github.com/nontiss/wiki-latihan-ai"')
    )
    inner = t("a", "Wiki Latihan AI", 'class="brand" href="' + prefix + 'index.html"') + t("nav", nav_inner)
    return t("header", inner)


def page(title, main_html, prefix):
    lines = [
        L + "!doctype html" + G,
        L + 'html lang="id"' + G,
        L + "head" + G,
        v("meta", 'charset="utf-8"'),
        v("meta", 'name="viewport" content="width=device-width, initial-scale=1"'),
        t("title", esc(title) + " - Wiki Latihan AI"),
        v("link", 'rel="stylesheet" href="' + prefix + 'assets/style.css"'),
        L + "/head" + G,
        L + "body" + G,
        header_html(prefix),
        L + "main" + G,
        main_html,
        L + "/main" + G,
        L + "/body" + G,
        L + "/html" + G,
    ]
    return "\n".join(lines)


def main():
    os.makedirs(OUT, exist_ok=True)
    arts = []
    for fn in sorted(os.listdir(ART)):
        if not fn.endswith(".md"):
            continue
        slug = fn[:-3]
        text = open(os.path.join(ART, fn), encoding="utf-8").read()
        meta, body = parse(text)
        title = meta.get("title", slug)
        cat = meta.get("category", "Umum")
        summ = meta.get("summary", "")
        tags = meta.get("tags", "")
        content = t("p", t("a", "Semua artikel", 'href="../index.html"'))
        content += t("p", esc(summ), 'class="lead"')
        content += body_html(body)
        with open(os.path.join(OUT, slug + ".html"), "w", encoding="utf-8") as f:
            f.write(page(title, content, "../"))
        search = esc((title + " " + cat + " " + summ + " " + tags).lower())
        card_inner = (
            t("h2", t("a", esc(title), 'href="artikel/' + slug + '.html"'))
            + t("p", esc(summ))
            + t("p", esc(cat + " - " + tags), 'class="meta"')
        )
        arts.append(t("article", card_inner, 'class="card" data-search="' + search + '"'))
    hero = t("h1", "Wiki Latihan AI")
    hero += t(
        "p",
        "Artikel tentang apa saja dari banyak orang. Artikel di sini disimpan permanen di repo GitHub ini, dan isinya bisa dipakai sebagai bahan belajar atau latihan AI.",
        'class="lead"',
    )
    searchbox = v("input", 'id="search" type="search" placeholder="Cari artikel" aria-label="Cari artikel"')
    noresult = t("p", "Tidak ada artikel yang cocok.", 'id="no-result" class="hidden"')
    listing = searchbox + noresult + t("section", "\n".join(arts), 'class="list"')
    listing += t("script", "", 'src="assets/app.js"')
    index_html = page("Beranda", hero + listing, "")
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
        f.write(index_html)
    print("built", len(arts), "articles")


if __name__ == "__main__":
    main()
