#!/usr/bin/env python3
"""
Halaman Pengabdian kepada Masyarakat (/pengabdian/), 100% widget native Elementor:
  1. Banner navy + remah roti
  2. Peta Jalan Pengabdian kepada Masyarakat (PkM) DTNTF 2026-2031
     (dari Buku Peta Jalan P2M DTNTF 2026-2031: Gambar 1.2 + Gambar 3.1 + 5 Tema Program Unggulan)
  3. Statistik bento (2016-2026) + Grafik Kegiatan per tahun (PNG berangka)
  4. Daftar Kegiatan Pengabdian per Tahun (2026-2016) bergaya accordion sama seperti halaman Publikasi
     (menggantikan grid artikel "Kegiatan bersama mitra").

Jalankan: python3 scripts/buat_native_pengabdian.py
  -> menulis deploy/halaman/pengabdian.json DAN elementor/native/pengabdian.json
"""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import buat_elementor as be  # noqa: E402
import buat_profil_dosen as bp  # noqa: E402
import buat_native_orang as bo  # noqa: E402
import buat_native_mitra as bm  # noqa: E402
import native_tipografi as nt  # noqa: E402

ROOT = be.ROOT
KAT = "Pengabdian kepada Masyarakat"
PETA26_JSON = ROOT / "data" / "kbk" / "peta-jalan-2026.json"
CDN_PETA = "https://cdn.jsdelivr.net/gh/chilmion/dtntf-publikasi@paket-deploy/deploy/kbk-peta/"
esc = bp.esc

NAVY = "#073C64"
DARK = "#1A2C43"
LIME = "#C8E86D"
INK = "#161616"
ABU_TEKS = "#636363"
GARIS = "#E3E3E3"
LATAR_ABU = "#F5F5F5"
PUTIH = "#FFFFFF"

R = json.loads((ROOT / "data/agregat/ringkas.json").read_text(encoding="utf-8"))
SERI = {t["tahun"]: t["per_kategori"].get(KAT, 0) for t in R["per_tahun"] if 2016 <= t["tahun"] <= 2026}
DOS = set()
PER_TAHUN = {}
for y in sorted(SERI.keys(), reverse=True):
    entri = [
        e for e in json.loads((ROOT / f"data/agregat/{y}.json").read_text(encoding="utf-8")).get("entri", [])
        if e.get("kategori") == KAT
    ]
    PER_TAHUN[y] = entri
    for e in entri:
        DOS.update(d["slug"] for d in e.get("dosen", []))

TOTAL = sum(SERI.values())
PUNCAK = max(SERI, key=SERI.get)

AKRONIM = {
    "UGM", "DTNTF", "FT", "DIY", "DIY,", "PKM", "KKN", "PPM", "KKN-PPM", "UMKM", "PLTS",
    "PLTMH", "RSU", "RSUD", "UGD", "SD", "SMP", "SMA", "SMK", "MAN", "MTS", "PAUD", "TK",
    "RT", "RW", "BPBD", "BNPB", "BAPETEN", "BRIN", "BATAN", "IAEA", "IOT", "AI", "VR",
    "BEMS", "EEWS", "GWL", "PV", "LED", "SOP", "SDM", "BUMDES", "KWT", "POSYANDU", "TNI",
    "RI", "TKT", "HKI", "B3", "LTJ", "X-RAY", "CT", "MRI", "K3", "APAR", "PLN", "PDAM",
    "BUMN", "DPRD", "PEMDA", "PEMKAB", "DESA", "MIPA", "STEM", "STEAM", "EBT", "NRE",
}


def rapi_judul(s):
    """Rapikan judul SINTA yang sering ALL-CAPS agar enak dibaca tanpa merusak singkatan umum."""
    s = re.sub(r"\s+", " ", (s or "").strip())
    if not s:
        return s
    huruf = [c for c in s if c.isalpha()]
    if huruf and sum(1 for c in huruf if c.isupper()) / len(huruf) < 0.7:
        return s
    kecil = {"dan", "di", "ke", "dari", "pada", "untuk", "dengan", "yang", "dalam", "sebagai", "melalui", "bagi", "oleh", "atau", "serta", "tentang", "secara", "menuju", "berbasis"}
    kata = s.split(" ")
    hasil = []
    for idx, w in enumerate(kata):
        bersih = re.sub(r"^[^A-Za-z0-9]+|[^A-Za-z0-9]+$", "", w)
        if bersih.upper() in AKRONIM or (len(bersih) <= 4 and bersih.isupper() and any(ch.isdigit() for ch in bersih)):
            hasil.append(w.upper())
        elif idx > 0 and bersih.lower() in kecil:
            hasil.append(w.lower())
        else:
            # Kapital huruf pertama saja
            hasil.append(re.sub(r"([A-Za-z])([A-Za-z]*)", lambda m: m.group(1).upper() + m.group(2).lower(), w, count=1))
    return " ".join(hasil)


