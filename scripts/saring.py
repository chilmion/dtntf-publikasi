"""Penyaring luaran per dosen (stdlib saja).

Tab Garuda SINTA dicocokkan berdasarkan NAMA, jadi dosen bernama tunggal
(mis. Faridah) kemasukan artikel orang lain. Dosen di GARUDA_ABAIKAN tidak
memakai entri Garuda sama sekali; Scopus, buku, paten, PPM, dan penelitian
tetap (semuanya berbasis ID SINTA, bukan nama).
Dipakai build.py (saat scrape) dan manual.py (idempoten, tiap penerbitan).
"""
GARUDA_ABAIKAN = {"faridah"}


def saring_artikel(slug, artikel):
    if slug not in GARUDA_ABAIKAN:
        return artikel
    return [a for a in artikel if a.get("sumber") != "garuda"]


def terapkan(d):
    """Saring data/<slug>.json yang sudah jadi; hitung ulang ringkasan turunannya. True bila berubah."""
    if d.get("slug") not in GARUDA_ABAIKAN:
        return False
    pub = d.get("publikasi") or []
    baru = [a for a in pub if a.get("sumber") != "garuda"]
    if len(baru) == len(pub):
        return False
    d["publikasi"] = baru
    ps = {}
    for a in baru:
        if not a.get("manual"):
            ps[a["sumber"]] = ps.get(a["sumber"], 0) + 1
    d["per_sumber"] = ps
    d.setdefault("ringkas", {})["publikasi_garuda"] = 0
    ilmiah = [a for a in baru if a.get("sumber") in ("scopus", "garuda", "buku")]
    pt = {}
    for a in ilmiah:
        if a.get("tahun"):
            e = pt.setdefault(a["tahun"], {"tahun": a["tahun"], "publikasi": 0, "sitasi": 0})
            e["publikasi"] += 1
            e["sitasi"] += a.get("sitasi") or 0
    d["per_tahun"] = sorted(pt.values(), key=lambda x: x["tahun"])
    v = {}
    for a in ilmiah:
        if a.get("venue"):
            v[a["venue"]] = v.get(a["venue"], 0) + 1
    d["venue_teratas"] = [{"nama": k, "jumlah": n} for k, n in sorted(v.items(), key=lambda kv: -kv[1])[:10]]
    return True
