# Prompt handover (salin-tempel ke Claude akun lain / Antigravity)

---

Kamu melanjutkan proyek situs Departemen Teknik Nuklir dan Teknik Fisika (DTNTF) UGM. Folder kerja: `/Users/zoom/Documents/dtntf-publikasi` (repo GitHub `chilmion/dtntf-publikasi`). Bahasa: Indonesia, singkat. User pemula GitHub, jadi beri langkah konkret.

**Sebelum mengerjakan apa pun, baca berurutan:**
1. `serah-terima/BACA-INI-DULU.md` — ringkasan posisi terakhir.
2. `CLAUDE.md` — arsitektur, aturan kerja, keputusan user, aturan privasi.
3. `serah-terima/memori/*.md` — konteks sesi sebelumnya.
4. `docs/antrian-revisi.md` — antrian pekerjaan (kotak `[ ]` = belum selesai).
5. `docs/serah-terima-deploy.md` dan bagian akhir `catatan-revisi-dosen.md` (terakhir Catatan 66).
6. `serah-terima/status-git.md` — branch aktif `foto-dosen-20nov`, berkas belum di-commit.

**Konteks singkat:**
- v1.katur.online = pratinjau; tf.ugm.ac.id = situs produksi (WordPress + Elementor, TIDAK boleh menambah plugin).
- tf menyaring `<style>`, `<svg>`, `<script>`, jadi halaman tf harus 100% widget native Elementor. Pakai `_flex_size` (bukan `flex_size`) dan warna hex (rgba ikut tersaring).
- Data publikasi: scraper Python stdlib → `data/*.json` → GitHub Pages → widget.

**Aturan wajib:**
- Jangan pernah mengisi sandi, captcha, atau 2FA. Login tf dilakukan staf.
- Token dan cookie tidak boleh masuk repo, log, atau halaman publik.
- Python stdlib saja, tanpa dependensi baru.
- Kerja lewat branch + PR, jangan langsung ke `main`.
- Jangan commit `referensi-lokal/`, `foto-dosen-untuk-diseragamkan.zip`, atau `.DS_Store`.
- Data privasi dosen (alamat rumah, HP pribadi, tanggal lahir, NIP/NIDN) dilarang tampil.
- Sebelum melapor "rapi", ukur elemen di halaman publik (getBoundingClientRect). User mengecek per grup menu dan sangat teliti.
- Setiap perubahan dicatat sebagai entri bernomor baru di `catatan-revisi-dosen.md` (lanjut dari Catatan 67).

**Tugas pertama:**
Baca semua berkas di atas. Laporkan dalam 5–8 baris: posisi terakhir, 3 item antrian teratas yang belum selesai, dan apakah branch `foto-dosen-20nov` perlu di-PR dulu. Lalu tunggu instruksi user. Jangan mengubah apa pun sebelum itu.

---
