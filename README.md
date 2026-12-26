# Wiki Latihan AI

Website wiki putih bersih ala Wikipedia, online publik lewat GitHub Pages.
Orang bisa membaca, mencari, dan mengirim artikel tentang apa saja.
Kumpulan artikelnya disimpan permanen dan bisa dipakai sebagai bahan latihan AI.

## Alamat

- Website: https://nontiss.github.io/wiki-latihan-ai/
- Repo: https://github.com/nontiss/wiki-latihan-ai

## Tempat simpan

- **GitHub = website dan tempat simpan sendiri.** Halaman web, pencarian, artikel teks (.md di folder `articles/`), dan lampiran (folder `uploads/`) semua tinggal di repo ini, permanen dengan riwayat Git. Tidak memakai website orang lain.
- **Upload orang masuk ke repo ini.** Artikel baru masuk ke `articles/`, lampiran masuk ke `uploads/`. Batas per file mengikuti batas GitHub: upload lewat web 25MB per file, lewat git push 100MB per file.

## Cara orang upload artikel

1. Buka halaman **Kirim Artikel** di website.
2. Isi judul, kategori, ringkasan, kata kunci, dan isi artikel.
3. Tekan tombol unduh, file `.md` artikel akan terunduh.
4. Di GitHub, buka folder `articles`, tekan **Add file - Upload files**, pilih file `.md` itu, lalu **Commit**.
5. Halaman artikelnya dibuat otomatis oleh GitHub Actions (workflow Build Wiki). Website berubah sendiri dalam beberapa menit setelah file .md masuk.

Cara lain tanpa upload file: pakai tombol **Kirim juga lewat GitHub Issue** yang muncul setelah form dikirim. Isi artikelnya masuk sebagai issue, lalu pemilik menerbitkannya jadi artikel.

File lampiran ditaruh di folder `uploads/` lewat GitHub web (batas upload web GitHub 25MB per file) atau lewat git push (batas per file GitHub 100MB).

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

## Struktur

- `index.html` - halaman utama dengan pencarian artikel
- `artikel/` - halaman tiap artikel (hasil build)
- `articles/` - sumber artikel .md, disimpan permanen di repo
- `kirim.html` - form kirim artikel untuk upload orang
- `uploads/` - lampiran kecil
- `assets/` - css dan javascript
- `build.py` - membangun halaman dari articles/*.md
