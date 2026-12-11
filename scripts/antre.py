#!/usr/bin/env python3
"""Antrean deploy ke tf.ugm.ac.id.

  python3 scripts/antre.py panduan layanan   # tambahkan halaman yang direvisi
  python3 scripts/antre.py                   # lihat antrean
  python3 scripts/antre.py --selesai         # kosongkan setelah deploy berhasil
  python3 scripts/antre.py --kirim           # antrekan yang berubah, commit, kirim, cetak perintah
  python3 scripts/antre.py --ganti layanan "teks lama" "teks baru"

"dasar" = waktu terakhir halaman diubah di tf (data publik). Saat deploy, halaman yang
sudah diubah orang lain sesudah itu akan dilewati, tidak ditimpa.
"""
import json, subprocess, sys, urllib.request
from pathlib import Path

D = Path(__file__).resolve().parent.parent / "deploy"


def git(*a, masuk=None):
    r = subprocess.run(["git", "-C", str(D.parent), *a], input=masuk, text=True, capture_output=True)
    if r.returncode:
        sys.exit(r.stderr)
    return r.stdout.strip()


def ganti(k, lama, baru):
    """Revisi teks atau tautan di satu halaman."""
    f = D / "halaman" / f"{k}.json"
    n = 0

    def jalan(o):
        nonlocal n
        if isinstance(o, dict):
            return {a: jalan(b) for a, b in o.items()}
        if isinstance(o, list):
            return [jalan(b) for b in o]
        if isinstance(o, str) and lama in o:
            n += o.count(lama)
            return o.replace(lama, baru)
        return o

    isi = jalan(json.loads(f.read_text()))
    if not n:
        sys.exit("Teks lama tidak ditemukan.")
    f.write_text(json.dumps(isi, ensure_ascii=False, indent=1))
    print(f"{n} tempat diganti di {k}.")


def kirim():
    """Branch paket-deploy hanya berisi deploy/: jsDelivr menolak repo di atas 50 MB."""
    peta = json.loads((D / "peta.json").read_text())
    lama = git("ls-remote", "origin", "refs/heads/paket-deploy").split()
    berubah = []
    if lama:
        git("fetch", "-q", "origin", "paket-deploy")
        daftar = git("diff", "--name-only", lama[0], "--", "deploy/halaman")
        daftar += "\n" + git("ls-files", "--others", "--exclude-standard", "deploy/halaman")
        berubah = sorted({Path(x).stem for x in daftar.split() if Path(x).stem in peta})
    if berubah:
        main(berubah)
    git("add", "deploy")
    if git("status", "--porcelain", "deploy"):
        git("commit", "-q", "-m", "Revisi halaman: " + (", ".join(berubah) or "paket"), "--", "deploy")
    pohon = git("mktree", masuk=f"040000 tree {git('rev-parse', 'HEAD:deploy')}\tdeploy\n")
    induk = ["-p", lama[0]] if lama else []
    c = git("commit-tree", pohon, *induk, "-m", "Paket deploy")
    git("push", "-q", "origin", f"{c}:refs/heads/paket-deploy")
    sha = c[:10]
    u = f"https://cdn.jsdelivr.net/gh/chilmion/dtntf-publikasi@{sha}/deploy/pasang.js"
    muat = f"(0,eval)(await(await fetch('{u}')).text());"
    daftar = json.dumps(berubah)
    print(f"\nSHA paket: {sha}\n\nDi wp-admin v1 (console browser):\n{muat} await DTNTF.pasang('{sha}', {daftar})"
          f"\n\nDi wp-admin tf (memasang isi antrean):\n{muat} await DTNTF.pasang('{sha}')")


def main(args):
    if args == ["--kirim"]:
        return kirim()
    if args[:1] == ["--ganti"] and len(args) == 4:
        return ganti(*args[1:])
    peta = json.loads((D / "peta.json").read_text())
    f = D / "antrian.json"
    antrian = json.loads(f.read_text()) if f.exists() else {}
    if args == ["--selesai"]:
        antrian = {}
    else:
        for k in args:
            if k not in peta:
                sys.exit(f"Tidak dikenal: {k}. Pilihan: {', '.join(peta)}")
            url = f"https://tf.ugm.ac.id/wp-json/wp/v2/pages/{peta[k]['tf']}?_fields=modified_gmt"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=40) as r:
                # Bila sudah diantrekan, "dasar" lama dipertahankan.
                antrian.setdefault(k, {"dasar": json.load(r)["modified_gmt"]})
    f.write_text(json.dumps(antrian, indent=1) + "\n")
    print("\n".join(f"{k}  (dasar {v['dasar']})" for k, v in antrian.items()) or "Antrean kosong.")


if __name__ == "__main__":
    main(sys.argv[1:])
