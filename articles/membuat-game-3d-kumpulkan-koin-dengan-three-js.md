---
title: Cara Membuat Game 3D Pertama dengan Three.js: Kumpulkan Koin
category: Pemrograman Game
summary: Langkah membuat game 3D sederhana di browser, lengkap dengan satu berkas HTML utuh.
tags: game 3d, three.js, javascript, webgl
---

Game 3D di web digambar dengan WebGL atau WebGPU pada elemen canvas. Pustaka seperti Three.js membuat kodenya jauh lebih pendek. Posisi setiap benda ditentukan oleh sistem koordinat tiga dimensi.

## Langkah

1. **Scene, kamera, renderer.** Scene menampung benda, kamera menentukan sudut pandang, renderer menggambarnya.
2. **Benda.** Setiap benda adalah *mesh*: gabungan *geometry* (bentuk) dan *material* (tampilan).
3. **Cahaya.** `MeshStandardMaterial` butuh cahaya supaya terlihat.
4. **Input.** Simpan status tombol, lalu baca di setiap frame.
5. **Loop game.** Kalikan kecepatan dengan selisih waktu agar gerak sama di semua perangkat.
6. **Tabrakan dan skor.** Jika jarak pemain ke koin cukup dekat, tambah skor dan pindahkan koin.

## Kode lengkap

Simpan sebagai `index.html`, lalu buka di browser dengan koneksi internet. Kontrol: WASD, tombol panah, atau sentuh dan tahan.

```html
<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Kumpulkan Koin 3D</title>
<style>
  body { margin: 0; overflow: hidden; font-family: sans-serif; touch-action: none; }
  #skor { position: fixed; top: 12px; left: 12px; color: #fff; font-size: 20px; }
</style>
</head>
<body>
<div id="skor">Koin: 0</div>
<script type="module">
import * as THREE from 'https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js';

const scene = new THREE.Scene();
scene.background = new THREE.Color(0x202840);

const camera = new THREE.PerspectiveCamera(60, innerWidth / innerHeight, 0.1, 100);
camera.position.set(0, 12, 12);
camera.lookAt(0, 0, 0);

const renderer = new THREE.WebGLRenderer({ antialias: true });
renderer.setSize(innerWidth, innerHeight);
document.body.appendChild(renderer.domElement);

scene.add(new THREE.HemisphereLight(0xffffff, 0x334455, 2));

const lantai = new THREE.Mesh(
  new THREE.BoxGeometry(16, 0.5, 16),
  new THREE.MeshStandardMaterial({ color: 0x3b7d4f })
);
lantai.position.y = -0.25;
scene.add(lantai);

const pemain = new THREE.Mesh(
  new THREE.BoxGeometry(1, 1, 1),
  new THREE.MeshStandardMaterial({ color: 0x4aa3ff })
);
pemain.position.y = 0.5;
scene.add(pemain);

const koin = new THREE.Mesh(
  new THREE.TorusGeometry(0.4, 0.15, 12, 24),
  new THREE.MeshStandardMaterial({ color: 0xffd23f })
);
scene.add(koin);

function acakKoin() {
  koin.position.set(Math.random() * 14 - 7, 0.7, Math.random() * 14 - 7);
}
acakKoin();

const tombol = {};
addEventListener('keydown', (e) => { tombol[e.key.toLowerCase()] = true; });
addEventListener('keyup', (e) => { tombol[e.key.toLowerCase()] = false; });

// Sentuh dan tahan: kubus bergerak ke arah jari, dihitung dari tengah layar
let sentuh = null;
const catat = (e) => { sentuh = { x: e.clientX - innerWidth / 2, z: e.clientY - innerHeight / 2 }; };
addEventListener('pointerdown', catat);
addEventListener('pointermove', (e) => { if (sentuh) catat(e); });
addEventListener('pointerup', () => { sentuh = null; });
addEventListener('pointercancel', () => { sentuh = null; });

addEventListener('resize', () => {
  camera.aspect = innerWidth / innerHeight;
  camera.updateProjectionMatrix();
  renderer.setSize(innerWidth, innerHeight);
});

let skor = 0;
const jam = new THREE.Clock();
const arah = new THREE.Vector3();

renderer.setAnimationLoop(() => {
  const dt = Math.min(jam.getDelta(), 0.1);
  arah.set(0, 0, 0);
  if (tombol.w || tombol.arrowup) arah.z -= 1;
  if (tombol.s || tombol.arrowdown) arah.z += 1;
  if (tombol.a || tombol.arrowleft) arah.x -= 1;
  if (tombol.d || tombol.arrowright) arah.x += 1;
  if (sentuh) arah.set(sentuh.x, 0, sentuh.z);

  pemain.position.addScaledVector(arah.normalize(), 6 * dt);
  pemain.position.x = THREE.MathUtils.clamp(pemain.position.x, -7.5, 7.5);
  pemain.position.z = THREE.MathUtils.clamp(pemain.position.z, -7.5, 7.5);
  koin.rotation.y += 2 * dt;

  if (Math.hypot(pemain.position.x - koin.position.x, pemain.position.z - koin.position.z) < 0.9) {
    skor += 1;
    document.getElementById('skor').textContent = 'Koin: ' + skor;
    acakKoin();
  }
  renderer.render(scene, camera);
});
</script>
</body>
</html>
```

## Latihan

Tambahkan batas waktu 30 detik, rintangan, atau beberapa koin sekaligus.

## Sumber dan lisensi

- Sumber konsep: “3D games on the Web”, Mozilla Contributors
- Lisensi sumber: CC BY-SA 2.5 atau versi lebih baru; artikel ini diterbitkan dengan CC BY-SA 4.0
- URL sumber: https://developer.mozilla.org/en-US/docs/Games/Techniques/3D_on_the_web
- Bukti lisensi: https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Attrib_copyright_license
- Rujukan API (tautan saja): https://threejs.org/manual/en/creating-a-scene.html
- Kode: ditulis baru untuk artikel ini, memakai pustaka Three.js (MIT)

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

Sumber: Mozilla Contributors, "3D games on the Web" (MDN, CC BY-SA 2.5+); artikel ini CC BY-SA 4.0. Lisensi: CC BY-SA 4.0. Asal: https://developer.mozilla.org/en-US/docs/Games/Techniques/3D_on_the_web
