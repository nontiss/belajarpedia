---
title: Faktoradik
category: Sistem bilangan
summary: Faktoradik adalah sebuah sistem bilangan yang setiap posisi angka memiliki basis sesuai dengan faktorial dari posisinya. Sistem bilangan ini memungkinkan untuk membangkitkan permutasi dalam urutan leksikografik.
tags: sistem bilangan, kombinatorika, faktoradik
---

Faktoradik adalah sebuah sistem bilangan yang setiap posisi angka memiliki basis sesuai dengan faktorial dari posisinya. Sistem bilangan ini memungkinkan untuk membangkitkan permutasi dalam urutan leksikografik.
Faktoradik memiliki bentuk deretan bilangan
a n ... a 4 a 3 a 2 a 1 a 0 , dengan setiap bilangan a i bersifat:
dan
## Nilai faktoradik
Nilai sebuah faktoradik a n ... a 4 a 3 a 2 a 1 a 0 dapat dengan mudah didapat menggunakan formula:
Sebagai contoh, bilangan 2,1,1,1,0
Posisi setiap bilangan, sama seperti pada sistem bilangan posisional lainnya, dinomori mulai dari 0 dari sebelah kanan.
Sehingga nilainya adalah sebesar:
2×4! + 1×3! + 1×2! + 1×1! + 0×0! = 57
Di bawah ini adalah daftar 24 faktoradik pertama beserta nilainya:
## Mendapatkan Faktoradik dari Sembarang Bilangan
Suatu faktoradik bisa diperoleh dari sembarang bilangan dengan algoritma sebagai berikut:
- Cari terbesar di mana
- Bagi dengan , akan didapatkan hasil bagi dan sisa bagi .
- adalah digit faktoradik ke- , yaitu
- Ulangi dari langkah kedua, dengan (sisa bagi) menggantikan , dan menggantikan .
- Algoritma selesai jika sudah mencapai 0.
Ketika berakhir, algoritma ini akan menghasilkan deretan faktoradik a n ... a 4 a 3 a 2 a 1 a 0 .
## Permutasi
## Membentuk Permutasi berdasarkan Faktoradik
Pertama-tama kita harus membuat kesepakatan mengenai indeks. Indeks untuk untai dimulai dengan indeks 0 dari kiri.
Disediakan sebuah untai , dan sebuah faktoradik , maka algoritma untuk menghasilkan sebuah permutasi dari adalah:
- Sediakan satu tempat, yaitu untuk menampung untai hasil permutasi
- Mulai dari digit paling kiri (digit dengan indeks posisi paling besar):
- Ambil huruf dari di posisi , pindahkan ke
- Ulangi hingga tidak ada lagi huruf pada untai
Ketika algoritma ini selesai, akan merupakan permutasi dari yang sesuai dengan
Sebagai contoh, untuk menghasilkan permutasi dari abcdefg , dengan indeks faktoradik 5341200 dengan algoritma tersebut, diberikan:
dan
Disediakan (masih kosong).
Pertama, mulai dari , yaitu 5. Kemudian pindahkan huruf ke-5 (indeks 5) pada untai ke untai , yaitu huruf f . Kondisi dan sekarang menjadi dan
Dengan sekarang menjadi:
Bilangan kedua dari , yaitu adalah 3, maka pindahkan huruf ke-3 pada untai ke untai . Maka kondisinya menjadi dan
Dan seterusnya, yang jika dituliskan sekaligus adalah seperti ini:
## Kode-kode program
## Kode program untuk membangkitkan faktoradik
## Pascal
FMax:= CariFaktorialTerbesar(Bilangan);
Sisa:= Bilangan;
for i:= FMax downto 0 do
begin
f:= Faktorial(i);
A[i]:= Sisa div f;
Sisa:= Sisa mod f;
end ;
## Kode untuk membangkitkan permutasi dari faktoradik
## Pascal
function Permutasi(Untai: STRING; Faktoradik: array of INTEGER): STRING;
var
Hasil: STRING;
i, Indeks: INTEGER;
begin
Hasil:= ;
for i:=Low(Faktoradik) to High(Faktoradik) do
begin
Indeks:=Faktoradik[i] + 1; // Indeks ditambah 1 karena indeks array berawal dari 0
Hasil:=Hasil + Untai[ Indeks ];
Delete(Untai, Indeks, 1);
end ;
Permutasi:=Hasil;
end ;

Sumber: Wikipedia Bahasa Indonesia (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://id.wikipedia.org/wiki/Faktoradik
