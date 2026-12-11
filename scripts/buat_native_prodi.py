#!/usr/bin/env python3
"""
Halaman prodi standar (100% widget native Elementor, tanpa HTML/style/svg/script):
  - Hero navy + ilustrasi
  - 4 kartu ringkas sejajar penuh; kartu Akreditasi menampilkan logo LAM Teknik
  - Pengantar 2 kolom + kartu Visi Keilmuan (lime)
  - Akordeon rapi (nested-accordion, jarak antar-item 12px, ikon di kanan, hover/aktif navy)
  - Tautan PDF yang sudah live di tf/v1 dipertahankan otomatis lewat PDF_URLS.

Jalankan: python3 scripts/buat_native_prodi.py
  -> menulis elementor/native/prodi-<nama>.json DAN deploy/halaman/prodi-<kode>.json
"""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import buat_prodi as bpr  # noqa: E402
import buat_elementor as be  # noqa: E402
import buat_profil_dosen as bp  # noqa: E402
import native_tipografi as nt  # noqa: E402

ROOT = be.ROOT
PNG = ROOT / "data" / "prodi" / "png-tf"
URLS = json.loads((PNG / "urls.json").read_text()) if (PNG / "urls.json").exists() else {}
LOGO_LAM = "https://tf.ugm.ac.id/wp-content/uploads/sites/7/2026/11/lam-teknik-s.png"

NAVY = "#073C64"
DARK = "#1A2C43"
LIME = "#C8E86D"
INK = "#161616"
ABU_TEKS = "#636363"
GARIS = "#E3E3E3"
PUTIH = "#FFFFFF"

# Tautan PDF resmi yang sudah dipasang di tf/v1 (Catatan 66)
PDF_URLS = {
    ("teknik-nuklir", "Dokumen Kurikulum 2026"): "https://tf.ugm.ac.id/wp-content/uploads/sites/7/2026/11/Panduan-Akademik-Program-Sarjana-Program-Teknik-Nuklir.docx-1.pdf",
    ("teknik-nuklir", "Laporan Kinerja Akademik TA 2024/2025"): "https://tf.ugm.ac.id/wp-content/uploads/sites/7/2026/11/Laporan-Kinerja-Prodi-STN-TA2024-2025-Final.pdf",
    ("teknik-nuklir", "Laporan Kinerja Akademik TA 2023/2024"): "https://tf.ugm.ac.id/wp-content/uploads/sites/7/2026/11/Laporan-Kinerja-Akademik-Prodi-STN-TA2023-2024-Final.pdf",
    ("teknik-nuklir", "Laporan Kinerja Akademik TA 2022/2023"): "https://tf.ugm.ac.id/wp-content/uploads/sites/7/2026/11/Laporan-Kinerja-Prodi-STN-2022-2023-10-04-Final.pdf",
    ("teknik-nuklir", "Laporan Kinerja Akademik TA 2021/2022"): "https://tf.ugm.ac.id/wp-content/uploads/sites/7/2026/11/Laporan-Kinerja-Prodi-STN-2021-2022-09-19-Final.pdf",
    ("teknik-fisika", "Dokumen Kurikulum Teknik Fisika"): "https://tf.ugm.ac.id/wp-content/uploads/sites/7/2026/10/Naskah-Akademik-Kurikulum-STF-2026-v23-Final.pdf",
    ("iup-teknik-nuklir", "Dokumen Kurikulum IUP Teknik Nuklir"): "https://drive.google.com/file/d/1uaAga5hvEiE8J7gEDB0fdcqn1uwAQb0Q/view?usp=sharing",
}

CUR_PRODI = [""]


def url_png(nama):
    nama = nama.removesuffix(".svg")
    return URLS.get(nama, f"https://raw.githubusercontent.com/chilmion/dtntf-publikasi/main/data/prodi/png-tf/{nama}.png")


_orig_html_blok = bpr.html_blok


