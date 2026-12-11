#!/usr/bin/env python3
"""Antrean deploy ke tf.ugm.ac.id.

  python3 scripts/antre.py panduan layanan   # tambahkan halaman yang direvisi
  python3 scripts/antre.py                   # lihat antrean
  python3 scripts/antre.py --selesai         # kosongkan setelah deploy berhasil
  python3 scripts/antre.py --kirim           # kirim paket (yang sudah di-commit) ke GitHub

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


def kirim():
    """Branch paket-deploy hanya berisi deploy/: jsDelivr menolak repo di atas 50 MB."""
    pohon = git("mktree", masuk=f"040000 tree {git('rev-parse', 'HEAD:deploy')}\tdeploy\n")
    lama = git("ls-remote", "origin", "refs/heads/paket-deploy").split()
    induk = []
    if lama:
        git("fetch", "-q", "origin", "paket-deploy")
        induk = ["-p", lama[0]]
    c = git("commit-tree", pohon, *induk, "-m", "Paket deploy")
    git("push", "-q", "origin", f"{c}:refs/heads/paket-deploy")
    print("SHA paket:", c[:10])


def main(args):
    if args == ["--kirim"]:
        return kirim()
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
