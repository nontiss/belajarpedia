# Wiki Latihan AI

Website wiki putih bersih ala Wikipedia, online publik lewat GitHub Pages.
Orang bisa membaca, mencari, dan mengirim artikel tentang apa saja.
Kumpulan artikelnya disimpan permanen dan bisa dipakai sebagai bahan latihan AI.

## Alamat

- Website: https://nontiss.github.io/wiki-latihan-ai/
- Repo: https://github.com/nontiss/wiki-latihan-ai

## Pembagian tempat simpan

- **GitHub = tampilan saja.** Halaman web, pencarian, dan artikel teks (.md di folder `articles/`) tinggal di repo ini. Teks artikel itu kecil, permanen, dan riwayatnya tercatat di Git.
- **File besar = arsip 1TB.** Lampiran dan file besar tidak disimpan di GitHub. Tempat yang dituju adalah Internet Archive, yang mengizinkan sampai 1TB per item. Tautan arsipnya ditulis di isi artikel. Akun arsipnya menyusul dibuat pemilik, jadi tautan file besar belum terpasang di artikel awal.

## Cara orang upload artikel

1. Buka halaman **Kirim Artikel** di website.
2. Isi judul, kategori, ringkasan, kata kunci, dan isi artikel.
3. Tekan tombol unduh, file `.md` artikel akan terunduh.
4. Di GitHub, buka folder `articles`, tekan **Add file - Upload files**, pilih file `.md` itu, lalu **Commit**.
5. Pemilik repo menjalankan `python3 build.py`, lalu commit hasilnya. Website otomatis berubah dalam beberapa menit.

Cara lain tanpa upload file: pakai tombol **Kirim juga lewat GitHub Issue** yang muncul setelah form dikirim. Isi artikelnya masuk sebagai issue, lalu pemilik menerbitkannya jadi artikel.

File lampiran biasa bisa ditaruh di folder `uploads/` lewat GitHub web (batas upload web GitHub 25MB per file). File yang lebih besar dari itu masuk arsip 1TB, lalu tautannya ditulis di artikel.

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
