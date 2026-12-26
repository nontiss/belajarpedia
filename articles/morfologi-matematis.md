---
title: Morfologi matematis
category: Morfologi matematis
summary: Morfologi matematis ( MM ) adalah teori dan teknik analisis dan pengolahan struktur geometri yang berdasarkan teori himpunan, teori kekisi, topologi, dan fungsi acak.
tags: morfologi matematis, geometri digital, pengolahan citra, morfologi, matematis
---

Morfologi matematis ( MM ) adalah teori dan teknik analisis dan pengolahan struktur geometri yang berdasarkan teori himpunan, teori kekisi, topologi, dan fungsi acak. MM sering dipakai dalam gambar digital, tetapi juga bisa dipakai dalam graf, jala poligon, padatan, dan struktur spasial lainnya.
Konsep ruang malar topologis dan geometris, seperti ukuran, bentuk, kecembungan, keterhubungan, dan jarak geodesi, diperkenalkan oleh MM dalam ruang kontinu ataupun ruang diskret. MM juga menjadi dasar pengolahan citra morfologis yang terdiri dari himpunan operator yang mengubah citra sesuai sifat-sifat tertentu.
Yang termasuk operasi morfologis dasar antara lain erosi, dilasi, pembukaan, dan penutupan.
Pada awalnya, MM dikembangkan untuk citra biner, lalu diperluas ke fungsi dan citra berderajat keabuan.
## Sejarah
## Morfologi biner
Dalam morfologi biner, sebuah citra dilihat sebagai himpunan bagian dari ruang Euklides atau kekisi bilangan bulat untuk dimensi d .
## Elemen penyusun
Konsep dasar morfologi biner adalah untuk menyelidiki citra dengan bentuk sederhana yang telah ditentukan, lalu menyimpulkan apakah bentuk tersebut cocok atau tidak terhadap citra. Penyelidik sederhana ini disebut dengan elemen penyusun dan berupa citra biner juga, yaitu himpunan bagian dari ruang atau kekisinya.
Berikut contoh elemen penyusun yang jamak dipakai (dinyatakan sebagai B dalam E ).
- Misal ; B adalah lingkaran berjari-jari r dan berpusat di titik asal.
- Misal ; B adalah persegi 3 × 3, yaitu B = {(−1, −1), (−1, 0), (−1, 1), (0, −1), (0, 0), (0, 1), (1, −1), (1, 0), (1, 1)}.
- Misal ; B adalah bentuk palang, yaitu B = {(−1, 0), (0, −1), (0, 0), (0, 1), (1, 0)}.
## Operasi dasar
Operasi dasarnya tidak terpengaruh pergeseran (translasi).
Misalkan E adalah ruang Euklides dan A adalah citra biner dalam E .
## Erosi
Erosi citra biner A dengan elemen penyusun B didefinisikan sebagai berikut:
dengan B z adalah pergeseran B oleh z , yaitu , dan .
Erosi A oleh B juga bisa dinyatakan sebagai .
Contoh penggunaan: Misalkan kita menerima faks berupa fotokopi gelap. Semuanya tampak seperti ditulis dengan pena yang bocor. Proses erosi akan menipiskan garis yang terlalu tebal sehingga menjadi garis tipis dan memunculkan lubang dalam huruf "o".
## Dilasi
Dilasi citra biner A oleh elemen penyusun B didefinisikan sebagai berikut.
Dilasi bersifat komutatif sehingga berlaku .
Contoh penggunaan: Dilasi adalah kebalikan dari erosi. Bentuk yang digambar dengan tipis akan menjadi tebal. Tulisan yang ditulis menjadi tebal seperti pena yang bocor.
## Pembukaan
Pembukaan citra biner A oleh B didapatkan dari erosi A oleh B , lalu diikuti dengan dilasi oleh B .
Contoh penggunaan: Misalkan ada tulisan pada kertas yang kurang menyerap sehingga tulisannya seperti memiliki rambut. Pembukaan ini menghilangkan rambut-rambut kecil itu. Efek sampingnya adalah semua bentuk menjadi tumpul. Sudut-sudut yang tajam mulai menghilang.
## Penutupan
Penutupan A oleh B didapatkan dari dilasi A oleh B , lalu diikuti dengan erosi oleh B .
## Sifat-sifat operasi dasar
## Morfologi derajat keabuan
## Morfologi matematis pada kekisi lengkap

Sumber: Wikipedia Bahasa Indonesia (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://id.wikipedia.org/wiki/Morfologi_matematis