def bersihkan_skema(v):
    v = (v or "").strip()
    m = re.match(r"^(.+?)\s*\(\s*\1\s*\)$", v, re.I)
    if m:
        return m.group(1).strip()
    return v


def tile_angka(kelas, angka, label):
    bg = {"lime": LIME, "putih": PUTIH, "abu": LATAR_ABU, "navy": NAVY}[kelas]
    ink = PUTIH if kelas == "navy" else DARK
    a = be.widget(
        "heading",
        title=f"{angka:,}".replace(",", ".") if angka else "–",
        header_size="div",
        title_color=ink,
        typography_typography="custom",
        typography_font_family="Plus Jakarta Sans",
        typography_font_weight="400",
        typography_font_size=be.ukuran_(56),
        typography_font_size_mobile=be.ukuran_(34),
        typography_line_height={"unit": "em", "size": 1.15, "sizes": []},
        typography_letter_spacing={"unit": "px", "size": -2, "sizes": []},
    )
    t = bp.tile([bp.kicker(label, PUTIH if kelas == "navy" else NAVY), a], bg, 23.5, garis=(kelas == "putih"))
    t["settings"]["width_tablet"] = be.ukuran(48.5, "%")
    t["settings"]["_title"] = "Statistik: " + label
    return t


def gambar_peta(fname, alt, caption):
    url = CDN_PETA + fname
    return be.container(
        [
            be.widget(
                "image",
                image={"url": url, "id": "", "alt": alt},
                image_size="full",
                link_to="custom",
                link={"url": url, "is_external": "on", "nofollow": "", "custom_attributes": ""},
                width=be.ukuran(100, "%"),
                image_border_radius=bp.sudut(10),
                _title=alt[:45],
            ),
            bp.teks(
                f'<p style="text-align:center">{esc(caption)} · <em>Klik gambar untuk memperbesar</em></p>',
                ABU_TEKS,
                14,
                None,
            ),
        ],
        content_width="full",
        flex_direction="column",
        flex_gap=be.gap(10),
        background_background="classic",
        background_color=PUTIH,
        border_border="solid",
        border_width=bp.ruang(1),
        border_color=GARIS,
        border_radius=bp.sudut(12),
        padding=bp.ruang(20),
        padding_mobile=bp.ruang(12),
        _title="Kartu " + alt[:35],
    )


def accordion_gaya(items, panels, title_text, tag="h3"):
    acc = be.widget(
        "nested-accordion",
        items=items,
        title_tag=tag,
        default_state="all_collapsed",
        max_items_expended="one",
        accordion_item_title_position_horizontal="stretch",
        accordion_item_title_icon_position="end",
        accordion_item_title_icon={"value": "fas fa-arrow-down", "library": "fa-solid"},
        accordion_item_title_icon_active={"value": "fas fa-arrow-up", "library": "fa-solid"},
        accordion_item_title_space_between=be.ukuran_(10),
        accordion_border_normal_border="solid",
        accordion_border_normal_width={"unit": "px", "top": "0", "right": "0", "bottom": "1", "left": "0", "isLinked": False},
        accordion_border_normal_color="#CAC0BE",
        accordion_border_hover_border="solid",
        accordion_border_hover_width={"unit": "px", "top": "0", "right": "0", "bottom": "1", "left": "0", "isLinked": False},
        accordion_border_hover_color=NAVY,
        accordion_border_active_border="none",
        accordion_background_hover_background="classic",
        accordion_background_hover_color=NAVY,
        accordion_background_active_background="classic",
        accordion_background_active_color=NAVY,
        content_background_background="classic",
        content_background_color=PUTIH,
        content_border_border="none",
        title_typography_typography="custom",
        title_typography_font_family="Plus Jakarta Sans",
        title_typography_font_weight="500",
        title_typography_font_size=be.ukuran_(17),
        title_typography_font_size_mobile=be.ukuran_(16),
        title_typography_line_height={"unit": "em", "size": 1.3, "sizes": []},
        normal_title_color=INK,
        hover_title_color=PUTIH,
        active_title_color=PUTIH,
        normal_icon_color=INK,
        hover_icon_color=PUTIH,
        active_icon_color=PUTIH,
        _title=title_text,
    )
    acc["elements"] = panels
    return acc


