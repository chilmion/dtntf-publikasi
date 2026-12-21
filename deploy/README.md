# Revisi dan deploy

v1 = tempat mengerjakan dan melihat. tf = produksi, dipasang saat laptop kampus login. Gaya: `DESIGN.md`.

## Revisi

1. Ubah halaman di `deploy/halaman/<nama>.json` (nama ada di `peta.json`). Teks atau tautan cukup:
   `python3 scripts/antre.py --ganti layanan "teks lama" "teks baru"`
2. Kirim: `python3 scripts/antre.py --kirim` (mengantrekan yang berubah, commit, kirim, mencetak dua baris perintah).
3. v1: tempel baris pertama di console browser pada tab wp-admin v1, atau minta Claude menjalankannya.
4. tf: saat laptop kampus login, tempel baris kedua di wp-admin tf.
5. Setelah berhasil: `python3 scripts/antre.py --selesai`, lalu `--kirim` lagi.

## Pengaman

- tf: halaman yang sudah diubah orang lain sejak diantrekan DILEWATI. Cek isinya dulu, jangan langsung `{paksa:true}`.
- Isi lama disimpan di browser: `await DTNTF.pulihkan(<id halaman>)`.
- Edit manual di editor Elementor v1 tidak ikut ke tf; perubahan harus ada di `deploy/halaman/`.

## Belum tercakup

Header, footer, Publikasi dan Riset (`16898`). Home, Publikasi (`16916`), KBK induk (`16768`), dan 38 profil dosen sudah tercakup di `deploy/halaman/`.
