---
title: PHP
category: PHP
summary: PHP: Hypertext Preprocessor (sebelumnya disebut Personal Home Pages) atau hanya PHP saja, adalah bahasa skrip dengan fungsi umum yang terutama digunakan untuk pengembangan web.
tags: php, bahasa pemrograman, perangkat lunak bebas
---

PHP: Hypertext Preprocessor (sebelumnya disebut Personal Home Pages) atau hanya PHP saja, adalah bahasa skrip dengan fungsi umum yang terutama digunakan untuk pengembangan web. Bahasa ini awalnya dibuat oleh seorang pemrogram Denmark-Kanada Rasmus Lerdorf pada tahun 1994. Implementasi referensi PHP sekarang diproduksi oleh The PHP Group. PHP awalnya merupakan singkatan dari Personal Home Page ,
Kode PHP biasanya diproses di peladen web oleh interpreter PHP yang diimplementasikan sebagai modul, daemon, atau sebagai Common Gateway Interface (CGI) yang bisa dijalankan. Di server web, hasil dari kode PHP yang ditafsirkan dan dieksekusi (dapat berupa semua jenis data, seperti HTML atau data gambar biner) akan membentuk keseluruhan atau sebagian dari respons HTTP. Berbagai sistem templat web, sistem manajemen konten web, dan kerangka kerja web ada yang dapat digunakan untuk mengatur atau memfasilitasi pembuatan respons itu. Selain itu, PHP dapat digunakan untuk banyak tugas pemrograman di luar konteks web, seperti aplikasi grafis mandiri dan kontrol drone robotik. Kode PHP juga dapat langsung dieksekusi dari baris perintah.
## Sejarah PHP
## Asal mula (1993 hingga 1997)
PHP pertama kali dikembangkan oleh Rasmus Lerdorf pada tahun 1994. Pada awalnya PHP merupakan kependekan dari Personal Home Page (Situs personal). Pada waktu itu PHP masih bernama Form Interpreted (FI), yang wujudnya berupa sekumpulan skrip yang digunakan untuk mengolah data formulir dari web.
Selanjutnya Rasmus merilis kode sumber tersebut untuk umum dan menamakannya PHP/FI. Dengan perilisan kode sumber ini menjadi sumber terbuka, maka banyak pemrogram yang tertarik untuk ikut mengembangkan PHP.
Pada November, dirilis PHP/FI 2.0. Pada perilisan ini, interpreter PHP sudah diimplementasikan dalam program C. Dalam rilis ini disertakan juga modul-modul ekstensi yang meningkatkan kemampuan PHP/FI secara signifikan.
Pada tahun 1995, sebuah perusahaan bernama Zend menulis ulang interpreter PHP menjadi lebih bersih, lebih baik, dan lebih cepat. Kemudian pada Juni 1995, perusahaan tersebut merilis interpreter baru untuk PHP dan meresmikan rilis tersebut sebagai PHP 3.0 dan singkatan PHP diubah menjadi akronim berulang PHP: Hypertext Preprocessor .
Pada pertengahan tahun 1999, Zend merilis interpreter PHP baru dan rilis tersebut dikenal dengan PHP 4.0. PHP 4.0 adalah versi PHP yang paling banyak dipakai pada awal abad ke-21. Versi ini banyak dipakai disebabkan kemampuannya untuk membangun aplikasi web kompleks tetapi tetap memiliki kecepatan dan stabilitas yang tinggi.
Pada Juni 2004, Zend merilis PHP 5.0. Dalam versi ini, inti dari interpreter PHP mengalami perubahan besar. Versi ini juga memasukkan model pemrograman berorientasi objek ke dalam PHP untuk menjawab perkembangan bahasa pemrograman ke arah paradigma berorientasi objek. Peladen web bawaan ditambahkan pada versi 5.4 untuk mempermudah pengembang menjalankan kode PHP tanpa menginstal peladen perangkat lunak.
Versi terbaru dan stabil dari bahasa pemrograman PHP saat ini adalah versi 8.4.
## Sintaksis
## Pembatas
PHP hanya mengeksekusi kode yang ditulis dalam pembatas sebagaimana ditentukan oleh dasar sintaks PHP. Apapun di luar pembatas tidak diproses oleh PHP meskipun teks PHP ini masih mengendalikan struktur yang dijelaskan dalam kode PHP. Pembatas yang paling umum adalah Untuk menutup kode PHP. Tujuan dari pembatas ini adalah untuk memisahkan kode PHP dari kode di luar PHP, seperti HTML, dan JavaScript.
## Variabel
Variabel diawali dengan simbol dolar $ . Pada versi php PHP 5 diperkenalkan jenis isyarat yang memungkinkan fungsi untuk memaksa mereka menjadi parameter objek dari class tertentu, array, atau fungsi. Namun, jenis petunjuk tidak dapat digunakan dengan jenis skalar seperti angka atau string. Contoh variabel dapat ditulis sebagai $nama_variabel.
Penulisan fungsi, penamaan kelas, nama variabel adalah peka akan huruf besar (Kapital) dan huruf kecil case sensitive . Kedua kutip ganda "" dari string memberikan kemampuan untuk interpolasi nilai variabel ke dalam string PHP. PHP menerjemahkan baris sebagai spasi, dan pernyataan harus diakhiri dengan titik koma ; .
## Komentar
PHP memiliki 3 jenis sintaks sebagai komentar pada kode yaitu tanda blok; # untuk satu baris komentar, // untuk dua baris komentar, dan /* komentar */ untuk lebih banyak komentar. Komentar digunakan untuk Komentar bertujuan untuk meninggalkan catatan pada kode PHP dan tidak akan diterjemahkan ke program.
## Fungsi
Ratusan fungsi yang disediakan oleh PHP serta ribuan lainnya yang tersedia melalui berbagai ekstensi tambahan. Fungsi-fungsi ini didokumentasikan dalam dokumentasi PHP. Namun, dalam berbagai tingkat pengembangan, kini memiliki berbagai konvensi penamaan. Salah satu contoh sintaks fungsi sederhana adalah seperti di bawah ini:
Maka browser akan menampilkan kalimat Perkenalkan, nama saya Dinda.
## Contoh
Membuat Sebuah Halaman Web PHP
Sebuah Halaman web yang ditulis menggunakan Bahasa Pemograman PHP adalah sebagai berikut:
Program bilangan Fibonacci
Berikut ini adalah contoh program yang relatif lebih kompleks yang ditulis dengan menggunakan PHP. Contoh program ini adalah program untuk menampilkan 20 bilangan pertama dari deret bilangan Fibonacci. Terdapat beberapa variabel atau sintaks, seperti function.
Program Mengukur Panjang Karakter
Berikut adalah contoh program mengukur panjang karakter pada sebuah teks dapat menggunakan fungsi strlen() pada PHP
## Tipe data
PHP memiliki 8 tipe data, yaitu:
- Boolean
- Integer
- Float / Double
- String
- Array
- Object
- Resource
- NULL
## Maskot
Maskot dari proyek PHP adalah elePHPant , seekor gajah biru dengan logo PHP disisinya, didesain oleh Vincent Pontier pada tahun 1998. "Tiba-tiba saya menyadari bahwa huruf [PHP] membentuk bentuk gajah jika dilihat dari sudut menyamping ."
elePHPant terkadang diwarnai berbeda pada bentuk mainan boneka. Selama bertahun-tahun telah dibuat berbagai variasi maskot fisik ini. Hanya elePHPants yang didasarkan pada desain asli karya Vincent Pontier yang dianggap resmi oleh komunitas. Ini adalah barang koleksi dan beberapa di antaranya sangat langka.
## Keamanan
Pada tahun 2019, 11% dari semua kerentanan yang tercantum dalam National Vulnerability Database terkait dengan PHP; secara historis, sekitar 30% dari semua kerentanan yang tercantum sejak tahun 1996 dalam basis data ini terkait dengan PHP. Kelemahan keamanan teknis pada bahasa itu sendiri atau pustaka intinya tidak sering terjadi (22 pada tahun 2009, sekitar 1% dari total meskipun PHP berlaku untuk sekitar 20% program yang terdaftar). Mengakui bahwa programmers membuat kesalahan, beberapa bahasa pemrograman menyertakan pemeriksaan taint checking untuk secara otomatis mendeteksi kurangnya validasi masukan yang dapat menimbulkan banyak masalah. Fitur semacam itu pernah diusulkan untuk PHP di masa lalu, tetapi ditolak atau proposal tersebut ditinggalkan.
Proyek pihak ketiga seperti Suhosin dan Snuffleupagus menargetkan untuk menghapus atau mengganti bagian berbahaya dari bahasa.
## Dukungan jangka panjang
Tim pengembang PHP menyediakan perbaikan bug resmi selama dua tahun setelah rilis setiap versi minor , diikuti oleh dua tahun berikutnya di mana hanya perbaikan keamanan yang dirilis. Setelah itu, rilis tersebut dianggap sudah mencapai akhir masa pakainya dan tidak lagi didukung secara resmi.
Dukungan jangka panjang yang lebih luas di luar ini tersedia dari penyedia komersial, seperti Zend dan lainnya.
## PHP2Shell
CVE-2026-109618 dan CVE-2026-109619 merupakan dua kerentanan di PHP yang memungkinkan eksekusi kode jarak jauh dan secara bersama-sama dikenal sebagai PHP2Shell. Keberadaan kerentanan tersebut diumumkan secara publik pada tanggal 20 Oktober 2026 dan tambalan darurat serta detail tentang kerentanan tersebut dirilis keesokan harinya.
## Kerangka kerja PHP
PHP memiliki banyak framework atau kerangka kerja, yaitu :
- Laravel
- CodeIgniter
- Symfony
- Yii
- CakePHP
- Zend Framework
- Phalcon
- FuelPHP

Sumber: Wikipedia Bahasa Indonesia (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://id.wikipedia.org/wiki/PHP
