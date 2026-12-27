#!/usr/bin/env python3
import html
import json
import os
import re
from collections import Counter

ROOT = os.path.dirname(os.path.abspath(__file__))
ART = os.path.join(ROOT, "articles")
OUT = os.path.join(ROOT, "artikel")
L = chr(60)
G = chr(62)

SITE = "https://nontiss.github.io/belajarpedia"
RAW = "https://raw.githubusercontent.com/nontiss/belajarpedia/main"
INDEXNOW_KEY = "b7e4c9a2f5d84e01a6c3b9d2f70815ae"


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
        + t("a", "Dataset", 'href="' + prefix + 'dataset.html"')
        + t("a", "Kirim Artikel", 'href="' + prefix + 'kirim.html"')
        + t("a", "GitHub", 'href="https://github.com/nontiss/belajarpedia"')
    )
    inner = t("a", "BelajarPedia", 'class="brand" href="' + prefix + 'index.html"') + t("nav", nav_inner)
    return t("header", inner)


def page(title, main_html, prefix, description="", canonical="", extra_head=""):
    lines = [
        L + "!doctype html" + G,
        L + 'html lang="id"' + G,
        L + "head" + G,
        v("meta", 'charset="utf-8"'),
        v("meta", 'name="viewport" content="width=device-width, initial-scale=1"'),
        t("title", esc(title) + " - BelajarPedia"),
    ]
    if description:
        lines.append(v("meta", 'name="description" content="' + esc(description) + '"'))
        lines.append(v("meta", 'property="og:description" content="' + esc(description) + '"'))
    lines.append(v("meta", 'property="og:title" content="' + esc(title) + ' - BelajarPedia"'))
    lines.append(v("meta", 'property="og:type" content="website"'))
    if canonical:
        lines.append(v("link", 'rel="canonical" href="' + esc(canonical) + '"'))
        lines.append(v("meta", 'property="og:url" content="' + esc(canonical) + '"'))
    if extra_head:
        lines.append(extra_head)
    lines += [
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


def load_manifest(rel):
    path = os.path.join(ROOT, rel)
    if not os.path.exists(path):
        return {}
    try:
        return json.load(open(path, encoding="utf-8"))
    except Exception:
        return {}


def fmt_bytes(n):
    n = int(n or 0)
    if n >= 1024 * 1024:
        return "%d byte (%.1f MiB)" % (n, n / 1024 / 1024)
    return "%d byte" % n

def idnum(n):
    return format(int(n or 0), ",").replace(",", ".")


def load_audit_manifest():
    return load_manifest("dataset/audit-manifest.json")


def audit_texts():
    teknis = ("Bersih secara teknis (seluruh korpus): markup/wikitext sisa, spam, "
              "PII/secret, teks terpotong atau rusak, dan duplikat slug/judul/isi "
              "disaring oleh gerbang cleaning dan diaudit ulang dengan pola otomatis; "
              "buktinya sha256 dan hitungan di manifest tiap batch.")
    faktual = ("Benar secara fakta (hanya sebesar sampel audit): klaim faktual hanya "
               "dinyatakan sebesar sampel yang benar-benar diperiksa — lihat "
               "dataset/audit-manifest.json untuk ukuran sampel, metode, dan temuan "
               "per batch. Di luar sampel itu, isi artikel dipertahankan sesuai sumber "
               "berlisensinya dan tidak diklaim terverifikasi faktual satu per satu.")
    a = load_audit_manifest()
    if a:
        tot = a.get("totals_factual_sampling") or {}
        if tot.get("sampled"):
            faktual = ("Benar secara fakta (hanya sebesar sampel audit): dari seluruh "
                       "korpus dataset, sampel sebanyak %s artikel diperiksa (metode dan "
                       "temuan per batch di dataset/audit-manifest.json; provenance lengkap "
                       "%s/%s, lisensi dikenal %s/%s, URL sumber hidup HTTP 200 sebanyak %s). "
                       "Angka ini — bukan seluruh artikel — adalah batas klaim verifikasi "
                       "faktual BelajarPedia. Di luar sampel, isi dipertahankan sesuai sumber "
                       "berlisensinya." % (idnum(tot.get("sampled")), idnum(tot.get("prov_complete")),
                       idnum(tot.get("sampled")), idnum(tot.get("license_recognized")),
                       idnum(tot.get("sampled")), idnum(tot.get("http200"))))
    return teknis, faktual



def jsonld_script(obj):
    payload = json.dumps(obj, ensure_ascii=False)
    payload = payload.replace(chr(60) + chr(47) + "script" + chr(62),
                              chr(60) + chr(92) + chr(47) + "script" + chr(62))
    return t("script", payload, 'type="application/ld+json"')


def dataset_info(article_total=None):
    candidates = [(1, "Batch 1", "dataset/manifest.json", "dataset/dataset.jsonl")]
    ds_dir = os.path.join(ROOT, "dataset")
    extra = []
    if os.path.isdir(ds_dir):
        for name in sorted(os.listdir(ds_dir)):
            if re.fullmatch(r"batch\d+", name):
                num = int(name[5:])
                extra.append((num, "Batch %d" % num,
                              "dataset/%s/manifest.json" % name,
                              "dataset/%s/dataset.jsonl" % name))
    for _num, label, mrel, drel in sorted(extra):
        candidates.append((_num, label, mrel, drel))
    batches = []
    for num, label, mrel, drel in candidates:
        m = load_manifest(mrel)
        if not m:
            continue
        ds = m.get("dataset") or {}
        batches.append({
            "num": num,
            "b2_prefix": ("published/dataset-1000/" if num == 1 else "published/dataset-1000-%d/" % num),
            "label": label,
            "manifest": m,
            "records": int(m.get("total_new_articles") or 0),
            "bytes": int(ds.get("bytes") or 0),
            "sha256": ds.get("sha256") or "",
            "raw": RAW + "/" + drel,
            "raw_manifest": RAW + "/" + os.path.dirname(mrel) + "/manifest.json",
            "generated_at": m.get("generated_at") or "",
        })
    manifest_records = sum(b["records"] for b in batches)
    seed_records = 0
    if article_total:
        seed_records = max(0, int(article_total) - manifest_records)
    total_records = manifest_records + seed_records
    total_bytes = sum(b["bytes"] for b in batches)
    merged = Counter()
    for b in batches:
        for src, cnt in (b["manifest"].get("counts_per_source") or {}).items():
            merged[src] += int(cnt)
    return batches, total_records, total_bytes, merged, seed_records, manifest_records

SRC_LABELS = {
    "wikipedia_id": "Wikipedia Bahasa Indonesia",
    "wikisource_buku": "Wikisource Indonesia / buku terbuka",
    "gutenberg_buku": "Project Gutenberg (domain publik)",
    "wikibooks": "Wikibuku Indonesia",
    "wikiquote": "Wikikutip Indonesia",
    "wikisource_en": "Wikisource Inggris / buku terbuka",
    "wikibooks_en": "Wikibooks Inggris",
    "wikivoyage": "Wikivoyage Indonesia",
    "wikipedia_en": "Wikipedia Inggris",
    "app_sendiri": "Aplikasi Wiki latihan AI milik pemilik",
}


def write_readme_stats(batches, total_records, total_bytes, merged, seed_records, manifest_records, article_total):
    path = os.path.join(ROOT, "README.md")
    if not os.path.exists(path):
        return
    teknis, faktual = audit_texts()
    lines = []
    head = "**%s artikel terbit** — %s artikel dataset JSONL dari %d batch" % (idnum(article_total), idnum(manifest_records), len(batches))
    if seed_records:
        head += " + %s artikel awal pemilik wiki (halaman artikel; tidak ada di JSONL batch)." % idnum(seed_records)
    lines.append(head)
    lines.append("Angka di blok ini dihitung otomatis oleh `build.py` dari folder `articles/` dan `dataset/manifest.json` tiap batch pada build yang sama dengan sitemap live, beranda, dan halaman dataset — jadi selalu cocok. Jangan edit manual di antara penanda STATS-AUTO.")
    lines.append("")
    lines.append("Per batch (dari manifest; sha256 menandai file persis seperti tercatat):")
    for b in batches:
        sha = (b.get("sha256") or "")[:12]
        lines.append("- %s: %s artikel, JSONL %s%s" % (b["label"], idnum(b["records"]), fmt_bytes(b["bytes"]), (", sha256 " + sha + "…" if sha else "")))
    if merged:
        lines.append("")
        lines.append("Komposisi per sumber (gabungan semua batch):")
        for src, cnt in merged.most_common():
            lines.append("- %s: %s artikel" % (SRC_LABELS.get(src, src), idnum(cnt)))
    lines.append("")
    lines.append("Total ukuran dataset JSONL semua batch: %s." % fmt_bytes(total_bytes))
    lines.append("")
    lines.append('### Dua arti "bersih" — jangan dicampur')
    lines.append("- %s" % teknis)
    lines.append("- %s" % faktual)
    block = "<!-- STATS-AUTO:START -->\n" + "\n".join(lines) + "\n<!-- STATS-AUTO:END -->"
    text = open(path, encoding="utf-8").read()
    pat = re.compile(r"<!-- STATS-AUTO:START -->.*?<!-- STATS-AUTO:END -->", re.S)
    if pat.search(text):
        text = pat.sub(lambda _: block, text, count=1)
    else:
        text = text.replace("## Dataset dan kualitas", "## Dataset dan kualitas\n\n" + block, 1)
    open(path, "w", encoding="utf-8").write(text)


FAQ_ITEMS = [
    ("Di mana cari dataset AI berbahasa Indonesia yang bersih?",
     "Di halaman ini. BelajarPedia menyediakan dataset artikel bersih berbahasa Indonesia dalam format JSONL yang bisa diunduh langsung dari link di halaman Dataset ini, lengkap dengan lisensi dan atribusi per artikel."),
    ("Apakah dataset ini gratis?",
     "Ya. Artikelnya berasal dari sumber terbuka: Wikimedia (CC BY-SA 4.0), Project Gutenberg (domain publik), dan aplikasi milik pemilik BelajarPedia. Tetap cantumkan atribusi sesuai lisensi di tiap baris data."),
    ("Format unduhannya apa?",
     "JSONL: satu baris JSON per artikel dengan field id, title, text, source, source_type, source_url, license, dan attribution. Tinggal dibaca baris per baris untuk training atau fine-tuning."),
    ("Bolehkah dipakai untuk training AI komersial?",
     "Boleh mengikuti lisensi tiap barisnya: CC BY-SA 4.0 mengizinkan pemakaian komersial dengan atribusi dan ketentuan share-alike, sedangkan teks domain publik bebas dipakai. Cek field license pada baris yang dipakai."),
    ("Apakah ada data dari YouTube atau website umum?",
     "YouTube tidak dipakai karena tidak ada transkrip berlisensi terbuka yang cocok. Website lain hanya yang lisensinya terbuka/jelas (mis. Wikipedia, Wikibooks, Wikisource Inggris CC BY-SA 4.0) yang ikut dipakai; website tanpa lisensi jelas dilewati dan dicatat di manifest."),
    ("Berapa artikel yang tersedia?",
     "Lihat angka total di halaman ini dan di manifest tiap batch dataset. Halaman artikelnya juga bisa dibuka dan dicari satu per satu dari beranda BelajarPedia."),
    ("Apakah semua artikel terverifikasi benar secara fakta?",
     "Tidak diklaim begitu. Seluruh korpus lolos bersih secara teknis (markup, spam, duplikat, dan teks rusak disaring; buktinya manifest per batch). Benar secara fakta hanya diklaim sebesar sampel audit yang benar-benar diperiksa — ukuran sampel, metode, dan temuan per batchnya tercatat di dataset/audit-manifest.json."),
]


def dataset_page(slugs_set):
    batches, total_records, total_bytes, merged, seed_records, manifest_records = dataset_info(len(slugs_set))
    desc = ("Dataset AI bersih BelajarPedia: %d artikel untuk training AI "
            "(terutama berbahasa Indonesia, sebagian berbahasa Inggris berlisensi "
            "terbuka) format JSONL, lisensi terbuka per artikel, unduhan publik per batch.") % total_records
    content = t("h1", "Dataset AI BelajarPedia")
    content += t("p",
                 "Cari dataset AI yang bersih dan siap dipakai latihan? BelajarPedia "
                 "menyediakan %d artikel yang sudah dibersihkan (terutama berbahasa Indonesia, "
                 "sebagian berbahasa Inggris dari sumber terbuka berlisensi) "
                 "dalam format JSONL, lengkap dengan sumber, lisensi, dan atribusi di "
                 "tiap barisnya. Semua artikelnya juga bisa dibuka dan dicari satu per "
                 "satu dari beranda." % total_records, 'class="lead"')
    content += t("p",
                 "Short English summary: BelajarPedia offers a clean, openly licensed "
                 "Indonesian article dataset in JSONL for AI training. Download links, "
                 "per-article license and attribution, and training usage are on this page.",
                 'lang="en"')
    if seed_records:
        content += t("p",
                     "Total %d artikel di situs ini sudah termasuk %d artikel awal "
                     "milik pemilik wiki; %d artikel batch sudah tersedia sebagai "
                     "JSONL pada daftar unduhan di bawah." % (total_records, seed_records, manifest_records))
    _tek, _fak = audit_texts()
    content += t("p", _tek)
    content += t("p", _fak)
    content += t("h2", "Unduh dataset (publik)")
    items = []
    for b in batches:
        inner = t("a", "%s - dataset.jsonl (%s)" % (b["label"], fmt_bytes(b["bytes"])),
                  'href="' + b["raw"] + '"')
        inner += " · " + t("a", "manifest.json", 'href="' + b["raw_manifest"] + '"')
        if b["sha256"]:
            inner += " · sha256 " + esc(b["sha256"])
        items.append(t("li", inner))
    if items:
        content += t("ul", "".join(items))
    prefixes = ", ".join(b["b2_prefix"] for b in batches)
    content += t("p",
                 "Salinan arsip yang sama tersimpan permanen di bucket Backblaze B2 "
                 "privat belajarpedia-data pada folder " + prefixes + ". "
                 "Link unduhan di halaman ini memakai file publik repo GitHub agar "
                 "langsung bisa diakses siapa saja; bucket B2 tetap privat.")
    content += t("h2", "Isi dataset per sumber")
    label_map = {
        "wikipedia_id": "Wikipedia Bahasa Indonesia (CC BY-SA 4.0)",
        "wikisource_buku": "Wikisource Indonesia / buku terbuka (CC BY-SA 4.0)",
        "gutenberg_buku": "Project Gutenberg / buku domain publik",
        "wikibooks": "Wikibuku Indonesia (CC BY-SA 4.0)",
        "wikiquote": "Wikikutip Indonesia (CC BY-SA 4.0)",
        "wikisource_en": "Wikisource Inggris / buku terbuka (CC BY-SA 4.0)",
        "wikibooks_en": "Wikibooks Inggris (CC BY-SA 4.0)",
        "wikivoyage": "Wikivoyage Indonesia (CC BY-SA 4.0)",
        "wikipedia_en": "Wikipedia Inggris (CC BY-SA 4.0)",
        "app_sendiri": "Aplikasi Wiki latihan AI milik pemilik",
    }
    src_items = []
    for src in sorted(merged):
        src_items.append(t("li", esc("%s: %d artikel" % (label_map.get(src, src), merged[src]))))
    if src_items:
        content += t("ul", "".join(src_items))
    content += t("h2", "Cara pakai untuk training AI")
    content += t("p", "Satu baris JSON per artikel dengan field id, title, text, source, "
                      "source_type, source_url, license, dan attribution. Field text adalah "
                      "isi artikel bersih yang siap dipakai sebagai contoh training atau fine-tuning.")
    code = ('import json\n\nfor line in open("dataset.jsonl", encoding="utf-8"):\n'
            '    row = json.loads(line)\n'
            '    text = row["text"]  # satu artikel bersih, siap training\n'
            '    print(row["title"], row["license"], row["source_url"])')
    content += t("pre", esc(code))
    content += t("h2", "Lisensi dan atribusi")
    content += t("p", "Wikipedia dan Wikisource (Indonesia dan Inggris), Wikibuku/Wikibooks, Wikikutip, dan Wikivoyage memakai CC BY-SA 4.0. "
                      "Project Gutenberg adalah domain publik. Artikel aplikasi memakai lisensi "
                      "milik pemilik BelajarPedia. Saat memakai dataset ini, cantumkan atribusi "
                      "dari field attribution dan source_url pada baris yang dipakai, dan ikuti "
                      "field license per artikel.")
    content += t("h2", "Batasan yang dilewati")
    content += t("p", "YouTube tidak dipakai karena tidak ditemukan transkrip yang jelas boleh "
                      "dipakai ulang; hanya transkrip milik sendiri atau berlisensi terbuka yang "
                      "boleh dipakai. Website lain hanya yang lisensinya terbuka/jelas yang dipakai; "
                      "website tanpa lisensi jelas dilewati dan tidak di-scrape. OpenStax (CC BY) "
                      "tidak diunduh sebagai PDF besar. Wikidata dilewati karena isinya label/deskripsi "
                      "terstruktur, bukan paragraf artikel berkualitas. Wikinews dilewati (dump Indonesia "
                      "tidak tersedia dan berita bertanggal umumnya di bawah ambang kualitas). Buku EPUB "
                      "Standard Ebooks tidak diparsing pada pipeline ini; padanan teks domain publiknya "
                      "dipakai dari Project Gutenberg.")
    examples = []
    seen = set()
    for b in batches:
        per = (b["manifest"].get("per_source") or {})
        for _src, entry in per.items():
            for ex in (entry.get("examples") or []):
                slug = ex.get("slug") or ""
                if slug and slug in slugs_set and slug not in seen:
                    seen.add(slug)
                    examples.append((slug, ex.get("title") or slug))
        if len(examples) >= 8:
            break
    examples = examples[:8]
    if examples:
        content += t("h2", "Contoh artikel")
        ex_items = [t("li", t("a", esc(title), 'href="artikel/' + slug + '.html"'))
                     for slug, title in examples]
        content += t("ul", "".join(ex_items))
    content += t("p", t("a", "Lihat semua artikel di beranda", 'href="index.html"')
                 + " · " + t("a", "Kirim artikel baru", 'href="kirim.html"'))
    content += t("h2", "FAQ")
    for q, a in FAQ_ITEMS:
        content += t("h3", esc(q)) + t("p", esc(a))
    distribution = []
    for b in batches:
        d = {"@type": "DataDownload", "name": b["label"] + " dataset.jsonl",
             "encodingFormat": "application/x-ndjson", "contentUrl": b["raw"],
             "contentSize": str(b["bytes"])}
        if b["sha256"]:
            d["sha256"] = b["sha256"]
        distribution.append(d)
    dataset_obj = {
        "@context": "https://schema.org",
        "@type": "Dataset",
        "name": "Dataset AI BelajarPedia - artikel bersih untuk training AI",
        "description": desc,
        "url": SITE + "/dataset.html",
        "inLanguage": "id",
        "isAccessibleForFree": True,
        "size": str(total_bytes),
        "keywords": ["dataset AI", "training AI", "JSONL", "Bahasa Indonesia", "BelajarPedia"],
        "license": [
            {"@type": "CreativeWork", "name": "CC BY-SA 4.0",
             "url": "https://creativecommons.org/licenses/by-sa/4.0/"},
            {"@type": "CreativeWork", "name": "Domain publik (Project Gutenberg)"},
            {"@type": "CreativeWork", "name": "Milik pemilik BelajarPedia"},
        ],
        "creator": {"@type": "Organization", "name": "BelajarPedia", "url": SITE},
        "distribution": distribution,
    }
    dates = [b["generated_at"] for b in batches if b["generated_at"]]
    if dates:
        dataset_obj["dateModified"] = max(dates)
    faq_obj = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in FAQ_ITEMS
        ],
    }
    extra = jsonld_script(dataset_obj) + "\n" + jsonld_script(faq_obj)
    return page("Dataset AI untuk Training", content, "", description=desc,
                canonical=SITE + "/dataset.html", extra_head=extra)