TEMA_RINGKAS = [
    (
        1,
        "Pemanfaatan Teknologi Nuklir dan Keselamatan Radiasi",
        "Penguatan edukasi, pelatihan keselamatan dan keamanan nuklir, evaluasi paparan radiasi fasilitas kesehatan dan layanan publik (antara lain RSU Islam Klaten dan Lapas Cebongan), serta bimbingan teknis pemanfaatan teknologi nuklir secara aman.",
    ),
    (
        2,
        "Mitigasi dan Kesiapsiagaan Bencana",
        "Peningkatan kesiapsiagaan masyarakat dan lembaga melalui penerapan sistem pemantauan serta peringatan dini gempa bumi dan banjir lahar hujan, komunikasi radio kebencanaan, serta pemetaan partisipatif batas aman tsunami.",
    ),
    (
        3,
        "Kemandirian Energi dan Teknologi Tepat Guna",
        "Pemanfaatan energi terbarukan dan teknologi tepat guna berbasis potensi lokal — seperti irigasi surya, penerangan berbasis sensor, dan penyulingan minyak atsiri — untuk mendorong produktivitas pertanian, UMKM, dan kemandirian energi.",
    ),
    (
        4,
        "Lingkungan Binaan Sehat dan Berkelanjutan",
        "Pendampingan audit dan konservasi energi, edukasi bangunan hijau, pengembangan Green Campus, serta penyusunan rekomendasi teknis menuju bangunan sehat, nyaman, hemat energi, dan rendah emisi karbon.",
    ),
    (
        5,
        "Peningkatan Literasi Sains dan Teknologi",
        "Pengembangan materi dan media pembelajaran sains aplikatif, penyusunan modul praktikum, serta pelatihan teknologi seperti dasar Internet of Things (IoT) bagi siswa dan guru.",
    ),
]


def seksi_peta_pkm(pkm):
    g1 = gambar_peta(pkm["gambar_departemen"], "Peta Jalan PkM DTNTF 2026–2043", pkm["caption_departemen"])
    g2 = gambar_peta(pkm["gambar_program"], "Peta Jalan Program Unggulan PkM DTNTF 2026–2031", pkm["caption_program"])

    # 5 Tema Program Unggulan dalam dropdown ringkas (1 paragraf singkat per tema)
    t_items = []
    t_panels = []
    for no, judul, ringkas in TEMA_RINGKAS:
        iid = be.eid()[:7]
        t_items.append({"item_title": f"{no:02d}  {judul}", "_id": iid, "element_css_id": ""})
        panel = be.container(
            [bp.teks(f"<p>{esc(ringkas)}</p>", ABU_TEKS, 15, None)],
            content_width="full",
            flex_direction="column",
            padding=bp.ruang(16),
            padding_mobile=bp.ruang(12),
            _title=f"Tema PkM {no}",
        )
        t_panels.append(panel)

    sub_tema = be.widget(
        "heading",
        title="Lima Tema Program Unggulan PkM (2026–2031)",
        header_size="h3",
        title_color=INK,
        typography_typography="custom",
        typography_font_family="Plus Jakarta Sans",
        typography_font_weight="600",
        typography_font_size=be.ukuran_(22),
        typography_font_size_mobile=be.ukuran_(20),
        typography_line_height={"unit": "em", "size": 1.3, "sizes": []},
    )
    acc_tema = accordion_gaya(t_items, t_panels, "Tema Program Unggulan PkM", tag="h4")

    return bm.blok(
        "Peta Jalan Pengabdian kepada Masyarakat 2026–2031",
        "PkM DTNTF 2026–2031 difokuskan pada pengabdian berbasis kebutuhan masyarakat melalui kepakaran dosen dan hilirisasi riset dalam lima tema unggulan.",
        [g1, g2, sub_tema, acc_tema],
        LATAR_ABU,
    )


