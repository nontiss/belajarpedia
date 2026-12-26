#!/usr/bin/env python3
"""Build exactly N new BelajarPedia articles from clearly reusable sources.

Sources (mixed): owner's Wabi app articles, Project Gutenberg public-domain
books (split by chapter), Wikisource Indonesia dump, Wikibooks Indonesia
dump, Wikiquote Indonesia dump, and Indonesian Wikipedia dump as filler.
All sources are streams or small texts; nothing copyrighted is scraped.
Each record carries source_type, source_url, license and attribution.
Output: one Markdown file per article, one JSONL dataset shard, manifest.
"""
import argparse
import bz2
import hashlib
import html as htmlmod
import json
import os
import re
import subprocess
import sys
import unicodedata
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter
from datetime import datetime, timezone

LICENSE_CC = "CC BY-SA 4.0"
DROP_SECTION_TITLES = {
    "referensi", "pranala luar", "bibliografi", "daftar pustaka",
    "lihat pula", "catatan", "rujukan", "sumber",
    "references", "external links", "bibliography", "see also",
    "notes", "further reading", "gallery", "sources",
}
BAD_TITLE_PREFIXES = {
    "pembicaraan", "wikipedia", "bantuan", "templat", "berkas", "file",
    "khusus", "kategori", "pengguna", "mediawiki", "istilah", "daftar",
    "senarai",
}
MONTHS = ["januari", "februari", "maret", "april", "mei", "juni", "juli",
          "agustus", "september", "oktober", "november", "desember"]
DATE_TITLE_RE = re.compile(r"^\d{1,2}\s+(" + "|".join(MONTHS) + r")$", re.I)
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
URL_RE = re.compile(r"https?://\S+")
SECRET_RE = re.compile(r"(api[_-]?key|access[_-]?token|password\s*[:=]|secret\s*[:=])", re.I)
STUB_RE = re.compile(r"\{\{\s*[^{}|]*\b(stub|rintisan)\b", re.I)
BAD_CONTENT_RE = re.compile(r"\b(pornografi|bokep|video porno|situs dewasa|konten dewasa|judi online|slot gacor|kasino online|pinjaman online ilegal)\b", re.I)
PHONE_RE = re.compile(r"(\+?62|0)8[1-9][\d\s\-]{6,}\d|\b\d{3}[\-. ]\d{3,4}[\-. ]\d{4}\b")
CARD_RE = re.compile(r"\b(?:\d[ -]?){13,19}\b")
BOILERPLATE_RE = re.compile(r"(kebijakan privasi|syarat dan ketentuan|kami menggunakan cookie|cookie ini|pasang iklan|berlangganan sekarang|subscribe sekarang|klik di sini untuk berlangganan|hak cipta dilindungi undang-undang|project gutenberg e-book|project gutenberg license|end of the project gutenberg)", re.I)


def strip_templates(s):
    out = []
    i = 0
    n = len(s)
    while i < n:
        if s.startswith("{{", i):
            depth = 0
            j = i
            while j < n:
                if s.startswith("{{", j):
                    depth += 1
                    j += 2
                elif s.startswith("}}", j):
                    depth -= 1
                    j += 2
                    if depth == 0:
                        break
                else:
                    j += 1
            out.append(" ")
            i = j
        else:
            out.append(s[i])
            i += 1
    return "".join(out)


def remove_file_links(s):
    out = []
    i = 0
    n = len(s)
    while i < n:
        if s.startswith("[[", i):
            head = s[i + 2:i + 24].lower()
            if any(head.lstrip().startswith(w) for w in ("berkas:", "berkas :", "file:", "file :", "image:", "image :", "gambar:", "gambar :")):
                depth = 0
                j = i
                while j < n:
                    if s.startswith("[[", j):
                        depth += 1
                        j += 2
                    elif s.startswith("]]", j):
                        depth -= 1
                        j += 2
                        if depth == 0:
                            break
                    else:
                        j += 1
                out.append(" ")
                i = j
                continue
        out.append(s[i])
        i += 1
    return "".join(out)


