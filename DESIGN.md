# Design system DTNTF

Sumber angka: [`deploy/token.json`](deploy/token.json). Ubah di sana, bukan di sini saja.

## Huruf

Judul memakai Plus Jakarta Sans, isi memakai Barlow. Ukuran dalam px: desktop / tablet / HP.

| Gaya | Font | Ukuran | Tebal | Tinggi baris |
|---|---|---|---|---|
| H1 Judul Halaman | Plus Jakarta Sans | 64 / 48 / 36 | 400 | 1.15 |
| H2 Judul Bagian | Plus Jakarta Sans | 36 / 30 / 28 | 400 | 1.2 |
| H3 Judul Kartu | Plus Jakarta Sans | 22 / 22 / 20 | 500 | 1.3 |
| H4 Judul Kecil | Plus Jakarta Sans | 18 / 18 / 17 | 700 | 1.35 |
| Angka Statistik | Plus Jakarta Sans | 40 / 34 / 28 | 800 | 1.1 |
| Isi | Barlow | 17 / 16 / 16 | 400 | 1.6 |
| Sub Judul | Barlow | 16 / 16 / 16 | 600 | 1.45 |
| Kecil | Barlow | 14 / 14 / 14 | 400 | 1.55 |
| Kecil Tebal | Barlow | 14 / 14 / 14 | 700 | 1.5 |
| Label Kapital | Barlow | 12 / 12 / 12 | 600 | 1.4 |
| Keterangan | Barlow | 12 / 12 / 12 | 400 | 1.5 |
| Tombol | Barlow | 14 / 14 / 14 | 600 | 1.2 |

Aturan pakai:
- **H1** satu kali per halaman, di banner. **H2** judul bagian. **H3** judul kartu atau nama orang. **H4** judul di dalam kartu.
- Jangan lompat tingkat (H1 langsung ke H3). Tag HTML di widget Heading mengikuti tingkatnya.
- **Label Kapital** untuk remah roti dan penanda kategori, bukan paragraf.
- Jangan mengetik ukuran huruf manual di widget; pilih gaya "DTNTF ..." lewat ikon globe di Typography.

## Warna

| Nama | Kode |
|---|---|
| Navy (Brand Main) | `#073C64` |
| Navy Tua (Brand Darker) | `#1A2C43` |
| Navy Terang (Brand Lighter) | `#003D79` |
| Lime (Brand Subtle) | `#C8E86D` |
| Hitam Judul | `#161616` |
| Abu Teks | `#636363` |
| Garis | `#E3E3E3` |
| Latar Abu | `#F5F5F5` |
| Putih | `#FFFFFF` |

Teks abu lain disamakan ke Abu Teks. Pakai kode hex; `rgba()` disaring server tf.

## Jarak dan sudut

- Jarak (gap/padding): 6, 10, 16, 24, 40, 60 px.
- Sudut: kecil 10, kartu 16, tombol bulat 999 px.
- Padding bawaan kontainer: 10 px (bawaan tf; di v1 diset eksplisit).

## Membuat halaman baru

- Hanya widget bawaan Elementor (Container, Heading, Text Editor, Image, Button, Accordion). Tanpa widget HTML, `<style>`, `<script>`, `<svg>`: tf menyaringnya.
- Anak flex memakai `_flex_size`, bukan `flex_size`.
- Mulai dengan menyalin halaman yang mirip di `deploy/halaman/`, lalu daftarkan di `deploy/peta.json`.

## Di v1 dan di tf

- **v1**: gaya ada di Elementor > Site Settings > Global Fonts / Colors. Halaman tertaut ke sana.
- **tf**: kit dipakai bersama halaman UGM lain, jadi tidak diubah; angka dari `token.json` ditulis langsung ke halaman saat deploy.
- Mengubah Global di v1 hanya mengubah v1. Agar ikut ke tf, ubah `token.json`. Gaya yang sudah ada di v1 tidak ditimpa otomatis, jadi ubah juga di Site Settings v1.
