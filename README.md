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
2. Isi judul, kategori, ringkasan, kata kunci, isi artikel, URL sumber, dan pernyataan lisensi.
3. Tekan **Kirim lewat GitHub Issue (terisi otomatis)**, lalu tekan Submit di GitHub (butuh akun GitHub gratis). Kirimanmu masuk sebagai Issue berstatus **pending** (antrean pemeriksaan) — belum tayang, dan tidak pernah menulis langsung ke `articles/`, dataset terbit, atau B2 `published/`.
4. Agent pusat yang aktif membersihkan dan merapikan kirimanmu dari Issue pending itu: markup/boilerplate/sampah dibuang, struktur heading dan paragraf dibetulkan, ringkasan pembuka yang langsung menjawab ditulis, kategori/tag/slug dirapikan, lisensi + URL sumber + atribusi dicek dan dilengkapi dari isi kiriman, dan anti-dobel slug/judul/isi dijalankan berulang kali.
5. Hanya bila versi rapian itu memenuhi semua syarat, agent pusat menerbitkannya (file `.md` di `articles/` + HTML statis tanpa JS + JSONL/Markdown/manifest, lampiran B2 dipindah `pending/` ke `published/`) dan membalas tautan live di Issue yang sama. Yang tidak bisa dirapikan menjadi lolos — dobel total, lisensi tidak ada/tidak terbuka, isi tidak lengkap, atau kopi hak cipta tanpa ringkasan asli — tidak ditayangkan; agent membalas alasan jujur dan apa yang harus diperbaiki di Issue yang sama, dan situs live tidak berubah.

Menulis file `.md` langsung ke folder `articles/` lewat GitHub web hanya untuk pemilik/agent pusat setelah semua gate lolos, bukan jalur kiriman publik. Halaman artikelnya kemudian dibuat oleh GitHub Actions (workflow Build Wiki).

File lampiran kecil bisa ditaruh di folder `uploads/` lewat GitHub web (batas upload web GitHub 25MB per file) atau lewat git push (batas per file GitHub 100MB).

Lampiran besar lewat alur B2:

1. Di halaman Kirim Artikel, isi form lalu tekan tombol GitHub Issue. Judul issue otomatis diawali `Upload B2:` dan isinya sudah terisi artikelmu.
2. Di halaman issue GitHub, lampirkan filemu (tombol attach/klip atau seret file), lalu Submit. Kamu perlu akun GitHub gratis untuk langkah ini.
3. Workflow GitHub Actions `Upload ke B2` berjalan sendiri: ia mengunduh lampiran dari issue, memeriksa jenis file dan batas aman 9 GiB total bucket, lalu menyalinnya ke `pending/<nomor-issue>/` di bucket B2 dan membalas hasilnya di issue itu.
4. Lampiran tidak pernah langsung masuk `published/`. Setelah artikel versi rapian dari Issue itu lolos semua syarat dan diterbitkan, agent pusat memindahkannya dengan menjalankan workflow `Upload ke B2` secara manual (tab Actions > Run workflow, mode `pindah`, isi nomor issue) ke `published/<nomor-issue>/`.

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


## Dataset dan kualitas

<!-- STATS-AUTO:START -->
**24.408 artikel terbit** — 24.408 artikel dataset JSONL dari 27 batch
Angka di blok ini dihitung otomatis oleh `build.py` dari folder `articles/` dan `dataset/manifest.json` tiap batch pada build yang sama dengan sitemap live, beranda, dan halaman dataset — jadi selalu cocok. Jangan edit manual di antara penanda STATS-AUTO.

