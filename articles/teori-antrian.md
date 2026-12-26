---
title: Teori Antrian
category: Teknologi
summary: Teori antrian mempelajari bagaimana orang, kendaraan, data, atau pekerjaan menunggu giliran untuk dilayani, dan memakai pola kedatangan serta waktu pelayanan untuk menghitung panjang antrean dan waktu tunggu.
tags: antrean, matematika terapan, simulasi, sistem layanan, server
---
Teori antrian adalah cabang matematika terapan yang mempelajari bagaimana orang, kendaraan, data, atau pekerjaan menunggu giliran untuk dilayani. Objek yang dipelajari bukan antrean itu sendiri sebagai barisan orang, melainkan pola kedatangan, waktu pelayanan, dan jumlah jalur layanan yang membentuk barisan tersebut. Dari pola-pola itu teori antrian menghitung hal-hal seperti panjang antrean rata-rata dan waktu tunggu rata-rata, lalu memakai angka tersebut untuk merancang sistem layanan yang lebih cepat, lebih murah, dan lebih adil.

Antrean muncul di hampir semua tempat. Pembeli menunggu di kasir, pasien menunggu dipanggil perawat, mobil menunggu di gerbang tol, dan permintaan halaman web menunggu dijawab server. Pada setiap kasus ini ada tiga hal yang selalu hadir: pihak yang datang meminta layanan, pihak yang melayani, dan aturan yang menentukan siapa dilayani lebih dulu. Teori antrian memberi bahasa yang sama untuk membandingkan ketiga hal tersebut, dari loket stasiun sampai pusat data.

## Komponen sistem antrean

Sistem antrean paling sederhana terdiri atas pelanggan, antrean, dan satu atau beberapa server. Pelanggan adalah siapa saja yang meminta layanan, bukan harus manusia: kendaraan di jalan tol dan paket data di jaringan juga berperan sebagai pelanggan. Server adalah pihak yang memberikan layanan, misalnya kasir, dokter, atau prosesor komputer.

Di sekeliling tiga komponen itu ada beberapa keputusan rancangan. Pola kedatangan pelanggan bisa teratur, seperti jadwal keberangkatan kereta, atau acak, seperti kedatangan pembeli ke toko. Waktu pelayanan pun bisa hampir tetap, misalnya pemeriksaan tiket otomatis, atau sangat beragam, misalnya perbaikan kendaraan yang kerusakannya belum diketahui sebelum dibongkar. Jumlah server bisa satu atau banyak, dan pelanggan bisa mengantre dalam satu barisan bersama untuk server mana pun yang bebas, atau memilih barisan sendiri-sendiri di depan tiap server. Ruang tunggu juga bisa terbatas, misalnya hanya tersedia kursi tunggu dalam jumlah tertentu, atau tidak terbatas sama sekali.

Disiplin antrean adalah aturan urutan pelayanan. Aturan yang paling umum adalah yang datang lebih dulu dilayani lebih dulu. Aturan lain yang sering dipakai adalah prioritas, misalnya pasien darurat didahulukan di rumah sakit atau paket data penting didahulukan di jaringan. Ada juga layanan yang tidak terlalu peduli urutan, seperti lift yang menjawab panggilan terdekat, atau yang melayani secara acak, seperti undian nomor antrean saat pelanggan datang terlambat.

## Cara membaca model antrean

Para peneliti menulis model antrean dalam notasi singkat agar asumsi sebuah sistem bisa dibaca dalam satu baris. Ide dasarnya sederhana: huruf pertama menggambarkan pola kedatangan pelanggan, huruf kedua menggambarkan pola waktu pelayanan, angka berikutnya adalah jumlah server, dan angka terakhir adalah kapasitas ruang tunggu. Huruf yang paling sering dipakai untuk pola acak adalah M, yang berarti kedatangan atau pelayanan mengikuti distribusi eksponensial, yaitu kejadian acak yang tidak mengingat kejadian sebelumnya.

Dengan cara membaca itu, sebuah sistem dengan kedatangan acak, pelayanan acak, satu server, dan ruang tunggu tanpa batas ditulis sebagai M/M/1. Sistem serupa tetapi dengan empat server paralel ditulis M/M/4. Notasi ini berguna karena hasil hitungan untuk model-model baku itu sudah tersedia dalam tabel dan rumus, sehingga perancang sistem tidak perlu menurunkan hitungan dari awal setiap kali menghadapi antrean baru. Batasnya, model baku hanya cocok bila asumsi pola kedatangannya memang mirip dengan kenyataan.

## Ukuran kinerja: seberapa buruk antrean itu

Ada empat ukuran yang paling sering dilihat. Panjang antrean rata-rata menunjukkan berapa banyak pelanggan biasanya sedang menunggu. Waktu tunggu rata-rata menunjukkan berapa lama pelanggan bertahan dalam barisan sebelum dilayani. Waktu total di sistem adalah waktu tunggu ditambah waktu pelayanan itu sendiri. Terakhir, tingkat kesibukan server menunjukkan porsi waktu server benar-benar bekerja melayani, bukan menganggur.

