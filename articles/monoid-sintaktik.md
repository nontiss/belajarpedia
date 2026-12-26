---
title: Monoid sintaktik
category: Bahasa formal
summary: Dalam matematika dan ilmu komputer, monoid sintaktik M ( L ) dari bahasa formal L adalah monoid terkecil yang mengenali bahasa L .
tags: bahasa formal, teori semigrup, monoid, sintaktik
---

Dalam matematika dan ilmu komputer, monoid sintaktik M ( L ) dari bahasa formal L adalah monoid terkecil yang mengenali bahasa L .
## Hasil bagi sintaktik
Monoid bebas pada suatu himpunan adalah monoid yang elemen-elemennya adalah semua untai dari nol atau lebih elemen dari himpunan, dengan rangkaian untai sebagai operasi monoid dan untai kosong sebagai elemen identitas. Diberikan himpunan bagian dari sebuah monoid bebas , salah satunya dapat mendefinisikan himpunan yang terdiri dari kiri atau kanan formal invers dari elemen di . Ini disebut hasil bagi, dan salah satunya dapat mendefinisikan hasil bagi kanan atau kiri, bergantung pada sisi mana yang digabungkan. Jadi, hasil bagi dari oleh elemen dari adalah himpunan
Demikian pula, hasil bagi kiri adalah
## Kesetaraan sintaktik
Hasil bagi sintaktik menginduksi sebuah relasi setara pada M , yang disebut relasi sintaktik , atau kesetaraan sintaktik (diinduksi oleh S ). Kesetaraan sintaktik yang tepat adalah hubungan kesetaraan
Demikian pula, relasi sintaktik kiri adalah
Kekongruenan sintaktik atau kekongruenan Myhill dapat didefinisikan sebagai
Definisi tersebut meluas ke kekongruenan yang didefinisikan oleh himpunan bagian S dari monoid umum M. Himpunan terpisah adalah himpunan bagian S sedemikian rupa sehingga kekongruenan sintaktik yang didefinisikan oleh S adalah relasi kesetaraan.
Mari kita sebut kelas setara dari untuk kekongruenan sintaktik.
kekongruenan sintaktik adalah serasi dengan penggabungan dalam monoid, yang satu memiliki
untuk . Jadi, hasil bagi sintaktiknya adalah morfisme monoid, dan menginduksi sebuah hasil bagi monoid
Monoid ini disebut monoid sintaktik dari S .
Dapat ditunjukkan bahwa itu adalah monoid terkecil yang mengenali S ; yaitu, M ( S ) mengenali S , dan untuk setiap monoid N mengenali S , M ( S ) adalah hasil bagi dari submonoid dari N . Monoid sintaktik dari S juga merupakan monoid transisi dari automata minimal dari S .
Demikian pula, bahasa L biasa jika dan hanya jika rumpun quotients
## Contoh
- Misalkan L menjadi bahasa atas A = { a , b } mengenai kata-kata yang panjangnya genap. kekongruenan sintaktik memiliki dua kelas, L itu sendiri dan L 1 , kata-kata yang panjangnya ganjil. Monoid sintaktik adalah grup tingkat 2 { L , L 1 }.
- Monoid bisiklik adalah monoid sintaktik dari bahasa Dyck (bahasa kumpulan tanda kurung yang seimbang).
- Monoid bebas pada A (| A | > 1) adalah monoid sintaktik { ww R | w in A * }, dimana w R menunjukkan pembalikan kata w .
- Setiap monoid berhingga bersifat homomorfik ke monoid sintaktik dari beberapa bahasa taktrivial, tetapi tidak setiap monoid hingga isomorfik ke monoid sintaktik.
- Setiap grup berhingga isomorfik dengan monoid sintaktik dari beberapa taktrivial. ditandai bahasa bebas bintang sebagai bahasa dengan monoid sintaktik takberkala hingga.

Sumber: Wikipedia Bahasa Indonesia (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://id.wikipedia.org/wiki/Monoid_sintaktik