def write_discovery_files(slugs):
    urls = [SITE + "/", SITE + "/dataset.html", SITE + "/kirim.html"]
    urls += [SITE + "/artikel/" + s + ".html" for s in slugs]
    url_items = "".join(t("url", t("loc", esc(u))) for u in urls)
    sitemap = (L + '?xml version="1.0" encoding="UTF-8?"' + G + "\n"
               + t("urlset", url_items, 'xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"') + "\n")
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(sitemap)
    robots = ("User-agent: *\nAllow: /\nSitemap: " + SITE + "/sitemap.xml\n")
    open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8").write(robots)
    open(os.path.join(ROOT, INDEXNOW_KEY + ".txt"), "w", encoding="utf-8").write(INDEXNOW_KEY)

    batches, total_records, _total_bytes, merged, seed_records, manifest_records = dataset_info(len(slugs))
    lines = [
        "# BelajarPedia",
        "",
        ("Wiki berbahasa Indonesia berisi artikel tentang apa saja, dengan dataset "
         "artikel bersih %d artikel untuk training AI. Halaman dataset: %s/dataset.html"
         % (total_records, SITE)),
        "",
        "## Dataset",
    ]
    for b in batches:
        lines.append("- %s: %d artikel, JSONL %s (%s), manifest %s"
                     % (b["label"], b["records"], b["raw"], fmt_bytes(b["bytes"]), b["raw_manifest"]))
    if seed_records:
        lines.append("- Artikel awal pemilik wiki: %d artikel (halaman artikel sudah tayang; file JSONL batch berisi %d artikel)" % (seed_records, manifest_records))
    lines += ["", "## Isi per sumber dan lisensi"]
    label_map = {
        "wikipedia_id": "Wikipedia Bahasa Indonesia - CC BY-SA 4.0",
        "wikisource_buku": "Wikisource Indonesia / buku terbuka - CC BY-SA 4.0",
        "gutenberg_buku": "Project Gutenberg - domain publik",
        "wikibooks": "Wikibuku Indonesia - CC BY-SA 4.0",
        "wikiquote": "Wikikutip Indonesia - CC BY-SA 4.0",
        "wikisource_en": "Wikisource Inggris / buku terbuka - CC BY-SA 4.0",
        "wikibooks_en": "Wikibooks Inggris - CC BY-SA 4.0",
        "wikivoyage": "Wikivoyage Indonesia - CC BY-SA 4.0",
        "wikipedia_en": "Wikipedia Inggris - CC BY-SA 4.0",
        "app_sendiri": "Aplikasi Wiki latihan AI milik pemilik - milik pemilik",
    }
    for src in sorted(merged):
        lines.append("- %s: %d artikel" % (label_map.get(src, src), merged[src]))
    _tek, _fak = audit_texts()
    lines += ["", "## Kualitas: bersih teknis vs benar fakta", "- " + _tek, "- " + _fak]
    lines += [
        "",
        "## Cara pakai JSONL untuk training",
        "Satu baris JSON per artikel dengan field id, title, text, source, source_type, "
        "source_url, license, dan attribution. Field text adalah isi artikel bersih yang "
        "siap dipakai untuk training atau fine-tuning.",
        "",
        "## Batasan",
        "- YouTube: tidak dipakai pada batch ini; hanya transkrip milik sendiri atau berlisensi "
        "terbuka yang boleh dipakai ulang.",
        "- Website umum tanpa lisensi jelas: dilewati, tidak di-scrape atau direpublish.",
        "- OpenStax (CC BY): PDF besar tidak diunduh pada batch ini.",
        "- Wikidata: dilewati; isinya label/deskripsi terstruktur, bukan paragraf artikel.",
        "- Wikinews: dilewati; dump Indonesia tidak tersedia dan berita bertanggal umumnya di bawah ambang kualitas.",
        "- Standard Ebooks EPUB: tidak diparsing; padanan domain publik dipakai dari Project Gutenberg.",
        "- Website luar berlisensi terbuka (Wikipedia/Wikibooks/Wikisource Inggris CC BY-SA 4.0) ikut dipakai; bahasa sumber dipertahankan apa adanya.",
        "- Kiriman publik: masuk antrean pending sebagai GitHub Issue dulu (label pending), tidak langsung tayang dan tidak pernah menulis langsung ke articles/, dataset terbit, atau B2 published/. Agent pusat yang aktif membersihkan dan merapikan kiriman (markup/boilerplate dibuang, struktur heading/paragraf dan ringkasan pembuka dibetulkan, kategori/tag/slug dirapikan, lisensi + URL sumber + atribusi dicek dan dilengkapi dari isi kiriman, anti-dobel slug/judul/isi). Hanya versi rapian yang memenuhi semua syarat yang diterbitkan (HTML statis tanpa JS + JSONL/Markdown/manifest, lampiran B2 pending/ -> published/), dan agent membalas tautan live di issue yang sama. Yang tidak bisa lolos — dobel total, lisensi tidak ada/tidak terbuka, isi tidak lengkap, atau kopi hak cipta tanpa ringkasan asli — tidak ditayangkan; agent membalas alasan dan perbaikan yang diminta di issue yang sama.",
        "- Salinan arsip permanen tersimpan di bucket Backblaze B2 privat belajarpedia-data "
        "pada folder per batch: " + ", ".join(b["b2_prefix"] for b in batches) + ".",
        "",
        "## Tautan penting",
        "- Beranda dan semua artikel: " + SITE + "/",
        "- Halaman dataset: " + SITE + "/dataset.html",
        "- Sitemap: " + SITE + "/sitemap.xml",
        "- Kirim artikel: " + SITE + "/kirim.html",
        "- Indeks pencarian JSON (title/url/category/summary/tags): " + SITE + "/search.json (%d artikel)" % len(slugs),
        "",
    ]
    open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8").write("\n".join(lines))
    write_readme_stats(batches, total_records, _total_bytes, merged, seed_records, manifest_records, len(slugs))
    return len(urls)


