---
title: Presentasi grup
category: Teori grup kombinatorial
summary: Dalam matematika, presentasi adalah salah satu metode untuk menentukan grup. Presentasi dari grup G terdiri dari satu set S dari generator , sehingga setiap elemen grup dapat ditulis sebagai produk kekuatan dari beberapa generator ini, dan
tags: teori grup kombinatorial, kombinatorik pada kata-kata, presentasi
---

Dalam matematika, presentasi adalah salah satu metode untuk menentukan grup. Presentasi dari grup G terdiri dari satu set S dari generator , sehingga setiap elemen grup dapat ditulis sebagai produk kekuatan dari beberapa generator ini, dan satu himpunan R dari relasi di antara generator tersebut. Kami kemudian mengatakan G memiliki presentasi
Secara informal, G memiliki presentasi di atas jika itu adalah "grup paling bebas" yang dihasilkan oleh S yang hanya tunduk pada relasi R . Secara formal, grup G dikatakan memiliki presentasi di atas jika isomorfik ke hasil bagi dari grup bebas pada S bebas oleh subgrup normal dihasilkan oleh relasi R .
Sebagai contoh sederhana, grup siklik dengan urutan n memiliki penyajian
dimana 1 adalah identitas grup. Ini dapat ditulis sama dengan
berkat konvensi bahwa istilah-istilah yang tidak menyertakan tanda sama dengan dianggap sama dengan identitas grup. Istilah seperti itu disebut relator , membedakannya dari relasi yang menyertakan tanda sama dengan.
Setiap kelompok memiliki presentasi, dan ternyata banyak presentasi yang berbeda; presentasi sering kali merupakan cara paling ringkas untuk mendeskripsikan struktur grup.
Sebuah konsep yang terkait erat tetapi berbeda adalah konsep presentasi mutlak dari suatu grup.
## Latar Belakang
Grup bebas pada himpunan S adalah grup di mana setiap elemen dapat secara unik dijelaskan sebagai produk panjang terbatas dari bentuk:
dimana s i adalah elemen S, berdekatan s i berbeda, dan a i adalah bilangan bulat bukan nol (tetapi n bisa jadi nol). Dalam istilah yang kurang formal, grup tersebut terdiri dari kata-kata di generator dan inversnya , hanya tunduk pada pembatalan generator dengan kejadian invers yang berdekatan.
Jika G adalah grup apa pun, dan S adalah subset yang menghasilkan dari G , maka setiap elemen G juga berbentuk di atas; namun secara umum, produk ini tidak akan secara unik menggambarkan elemen G .
Misalnya, grup dihedral D 8 berorde enam belas dapat dihasilkan oleh rotasi, r , berorde 8; dan flip, f , of order 2; dan tentunya setiap elemen D 8 adalah produk dari r dan f .
Namun, kami memiliki, misalnya, , , dll., jadi produk seperti itu tidak unik di D 8 . Masing-masing produk ekuivalen dapat diekspresikan sebagai persamaan dengan identitas, seperti
- , or
Secara informal, kita dapat menganggap produk ini di sisi kiri sebagai elemen dari grup bebas , dan dapat mempertimbangkan subgrup R dari F yang dihasilkan oleh string ini; masing-masing juga akan sama dengan 1 jika dianggap sebagai produk dalam D 8 .
Jika kemudian kita membiarkan N menjadi subgrup dari F yang dihasilkan oleh semua konjugasi x −1 Rx dari R , maka berikut definisi bahwa setiap elemen N adalah produk hingga x 1 −1 r 1 x 1 ... x m −1 r m x m of anggota konjugat tersebut. Oleh karena itu, setiap elemen N , jika dianggap sebagai produk pada D 8 , juga akan mengevaluasi ke 1; dan dengan demikian N adalah subgrup normal dari F . Jadi D 8 isomorfik ke grup hasil bagi . Kami kemudian mengatakan bahwa D 8 memiliki presentasi
Di sini himpunan generatornya }, dan himpunan relasinya adalah . Kita sering melihat R disingkat, memberikan presentasi
Bentuk yang lebih pendek menghilangkan tanda-tanda kesetaraan dan identitas, untuk mendaftar hanya himpunan relator, yaitu . Melakukan ini memberikan presentasi
Ketiga presentasi itu setara.
## Notasi
Meskipun notasi digunakan dalam artikel ini untuk presentasi sekarang yang paling umum, penulis sebelumnya menggunakan variasi yang berbeda pada format yang sama. Notasi tersebut meliputi:
## Definisi
Maka S menjadi satu set dan biarkan F S jadilah grup gratis di S . Misalkan R menjadi satu himpunan kata-kata pada S , jadi R secara alami memberikan subset dari . Untuk membentuk grup dengan presentasi , ambil hasil bagi dari oleh subgrup normal terkecil yang berisi setiap elemen R . (Subgrup ini disebut penutupan normal N dari R di .) Grup kemudian ditentukan sebagai grup hasil bagi
Elemen S disebut generator dari dan elemen R disebut relator . Grup G dikatakan memiliki presentasi if G isomorfik menjadi .
Merupakan praktik umum untuk menulis relator dalam bentuk di mana x dan y adalah kata-kata di S . Artinya adalah itu . Ini memiliki arti intuitif bahwa gambar x dan y seharusnya sama dalam kelompok hasil bagi. Jadi, misalnya, r n dalam daftar relator sama dengan .
Studi sistematis pertama diberikan oleh Walther von Dyck, siswa Felix Klein, pada awal 1880-an, meletakkan dasar untuk teori grup kombinatorial.
## Contoh
Tabel berikut mencantumkan beberapa contoh presentasi untuk kelompok yang umum dipelajari. Perhatikan bahwa dalam setiap kasus ada banyak presentasi lain yang memungkinkan. Presentasi yang terdaftar belum tentu yang paling efisien.
Contoh grup yang dibuat secara terbatas yang disajikan tidak terbatas adalah produk karangan bunga dari grup bilangan bulat dengan dirinya sendiri.
## Beberapa teorema
Teorema. Setiap grio memiliki presentasi.
Untuk melihat ini, diberi grup G , pertimbangkan grup bebas F G pada G . Dengan sifat universal grup bebas, terdapat homomorfisme grup yang batasannya untuk G adalah peta identitas. Misalkan K menjadi kernel dari homomorfisme ini. Kemudian K normal di F G , Oleh karena itu sama dengan penutupan normalnya, jadi . Karena peta identitas bersifat surjektif, φ juga bersifat surjektif, jadi menurut Teorema Isomorfisme Pertama, . Presentasi ini mungkin sangat tidak efisien jika G dan K lebih besar dari yang diperlukan.
Korollari. Setiap grup terbatas memiliki presentasi yang terbatas.
Seseorang dapat mengambil elemen grup untuk generator dan tabel Cayley untuk relasi.
## Teorema Novikov – Boone
Solusi negatif untuk masalah kata untuk grup menyatakan bahwa ada presentasi yang terbatas di mana tidak ada algoritma yang, diberikan dua kata u , v , memutuskan apakah u dan v mendeskripsikan elemen yang sama dalam grup. Hal ini ditunjukkan oleh Pyotr Novikov pada tahun 1955 dan bukti yang berbeda diperoleh oleh William Boone pada tahun 1958.
## Teori grup geometris
Presentasi dari sebuah grup menentukan sebuah geometri, dalam pengertian teori grup geometri: satu memiliki grafik Cayley, yang memiliki metrik, yang disebut metrik kata. Ini juga dua order yang dihasilkan, order lemah dan urutan Bruhat , dan diagram Hasse yang sesuai. Contoh penting ada di grup Coxeter.
Lebih lanjut, beberapa properti grafik ini (geometri kasar) bersifat intrinsik, yang berarti tidak bergantung pada pilihan generator.

Sumber: Wikipedia Bahasa Indonesia (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://id.wikipedia.org/wiki/Presentasi_grup