def clean_inline(s):
    s = s.replace("'''", " ").replace("''", " ").replace("**", " ")
    s = s.replace("`", " ")
    s = re.sub(r"\[(\d+)\]", " ", s)
    s = URL_RE.sub(" ", s)
    return re.sub(r"\s+", " ", s).strip(" \t\r\n|")


def extract_categories(wikitext):
    cats = []
    for m in re.finditer(r"\[\[(?:Kategori|Category):([^\]|]+)(?:\|[^\]]*)?\]\]", wikitext, re.I):
        c = clean_inline(m.group(1)).strip()
        if c and c not in cats:
            cats.append(c)
    return cats


def clean_wikitext(wikitext):
    s = wikitext or ""
    cats = extract_categories(s)
    s = re.sub(r"<!--.*?-->", " ", s, flags=re.S)
    s = re.sub(r"<nowiki>(.*?)</nowiki>", r"\1", s, flags=re.S | re.I)
    s = re.sub(r"<(math|gallery|source|syntaxhighlight|templatedata|ref|references?)\b[^>]*>.*?</\1>", " ", s, flags=re.S | re.I)
    s = re.sub(r"<(ref|references?)\b[^>]*/>", " ", s, flags=re.I)
    s = re.sub(r"\{\|.*?\|\}", " ", s, flags=re.S)
    s = remove_file_links(s)
    s = strip_templates(s)
    s = re.sub(r"\[\[(?:Berkas|File|Image|Gambar)\s*:[^\]]*\]\]", " ", s, flags=re.I)
    s = re.sub(r"\[\[(?:Kategori|Category):[^\]]*\]\]", " ", s, flags=re.I)
    for _ in range(3):
        s = re.sub(r"\[\[#[^\]]*\]\]", " ", s)
        s = re.sub(r"\[\[([^|\]]+)\|([^\]]+)\]\]", r"\2", s)
        s = re.sub(r"\[\[([^\]]+)\]\]", lambda m: m.group(1).split("#")[0], s)
    s = re.sub(r"\[(https?://[^\s\]]+)\s+([^\]]+)\]", r"\2", s)
    s = re.sub(r"\[https?://[^\]]+\]", " ", s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = htmlmod.unescape(s)
    lines = []
    skipping = False
    for raw in s.splitlines():
        line = raw.strip()
        if not line or line.startswith("{|") or line.startswith("|}"):
            continue
        hm = re.match(r"^(={1,6})\s*(.+?)\s*=+\s*$", line)
        if hm:
            title = clean_inline(hm.group(2))
            if title.lower() in DROP_SECTION_TITLES:
                skipping = True
                continue
            skipping = False
            if title:
                lines.append("## " + title)
            continue
        if skipping:
            continue
        if line.startswith("|") and not re.match(r"^[*#]", line):
            continue
        if re.match(r"^[*#;:\-]\s*", line):
            content = clean_inline(re.sub(r"^[*#;:\-\u2022]+\s*", "", line))
            if content and len(content) > 1:
                lines.append("- " + content)
        else:
            content = clean_inline(line)
            while content.endswith("]]"):
                content = content[:-2].strip()
            if content and len(content) > 1 and not re.fullmatch(r"[\W_]+", content):
                lines.append(content)
    return lines, cats


def body_stats(lines):
    paras = [l for l in lines if l and not l.startswith("## ") and not l.startswith("- ")]
    heads = [l for l in lines if l.startswith("## ")]
    lists = [l for l in lines if l.startswith("- ")]
    text = "\n".join(lines)
    return {
        "chars": len(text),
        "words": len(text.split()),
        "paragraphs": len(paras),
        "headings": len(heads),
        "list_ratio": (len(lists) / max(1, len(lines))),
        "text": text,
        "first_para": paras[0] if paras else "",
    }


def norm_title(t):
    t = unicodedata.normalize("NFKC", t or "").lower().replace("_", " ")
    t = re.sub(r"[^a-z0-9]+", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def slugify(title, fallback):
    t = unicodedata.normalize("NFKD", title or "")
    t = t.encode("ascii", "ignore").decode("ascii").lower()
    t = re.sub(r"[^a-z0-9]+", "-", t).strip("-")
    t = re.sub(r"-{2,}", "-", t)[:90].strip("-")
    return t or fallback


def one_line(s, limit=240):
    s = re.sub(r"\s+", " ", s or "").strip()
    if len(s) <= limit:
        return s
    cut = s[:limit]
    pos = max(cut.rfind(". "), cut.rfind("! "), cut.rfind("? "))
    return (cut[:pos + 1] if pos > 80 else cut).strip()


def pick_category(cats):
    bad_words = ("stub", "rintisan", "semua halaman", "halaman yang dilindungi")
    for c in cats:
        cl = c.lower()
        if len(c) <= 60 and not any(b in cl for b in bad_words):
            return c
    return cats[0][:60] if cats else "Ensiklopedia"


def bad_content(text):
    return bool(EMAIL_RE.search(text) or PHONE_RE.search(text) or CARD_RE.search(text) or SECRET_RE.search(text) or BAD_CONTENT_RE.search(text))


def normalize_text(txt):
    txt = unicodedata.normalize("NFKC", txt or "")
    txt = "".join(ch for ch in txt if unicodedata.category(ch)[0] != "C" or ch in "\n\t ")
    txt = txt.replace("\u200b", "").replace("\ufeff", "")
    return txt


def clean_lines(lines):
    out = []
    for raw in lines or []:
        line = normalize_text(str(raw))
        line = htmlmod.unescape(line)
        line = strip_templates(line)
        line = re.sub(r"\[\[([^|\]]+)\|([^\]]+)\]\]", r"\2", line)
        line = re.sub(r"\[\[([^\]]+)\]\]", lambda m: m.group(1).split("#")[0], line)
        line = re.sub(r"<[^>]+>", " ", line)
        line = URL_RE.sub(" ", line)
        line = re.sub(r"\b_([^_\n]+)_\b", r"\1", line)
        line = line.replace("]]", " ").replace("[[", " ").replace("{{", " ").replace("}}", " ")
        while line.endswith("]]"):
            line = line[:-2].strip()
        line = re.sub(r"[ \t]+", " ", line).strip()
        if not line:
            continue
        if BOILERPLATE_RE.search(line):
            continue
        if line.startswith("- "):
            content = line[2:].strip()
            if content:
                out.append("- " + content)
        else:
            out.append(line)
    return out


def cleaning_gate(lines):
    text = "\n".join(lines)
    if "\ufffd" in text:
        return False, "teks_rusak_unicode"
    if len(text) < 500 or len(text.split()) < 80:
        return False, "stub_terlalu_pendek"
    if bad_content(text):
        return False, "pii_secret_atau_konten_bermasalah"
    letters = sum(1 for ch in text if ch.isalpha())
    nonspace = sum(1 for ch in text if not ch.isspace())
    if nonspace == 0 or letters / nonspace < 0.55:
        return False, "teks_rusak_atau_sampah_ocr"
    if len(re.findall(r"([A-Za-z])\1{6,}", text)) > 2:
        return False, "sampah_ocr_huruf_berulang"
    bp = [l for l in lines if BOILERPLATE_RE.search(l)]
    if lines and len(bp) / len(lines) > 0.2:
        return False, "boilerplate"
    return True, ''


class Writer:
    def __init__(self, outdir, dataset_path, existing_titles, existing_slugs):
        self.outdir = outdir
        self.dataset_path = dataset_path
        os.makedirs(outdir, exist_ok=True)
        os.makedirs(os.path.dirname(os.path.abspath(dataset_path)), exist_ok=True)
        self.seen_titles = {norm_title(t) for t in existing_titles}
        self.seen_hashes = set()
        self.seen_slugs = set(existing_slugs)
        self.counts = Counter()
        self.skipped = Counter()
        self.records = []
        self.seen_shingles = []
        self.shingle_index = {}
        self.shingle_sizes = []
        self.ds = open(dataset_path, "w", encoding="utf-8")

    def close(self):
        self.ds.close()

    def skip(self, reason):
        self.skipped[reason] += 1

    def try_add(self, rec):
        title = re.sub(r"\s+", " ", rec["title"]).strip()
        if not title:
            self.skip("judul_kosong")
            return False
        nt = norm_title(title)
        if nt in self.seen_titles:
            self.skip("duplikat_judul")
            return False
        body = clean_lines(rec["body_lines"])
        ok, reason = cleaning_gate(body)
        if not ok:
            self.skip(rec["source_type"] + ":" + reason)
            return False
        plain = "\n".join(body)
        if len(plain) < 2000 or len(plain.split()) < 250:
            self.skip(rec["source_type"] + ":kualitas_rendah")
            return False
        h = hashlib.sha256(re.sub(r"\s+", " ", plain.lower()).encode("utf-8")).hexdigest()
        if h in self.seen_hashes:
            self.skip("duplikat_isi")
            return False
        words80 = re.findall(r"[a-z0-9]+", plain.lower())[:80]
        shingles = {hash(" ".join(words80[i:i + 5])) for i in range(max(0, len(words80) - 4))}
        if shingles:
            overlap = Counter()
            for sh in shingles:
                for idx in self.shingle_index.get(sh, ()): 
                    overlap[idx] += 1
            for idx, inter in overlap.items():
                denom = max(1, min(len(shingles), self.shingle_sizes[idx]))
                if inter / denom > 0.55:
                    self.skip(rec["source_type"] + ":near_duplikat")
                    return False
        slug = slugify(title, "artikel-" + h[:10])
        base = slug
        n = 2
        while slug in self.seen_slugs:
            slug = "%s-%d" % (base, n)
            n += 1
        stats = body_stats(body)
        summary = rec.get("summary") or one_line(stats["first_para"])
        _sc = clean_lines([summary])
        summary = _sc[0] if _sc else summary
        category = (rec.get("category") or "Ensiklopedia").replace("\n", " ").strip()[:80]
        tags = []
        for t in (rec.get("tags") or []):
            tt = re.sub(r"[,#\n]+", " ", str(t)).strip().lower()
            if tt and tt not in tags:
                tags.append(tt)
        tags = tags[:5]
        footer = "Sumber: %s. Lisensi: %s." % (rec["attribution"], rec["license"])
        if rec.get("source_url"):
            footer += " Asal: " + rec["source_url"]
        fm = ["---", "title: " + title.replace("\n", " "),
              "category: " + category,
              "summary: " + summary.replace("\n", " "),
              "tags: " + ", ".join(tags), "---"]
        content = "\n".join(fm) + "\n\n" + "\n".join(body) + "\n\n" + footer + "\n"
        path = os.path.join(self.outdir, slug + ".md")
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        data = content.encode("utf-8")
        row = {"id": slug, "title": title, "text": plain,
               "source": rec["source_name"], "source_type": rec["source_type"],
               "source_url": rec.get("source_url", ""), "license": rec["license"],
               "attribution": rec["attribution"]}
        self.ds.write(json.dumps(row, ensure_ascii=False) + "\n")
        self.seen_titles.add(nt)
        self.seen_hashes.add(h)
        self.seen_shingles.append(shingles)
        self.shingle_sizes.append(len(shingles))
        idx_new = len(self.shingle_sizes) - 1
        for sh in shingles:
            self.shingle_index.setdefault(sh, []).append(idx_new)
        self.seen_slugs.add(slug)
        self.counts[rec["source_type"]] += 1
        self.records.append({
            "slug": slug, "title": title, "source_type": rec["source_type"],
            "source_url": rec.get("source_url", ""), "license": rec["license"],
            "attribution": rec["attribution"], "bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
            "chars": stats["chars"], "words": stats["words"]})
        return True


def qualify_xml(title, wikitext, cfg):
    """Return (lines, cats, stats) or (None, reason, None)."""
    t = re.sub(r"\s+", " ", (title or "")).strip()
    low = t.lower()
    first_word = re.split(r"[\s:]+", low)[0] if low else ""
    if first_word in BAD_TITLE_PREFIXES or t.startswith("Daftar "):
        return None, "prefix_dilarang", None
    if "(disambiguasi)" in low or DATE_TITLE_RE.match(t) or re.fullmatch(r"\d{3,4}", t):
        return None, "judul_daftar_atau_tanggal", None
    wt = wikitext or ""
    if re.match(r"^\s*#(REDIRECT|alihan)\b", wt, re.I):
        return None, "redirect", None
    if STUB_RE.search(wt):
        return None, "stub", None
    lines, cats = clean_wikitext(wt)
    st = body_stats(lines)
    if st["chars"] < cfg["min_chars"]:
        return None, "terlalu_pendek", None
    if st["words"] < cfg["min_words"]:
        return None, "kata_kurang", None
    if st["paragraphs"] < cfg["min_paragraphs"]:
        return None, "paragraf_kurang", None
    if st["headings"] < cfg["min_headings"]:
        return None, "tanpa_subjudul", None
    if st["list_ratio"] > cfg["max_list"]:
        return None, "kebanyakan_daftar", None
    if len(st["first_para"]) < cfg.get("min_first", 80):
        return None, "pembuka_pendek", None
    if bad_content(st["text"]):
        return None, "konten_bermasalah", None
    return lines, cats, st


def localname(tag):
    return tag.rsplit("}", 1)[-1]


def iter_pages(url):
    proc = subprocess.Popen(["curl", "-L", "--fail", "--silent", url], stdout=subprocess.PIPE)
    stream = bz2.BZ2File(proc.stdout)
    it = ET.iterparse(stream, events=("end",))
    root = None
    count = 0
    try:
        for _event, elem in it:
            if root is None:
                root = it.root
            if localname(elem.tag) != "page":
                continue
            data = {}
            for child in elem:
                name = localname(child.tag)
                if name == "title":
                    data["title"] = child.text or ""
                elif name == "ns":
                    data["ns"] = child.text or ""
                elif name == "id" and "pageid" not in data:
                    data["pageid"] = child.text or ""
                elif name == "revision":
                    for sub in child:
                        if localname(sub.tag) == "text":
                            data["text"] = sub.text or ""
            elem.clear()
            count += 1
            if root is not None and count % 1000 == 0:
                root.clear()
            yield data
    finally:
        try:
            proc.terminate()
        except Exception:
            pass


def process_xml(writer, url, cfg, quota, max_pages):
    if quota <= 0:
        return 0
    got = 0
    scanned = 0
    for page in iter_pages(url):
        scanned += 1
        if scanned > max_pages:
            break
        if str(page.get("ns", "")).strip() != "0":
            writer.skip(cfg["source_type"] + ":non_ns0")
            continue
        title = (page.get("title") or "").replace("_", " ")
        lines, cats_or_reason, st = qualify_xml(title, page.get("text", ""), cfg)
        if lines is None:
            writer.skip(cfg["source_type"] + ":" + str(cats_or_reason))
            continue
        cats = cats_or_reason or []
        category = pick_category(cats)
        tags = []
        for c in cats[:3]:
            tags.append(c.lower())
        for w in re.findall(r"[A-Za-z]{5,}", title.lower())[:3]:
            if w not in tags:
                tags.append(w)
        source_url = cfg["url_base"] + title.replace(" ", "_")
        rec = {
            "title": title, "body_lines": lines, "category": cfg.get("category") or category,
            "tags": tags, "summary": one_line(st["first_para"]),
            "source_type": cfg["source_type"], "source_name": cfg["source_name"],
            "source_url": source_url, "license": LICENSE_CC,
            "attribution": cfg["attribution"],
        }
        if writer.try_add(rec):
            got += 1
            if got % 25 == 0:
                print("progress %s: %d (scanned %d)" % (cfg["source_type"], got, scanned), flush=True)
            if got >= quota:
                break
    print("selesai %s: got=%d scanned=%d" % (cfg["source_type"], got, scanned), flush=True)
    return got


GUTENBERG_BOOKS = [
    (11, "Alice's Adventures in Wonderland", "Lewis Carroll"),
    (35, "The Time Machine", "H. G. Wells"),
    (120, "Treasure Island", "Robert Louis Stevenson"),
    (244, "A Study in Scarlet", "Arthur Conan Doyle"),
    (1661, "The Adventures of Sherlock Holmes", "Arthur Conan Doyle"),
    (84, "Frankenstein", "Mary Shelley"),
    (1342, "Pride and Prejudice", "Jane Austen"),
]
CHAPTER_RE = re.compile(r"^\s*(CHAPTER|Chapter|LETTER|Letter)\s+([IVXLCDM\d]+)\b\.?\s*(.{0,60})$")


def fetch_gutenberg(book_id):
    urls = [
        "https://www.gutenberg.org/files/%d/%d-0.txt" % (book_id, book_id),
        "https://www.gutenberg.org/cache/epub/%d/pg%d.txt" % (book_id, book_id),
    ]
    last = None
    for u in urls:
        try:
            r = subprocess.run(
                ["curl", "-k", "-L", "--fail", "--silent", "--show-error", "--max-time", "90", u],
                capture_output=True, timeout=100)
            if r.returncode == 0 and r.stdout:
                return r.stdout.decode("utf-8", "replace")
            last = r.stderr.decode("utf-8", "replace")[:500]
        except Exception as e:
            last = e
    raise RuntimeError("gagal ambil Gutenberg %s: %s" % (book_id, last))


def reflow_paragraphs(text):
    out = []
    for para in re.split(r"\n\s*\n", text):
        p = re.sub(r"\s+", " ", para).strip()
        p = re.sub(r"^[\*\s_]+|[\*\s_]+$", "", p)
        if len(p) >= 40:
            out.append(p)
    return out


def gutenberg_segments(text):
    m = re.search(r"\*\*\* START OF THE PROJECT GUTENBERG EBOOK[^\n]*\n", text)
    body = text[m.end():] if m else text
    m2 = re.search(r"\n\*\*\* END OF THE PROJECT GUTENBERG EBOOK", body)
    if m2:
        body = body[:m2.start()]
    lines = body.splitlines()
    heads = []
    for idx, line in enumerate(lines):
        mm = CHAPTER_RE.match(line)
        if mm:
            heads.append((idx, line.strip()))
    segments = []
    if len(heads) >= 3:
        for k, (idx, htitle) in enumerate(heads):
            end = heads[k + 1][0] if k + 1 < len(heads) else len(lines)
            segments.append((htitle, "\n".join(lines[idx + 1:end])))
    else:
        paras = reflow_paragraphs(body)
        cur = []
        cur_len = 0
        part = 1
        for p in paras:
            cur.append(p)
            cur_len += len(p)
            if cur_len >= 12000:
                segments.append(("Bagian %d" % part, "\n\n".join(cur)))
                part += 1
                cur = []
                cur_len = 0
        if cur:
            segments.append(("Bagian %d" % part, "\n\n".join(cur)))
    return segments


def process_gutenberg(writer, quota):
    got = 0
    for book_id, book_title, author in GUTENBERG_BOOKS:
        if got >= quota:
            break
        try:
            text = fetch_gutenberg(book_id)
        except Exception as e:
            writer.skipped["gutenberg:gagal_unduh"] += 1
            print("gagal gutenberg", book_id, e, flush=True)
            continue
        for seg_title, seg_text in gutenberg_segments(text):
            if got >= quota:
                break
            paras = reflow_paragraphs(seg_text)
            joined = "\n".join(paras)
            st = body_stats(paras)
            if st["chars"] < 2500 or st["words"] < 400 or st["paragraphs"] < 3 or bad_content(joined):
                writer.skip("gutenberg_buku:tidak_lolos")
                continue
            body = []
            if seg_title and not seg_title.startswith("Bagian"):
                body.append("## " + seg_title)
            body.extend(paras)
            title = "%s - %s" % (book_title, seg_title)
            rec = {
                "title": title, "body_lines": body, "category": "Buku domain publik",
                "tags": ["buku", "domain publik", author.lower()],
                "summary": one_line(paras[0]) if paras else "",
                "source_type": "gutenberg_buku",
                "source_name": "Project Gutenberg nomor %d" % book_id,
                "source_url": "https://www.gutenberg.org/ebooks/%d" % book_id,
                "license": "Domain publik (Public Domain)",
                "attribution": "Project Gutenberg (domain publik), penulis %s" % author,
            }
            if writer.try_add(rec):
                got += 1
        print("gutenberg selesai buku %s: total %d" % (book_title, got), flush=True)
    return got


def md_to_lines(md):
    lines = []
    for raw in (md or "").splitlines():
        line = raw.strip()
        if not line:
            continue
        line = line.replace("**", "")
        if line.startswith("#"):
            title = line.lstrip("#").strip()
            if title:
                lines.append("## " + title)
        elif line.startswith("- "):
            lines.append(line)
        else:
            lines.append(line)
    return lines


def process_own(writer, own_json_path):
    got = 0
    if not own_json_path or not os.path.exists(own_json_path):
        writer.skipped["app_sendiri:file_tidak_ada"] += 1
        return 0
    with open(own_json_path, encoding="utf-8") as f:
        items = json.load(f)
    for it in items:
        body = md_to_lines(it.get("bodyMarkdown", ""))
        lat = md_to_lines(it.get("latihanMarkdown", ""))
        if lat:
            body.append("## Contoh latihan")
            body.extend(lat)
        if bad_content("\n".join(body)):
            writer.skip("app_sendiri:konten_bermasalah")
            continue
        rec = {
            "title": it.get("title", ""), "body_lines": body,
            "category": it.get("category") or "Latihan AI",
            "tags": it.get("tags") or ["latihan ai"],
            "summary": it.get("summary") or "",
            "source_type": "app_sendiri",
            "source_name": "Aplikasi Wiki latihan AI (Wabi, milik pemilik)",
            "source_url": "", "license": "Milik pemilik (BelajarPedia)",
            "attribution": "Aplikasi Wiki latihan AI milik pemilik di Wabi",
        }
        if writer.try_add(rec):
            got += 1
    return got


def read_existing(existing_dir):
    titles = []
    slugs = set()
    if existing_dir and os.path.isdir(existing_dir):
        for fn in sorted(os.listdir(existing_dir)):
            if not fn.endswith(".md"):
                continue
            slugs.add(fn[:-3])
            try:
                head = open(os.path.join(existing_dir, fn), encoding="utf-8").read(2000)
            except Exception:
                continue
            for line in head.splitlines():
                if line.lower().startswith("title:"):
                    titles.append(line.split(":", 1)[1].strip())
                    break
    return titles, slugs


SKIPPED_SOURCES = [
    {"source": "YouTube pemilik dan lainnya",
     "reason": "tidak ditemukan transkrip yang jelas boleh dipakai ulang dan cocok menjadi artikel dalam batch ini; konten berhak cipta tidak disalin"},
    {"source": "OpenStax",
     "reason": "lisensi CC BY jelas, tetapi PDF buku besar tidak diunduh dalam batch ini demi batas ukuran dan waktu; porsi buku dipenuhi Wikisource, Gutenberg, dan Wikibooks"},
    {"source": "Website umum tanpa lisensi jelas",
     "reason": "dilewati dan tidak di-scrape atau direpublish"},
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--dataset", required=True)
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--existing-dir", default="articles")
    ap.add_argument("--own-json", default="")
    ap.add_argument("--target", type=int, default=1000)
    ap.add_argument("--wikisource-quota", type=int, default=140)
    ap.add_argument("--gutenberg-quota", type=int, default=60)
    ap.add_argument("--wikibooks-quota", type=int, default=25)
    ap.add_argument("--wikiquote-quota", type=int, default=10)
    ap.add_argument("--max-pages", type=int, default=700000)
    args = ap.parse_args()

    titles, slugs = read_existing(args.existing_dir)
    writer = Writer(args.out_dir, args.dataset, titles, slugs)
    try:
        process_own(writer, args.own_json)
        process_gutenberg(writer, args.gutenberg_quota)

        dump_base = "https://dumps.wikimedia.org/%s/latest/%s-latest-pages-articles-multistream.xml.bz2"
        process_xml(writer, dump_base % ("idwikisource", "idwikisource"), {
            "source_type": "wikisource_buku",
            "source_name": "Wikisource Bahasa Indonesia (dump resmi Wikimedia, 1 Desember 2026)",
            "attribution": "Wikisource Bahasa Indonesia (dump resmi Wikimedia)",
            "url_base": "https://id.wikisource.org/wiki/",
            "category": "Buku terbuka",
            "min_chars": 2200, "min_words": 330, "min_paragraphs": 4,
            "min_headings": 0, "max_list": 0.40, "min_first": 40,
        }, args.wikisource_quota, 300000)

        process_xml(writer, dump_base % ("idwikibooks", "idwikibooks"), {
            "source_type": "wikibooks",
            "source_name": "Wikibuku Bahasa Indonesia (dump resmi Wikimedia, 1 Desember 2026)",
            "attribution": "Wikibuku Bahasa Indonesia (dump resmi Wikimedia)",
            "url_base": "https://id.wikibooks.org/wiki/",
            "category": "Buku pelajaran",
            "min_chars": 1800, "min_words": 260, "min_paragraphs": 3,
            "min_headings": 0, "max_list": 0.35, "min_first": 60,
        }, args.wikibooks_quota, 300000)

        process_xml(writer, dump_base % ("idwikiquote", "idwikiquote"), {
            "source_type": "wikiquote",
            "source_name": "Wikikutip Bahasa Indonesia (dump resmi Wikimedia, 1 Desember 2026)",
            "attribution": "Wikikutip Bahasa Indonesia (dump resmi Wikimedia)",
            "url_base": "https://id.wikiquote.org/wiki/",
            "category": "Kutipan",
            "min_chars": 1800, "min_words": 260, "min_paragraphs": 4,
            "min_headings": 0, "max_list": 0.30, "min_first": 60,
        }, args.wikiquote_quota, 300000)

        have = sum(writer.counts.values())
        remaining = args.target - have
        print("sebelum wikipedia id: %d, sisa %d" % (have, remaining), flush=True)
        if remaining > 0:
            process_xml(writer, dump_base % ("idwiki", "idwiki"), {
                "source_type": "wikipedia_id",
                "source_name": "Wikipedia Bahasa Indonesia (dump resmi Wikimedia, 1 Desember 2026)",
                "attribution": "Wikipedia Bahasa Indonesia (dump resmi Wikimedia)",
                "url_base": "https://id.wikipedia.org/wiki/",
                "category": "",
                "min_chars": 1700, "min_words": 250,
                "min_paragraphs": 3, "min_headings": 1,
                "max_list": 0.35, "min_first": 80,
            }, remaining, args.max_pages)
    finally:
        writer.close()

    total = sum(writer.counts.values())
    ds_bytes = os.path.getsize(args.dataset)
    ds_sha = hashlib.sha256(open(args.dataset, "rb").read()).hexdigest()
    arts_bytes = sum(r["bytes"] for r in writer.records)
    per_source = {}
    for src, cnt in writer.counts.items():
        per_source[src] = {"accepted": cnt, "rejected_total": 0, "rejected_reasons": {},
                           "examples": [{"slug": r["slug"], "title": r["title"]} for r in writer.records if r["source_type"] == src][:3]}
    for key, cnt in writer.skipped.items():
        if ":" in key:
            src, reason = key.split(":", 1)
        else:
            src, reason = "lainnya", key
        entry = per_source.setdefault(src, {"accepted": 0, "rejected_total": 0, "rejected_reasons": {}, "examples": []})
        entry["rejected_total"] += cnt
        entry["rejected_reasons"][reason] = cnt
    manifest = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "target": args.target,
        "total_new_articles": total,
        "counts_per_source": dict(writer.counts),
        "per_source": per_source,
        "cleaning_gate": "unicode NFKC + buang HTML/template/link/kategori/nav, buang baris boilerplate (cookie/kebijakan privasi/iklan/lisensi Gutenberg), saring email/telepon/kartu/secret/PII, konten dewasa/judi, stub (di bawah ambang per sumber), teks rusak/sampah OCR, duplikat judul+isi persis, near-duplicate shingle 5-kata",
        "skipped_reasons": dict(writer.skipped),
        "skipped_sources": SKIPPED_SOURCES,
        "existing_articles_excluded": len(titles),
        "articles_total_bytes": arts_bytes,
        "dataset": {"path": os.path.basename(args.dataset), "bytes": ds_bytes, "sha256": ds_sha,
                    "format": "JSONL: id,title,text,source,source_type,source_url,license,attribution"},
        "records": writer.records,
    }
    with open(args.manifest, "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    print("TOTAL", total, dict(writer.counts), "dataset_bytes", ds_bytes, "articles_bytes", arts_bytes, flush=True)
    if total != args.target:
        print("BELUM TEPAT TARGET", flush=True)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