Ukuran-ukuran itu saling terkait dan melahirkan pelajaran penting: ketika tingkat kesibukan server mendekati penuh, waktu tunggu naik sangat tajam, bukan sekadar naik sebanding. Server yang sibuk 90 persen dari waktu misalnya dapat menghasilkan antrean yang jauh lebih panjang daripada server yang sibuk 70 persen, meskipun selisih kesibukannya hanya 20 persen. Karena itu menekan biaya dengan membiarkan satu server bekerja hampir tanpa henti biasanya bukan keputusan yang bijak; antrean yang meledak di jam sibuk adalah harga yang harus dibayar, dan pelanggan yang menyerah di tengah jalan adalah kerugian yang tidak terlihat di laporan biaya.

## Contoh sehari-hari

Kasir supermarket pada jam pulang kerja adalah contoh perubahan jumlah server yang paling mudah dilihat. Menambah satu kasir pada jam sibuk tidak mengurangi waktu tunggu secara sebanding dengan jumlah kasir, karena antrean yang panjang langsung menyusut begitu ada jalur layanan baru. Sebaliknya, membuka kasir tambahan pada jam sepi hampir tidak mengubah apa pun, karena server tambahan itu sebagian besar waktu hanya menganggur.

Contoh lain adalah mesin fotokopi bersama di kantor. Pegawai datang secara acak dengan jumlah halaman yang beragam, sehingga waktu pelayanan tiap pekerjaan sangat berbeda. Satu pekerjaan besar dapat membuat barisan menunggu lama meskipun rata-rata waktu pelayanannya kecil. Di dunia digital, antrean justru menjadi pelindung: server situs yang menerima lonjakan pengunjung menahan sebagian permintaan dalam antrean internal agar server tidak tumbang, lalu melayaninya satu per satu secepat kemampuan.

## Simulasi: mencoba sistem sebelum dibangun

Tidak semua sistem antrean cukup sederhana untuk dihitung dengan rumus. Untuk sistem yang rumit, perancang memakai simulasi: komputer meniru kedatangan pelanggan dan waktu pelayanan dengan angka acak sesuai pola yang diamati, menjalankan sistem tiruan itu untuk periode yang panjang, lalu mencatat panjang antrean dan waktu tunggu yang muncul. Skenario kemudian dibandingkan, misalnya dua kasir melawan tiga kasir, atau satu barisan bersama melawan barisan sendiri-sendiri.

Simulasi menang dalam hal keluwesan, karena perilaku manusia yang rumit, seperti pelanggan yang membatalkan dan pergi atau loket yang tutup untuk istirahat, dapat dimasukkan langsung ke dalam tiruan. Kelemahannya, hasil simulasi bergantung pada kualitas angka acak dan lamanya simulasi dijalankan, sehingga hasil satu kali jalan tidak boleh langsung dipercaya. Praktik yang baik adalah menjalankan banyak ulangan, membandingkan rata-ratanya, dan memeriksa apakah pola kedatangan dan pelayanan tiruan benar-benar mirip dengan data lapangan.

## Keterbatasan teori antrian

Model antrean adalah penyederhanaan. Manusia tidak datang secara acak murni: mereka cenderung datang berkelompok setelah jam kerja berakhir, menghindari antrean yang terlihat panjang, atau menyerah dan pergi sebelum dilayani. Pola kedatangan juga berubah sepanjang hari, sehingga rata-rata seharian dapat menyembunyikan kemacetan parah pada satu jam sibuk. Waktu pelayanan pun sering tidak mengikuti pola sederhana, karena satu pelanggan yang bermasalah dapat menahan server jauh lebih lama daripada pelanggan lain.

Karena keterbatasan itu, hasil hitungan teori antrian sebaiknya dibaca sebagai arah keputusan, bukan ramalan persis. Teori ini sangat baik untuk menjawab pertanyaan seperti apakah antrean akan meledak bila jumlah pelanggan naik 20 persen, atau apakah satu server tambahan lebih baik daripada memperluas ruang tunggu. Teori ini kurang baik untuk menjanjikan bahwa waktu tunggu hari Selasa pukul sembilan pagi akan tepat sekian menit. Menggabungkan hitungan model, data kedatangan yang nyata, dan simulasi yang dijalankan berulang-ulang menghasilkan keputusan yang jauh lebih aman daripada mengandalkan satu angka saja.

## Ringkasan

Teori antrian mempelajari sistem menunggu secara kuantitatif: siapa yang datang, siapa yang melayani, berapa banyak jalur layanan yang tersedia, dan siapa yang dilayani lebih dulu. Dari unsur-unsur itu teori ini menghitung panjang antrean, waktu tunggu, dan kesibukan server, lalu membantu merancang sistem layanan yang tidak mudah macet pada jam sibuk. Pelajaran praktisnya yang paling penting adalah sederhana: server yang dibiarkan hampir selalu sibuk akan menghasilkan antrean yang panjang dan waktu tunggu yang naik tajam, sehingga kapasitas layanan perlu selalu disisakan ruang untuk lonjakan.

Sumber: Karya asli untuk BelajarPedia (kiriman publik lewat GitHub Issue #2). Lisensi: CC BY-SA 4.0. Asal: https://github.com/nontiss/belajarpedia/issues/2