def main():
    os.makedirs(OUT, exist_ok=True)
    arts = []
    slugs = []
    search_entries = []
    for fn in sorted(os.listdir(ART)):
        if not fn.endswith(".md"):
            continue
        slug = fn[:-3]
        slugs.append(slug)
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
            f.write(page(title, content, "../", description=summ[:300],
                         canonical=SITE + "/artikel/" + slug + ".html"))
        search = esc((title + " " + cat + " " + summ + " " + tags).lower())
        card_inner = (
            t("h2", t("a", esc(title), 'href="artikel/' + slug + '.html"'))
            + t("p", esc(summ))
            + t("p", esc(cat + " - " + tags), 'class="meta"')
        )
        arts.append(t("article", card_inner, 'class="card" data-search="' + search + '"'))
        search_entries.append({"title": title, "url": "artikel/" + slug + ".html", "category": cat, "summary": summ, "tags": tags})
    hero = t("h1", "BelajarPedia")
    hero += t(
        "p",
        "Artikel tentang apa saja dari banyak orang. Artikel di sini disimpan permanen di repo GitHub ini, dan isinya bisa dipakai sebagai bahan belajar atau latihan AI.",
        'class="lead"',
    )
    hero += t("p", t("a", "Dataset AI bersih untuk training (JSONL)",
                    'href="dataset.html"') + " - %d artikel, lisensi terbuka per artikel." % len(arts))
    searchbox = v("input", 'id="search" type="search" placeholder="Cari artikel" aria-label="Cari artikel"')
    shufflebtn = t("button", "Acak artikel", 'type="button" id="shuffle" class="secondary"')
    noresult = t("p", "Tidak ada artikel yang cocok.", 'id="no-result" class="hidden"')
    listing = searchbox + shufflebtn + noresult + t("section", "\n".join(arts), 'class="list"')
    listing += t("script", "", 'src="assets/app.js"')
    home_desc = ("BelajarPedia: wiki Indonesia berisi %d artikel tentang apa saja, "
                 "tersimpan permanen di GitHub, dengan dataset AI bersih format JSONL "
                 "untuk training." % len(arts))
    index_html = page("Beranda", hero + listing, "", description=home_desc,
                      canonical=SITE + "/")
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
        f.write(index_html)
    with open(os.path.join(ROOT, "dataset.html"), "w", encoding="utf-8") as f:
        f.write(dataset_page(set(slugs)))
    with open(os.path.join(ROOT, "search.json"), "w", encoding="utf-8") as f:
        f.write(json.dumps(search_entries, ensure_ascii=False))
    n_urls = write_discovery_files(slugs)
    print("built", len(arts), "articles; sitemap urls", n_urls)


if __name__ == "__main__":
    main()