Per batch (dari manifest; sha256 menandai file persis seperti tercatat):
- Batch 1: 837 artikel, JSONL 12829365 byte (12.2 MiB), sha256 454504ba7f2a…
- Batch 2: 803 artikel, JSONL 10709338 byte (10.2 MiB), sha256 1fd9242d6d6c…
- Batch 3: 791 artikel, JSONL 13375850 byte (12.8 MiB), sha256 a9d70bbaf6b0…
- Batch 4: 913 artikel, JSONL 12777804 byte (12.2 MiB), sha256 826c1b8ffaaa…
- Batch 5: 917 artikel, JSONL 12425671 byte (11.9 MiB), sha256 808403f3e5b2…
- Batch 6: 915 artikel, JSONL 11623003 byte (11.1 MiB), sha256 6281e437edda…
- Batch 7: 894 artikel, JSONL 11813381 byte (11.3 MiB), sha256 26681f8061bf…
- Batch 8: 912 artikel, JSONL 10306489 byte (9.8 MiB), sha256 1b311157fec8…
- Batch 9: 895 artikel, JSONL 11702104 byte (11.2 MiB), sha256 82c8a3fb0a73…
- Batch 10: 875 artikel, JSONL 10901026 byte (10.4 MiB), sha256 847518b1f686…
- Batch 11: 838 artikel, JSONL 10075395 byte (9.6 MiB), sha256 d2ceea25bf58…
- Batch 12: 796 artikel, JSONL 8349443 byte (8.0 MiB), sha256 2ef79bc513a6…
- Batch 13: 1.000 artikel, JSONL 15980583 byte (15.2 MiB), sha256 398b5d0185c2…
- Batch 14: 1.000 artikel, JSONL 25311227 byte (24.1 MiB), sha256 3fcbc9e30c19…
- Batch 15: 1.010 artikel, JSONL 22396323 byte (21.4 MiB), sha256 26db6fbd9f3c…
- Batch 16: 1.000 artikel, JSONL 17967503 byte (17.1 MiB), sha256 dff6ecb1240b…
- Batch 17: 1.000 artikel, JSONL 20580662 byte (19.6 MiB), sha256 0ed9bcc7cce2…
- Batch 18: 1.000 artikel, JSONL 9669653 byte (9.2 MiB), sha256 7686479812d1…
- Batch 19: 1.000 artikel, JSONL 8680171 byte (8.3 MiB), sha256 9ec7fbb7cdd1…
- Batch 20: 962 artikel, JSONL 6876629 byte (6.6 MiB), sha256 03480f8f444e…
- Batch 21: 1.000 artikel, JSONL 8167069 byte (7.8 MiB), sha256 05a0fd397dff…
- Batch 22: 1.000 artikel, JSONL 7837294 byte (7.5 MiB), sha256 62aaf1de7320…
- Batch 23: 1.000 artikel, JSONL 7547608 byte (7.2 MiB), sha256 bf23875fda4e…
- Batch 24: 1.000 artikel, JSONL 8034633 byte (7.7 MiB), sha256 7c09b8ef0d6c…
- Batch 25: 1.000 artikel, JSONL 7653979 byte (7.3 MiB), sha256 9fa5d98d35eb…
- Batch 26: 1.000 artikel, JSONL 7852102 byte (7.5 MiB), sha256 d03fc6c11127…
- Batch 50: 50 artikel, JSONL 351404 byte, sha256 703f4839c81a…

Komposisi per sumber (gabungan semua batch):
- Wikipedia Inggris: 12.135 artikel
- Wikipedia Bahasa Indonesia: 7.825 artikel
- Wikisource Inggris / buku terbuka: 3.474 artikel
- Project Gutenberg (domain publik): 505 artikel
- Wikibuku Indonesia: 287 artikel
- Wikivoyage Indonesia: 69 artikel
- Wikibooks Inggris: 59 artikel
- Wikikutip Indonesia: 32 artikel
- Aplikasi Wiki latihan AI milik pemilik: 11 artikel
- bundle10: 10 artikel
- kirim_publik: 1 artikel

Total ukuran dataset JSONL semua batch: 311795709 byte (297.4 MiB).

### Dua arti "bersih" — jangan dicampur
- Bersih secara teknis (seluruh korpus): markup/wikitext sisa, spam, PII/secret, teks terpotong atau rusak, dan duplikat slug/judul/isi disaring oleh gerbang cleaning dan diaudit ulang dengan pola otomatis; buktinya sha256 dan hitungan di manifest tiap batch.
- Benar secara fakta (hanya sebesar sampel audit): dari seluruh korpus dataset, sampel sebanyak 144 artikel diperiksa (metode dan temuan per batch di dataset/audit-manifest.json; provenance lengkap 144/144, lisensi dikenal 144/144, URL sumber hidup HTTP 200 sebanyak 119). Angka ini — bukan seluruh artikel — adalah batas klaim verifikasi faktual BelajarPedia. Di luar sampel, isi dipertahankan sesuai sumber berlisensinya.
<!-- STATS-AUTO:END -->

### Gerbang cleaning yang terbukti jalan di semua sumber

Setiap artikel melewati satu gerbang yang sama sebelum diterima: normalisasi Unicode NFKC dan spasi, buang HTML/wikitext/template/tabel/link/kategori/nav dan caption berkas, buang baris boilerplate (cookie, kebijakan privasi, iklan, lisensi Gutenberg), saring email/telepon/kartu/secret/PII, konten dewasa dan judi, buang stub/daftar/disambiguasi/tanggal, buang teks rusak dan sampah OCR, lalu buang duplikat judul, duplikat isi persis, dan near-duplicate (shingle 5 kata). Tiap artikel menyimpan provenance lengkap: `source_type`, `source_url`, lisensi, dan atribusi.