def html_blok(md):
    md = re.sub(r"!\[(.*?)\]\(svg:(.+?)\)", lambda m: f"![{m.group(1)}](TFPNG:{m.group(2)})", md)
    out = _orig_html_blok(md)
    return re.sub(r'src="[^"]*?TFPNG:([^"]+)"', lambda m: f'src="{url_png(m.group(1))}"', out)


bpr.html_blok = html_blok
_orig_hero = bpr.hero


def hero(judul, lead, hm):
    hm = dict(hm)
    if hm.get("gambar", "").endswith(".svg"):
        hm["gambar"] = "TFPNG:" + hm["gambar"][:-4]
    w = _orig_hero(judul, lead, hm)
    s = json.dumps(w, ensure_ascii=False)
    s = re.sub(r'https?://[^"]*?/prodi/TFPNG:([^"]+)', lambda m: url_png(m.group(1)), s)
    return json.loads(s)


bpr.hero = hero


def _h(tek, ukur, warna, bobot="700", tag="h4", font="Plus Jakarta Sans", spasi=0):
    return be.widget(
        "heading",
        title=tek,
        header_size=tag,
        title_color=warna,
        typography_typography="custom",
        typography_font_family=font,
        typography_font_weight=bobot,
        typography_font_size=be.ukuran_(ukur),
        typography_letter_spacing={"unit": "px", "size": spasi, "sizes": []},
        typography_line_height={"unit": "em", "size": 1.2, "sizes": []},
    )


def kartu_bento_standar(k):
    gaya, label, nilai, ket = k
    bg = {"lime": LIME, "navy": NAVY, "putih": PUTIH, "abu": bp.ABU}[gaya]
    ink = PUTIH if gaya == "navy" else (DARK if gaya == "lime" else INK)
    isi_clr = PUTIH if gaya == "navy" else (DARK if gaya == "lime" else ABU_TEKS)
    kicker_clr = PUTIH if gaya == "navy" else (DARK if gaya == "lime" else NAVY)

    is_akred = "akreditasi" in label.lower()
    anak = []
    if is_akred:
        badge_logo = be.container(
            [
                be.widget(
                    "image",
                    image={"url": LOGO_LAM, "id": "", "alt": "LAM Teknik"},
                    image_size="full",
                    width={"unit": "px", "size": 36, "sizes": []},
                    height={"unit": "px", "size": 36, "sizes": []},
                    _title="Logo LAM Teknik",
                    **{"object-fit": "contain"},
                )
            ],
            content_width="full",
            width={"unit": "px", "size": 48, "sizes": []},
            flex_align_items="center",
            flex_justify_content="center",
            _flex_size="none",
            background_background="classic",
            background_color=PUTIH,
            border_radius=bp.sudut(8),
            padding=bp.ruang(6),
            _title="Badge LAM Teknik",
        )
        kepala_baris = be.container(
            [bpr.label_kecil(label, kicker_clr), badge_logo],
            content_width="full",
            flex_direction="row",
            flex_wrap="nowrap",
            flex_justify_content="space-between",
            flex_align_items="center",
            flex_gap=be.gap(8),
            padding=bp.ruang(0),
            _title="Header Kartu Akreditasi",
        )
        anak.append(kepala_baris)
    else:
        anak.append(bpr.label_kecil(label, kicker_clr))

    anak.append(bpr.angka(nilai, ink))
    anak.append(bp.teks(f"<p>{bpr.inline(ket)}</p>", isi_clr, 15, None))

    t = bp.tile(anak, bg, 23.6, garis=(gaya == "putih"))
    t["settings"]["width_tablet"] = be.ukuran(48.5, "%")
    t["settings"]["width_mobile"] = be.ukuran(100, "%")
    t["settings"]["_flex_size"] = "none"
    t["settings"]["flex_gap"] = be.gap(8)
    t["settings"]["_title"] = f"Kartu {label}"
    return t


