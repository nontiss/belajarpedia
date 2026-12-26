# Alur Kiriman Publik — dari GitHub Issue sampai Tayang

Dokumen ini untuk agent/pemilik BelajarPedia. Pengguna publik mengirim artikel lewat form di halaman Cara Menulis/Kirim Artikel (kirim.html) atau lewat template Issue `.github/ISSUE_TEMPLATE/artikel-baru.md`. Pembaca manusia: buka halaman kirim di situs.

## Prinsip akses (jujur, jangan dilanggar)

- Repo: https://github.com/nontiss/belajarpedia (publik). Siapa pun dengan akun GitHub gratis bisa membuka Issue.
- Situs statis (GitHub Pages) TIDAK PERNAH menyimpan token GitHub/B2 atau kunci apa pun. Orang publik tidak bisa dan tidak boleh menulis langsung ke repo atau bucket B2 pemilik tanpa login.
- Semua commit ke repo dan semua salinan ke B2 dilakukan agent/pemilik setelah pemeriksaan. Jalur "Upload B2" otomatis hanya untuk issue lampiran yang dibuka pemilik/agent, bukan jalur publik.

## Langkah agent

1. **Baca Issue.** Ambil field berlabel persis sama dari body issue: `Judul:`, `Kategori:`, `Ringkasan:`, `Kata kunci:`, `Isi artikel (Markdown):`, `URL sumber:`, `Pernyataan lisensi:`, `Lampiran (opsional):`. Form kirim.html menghasilkan label yang sama lewat URL terisi-otomatis (`issues/new?template=artikel-baru.md&title=...&body=...`).
2. **Cek kelengkapan.** Judul, isi artikel, dan pernyataan lisensi wajib ada. Ringkasan kosong: minta pelengkap di issue, atau tulis kalimat pembuka dari paragraf pertama dan sebutkan di balasan.
3. **Cek lisensi.** Terima hanya: karya pengirim sendiri, CC0, CC BY, CC BY-SA, atau domain publik — dengan atribusi dan URL sumber jelas bila bukan karya sendiri. Tolak tulisan tanpa lisensi jelas, bajakan, atau sekadar "copas dari internet" tanpa izin. Balas alasan singkat di issue.
4. **Bersihkan berulang.** Buang sisa markup/wikitext/HTML, boilerplate referensi dan tautan luar tak perlu, teks terpotong di awal/akhir, serta hal bermasalah (data pribadi, kredensial, spam, konten dewasa). Pembuka berupa fragmen (mis. "...adalah ..." tanpa subjek) ditolak. Setelah bersih, jalankan cek yang sama sekali lagi.
5. **Anti-dobel.** Bandingkan slug dan judul ternormalisasi terhadap semua artikel di `articles/` dan semua record dataset; cek near-duplicate isi terhadap korpus yang ada. Bila dobel, balas di issue dengan tautan artikel yang sudah ada.
6. **Terbitkan sebagai artikel.** Tulis sumbernya di `articles/<slug>.md` (frontmatter title/category/summary/tags + body Markdown bersih). Tambahkan record dataset JSONL (batch berjalan atau batch baru) dengan field id, title, text (isi bersih), source, source_type, source_url, license, attribution — provenance dari issue (judul, URL sumber, pernyataan lisensi, nomor issue).
7. **Commit & push** ke branch `main` repo ini. GitHub Actions "Build Wiki" membangun halaman statis (HTML per artikel tanpa perlu JS, beranda + pencarian, sitemap.xml, robots.txt, llms.txt, dataset.html) dan menerbitkannya ke GitHub Pages:
   https://nontiss.github.io/belajarpedia/
8. **Lampiran ke B2.** Bila ada lampiran: periksa maksimal 50 MB per file dan total bucket di bawah batas aman 9 GiB, lalu salin ke bucket Backblaze B2 `belajarpedia-data` lewat workflow "Upload ke B2" / `.github/scripts/upload_b2.py`. Lampiran yang tidak lolos disebutkan di balasan issue; artikel teks tetap bisa tayang.
9. **Index.** Pastikan URL artikel baru masuk sitemap.xml hasil build, lalu kirim IndexNow untuk URL tersebut.
10. **Balas di Issue.** Tulis tautan live artikel (`https://nontiss.github.io/belajarpedia/artikel/<slug>.html`) dan lisensi/atribusi yang dipakai. Bila dikembalikan/ditolak, sebutkan alasan pastinya dan apa yang harus diperbaiki — kiriman tidak pernah hilang tanpa jawaban.

## Yang tidak dilakukan

- Tidak menerima tulisan tanpa sumber/lisensi yang jelas.
- Tidak menyalin massal dari website/buku berhak cipta di luar lisensi terbuka.
- Tidak menempel token/kredensial apa pun di situs statis atau di issue.
- Tidak menerbitkan sebelum lolos langkah 2–5 di atas.
