# BelajarPedia

Website wiki putih bersih ala Wikipedia, online publik lewat GitHub Pages.
Orang bisa membaca, mencari, dan mengirim artikel tentang apa saja.
Kumpulan artikelnya disimpan permanen dan bisa dipakai sebagai bahan latihan AI.

## Alamat

- Website: https://nontiss.github.io/belajarpedia/
- Repo: https://github.com/nontiss/belajarpedia

## Tempat simpan

- **GitHub = website dan tempat simpan sendiri.** Halaman web, pencarian, artikel teks (.md di folder `articles/`), dan lampiran (folder `uploads/`) semua tinggal di repo ini, permanen dengan riwayat Git. Tidak memakai website orang lain.
- **Upload orang masuk ke repo ini.** Artikel baru masuk ke `articles/`. Batas per file mengikuti batas GitHub: upload lewat web 25MB per file, lewat git push 100MB per file.
- **Backblaze B2 = tempat lampiran besar.** Bucket privat `belajarpedia-data` (endpoint `s3.us-east-005.backblazeb2.com`) menampung salinan lampiran di folder `pending/`, lalu `published/` setelah diperiksa pemilik. Batas aman otomatis: total bucket berhenti di 9 GiB (di bawah jatah gratis 10GB pertama B2), maksimal 50 MiB per file. Bucket tetap privat dan tidak dibuka untuk publik; kunci B2 hanya disimpan sebagai GitHub Actions secrets (`B2_KEY_ID`, `B2_APPLICATION_KEY`), tidak pernah ditulis di repo atau halaman web.

## Cara orang upload artikel

1. Buka halaman **Kirim Artikel** di website.
2. Isi judul, kategori, ringkasan, kata kunci, dan isi artikel.
3. Tekan tombol unduh, file `.md` artikel akan terunduh.
4. Di GitHub, buka folder `articles`, tekan **Add file - Upload files**, pilih file `.md` itu, lalu **Commit**.
5. Halaman artikelnya dibuat otomatis oleh GitHub Actions (workflow Build Wiki). Website berubah sendiri dalam beberapa menit setelah file .md masuk.

Cara lain tanpa upload file: pakai tombol **Kirim juga lewat GitHub Issue** yang muncul setelah form dikirim. Isi artikelnya masuk sebagai issue, lalu pemilik menerbitkannya jadi artikel.

File lampiran kecil bisa ditaruh di folder `uploads/` lewat GitHub web (batas upload web GitHub 25MB per file) atau lewat git push (batas per file GitHub 100MB).

Lampiran besar lewat alur B2:

1. Di halaman Kirim Artikel, isi form lalu tekan tombol GitHub Issue. Judul issue otomatis diawali `Upload B2:` dan isinya sudah terisi artikelmu.
2. Di halaman issue GitHub, lampirkan filemu (tombol attach/klip atau seret file), lalu Submit. Kamu perlu akun GitHub gratis untuk langkah ini.
3. Workflow GitHub Actions `Upload ke B2` berjalan sendiri: ia mengunduh lampiran dari issue, memeriksa jenis file dan batas aman 9 GiB total bucket, lalu menyalinnya ke `pending/<nomor-issue>/` di bucket B2 dan membalas hasilnya di issue itu.
4. Setelah pemilik memeriksa file di B2, pemilik memindahkannya dengan menjalankan workflow `Upload ke B2` secara manual (tab Actions > Run workflow, mode `pindah`, isi nomor issue). File berpindah ke `published/<nomor-issue>/`, barulah dianggap terbit.

## Menulis artikel baru langsung di repo

Buat satu file `.md` per artikel di folder `articles/`. Formatnya:

```
---
title: Judul Artikel
category: Kategori
summary: Ringkasan satu kalimat.
tags: kata1, kata2
---

Paragraf pembuka artikel.

## Subjudul

- Poin satu
- Poin dua
```

Lalu jalankan:

```
python3 build.py
git add -A
git commit -m "Tambah artikel: Judul Artikel"
git push
```


## Dataset bersih 1000 artikel (batch pertama)

Di samping 6 artikel awal, repo ini sekarang berisi **tepat 1000 artikel baru** yang sudah dibersihkan, dari sumber terbuka yang boleh dipakai ulang. Komposisinya:

