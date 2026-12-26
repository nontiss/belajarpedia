---
title: Pemrograman HTML/Tabel
category: Buku pelajaran
summary: Tabel digunakan untuk menyajikan data terstruktur, dan dapat pula digunakan untuk menata tampilan halaman. Tabel dapat disisipkan di manapun pada halaman, bahkan di dalam tabel lainnya.
tags: pemrograman html, pemrograman, tabel
---

Tabel digunakan untuk menyajikan data terstruktur, dan dapat pula digunakan untuk menata tampilan halaman. Tabel dapat disisipkan di manapun pada halaman, bahkan di dalam tabel lainnya. Tag yang paling berguna saat membuat tabel adalah - tabel, - baris tabel, - data tabel, dan - kepala tabel.
## Tabel minimal
Pertama, lihatlah contoh berikut:
Setiap tabel dimulai dengan tag dan diakhiri dengan tag . Dalam tag tabel, dapat dimasukkan atribut tabel.
Tabel memiliki baris, setiap baris dimulai dengan tag baris tabel dan bisa ditutup dengan tag . Baris harus berada di dalam tabel, seperti yang akan Anda lihat kemudian.
Baris-baris tersebut mengandung sel, setiap sel dimulai tag data tabel dan secara opsional diakhiri dengan tag . Sel harus berada di dalam baris.
Jika kita meletakkan sel tabel di luar baris, atau jika Anda lupa menutup sel, atau baris, atau tabel, hasil yang akan terjadi tidak dapat dipastikan. Teks yang dimaksudkan untuk berada di dalam tabel dapat tampil di tempat yang tidak diduga. Hal terburuk, keseluruhan isi tabel tidak akan ditampilkan.
Sebagai contoh, pada IE dan Firefox:
- Sebuah sel di luar baris diperlakukan sebagai baris terpisah pada posisi vertikal tersebut.
- Seluruh konten / isi di luar sel, baik dalam sebuah baris maupun tidak, diletakkan sebelum keseluruhan tabel, dalam urutan penulisannya; IE meletakkan setiap item pada sebuah baris baru; Firefox tidak, namun pada beberapa kasus meletakkan sebuah spasi kosong di antara item nya.
Jika dan opsional tidak diletakkan, hal di atas merujuk hanya ke konten sebelum baris pertama, dan pada baris sebelum elemen pertama. Perhatikan bahwa diperlukan; jika lupa, maka seluruh konten berikutnya dianggap bagian dari sel terakhir dari baris terakhir, bahkan ke tabel berikutnya.
Tugas - Membuat sebuah tabel
- Bukalah default.htm dan simpan sebagai tabel.htm pada folder yang sama.
- Buatlah kode HTML ini pada body dokumen:
- Simpan berkas ( file ) dan lihatlah dari sebuah peramban.
Hasilnya adalah:
Makanan Harga
Soto Rp10.000,00
Nasi goreng Rp12.000,00
Catatan: Tabel ini terdiri dari dua baris (lihatlah dua tag ), dan di dalam setiap baris ada dua data (dua tag ).
Anda dapat membandingkan tabel dan spreadsheet . Tabel ini mempunyai dua baris dan dua kolom, membuat 4 sel yang berisi data. (2 baris * 2 kolom = 4 sel).
## Judul tabel dan heading
Terdapat contoh berikut:
Judul tabel ( caption ) berguna untuk menentukan atau menggambarkan isi tabel. Judul ini bisa dipakai ataupun tidak.
Untuk menambahkan judul pada tabel, masukkan elemen caption setelah tag pembuka table , dengan teks tulisan di dalam elemennya, seperti ditunjukkan berikut ini.
Judul biasanya ditampilkan di luar garis tepi tabel, di bagian atas. Tampilan dan letak pasti dari judul ini bergantung pada penataan CSS.
Heading tabel adalah suatu cara untuk mendefinisikan konten dari kolom tabel. Heading biasanya hanya digunakan pada (baris tabel) pertama.
Daripada menggunakan untuk sel itu, digunakanlah .
## Border
Border (garis tepi) di sekeliling tabel bisa ada, bisa pula tidak: kadang-kadang border membantu untuk menentukan pembuatan tabel, dan kadang-kadang tabel terlihat lebih baik tanpanya.
Border tabel ini lebarnya 1 piksel.
Border tabel ini lebarnya 5 piksel.
Nilai default nya adalah 0 (tanpa garis tepi).
Border adalah sebuah atribut dari tag table. Sintaks penulisannya yaitu:
dengan X adalah ukuran border dalam piksel.
Dalam tabel, juga dapat ditentukan warna border, meskipun hanya berlaku dalam Internet Explorer. Sintaksnya:
Perlu dicatat bahwa menentukan warna border menggunakan HTML tidak dianjurkan - jauh lebih baik menggunakan CSS untuk hal ini.
## Panjang dan lebar
Sebuah tabel, secara default , akan menjadi sebesar data yang dimasukkan di dalamnya.
Kita dapar mengubah panjang / tinggi dan lebar keseluruhan dari tabel untuk menjadikan ukuran yang kita inginkan.
Dimungkinkan untuk memberikan ukuran dengan piksel absolut, atau dengan persentase relatif dari ukuran layar.
Sintaksnya adalah:
dengan ??? adalah ukuran dalam piksel atau persentase.
en:HyperText Markup Language/Tables
it:HTML/Tabelle

Sumber: Wikibuku Bahasa Indonesia (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://id.wikibooks.org/wiki/Pemrograman_HTML/Tabel
