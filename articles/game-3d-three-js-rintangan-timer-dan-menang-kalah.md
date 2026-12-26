---
title: Game 3D Three.js Lengkap: Rintangan, Timer, serta Menang dan Kalah
category: Pemrograman Game
summary: Game browser utuh dalam satu berkas: gerak, rintangan, koin, batas waktu, dan tombol ulang.
tags: game 3d, three.js, javascript, logika game
---

Game ini punya tujuan yang jelas: ambil 10 koin dalam 30 detik sambil menghindari balok merah.

## Susunan program

1. **Dunia.** Buat scene, kamera, cahaya, lantai, pemain, rintangan, dan koin.
2. **Tabrakan.** Pemain dan rintangan dibungkus AABB.
3. **Gerak per sumbu.** Geser X dan Z bergantian, sehingga pemain bisa meluncur di sisi balok.
4. **Aturan.** Kurangi waktu di setiap frame, tambah skor saat koin terambil.
5. **Ulang.** Fungsi `mulai()` mengembalikan seluruh keadaan awal.

## Kode lengkap

Simpan sebagai `index.html`, lalu buka di browser dengan koneksi internet. Kontrol: WASD, tombol panah, atau sentuh dan tahan.

```html
<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Koin dan Rintangan 3D</title>
<style>
  body { margin: 0; overflow: hidden; font-family: sans-serif; touch-action: none; }
  #info { position: fixed; top: 12px; left: 12px; right: 12px; color: #fff; font-size: 18px; }
</style>
</head>
<body>
<div id="info"></div>
<script type="module">
import * as THREE from 'https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js';

const BATAS = 7.5, TARGET = 10, WAKTU = 30, LAJU = 6;

const scene = new THREE.Scene();
scene.background = new THREE.Color(0x202840);
const camera = new THREE.PerspectiveCamera(60, innerWidth / innerHeight, 0.1, 100);
camera.position.set(0, 13, 12);
camera.lookAt(0, 0, 0);
const renderer = new THREE.WebGLRenderer({ antialias: true });
renderer.setSize(innerWidth, innerHeight);
document.body.appendChild(renderer.domElement);
scene.add(new THREE.HemisphereLight(0xffffff, 0x334455, 2));

function buatKotak(lebar, tinggi, dalam, warna, x, y, z) {
  const mesh = new THREE.Mesh(
    new THREE.BoxGeometry(lebar, tinggi, dalam),
    new THREE.MeshStandardMaterial({ color: warna })
  );
  mesh.position.set(x, y, z);
  scene.add(mesh);
  return mesh;
}

buatKotak(16, 0.5, 16, 0x3b7d4f, 0, -0.25, 0);
const pemain = buatKotak(1, 1, 1, 0x4aa3ff, 0, 0.5, 0);
const rintangan = [[-3, -2], [3, 1], [0, 4], [1, -5]]
  .map(([x, z]) => buatKotak(2, 1, 1, 0xc0504d, x, 0.5, z));

const koin = new THREE.Mesh(
  new THREE.TorusGeometry(0.4, 0.15, 12, 24),
  new THREE.MeshStandardMaterial({ color: 0xffd23f })
);
scene.add(koin);

function aabb(x, z, lebar, dalam) {
  return { minX: x - lebar / 2, maxX: x + lebar / 2, minY: 0, maxY: 1,
           minZ: z - dalam / 2, maxZ: z + dalam / 2 };
}

function intersect(a, b) {
  return (
    a.minX <= b.maxX && a.maxX >= b.minX &&
    a.minY <= b.maxY && a.maxY >= b.minY &&
    a.minZ <= b.maxZ && a.maxZ >= b.minZ
  );
}

function menabrak(x, z) {
  const kotak = aabb(x, z, 1, 1);
  return rintangan.some((r) => intersect(kotak, aabb(r.position.x, r.position.z, 2, 1)));
}

function acakKoin() {
  do {
    koin.position.set(Math.random() * 14 - 7, 0.7, Math.random() * 14 - 7);
  } while (menabrak(koin.position.x, koin.position.z) ||
           Math.hypot(koin.position.x - pemain.position.x, koin.position.z - pemain.position.z) < 2);
}

let skor, sisa, selesai;
function mulai() {
  skor = 0;
  sisa = WAKTU;
  selesai = false;
  pemain.position.set(0, 0.5, 0);
  acakKoin();
}
mulai();

const tombol = {};
let sentuh = null;
addEventListener('keydown', (e) => {
  tombol[e.key.toLowerCase()] = true;
  if (selesai && e.key.toLowerCase() === 'r') mulai();
});
addEventListener('keyup', (e) => { tombol[e.key.toLowerCase()] = false; });
const catat = (e) => { sentuh = { x: e.clientX - innerWidth / 2, z: e.clientY - innerHeight / 2 }; };
addEventListener('pointerdown', (e) => { if (selesai) mulai(); else catat(e); });
addEventListener('pointermove', (e) => { if (sentuh) catat(e); });
addEventListener('pointerup', () => { sentuh = null; });
addEventListener('pointercancel', () => { sentuh = null; });
addEventListener('resize', () => {
  camera.aspect = innerWidth / innerHeight;
  camera.updateProjectionMatrix();
  renderer.setSize(innerWidth, innerHeight);
});

const jam = new THREE.Clock();
const arah = new THREE.Vector3();
const info = document.getElementById('info');

function geser(sumbu, jarak) {
  const lama = pemain.position[sumbu];
  pemain.position[sumbu] = THREE.MathUtils.clamp(lama + jarak, -BATAS, BATAS);
  if (menabrak(pemain.position.x, pemain.position.z)) pemain.position[sumbu] = lama;
}

renderer.setAnimationLoop(() => {
  const dt = Math.min(jam.getDelta(), 0.1);
  if (!selesai) {
    sisa -= dt;
    arah.set(0, 0, 0);
    if (tombol.w || tombol.arrowup) arah.z -= 1;
    if (tombol.s || tombol.arrowdown) arah.z += 1;
    if (tombol.a || tombol.arrowleft) arah.x -= 1;
    if (tombol.d || tombol.arrowright) arah.x += 1;
    if (sentuh) arah.set(sentuh.x, 0, sentuh.z);
    arah.normalize();
    geser('x', arah.x * LAJU * dt);
    geser('z', arah.z * LAJU * dt);
    koin.rotation.y += 2 * dt;

    if (Math.hypot(pemain.position.x - koin.position.x, pemain.position.z - koin.position.z) < 0.9) {
      skor += 1;
      acakKoin();
    }
    if (skor >= TARGET || sisa <= 0) selesai = true;
  }
  info.textContent = selesai
    ? (skor >= TARGET ? 'Menang! ' : 'Waktu habis. ') + 'Tekan R atau sentuh layar untuk ulang.'
    : 'Koin: ' + skor + '/' + TARGET + ' | Waktu: ' + Math.ceil(sisa);
  renderer.render(scene, camera);
});
</script>
</body>
</html>
```

## Sumber dan lisensi

- Sumber fungsi tabrakan: “3D collision detection”, Mozilla Contributors (contoh kode CC0)
- URL sumber: https://developer.mozilla.org/en-US/docs/Games/Techniques/3D_collision_detection
- Bukti lisensi: https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Attrib_copyright_license
- Bagian lain: ditulis baru untuk artikel ini, memakai pustaka Three.js (MIT)
- Lisensi artikel: CC BY-SA 4.0

## Lisensi pustaka Three.js

Kode game di artikel ini memakai pustaka Three.js yang berlisensi MIT:

```text
The MIT License

Copyright © 2010-2023 three.js authors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in
all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
THE SOFTWARE.
```

Sumber: Mozilla Contributors, "3D collision detection" (MDN, contoh kode CC0); bagian lain ditulis baru untuk artikel ini; artikel ini CC BY-SA 4.0. Lisensi: CC BY-SA 4.0. Asal: https://developer.mozilla.org/en-US/docs/Games/Techniques/3D_collision_detection
