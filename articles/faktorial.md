---
title: Faktorial
category: Matematika
summary: Dalam matematika, Faktorial dari bilangan bulat positif dari yang dilambangkan dengan , adalah produk dari semua bilangan bulat positif yang kurang dari atau sama dengan :
tags: matematika, faktorial
---

Dalam matematika, Faktorial dari bilangan bulat positif dari yang dilambangkan dengan , adalah produk dari semua bilangan bulat positif yang kurang dari atau sama dengan :
Sebagai contoh,
Nilai 0! adalah 1, menurut konvensi untuk produk kosong.
Operasi faktorial digunakan sebagai bidang matematika, terutama di kombinatorik, aljabar, dan analisis matematika. Penggunaannya yang paling dasar menghitung kemungkinan urutan dan permutasi dari
yang berada di objek yang berbeda.
Faktorial pada fungsi juga dapat berupa nilai ke argumen non-bilangan bulat sambil mempertahankan properti terpentingnya dengan cara mendefinisikan , di mana adalah fungsi gamma; ini tidak ditentukan saat adalah bilangan bulat negatif.
## Sejarah
Faktorial digunakan untuk menghitung permutasi setidaknya sejak abad ke-12, oleh para sarjana Matematika India. Pada tahun 1677, Fabian Stedman mendeskripsikan faktorial yang diterapkan pada mengubah dering, seni musik yang melibatkan dering dari banyak lonceng yang disetel. Setelah menggambarkan pendekatan rekursif, Stedman memberikan pernyataan faktorial (menggunakan bahasa aslinya):
notasi dari diperkenalkan oleh matematikawan asal Prancis bernama Christian Kramp pada tahun 1808.
## Pengertian
Fungsi faktorial didefinisikan sebagai:
Selain definisi tersebut, terdapat juga definisi secara rekursif, yang didefinisikan untuk
Untuk n yang sangat besar, akan terlalu melelahkan untuk menghitung n! menggunakan kedua definisi tersebut. Jika presisi tidak terlalu penting, pendekatan dari n! bisa dihitung menggunakan rumus Stirling:
Juga terdapat definisi analitik untuk faktorial, yaitu menggunakan fungsi gamma:
## Definisi
Fungsi faktorial ditentukan oleh produk, yaitu:
diatas merupakan bilangan bulat dari . Ini dapat ditulis dalam notasi perkalian pi sebagai:
Hal tersebut mengarah menuju relasi pengulangan:
Sebagai contoh,
dan seterusnya.
## Faktorial nol
Faktorial dari adalah , atau dalam simbol, .
Ada beberapa motivasi untuk definisi ini:
- Untuk nilai , definisi dari sebagai perkalian melibatkan hasil kali tanpa bilangan sama sekali, dan begitu juga contoh dari konvensi yang lebih luas bahwa produk dari tidak ada faktor yang sama dengan identitas perkalian (lihat Produk kosong).
- Hanya ada satu permutasi dari nol objek (tanpa ada yang diubah, satu-satunya penataan ulang adalah tidak melakukan apa-apa).
- Karena membuat banyak identitas di kombinatorik berlaku untuk semua ukuran yang berlaku. Banyaknya cara untuk memilih 0 elemen dari himpunan kosong diberikan oleh koefisien binomial
- Secara lebih umum, jumlah cara untuk memilih semua elemen di antara himpunan adalah
- Hal ini memungkinkan untuk ekspresi ringkas dari banyak rumus, seperti fungsi eksponensial, sebagai deret pangkat:
- Hal ini dapat memperluas hubungan pengulangan ke 0.
## Aplikasi
Meskipun fungsi faktorial berakar pada kombinatorik, rumus yang melibatkan faktorial terjadi di banyak bidang matematika.
- Terdapat nilai dengan cara yang berbeda untuk menyusun objek yang berbeda menjadi sebuah urutan, permutasi dari objek tersebut.
- Sering kali faktorial muncul di penyebut rumus untuk menjelaskan fakta bahwa pengurutan harus diabaikan. Contoh klasik menghitung nilai kombinasi (himpunan bagian dari elemen nilai ) dari himpunan dengan elemen . Seseorang bisa mendapatkan kombinasi seperti itu dengan memilih sebagai permutasi: secara berturut-turut memilih dan menghapus satu elemen himpunan, kali, dengan total
- Namun, hal ini menghasilkan kombinasi dalam urutan tertentu yang ingin dinyalakan; karena setiap - kombinasi diperoleh dengan cara yang berbeda, jumlah yang benar dari kombinasi adalah
- Nomor ini diketahui sebagai koefisien binomial, karena ia juga merupakan koefisien dari pada . Syarat sering disebut faktorial jatuh (dilafalkan " n menjadi penurunan k ").
- Faktorial terjadi di aljabar karena berbagai alasan, seperti melalui koefisien yang telah disebutkan dari rumus binomial, atau melalui rata-rata lebih dari permutasi untuk simetri operasi tertentu.
- Faktorial juga muncul di kalkulus; misalnya, mereka muncul di penyebut suku-suku rumus Taylor, di mana mereka digunakan sebagai persyaratan kompensasi karena turunan dari setara dengan .
- Faktorial juga digunakan secara ekstensif di teori probabilitas dan teori bilangan (lihat di bawah).
- Faktorial dapat berguna untuk memfasilitasi manipulasi ekspresi. Misalnya jumlah permutasi dari dapat ditulis sebagai
- meskipun ini tidak efisien sebagai cara untuk menghitung bilangan itu, ini dapat berfungsi untuk membuktikan sifat simetri
## Tingkat pertumbuhan dan perkiraan untuk yang besar
Seiring bertambahnya , faktorial Meningkat lebih cepat daripada semua polinomial dan fungsi eksponensial (tetapi lebih lambat dari dan fungsi eksponensial ganda) masuk .
Sebagian besar perkiraan untuk n ! didasarkan pada perkiraan logaritma natural
Grafik fungsi ditunjukkan pada gambar di sebelah kanan. Ini terlihat kira-kira linear untuk semua nilai wajar dari , tetapi intuisi ini salah. Kami mendapatkan salah satu perkiraan paling sederhana untuk dengan membatasi jumlah dengan integral dari atas dan bawah sebagai berikut:
yang memberi kami perkiraan
Karenanya (lihat Notasi Big ). Hasil ini memainkan peran kunci dalam analisis kompleksitas komputasi dari algoritma pengurutan (lihat jenis perbandingan). Dari batas disimpulkan di atas kita mendapatkan
Terkadang praktis untuk menggunakan perkiraan yang lebih lemah tetapi lebih sederhana. Menggunakan rumus di atas, dengan mudah ditunjukkan bahwa untuk semua kita punya , dan untuk semua kita punya .
Untuk besar kita mendapatkan perkiraan yang lebih baik untuk bilangan Menggunakan pendekatan Stirling:
Ini sebenarnya berasal dari deret asimtotik untuk logaritma, dan faktorial terletak di antara pendekatan ini dan pendekatan berikutnya:
Perkiraan lain untuk Diberikan oleh Srinivasa Ramanujan
Baik pendekatan ini maupun perkiraan Stirling memberikan kesalahan relatif pada urutan , tapi Ramanujan sekitar empat kali lebih akurat. Namun, jika kita menggunakan istilah koreksi dua dalam pendekatan tipe Stirling, seperti dengan pendekatan Ramanujan, kesalahan relatifnya akan teratur. :
## Teori bilangan
Faktorial memiliki banyak penerapan dalam teori bilangan. Secara khusus, Harus habis dibagi semua bilangan prima hingga dan termasuk . Sebagai konsekuensi, adalah bilangan komposit jika dan hanya jika
Hasil yang lebih kuat adalah Teorema Wilson, yang menyatakan bahwa
if and only if is prime.
Rumus Legendre memberikan kelipatan bilangan prima yang terjadi dalam faktorisasi prima dari Sebagai
or, equivalently,
di mana menunjukkan jumlah dari basis standar digit .
Menambahkan 1 ke faktorial Menghasilkan bilangan yang hanya habis dibagi oleh bilangan prima yang lebih besar dari . Fakta ini dapat digunakan untuk membuktikan Teorema Euklides bahwa bilangan prima tidak terbatas. Bentuk prima disebut prima faktorial.
## Serangkaian timbal balik
kebalikan dari faktorial menghasilkan deret konvergen yang jumlahnya basis eksponensial :
Meskipun jumlah deret ini adalah bilangan irasional, kita bisa mengalikan faktorial dengan bilangan bulat positif untuk menghasilkan deret konvergen dengan jumlah yang rasional:
Konvergensi deret ini ke 1 dapat dilihat dari fakta bahwa jumlah parsial adalah .
Oleh karena itu, faktorial tidak membentuk urutan irasionalitas.

Sumber: Wikipedia Bahasa Indonesia (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://id.wikipedia.org/wiki/Faktorial