def kartu_dok(judul, ket, sampul, tag, url=""):
    if not url:
        url = PDF_URLS.get((CUR_PRODI[0], judul), "")
    link = {"url": url, "is_external": "on" if url else "", "nofollow": "", "custom_attributes": ""}
    cover = be.container(
        [
            _h("DTNTF · UGM", 11, LIME, "700", "span", "Barlow"),
            _h(sampul.replace(";", " "), 22, PUTIH, "800", "span"),
        ],
        content_width="full",
        flex_direction="column",
        justify_content="space-between",
        width=be.ukuran(240, "px"),
        width_mobile=be.ukuran(100, "%"),
        _flex_size="none",
        flex_gap=be.gap(18),
        background_background="classic",
        background_color=NAVY,
        border_radius=bp.sudut(8),
        padding=bp.ruang(16),
        _title="Sampul dokumen",
    )
    tombol = be.widget(
        "button",
        text="Unduh dokumen",
        link=link,
        align="left",
        background_color=NAVY,
        button_text_color=PUTIH,
        border_radius=bp.sudut(999),
        typography_typography="custom",
        typography_font_family="Barlow",
        typography_font_weight="600",
        typography_font_size=be.ukuran_(14),
        text_padding={"unit": "px", "top": "10", "right": "18", "bottom": "10", "left": "18", "isLinked": False},
    )
    isi = be.container(
        [_h(judul, 17, NAVY), bp.teks(f"<p>{bpr.inline(ket)}</p>", "#5B6670", 14, None), tombol],
        content_width="full",
        flex_direction="column",
        flex_gap=be.gap(8),
        _flex_size="grow",
        _title="Isi kartu dokumen",
    )
    return be.container(
        [cover, isi],
        content_width="full",
        flex_direction="row",
        flex_direction_mobile="column",
        flex_gap=be.gap(18),
        flex_align_items="center",
        width=be.ukuran(100, "%"),
        background_background="classic",
        background_color=PUTIH,
        border_border="solid",
        border_width={"unit": "px", "top": "1", "right": "1", "bottom": "1", "left": "1", "isLinked": True},
        border_color=GARIS,
        border_radius=bp.sudut(14),
        padding=bp.ruang(16),
        _title="Kartu dokumen: " + judul,
    )


def widget_blok(md):
    """Markdown -> daftar widget/container native (tanpa HTML kustom)."""
    out, para, bul, tab, dok = [], [], [], [], []

    def tutup():
        nonlocal para, bul, tab
        if para:
            out.append(bp.teks("<p>" + bpr.inline(" ".join(para)) + "</p>", ABU_TEKS, 16, None))
        if bul:
            out.append(bp.teks("<ul>" + "".join(f"<li>{bpr.inline(b)}</li>" for b in bul) + "</ul>", ABU_TEKS, 16, None))
        if tab:
            out.append(bp.teks(bpr.tabel_html(tab), INK, 15, None))
        para, bul, tab = [], [], []

    def tutup_dok():
        if dok:
            # 1 kolom menurun (terbaru di atas) sesuai checklist revisi #10 & #11
            out.append(
                be.container(
                    [kartu_dok(*d) for d in dok],
                    content_width="full",
                    flex_direction="column",
                    flex_gap=be.gap(16),
                    padding=bp.ruang(0),
                    _title="Dokumen",
                )
            )
            dok.clear()

    for baris in md.split("\n"):
        b = baris.rstrip()
        if not b.strip():
            tutup()
            continue
        md_ = re.fullmatch(r"\[\[dokumen (.+?)\]\]", b.strip())
        if not md_:
            tutup_dok()
        if md_:
            tutup()
            dok.append([x.strip() for x in md_.group(1).split("|")])
            continue
        if b.startswith("### "):
            tutup()
            out.append(_h(b[4:], 21, INK, "600", "h4", spasi=-0.4))
            continue
        if b.startswith("> "):
            tutup()
            out.append(bp.tile([bp.subjudul(b[2:], DARK)], LIME))
            continue
        m = re.fullmatch(r"!\[(.*?)\]\((.+?)\)", b.strip())
        if m:
            tutup()
            nm = m.group(2)
            u = url_png(nm[4:]) if nm.startswith("svg:") else URLS.get(nm.rsplit(".", 1)[0], f"{be.BASE}/prodi/{nm}")
            out.append(
                be.widget(
                    "image",
                    image={"url": u, "id": "", "alt": m.group(1)},
                    image_size="full",
                    width=be.ukuran(100, "%"),
                    image_border_radius=bp.sudut(10),
                    _title="Gambar: " + m.group(1)[:40],
                )
            )
            continue
        if b.strip() == "[[lorem]]":
            tutup()
            out.append(bp.teks("<p>Informasi sedang dalam proses pemutakhiran oleh program studi.</p>", ABU_TEKS, 16, None))
            continue
        if b.startswith("- "):
            if para:
                tutup()
            bul.append(b[2:])
            continue
        if b.startswith("|"):
            tab.append(b)
            continue
        if bul:
            tutup()
        para.append(b.strip())
    tutup()
    tutup_dok()
    return out


