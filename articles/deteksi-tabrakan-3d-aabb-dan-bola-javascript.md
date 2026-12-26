---
title: Deteksi Tabrakan 3D dengan AABB dan Bola di JavaScript
category: Pemrograman Game
summary: Cara memeriksa tabrakan antara kotak sejajar sumbu dan bola, lengkap dengan kodenya.
tags: game 3d, deteksi tabrakan, javascript, aabb
---

Deteksi tabrakan menentukan apakah dua benda dalam game saling bersentuhan. Cara yang umum adalah membungkus benda dengan bentuk sederhana, lalu memeriksa bentuk pembungkusnya.

## AABB

AABB (*axis-aligned bounding box*) adalah kotak pembungkus yang tidak diputar. Pemeriksaannya cepat karena hanya membandingkan batas di tiap sumbu. Dua kotak bertabrakan jika rentangnya tumpang tindih di sumbu X, Y, dan Z sekaligus.

```js
function intersect(a, b) {
  return (
    a.minX <= b.maxX && a.maxX >= b.minX &&
    a.minY <= b.maxY && a.maxY >= b.minY &&
    a.minZ <= b.maxZ && a.maxZ >= b.minZ
  );
}
```

Jika benda berputar, ukuran kotaknya perlu dihitung ulang agar tetap membungkus benda.

## Bola pembungkus

Bola tidak terpengaruh rotasi, tetapi kurang pas untuk benda panjang seperti tubuh manusia. Membandingkan jarak kuadrat menghindari perhitungan akar kuadrat.

```js
function isPointInsideSphere(point, sphere) {
  const dx = point.x - sphere.x;
  const dy = point.y - sphere.y;
  const dz = point.z - sphere.z;
  return dx * dx + dy * dy + dz * dz < sphere.radius * sphere.radius;
}

function spheresIntersect(a, b) {
  const dx = a.x - b.x;
  const dy = a.y - b.y;
  const dz = a.z - b.z;
  const r = a.radius + b.radius;
  return dx * dx + dy * dy + dz * dz < r * r;
}

function sphereIntersectsBox(sphere, box) {
  const x = Math.max(box.minX, Math.min(sphere.x, box.maxX));
  const y = Math.max(box.minY, Math.min(sphere.y, box.maxY));
  const z = Math.max(box.minZ, Math.min(sphere.z, box.maxZ));
  return isPointInsideSphere({ x, y, z }, sphere);
}
```

## Mana yang dipakai?

Gunakan AABB untuk dinding, peti, dan lantai. Gunakan bola untuk benda bulat atau benda yang sering berputar. Untuk fisika yang rumit, pakai mesin fisika.

## Sumber dan lisensi

- Sumber: “3D collision detection”, Mozilla Contributors
- Lisensi: teks CC BY-SA 2.5 atau lebih baru, contoh kode CC0; artikel ini CC BY-SA 4.0
- URL sumber: https://developer.mozilla.org/en-US/docs/Games/Techniques/3D_collision_detection
- Bukti lisensi: https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Attrib_copyright_license
- Perubahan: diringkas dalam bahasa Indonesia, kode disesuaikan

Sumber: Mozilla Contributors, "3D collision detection" (MDN; teks CC BY-SA 2.5+, contoh kode CC0); artikel ini CC BY-SA 4.0. Lisensi: CC BY-SA 4.0. Asal: https://developer.mozilla.org/en-US/docs/Games/Techniques/3D_collision_detection
