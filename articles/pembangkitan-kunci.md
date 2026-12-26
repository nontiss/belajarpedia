---
title: Pembangkitan kunci
category: Pengelolaan kunci
summary: Pembangkitan kunci atau pembuatan kunci ( ) adalah proses dibuatnya kunci kriptografis. Kunci sejenis ini dipakai untuk mengenkripsi maupun mendekripsi (melepas enkripsi) data.
tags: pengelolaan kunci, pembangkitan, kunci
---

Pembangkitan kunci atau pembuatan kunci ( ) adalah proses dibuatnya kunci kriptografis. Kunci sejenis ini dipakai untuk mengenkripsi maupun mendekripsi (melepas enkripsi) data.
Peranti atau program yang membuat kunci kriptografis disebut pembangkit kunci.
## Dalam sistem kriptogtafis
Sistem kriptografis modern mencakup dan algoritma kunci publik. Algoritma simetris memakai kunci tunggal bersama (berbagi), sehingga data dirahasiakan dengan merahasiakan pula kunci tersebut. Di sisi lain, algoritma publik memakai kunci publik dan kunci privat, sehingga cara kerjanya yaitu pengirim mengenkripsi data menggunakan kunci publik milik penerima data, tetapi hanya pemilik kunci privat yang bisa mendekripsi data tersebut. Kunci publik umumnya disediakan menggunakan sertifikat digital.
Algoritma kunci publik cenderung lebih lambat daripada algoritma kunci simetris. Maka dari itu, banyak sistem modern seperti Keamanan Lapisan Transportasi (TLS) dan Protokol SSH menggabungkan kedua algoritma ini. Misal sebagian kecil data dienkripsi menggunakan algoritma kunci publik, tetapi sisanya dienkripsi menggunakan algoritma kunci simetris.
Kunci kriptografis biasanya berupa bilangan bulat. Bilangan bulat ini kadang kalanya dihasilkan secara acak menggunakan pembangkit bilangan acak (RNG) atau (PRNG). PRNG adalah algoritma yang menghasilkan data yang tampak acak dari sudut pandang analisis. PRNG yang memakai sistem untuk membenihkan data ( ) umumnya mempunyai hasil yang lebih bagus, sebab kondisi awal PRNG tersebut makin sulit ditebak oleh penyerang (seperti peretas). (sebuah aplikasi pengenkripsi ) memanfaatkan gerakan tetikus yang dilakukan pengguna secara sporadis (sembarangan) untuk membuat kunci. Di situasi lain, kunci diperoleh secara menentu menggunakan dan .
Banyak protokol modern dirancang untuk memakai fitur , yang memerlukan dibuatnya kunci bersama baru untuk tiap sesi.
klasik selalu menghasilkan dua kunci identik di salah satu ujung jalur komunikasi, lalu mengirimkan salah satu kunci tersebut ke ujung lainnya dengan cara tertentu. Namun, akan lebih sederhana jika pertukaran kunci Diffie–Hellman digunakan.
Cara paling sederhana untuk membaca data terenkripsi tanpa benar-benar mendekripsikannya adalah serangan brutal, yakni dengan mencoba-coba setiap bilangan, hingga panjang maksimum kunci yang dimaksud. Maka dari itu, penting untuk memakai kunci yang panjang secara memadai; Kunci yang lebih panjang membutuhkan waktu yang jauh lebih lama untuk diserang, sehingga serangan brutal menjadi tak praktis. Saat ini, umumya kunci kriptografis memiliki panjang 128 bit (untuk algoritma kunci simetris) dan 2048 bit (untuk algoritma kunci publik).
## Dalam lapisan fisik
## Saluran nirkabel
Pada sebuah saluran nirkabel, terdapat dua pengguna ujung ( ) yang bisa berkiriman untuk memperkirakan informasi saluran di antara mereka, lalu menggunakan informasi tersebut untuk membuat kunci rahasia. Jika beberapa pasang pengguna ingin membentuk kunci rahasia secara berkelompok, kunci tersebut bisa dihasilkan menggunakan informasi saluran milik masing-masing pasang pengguna.
## Serat optik
Kunci kriptografis juga bisa dihasilkan dengan memanfaatkan fluktasi (keguncangan) fase pada tautan serat optik.

Sumber: Wikipedia Bahasa Indonesia (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://id.wikipedia.org/wiki/Pembangkitan_kunci