def akordeon_native(bagian):
    """Accordion rapi: jarak antar-item 12px, ikon di ujung kanan, hover/aktif navy, tanpa kotak dobel."""
    items, anak = [], []
    for j, isi in bagian:
        iid = be.eid()[:7]
        items.append({"item_title": j, "_id": iid, "element_css_id": ""})
        anak.append(
            be.container(
                widget_blok(isi),
                content_width="full",
                flex_direction="column",
                flex_gap=be.gap(16),
                padding=bp.ruang(24),
                padding_mobile=bp.ruang(16),
                background_background="classic",
                background_color=PUTIH,
                _title=j,
            )
        )
    w = be.widget(
        "nested-accordion",
        items=items,
        title_tag="h3",
        default_state="all_collapsed",
        max_items_expended="one",
        accordion_item_title_position_horizontal="stretch",
        accordion_item_title_icon_position="end",
        accordion_item_title_icon={"value": "fas fa-chevron-down", "library": "fa-solid"},
        accordion_item_title_icon_active={"value": "fas fa-chevron-up", "library": "fa-solid"},
        accordion_item_title_space_between=be.ukuran_(12),
        accordion_padding={"unit": "px", "top": "18", "right": "22", "bottom": "18", "left": "22", "isLinked": False},
        accordion_border_normal_border="solid",
        accordion_border_normal_width=bp.ruang(1),
        accordion_border_normal_color=GARIS,
        accordion_border_hover_border="solid",
        accordion_border_hover_width=bp.ruang(1),
        accordion_border_hover_color=NAVY,
        accordion_border_active_border="solid",
        accordion_border_active_width=bp.ruang(1),
        accordion_border_active_color=NAVY,
        accordion_border_radius=bp.sudut(10),
        accordion_background_normal_background="classic",
        accordion_background_normal_color=PUTIH,
        accordion_background_hover_background="classic",
        accordion_background_hover_color=NAVY,
        accordion_background_active_background="classic",
        accordion_background_active_color=NAVY,
        content_background_background="classic",
        content_background_color=PUTIH,
        content_border_border="solid",
        content_border_width=bp.ruang(1),
        content_border_color=GARIS,
        title_typography_typography="custom",
        title_typography_font_family="Plus Jakarta Sans",
        title_typography_font_weight="600",
        title_typography_font_size=be.ukuran_(20),
        title_typography_font_size_mobile=be.ukuran_(17),
        title_typography_line_height={"unit": "em", "size": 1.35, "sizes": []},
        normal_title_color=INK,
        hover_title_color=PUTIH,
        active_title_color=PUTIH,
        normal_icon_color=NAVY,
        hover_icon_color=LIME,
        active_icon_color=LIME,
        _title="Akordeon Program Studi",
    )
    w["elements"] = anak
    return be.container(
        [w],
        content_width="full",
        flex_direction="column",
        padding=bp.ruang(0),
        _title="Bagian akordeon",
    )


