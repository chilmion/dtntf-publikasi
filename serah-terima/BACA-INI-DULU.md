# Serah terima ke agen lain (Claude akun lain / Antigravity) — 11 Des 2026

Proyek: situs DTNTF UGM (v1.katur.online = pratinjau, tf.ugm.ac.id = produksi). Repo GitHub `chilmion/dtntf-publikasi`.

## Urutan baca
1. `CLAUDE.md` (akar repo) — arsitektur, aturan kerja, keputusan user, privasi.
2. `serah-terima/memori/` — memori sesi Claude (status deploy tf native, alur revisi dosen).
3. `docs/antrian-revisi.md` — antrian kerja per grup menu + status centang (SUMBER UTAMA "apa berikutnya").
4. `docs/serah-terima-deploy.md` — status deploy v1 → tf, prasyarat, data yang masih kurang.
5. `catatan-revisi-dosen.md` — log rinci bernomor (terakhir: Catatan 66, tombol panduan TF). `catatan-revisi-home.md` — revisi Home (belum di-commit).
6. `serah-terima/status-git.md` — branch aktif, berkas belum di-commit, 30 commit terakhir.
7. `backup/` — JSON halaman tf/v1 (20 Nov) untuk pemulihan.

## Posisi terakhir
- Branch aktif: `foto-dosen-20nov` (foto 15 dosen seragam sudah dipasang di tf; catatan 66 selesai). Belum di-PR/merge ke `main`.
- Berkas `uji-*.html` termodifikasi & `uji-mitra/prodi-*.html` baru: halaman uji lokal, hasil generator.
- Sisa antrian: lihat kotak `[ ]` di `docs/antrian-revisi.md` (mis. detail 38 profil dosen: angka bagian center + lebih besar).

## Aturan penting (ringkas)
- tf menyaring `<style>/<svg>/<script>` → halaman tf 100% widget native Elementor. Pakai `_flex_size`, warna hex (rgba disaring).
- Ukur elemen di halaman publik (getBoundingClientRect) sebelum lapor "rapi"; user cek per grup menu.
- Jangan sentuh sandi/captcha/2FA; login tf dilakukan staf. Token/cookie tidak boleh masuk repo.
- Python stdlib saja; kerja lewat branch + PR, bukan langsung ke `main`.
- `referensi-lokal/` dan `foto-dosen-untuk-diseragamkan.zip` jangan di-commit.