- Wikipedia Bahasa Indonesia (dump resmi Wikimedia): 760 artikel
- Wikisource Bahasa Indonesia / buku terbuka (dump resmi Wikimedia): 140 artikel
- Project Gutenberg / buku domain publik (per bab): 60 artikel
- Wikibuku Bahasa Indonesia (dump resmi Wikimedia): 25 artikel
- Wikikutip Bahasa Indonesia (dump resmi Wikimedia): 10 artikel
- Aplikasi Wiki latihan AI milik pemilik: 5 artikel

Total ditolak gerbang cleaning per sumber (tercatat di `dataset/manifest.json`): Gutenberg 26, Wikisource 864, Wikibuku 693, Wikikutip 4310, Wikipedia Indonesia 1738. Sumber yang **dilewati** karena lisensinya tidak jelas atau tidak cocok: YouTube (hanya transkrip milik sendiri/berlisensi terbuka yang boleh dipakai; batch ini tidak menemukan yang cocok), OpenStax (CC BY, PDF besar tidak diunduh di batch ini), dan website umum tanpa lisensi jelas (tidak di-scrape).

### Gerbang cleaning yang terbukti jalan di semua sumber

Setiap artikel melewati satu gerbang yang sama sebelum diterima: normalisasi Unicode NFKC dan spasi, buang HTML/wikitext/template/tabel/link/kategori/nav dan caption berkas, buang baris boilerplate (cookie, kebijakan privasi, iklan, lisensi Gutenberg), saring email/telepon/kartu/secret/PII, konten dewasa dan judi, buang stub/daftar/disambiguasi/tanggal, buang teks rusak dan sampah OCR, lalu buang duplikat judul, duplikat isi persis, dan near-duplicate (shingle 5 kata). Tiap artikel menyimpan provenance lengkap: `source_type`, `source_url`, lisensi, dan atribusi.

### Lisensi

- Wikipedia, Wikisource, Wikibuku, Wikikutip: **CC BY-SA 4.0** (atribusi tercantum di kaki tiap artikel)
- Project Gutenberg: **domain publik**
- Aplikasi Wiki latihan AI: **milik pemilik**

### Pakai untuk training AI

- `dataset/dataset.jsonl` — satu baris JSON per artikel dengan field `id`, `title`, `text`, `source`, `source_type`, `source_url`, `license`, `attribution`. Ukuran 15.916.838 byte.
- `dataset/manifest.json` — hitungan per sumber (diterima, ditolak + alasannya, contoh artikel lolos), sha256, dan ukuran tiap artikel.
- Salinan permanen yang sama juga tersimpan di bucket B2 `belajarpedia-data` folder `published/dataset-1000/` lewat workflow `Upload ke B2` mode `dataset`. Total bucket tetap jauh di bawah batas gratis 10GB pertama (batas aman otomatis 9 GiB).
- Generatornya: `.github/scripts/make_wiki_1000.py` (streaming dump resmi, tidak mengunduh dump penuh ke disk).

## Struktur

- `index.html` - halaman utama dengan pencarian artikel
- `artikel/` - halaman tiap artikel (hasil build)
- `articles/` - sumber artikel .md, disimpan permanen di repo
- `kirim.html` - form kirim artikel untuk upload orang
- `uploads/` - lampiran kecil
- `assets/` - css dan javascript
- `build.py` - membangun halaman dari articles/*.md
- `dataset/` - dataset.jsonl + manifest.json untuk training AI (batch 1000 artikel bersih)

## Mengirim artikel (publik)

Lewat halaman [Cara Menulis dan Mengirim Artikel](https://nontiss.github.io/belajarpedia/kirim.html): formnya membuka GitHub Issue terisi-otomatis memakai template `.github/ISSUE_TEMPLATE/artikel-baru.md` (judul, kategori, ringkasan, isi Markdown, URL sumber, pernyataan lisensi). Agent memeriksa setiap kiriman — lisensi, kebersihan teks berulang kali, dan anti-dobel — sebelum menjadi artikel, masuk dataset JSONL, dan disalin arsipnya ke B2. Alur lengkapnya di `docs/alur-kiriman-publik.md`. Situs statis ini tidak menyimpan token apa pun; publik mengirim lewat Issue, bukan menulis langsung ke repo/B2.