def halaman_v2(md):
    meta, bagian = bpr.bagi(md)
    (j0, i0), *lain = bagian
    paras = [p.strip() for p in i0.split("\n\n") if p.strip()]
    anak = [bpr.hero(meta["hero"].get("judul", j0), paras[0], meta["hero"])]
    anak[0]["settings"]["_title"] = "Hero"
    if meta["kartu"]:
        anak.append(
            be.container(
                [kartu_bento_standar(k) for k in meta["kartu"]],
                content_width="full",
                flex_direction="row",
                flex_wrap="wrap",
                flex_justify_content="space-between",
                flex_align_items="stretch",
                flex_gap=be.gap(16),
                flex_direction_mobile="column",
                padding=bp.ruang(0),
                _title="Kartu ringkas",
            )
        )
    if len(paras) > 1:
        t = bp.teks("".join("<p>" + bpr.inline(p) + "</p>" for p in paras[1:]), ABU_TEKS, 17)
        t["settings"]["text_columns"] = "2"
        t["settings"]["text_columns_mobile"] = "1"
        t["settings"]["column_gap"] = {"unit": "px", "size": 40, "sizes": []}
        anak.append(t)
    akor = []
    for j, isi in lain:
        if j.lower().startswith("mitra"):
            continue
        if j.lower().startswith("visi"):
            anak.append(bpr.kartu_visi(j, isi))
        else:
            akor.append((j, isi))
    if akor:
        anak.append(akordeon_native(akor))
    h = be.halaman_katur(anak)
    h["settings"]["_title"] = "Halaman prodi"
    h["settings"]["flex_gap"] = be.gap(32)
    return h


bpr.halaman_v2 = halaman_v2

PRODI_LIST = (
    ("teknik-nuklir", "prodi-tn", "Prodi Sarjana Teknik Nuklir"),
    ("teknik-fisika", "prodi-tf", "Prodi S1 Teknik Fisika"),
    ("iup-teknik-nuklir", "prodi-iup", "IUP Teknik Nuklir"),
    ("magister-teknik-fisika", "prodi-magister", "Magister Teknik Fisika"),
)


def main():
    for nama, dep_key, judul in PRODI_LIST:
        CUR_PRODI[0] = nama
        be._n[0] = 0
        md = (ROOT / "manual" / "prodi" / f"{nama}.md").read_text(encoding="utf-8")
        h = bpr.halaman_v2(md) if "@hero" in md else bpr.halaman(md, judul)[0]
        nt.terapkan(h)

        def patch_str(s):
            s = re.sub(
                r"https://chilmion\.github\.io/dtntf-publikasi/data/prodi/([A-Za-z0-9_.-]+)",
                lambda m: URLS.get(m.group(1).rsplit(".", 1)[0], m.group(0)),
                s,
            )
            return s.replace("[[lorem]]", "Informasi sedang dalam proses pemutakhiran oleh program studi.")

        s_exp = patch_str(
            json.dumps({"version": "0.4", "title": judul, "type": "container", "content": [h], "page_settings": []}, ensure_ascii=False)
        )
        assert "<style" not in s_exp and "<svg" not in s_exp and "<script" not in s_exp and '"widgetType": "html"' not in s_exp, nama
        (ROOT / "elementor" / "native" / f"prodi-{nama}.json").write_text(s_exp, encoding="utf-8")

        s_dep = patch_str(json.dumps({"elements": [h], "custom_css": ""}, ensure_ascii=False, indent=1))
        (ROOT / "deploy" / "halaman" / f"{dep_key}.json").write_text(s_dep, encoding="utf-8")
        print(f"ok {dep_key} ({nama}): {len(s_dep):,} bytes")


if __name__ == "__main__":
    main()
