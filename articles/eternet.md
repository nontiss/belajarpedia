---
title: Eternet
category: Eternet
summary: Eternet ( ) adalah keluarga teknologi jejaring komputer untuk jaringan area lokal (LAN). Eternet mulai merambah pasaran pada tahun 1980 dan dibakukan pada tahun 1985 sebagai IEEE 802.3.
tags: eternet, reka cipta amerika serikat, standar ieee
---

Eternet ( ) adalah keluarga teknologi jejaring komputer untuk jaringan area lokal (LAN). Eternet mulai merambah pasaran pada tahun 1980 dan dibakukan pada tahun 1985 sebagai IEEE 802.3. Eternet telah berhasil menggantikan kabel teknologi LAN yang ikut bersaing lainnya.
Standar Eternet terdiri dari beberapa kabel dan sinyal yang beragam dari lapisan wujud OSI yang digunakan dengan Eternet. Eternet 10BASE5 asli menggunakan kabel sepaksi ( ) sebagai sarana berbagi ( shared medium ). Kabel sepaksi nanti akan digantikan dengan pasangan bengkok dan serat optik untuk penyambungannya dengan pusatan ( hub ) atau pengalih ( switch ). Kecepatan data secara berkala kian meningkat pula dari 10 Megabit per detik hingga mencapai 100 Gigabit per detik.
Sistem perhubungan melalui Eternet membagi aliran data menjadi potongan-potongan pendek yang disebut sebagai bingkai ( frame ). Setiap bingkai berisi alamat sumber dan tujuan, serta data pemeriksa kesalahan ( ) sehingga data yang rusak dapat dilacak dan terkirim kembali. Sesuai dengan acuan OSI, Eternet menyediakan layanan sampai dengan lapisan taut data ( data link layer ).
Sejak perintisan awal, Eternet telah mempertahankan mutu keserasian antar-peranti ( ) yang cukup baik. Fitur-fitur seperti alamat MAC 48-bit dan bentuk jadi bingkai Eternet telah memengaruhi kaidah jejaring ( network protocol ) lainnya.
## Selayang pandang
Versi awal Xerox Eternet dikeluarkan pada tahun 1975 dan didesain untuk menyambungkan 100 komputer pada kecepatan 2,94 megabit per detik melalui kabel sepanjang satu kilometer.
Desain tersebut menjadi sedemikian sukses pada masa itu sehingga Xerox, Intel dan Digital Equipment Corporation (DEC) mengeluarkan standar Eternet 10Mbps yang banyak digunakan pada jaringan komputer saat ini. Selain itu, terdapat standar Eternet dengan kecepatan 100Mbps yang dikenal sebagai Fast Eternet.
Asal Eternet bermula dari sebuah pengembangan WAN di University of Hawaii pada akhir tahun 1960 yang dikenal dengan nama "ALOHA". Universitas tersebut memiliki daerah geografis kampus yang luas dan berkeinginan untuk menghubungkan komputer-komputer yang tersebar di kampus tersebut menjadi sebuah jaringan komputer kampus.
Proses standardisasi teknologi Eternet akhirnya disetujui pada tahun 1985 oleh Institute of Electrical and Electronics Engineers (IEEE), dengan sebuah standar yang dikenal dengan Project 802. Standar IEEE selanjutnya diadopsi oleh International Organization for Standardization (ISO), sehingga menjadikannya sebuah standar internasional dan mendunia yang ditujukan untuk membentuk jaringan komputer. Karena kesederhanaan dan keandalannya,
## Jenis-jenis Eternet
Jika dilihat dari kecepatannya, Eternet terbagi menjadi empat jenis, yakni sebagai berikut:
- 10 Mbit/detik, yang sering disebut sebagai Eternet saja (standar yang digunakan: 10Base2, 10Base5, 10BaseT, 10BaseF)
- 100 Mbit/detik, yang sering disebut sebagai Fast Eternet (standar yang digunakan: 100BaseFX, 100BaseT, 100BaseT4, 100BaseTX)
- 1000 Mbit/detik atau 1 Gbit/detik, yang sering disebut sebagai Gigabit Eternet (standar yang digunakan: 1000BaseCX, 1000BaseLX, 1000BaseSX, 1000BaseT).
- 10000 Mbit/detik atau 10 Gbit/detik. Standar ini belum banyak diimplementasikan.
## Cara kerja
Spesifikasi Eternet mendefinisikan fungsi-fungsi yang terjadi pada lapisan fisik dan lapisan data-link dalam model referensi jaringan tujuh lapis OSI, dan cara pembuatan paket data ke dalam frame sebelum ditransmisikan di atas kabel.
Eternet merupakan sebuah teknologi jaringan yang menggunakan metode transmisi Baseband yang mengirim sinyalnya secara serial 1 bit pada satu waktu. Eternet beroperasi dalam modus half-duplex , yang berarti setiap station dapat menerima atau mengirim data tetapi tidak dapat melakukan keduanya secara sekaligus. Fast Eternet serta Gigabit Eternet dapat bekerja dalam modus full-duplex atau half-duplex .
Eternet menggunakan metode kontrol akses media Carrier Sense Multiple Access with Collision Detection untuk menentukan station mana yang dapat mentransmisikan data pada waktu tertentu melalui media yang digunakan. Dalam jaringan yang menggunakan teknologi Eternet, setiap komputer akan "mendengar" terlebih dahulu sebelum "berbicara", artinya mereka akan melihat kondisi jaringan apakah tidak ada komputer lain yang sedang mentransmisikan data. Jika tidak ada komputer yang sedang mentransmisikan data, maka setiap komputer yang mau mengirimkan data dapat mencoba untuk mengambil alih jaringan untuk mentransmisikan sinyal. Sehingga, dapat dikatakan bahwa jaringan yang menggunakan teknologi Eternet adalah jaringan yang dibuat berdasrkan basis First-Come, First-Served, daripada melimpahkan kontrol sinyal kepada Master Station seperti dalam teknologi jaringan lainnya.
Jika dua station hendak mencoba untuk mentransmisikan data pada waktu yang sama, maka kemungkinan akan terjadi tabrakan (collision), yang akan mengakibatkan dua station tersebut menghentikan transmisi data, sebelum akhirnya mencoba untuk mengirimkannya lagi pada interval waktu yang acak (yang diukur dengan satuan milidetik). Semakin banyak station dalam sebuah jaringan Eternet, akan mengakibatkan jumlah kolisi yang semakin besar pula dan kinerja jaringan pun akan menjadi buruk. Kinerja Eternet yang seharusnya 10 Mbit/detik, jika dalam jaringan terpasang 100 node, umumnya hanya menghasilkan kinerja yang berkisar antara 40% hingga 55% dari bandwidth yang diharapkan (10 Mbit/detik). Salah satu cara untuk menghadapi masalah ini adalah dengan menggunakan Switch Eternet untuk melakukan segmentasi terhadap jaringan Eternet ke dalam beberapa collision domain.
## Frame Eternet
Eternet mentransmisikan data melalui kabel jaringan dalam bentuk paket-paket data yang disebut dengan Eternet Frame . Sebuah Eternet frame memiliki ukuran minimum 64 byte, dan maksimum 1518 byte dengan 18 byte di antaranya digunakan sebagai informasi mengenai alamat sumber, alamat tujuan, protokol jaringan yang digunakan, dan beberapa informasi lainnya yang disimpan dalam header serta trailer ( footer ). Dengan kata lain, maksimum jumlah data yang dapat ditransmisikan ( payload ) dalam satu buah frame adalah 1500 byte.
Eternet menggunakan beberapa metode untuk melakukan enkapsulasi paket data menjadi Eternet frame, yakni sebagai berikut:
- Eternet II (yang digunakan untuk TCP/IP)
- Eternet 802.3 (atau dikenal sebagai Raw 802.3 dalam sistem jaringan Novell, dan digunakan untuk berkomunikasi dengan Novell NetWare versi 3.11 atau yang sebelumnya)
- Eternet 802.2 (juga dikenal sebagai Eternet 802.3/802.2 without Subnetwork Access Protocol , dan digunakan untuk konektivitas dengan Novell NetWare 3.12 dan selanjutnya)
- Eternet SNAP (juga dikenal sebagai Eternet 802.3/802.2 with SNAP , dan dibuat sebagai kompatibilitas dengan sistem Macintosh yang menjalankan TCP/IP)
Sayangnya, setiap format frame Eternet di atas tidak saling cocok/kompatibel satu dengan lainnya, sehingga menyulitkan instalasi jaringan yang bersifat heterogen. Untuk mengatasinya, lakukan konfigurasi terhadap protokol yang digunakan via sistem operasi.
## Topologi
Eternet dapat menggunakan topologi jaringan fisik apa saja (bisa berupa topologi bus, topologi ring, topologi star atau topologi mesh) serta jenis kabel yang digunakan (bisa berupa kabel koaksial (bisa berupa Thicknet atau Thinnet ), kabel tembaga (kabel UTP atau kabel STP), atau kabel serat optik). Meskipun demikian, topologi star lebih disukai. Secara logis, semua jaringan Eternet menggunakan topologi bus, sehingga satu node akan menaruh sebuah sinyal di atas bus dan sinyal tersebut akan mengalir ke semua node lainnya yang terhubung ke bus.
## Bacaan lebih lanjut
- Version 1.0 of the DIX specification.

Sumber: Wikipedia Bahasa Indonesia (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://id.wikipedia.org/wiki/Eternet