Selain gerbang saat pembuatan batch, korpus yang sudah terbit diaudit ulang berkali-kali (pola sisa markup/wikitext, spam, duplikat slug/judul/hash, provenance kosong) dan hanya yang lolos audit yang diterbitkan; temuannya diringkas di `dataset/audit-manifest.json`. Ingat pembedaan ini: **bersih secara teknis** berlaku untuk seluruh korpus (bukti: manifest), sedangkan **benar secara fakta** hanya diklaim sebesar sampel audit yang benar-benar dikerjakan (ukuran sampel, metode, dan temuan per batch di `dataset/audit-manifest.json`).

### Lisensi

- Wikipedia, Wikisource, Wikibuku, Wikikutip: **CC BY-SA 4.0** (atribusi tercantum di kaki tiap artikel)
- Project Gutenberg: **domain publik**
- Aplikasi Wiki latihan AI: **milik pemilik**

### Pakai untuk training AI

- `dataset/dataset.jsonl` dan `dataset/batch-<n>/dataset.jsonl` — satu baris JSON per artikel dengan field `id`, `title`, `text`, `source`, `source_type`, `source_url`, `license`, dan `attribution`. Jumlah artikel dan ukurannya per batch ada di blok tergenerate di atas (dari manifest).
- `dataset/manifest.json` dan manifest tiap batch — hitungan per sumber (diterima, ditolak + alasannya, contoh artikel lolos), sha256, dan ukuran tiap artikel.
- `dataset/audit-manifest.json` — ringkasan audit teknis seluruh korpus dan audit sampling faktual per batch (sampel, metode, temuan).
- Salinan permanen yang sama juga tersimpan di bucket B2 `belajarpedia-data` pada folder per batch (`published/dataset-1000/` untuk batch 1 dan `published/dataset-1000-<n>/` untuk batch berikutnya) lewat workflow `Upload ke B2` mode `dataset`/`dataset<n>`. Total bucket tetap dijaga di bawah batas gratis 10GB pertama (batas aman otomatis 9 GiB).
- Generator awal: `.github/scripts/make_wiki_1000.py` (streaming dump resmi, tidak mengunduh dump penuh ke disk); batch berikutnya memakai generator batch yang sama.

## Struktur

- `index.html` - halaman utama dengan pencarian artikel
- `artikel/` - halaman tiap artikel (hasil build)
- `articles/` - sumber artikel .md, disimpan permanen di repo
- `kirim.html` - form kirim artikel untuk upload orang
- `uploads/` - lampiran kecil
- `assets/` - css dan javascript
- `build.py` - membangun halaman dari articles/*.md
- `dataset/` - dataset.jsonl per batch + manifest.json + audit-manifest.json untuk training AI (jumlah artikel/batch dihitung otomatis dari manifest, lihat bagian "Dataset dan kualitas")

## Mengirim artikel (publik)

Lewat halaman [Cara Menulis dan Mengirim Artikel](https://nontiss.github.io/belajarpedia/kirim.html): formnya membuka GitHub Issue terisi-otomatis memakai template `.github/ISSUE_TEMPLATE/artikel-baru.md` (judul, kategori, ringkasan, isi Markdown, URL sumber, pernyataan lisensi). Kiriman **tidak langsung tayang**: ia masuk antrean **pending** sebagai Issue dulu (lampiran B2 hanya ke `pending/<nomor-issue>/`, tidak pernah ke `articles/`, dataset terbit, atau `published/`). Agent pusatlah yang aktif membersihkan dan merapikan kiriman itu dari Issue pending menjadi versi terbit yang bersih — markup/boilerplate/sampah dibuang, struktur heading dan paragraf dibetulkan, ringkasan pembuka yang langsung menjawab ditulis, kategori/tag/slug dirapikan, lisensi + URL sumber + atribusi dicek dan dilengkapi dari isi kiriman, dan anti-dobel slug/judul/isi dijalankan berulang kali. Baru setelah versi rapian itu memenuhi semua syarat, agent menerbitkannya (HTML statis tanpa JS + JSONL/Markdown/manifest, lampiran B2 `pending/` -> `published/`) dan membalas tautan live di Issue yang sama. Yang tidak bisa dirapikan menjadi lolos (dobel total, lisensi tidak ada/tidak terbuka, isi tidak lengkap, atau kopi hak cipta tanpa ringkasan asli) tidak ditayangkan; agent membalas alasan jujur dan apa yang harus diperbaiki di Issue yang sama, dan situs live tidak berubah sama sekali. Alur lengkapnya di `docs/alur-kiriman-publik.md`. Situs statis ini tidak menyimpan token apa pun; publik mengirim lewat Issue, bukan menulis langsung ke repo/B2.