def seksi_daftar_pkm():
    items = []
    panels = []
    for y in sorted(PER_TAHUN.keys(), reverse=True):
        daftar = PER_TAHUN[y]
        if not daftar:
            continue
        iid = be.eid()[:7]
        items.append({"item_title": f"{y}  ({len(daftar)} kegiatan)", "_id": iid, "element_css_id": ""})
        baris_li = []
        for e in daftar:
            judul = rapi_judul(e.get("judul") or "")
            skema = bersihkan_skema(e.get("venue") or "")
            dosen_links = ", ".join(
                f'<a href="/{esc(d["slug"])}/" style="color:{NAVY};text-decoration:none;font-weight:500">{esc(d["nama"])}</a>'
                for d in (e.get("dosen") or [])
            )
            meta = []
            if skema:
                meta.append(f"<strong>{esc(skema)}</strong>")
            if dosen_links:
                meta.append(dosen_links)
            meta_html = f'<br><span style="font-size:14px;color:{ABU_TEKS}">{" · ".join(meta)}</span>' if meta else ""
            baris_li.append(f'<li style="margin-bottom:12px;line-height:1.55"><strong>{esc(judul)}</strong>{meta_html}</li>')

        html_list = '<ol style="padding-left:20px;margin:0">' + "".join(baris_li) + "</ol>"
        panel = be.container(
            [bp.teks(html_list, INK, 15, None)],
            content_width="full",
            flex_direction="column",
            padding=bp.ruang(18),
            padding_mobile=bp.ruang(12),
            _title=f"Daftar PkM {y}",
        )
        panels.append(panel)

    acc = accordion_gaya(items, panels, "Daftar Kegiatan Pengabdian per Tahun", tag="h3")
    return bm.blok(
        "Daftar Kegiatan Pengabdian kepada Masyarakat (2016–2026)",
        f"Rekap {TOTAL} kegiatan pengabdian kepada masyarakat dosen DTNTF per tahun (sumber: SINTA). Klik tahun untuk membuka daftar lengkap.",
        [acc],
        PUTIH,
    )


def main():
    pkm = json.loads(PETA26_JSON.read_text())["pkm"]
    be._n[0] = 0

    sec_peta = seksi_peta_pkm(pkm)
    stat = bm.baris(
        [
            tile_angka("lime", TOTAL, "Kegiatan 2016–2026"),
            tile_angka("putih", len(DOS), "Dosen terlibat"),
            tile_angka("abu", SERI[PUNCAK], f"Tahun puncak ({PUNCAK})"),
            tile_angka("navy", SERI[2026], "Kegiatan tahun 2026"),
        ],
        judul="Statistik",
    )
    grafik = be.widget(
        "image",
        image={
            "url": bm.B + "dtntf-pengabdian-per-tahun-scaled.png",
            "id": "",
            "alt": "Grafik kegiatan pengabdian kepada masyarakat per tahun, 2016 sampai 2026: "
            + ", ".join(f"{y} {n}" for y, n in sorted(SERI.items())),
        },
        image_size="full",
        width=be.ukuran(100, "%"),
        _title="Grafik kegiatan per tahun",
    )
    sec_g = bm.blok(
        "Kegiatan per tahun",
        "Jumlah kegiatan pengabdian kepada masyarakat DTNTF per tahun, 2016–2026 (sumber: SINTA).",
        [grafik],
        PUTIH,
    )
    sec_daftar = seksi_daftar_pkm()

    d = bo.halaman([sec_peta, stat, sec_g, sec_daftar], "Pengabdian kepada Masyarakat", "Pengabdian")
    nt.terapkan(d["content"][0])
    s_exp = json.dumps(d, ensure_ascii=False)
    assert "<style" not in s_exp and "<svg" not in s_exp and "<script" not in s_exp and '"widgetType": "html"' not in s_exp
    (ROOT / "elementor" / "native" / "pengabdian.json").write_text(s_exp, encoding="utf-8")

    s_dep = json.dumps({"elements": d["content"], "custom_css": ""}, ensure_ascii=False, indent=1)
    (ROOT / "deploy" / "halaman" / "pengabdian.json").write_text(s_dep, encoding="utf-8")
    print(f"ok pengabdian: {TOTAL} kegiatan ({len(PER_TAHUN)} tahun) + Peta Jalan PkM ({len(s_dep):,} bytes)")


if __name__ == "__main__":
    main()
