---
name: deploy-tf-native-19nov
description: Status dan jebakan deploy halaman native ke tf.ugm.ac.id (19 Nov 2026); antrian lanjutan ada di docs/antrian-revisi.md
metadata:
  node_type: memory
  type: project
  originSessionId: 413b1c52-0e34-409b-a060-f23b608b80a8
  modified: 2026-11-19T11:14:33.246Z
---

Halaman tf dibangun ulang 100% native Elementor (tanpa HTML/style/svg/script; server tf menyaringnya). Selesai dan di-ACC/dicek: Prodi x4, KBK x4 (tanpa Anggota), menu KBK/Mitra (header CSS), Pengurus 16793, Tenaga Kependidikan 16884 (ACC), Dosen Tetap 16763. Sisa: lihat `docs/antrian-revisi.md` (Checkpoint 2 sisa: profil dosen, Sejarah, Fasilitas, Visi Misi, Struktur; lalu Pendidikan, Mitra/Pengabdian, Kemahasiswaan, Layanan, footer di halaman "new" saja, logo terakhir).

**Why:** user mengecek per grup menu dan sangat sensitif pada kerapian; limit Pro hampir habis (weekly 90%), user punya satu reset.
**How to apply:** kerjakan per checkpoint, ukur posisi/ukuran elemen di halaman publik (getBoundingClientRect) sebelum lapor "rapi"; pakai `_flex_size` (bukan `flex_size`), warna hex (rgba disaring); verifikasi simpan dari HTML publik; revisi pemulihan dicatat di catatan-revisi-dosen.md. Link video hero = kanal YouTube DTNTF, judul kartu SOP dikosongkan, logo mitra dicari terakhir. Lihat [[revisi-dosen-18nov]].
