#!/usr/bin/env python3
"""
Halaman induk KBK (/kbk/ di v1, /kbk-v2/ di tf), 100% widget native Elementor
(tanpa HTML/style/svg/script), mengikuti DESIGN.md dan deploy/token.json:
- Banner navy + remah roti
- Grid 2 kolom (4 kartu KBK, judul rata tengah) dengan jumlah dosen & riset unggulan 2026-2031
- Peta Jalan Penelitian Departemen (2026-2043) dari Buku Peta Jalan P2M DTNTF 2026-2031
- Tautan memakai slug_tf supaya deploy/pasang.js otomatis menerjemahkan ke slug_v1 di v1.

Jalankan: python3 scripts/buat_native_kbk_induk.py -> deploy/halaman/kbk-induk.json
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import buat_elementor as be  # noqa: E402
import buat_profil_dosen as bp  # noqa: E402

ROOT = be.ROOT
KBK_JSON = ROOT / "data" / "kbk" / "kbk.json"
PETA26_JSON = ROOT / "data" / "kbk" / "peta-jalan-2026.json"
URLS_TF = ROOT / "data" / "kbk" / "urls-tf.json"
PETA = ROOT / "deploy" / "peta.json"
OUT = ROOT / "deploy" / "halaman" / "kbk-induk.json"
CDN_PETA = "https://cdn.jsdelivr.net/gh/chilmion/dtntf-publikasi@paket-deploy/deploy/kbk-peta/"

NAVY = "#073C64"
DARK = "#1A2C43"
LIME = "#C8E86D"
INK = "#161616"
ABU_TEKS = "#636363"
GARIS = "#E3E3E3"
LATAR_ABU = "#F5F5F5"
PUTIH = "#FFFFFF"


def px(n):
    return {"unit": "px", "size": n, "sizes": []}


def em(n):
    return {"unit": "em", "size": n, "sizes": []}


def ruang(t, r=None, b=None, l=None):
    if r is None:
        r = b = l = t
    elif b is None:
        b, l = t, r
    return {
        "unit": "px",
        "top": str(t),
        "right": str(r),
        "bottom": str(b),
        "left": str(l),
        "isLinked": t == r == b == l,
    }


def sudut(n):
    return {
        "unit": "px",
        "top": str(n),
        "right": str(n),
        "bottom": str(n),
        "left": str(n),
        "isLinked": True,
    }


def heading(teks, tag, font, ukuran, tebal, baris, warna, align="left", spasi=0, kapital=False):
    s = {
        "title": teks,
        "header_size": tag,
        "align": align,
        "title_color": warna,
        "typography_typography": "custom",
        "typography_font_family": font,
        "typography_font_weight": str(tebal),
        "typography_font_size": px(ukuran[0]),
        "typography_font_size_tablet": px(ukuran[1]),
        "typography_font_size_mobile": px(ukuran[2]),
        "typography_line_height": em(baris),
        "typography_word_spacing": px(0),
        "typography_letter_spacing": px(spasi) if kapital else em(spasi),
        "typography_text_transform": "uppercase" if kapital else "none",
    }
    return be.widget("heading", **s)


def teks_editor(html, warna, ukuran=(17, 16, 16), tebal="400", baris=1.6, align="left"):
    return be.widget(
        "text-editor",
        editor=html,
        align=align,
        text_color=warna,
        typography_typography="custom",
        typography_font_family="Barlow",
        typography_font_weight=str(tebal),
        typography_font_size=px(ukuran[0]),
        typography_font_size_tablet=px(ukuran[1]),
        typography_font_size_mobile=px(ukuran[2]),
        typography_line_height=em(baris),
        typography_word_spacing=px(0),
    )


def tombol(teks, url, bg, fg, align="center"):
    return be.widget(
        "button",
        text=teks,
        link={"url": url, "is_external": "", "nofollow": "", "custom_attributes": ""},
        align=align,
        background_background="classic",
        background_color=bg,
        button_text_color=fg,
        border_radius=sudut(999),
        typography_typography="custom",
        typography_font_family="Barlow",
        typography_font_weight="600",
        typography_font_size=px(14),
        typography_font_size_tablet=px(14),
        typography_font_size_mobile=px(14),
        typography_line_height=em(1.2),
        typography_letter_spacing=em(0.02),
        text_padding=ruang(12, 22, 12, 22),
    )


def banner():
    crumb = teks_editor(
        '<p><a href="/new/" style="color:#C8E86D;text-decoration:none">Beranda</a> / Penelitian / Kelompok Bidang Keahlian</p>',
        PUTIH,
        ukuran=(14, 14, 14),
        baris=1.55,
    )
    h1 = heading("Kelompok Bidang Keahlian", "h1", "Plus Jakarta Sans", (64, 48, 36), "400", 1.15, PUTIH, spasi=-0.025)
    sub = teks_editor(
        "<p>Empat kelompok bidang keahlian di Departemen Teknik Nuklir dan Teknik Fisika FT UGM yang menaungi pengajaran, penelitian, dan hilirisasi inovasi.</p>",
        PUTIH,
        ukuran=(17, 16, 16),
        baris=1.6,
    )
    return be.container(
        [crumb, h1, sub],
        content_width="boxed",
        boxed_width=px(1180),
        flex_direction="column",
        flex_gap=be.gap(14),
        padding=ruang(56, 24, 56, 24),
        padding_tablet=ruang(44, 24, 44, 24),
        padding_mobile=ruang(36, 20, 36, 20),
        background_background="gradient",
        background_color=NAVY,
        background_color_b=DARK,
        background_gradient_angle={"unit": "deg", "size": 135, "sizes": []},
        _title="Banner KBK Induk",
    )


def kartu_kbk(k, p26_kbk, urls, peta, idx):
    kode = k["kode"]
    peta_key = "kbk-" + kode
    slug_tf = peta[peta_key]["slug_tf"] if peta_key in peta else k["halaman"]
    target_url = "/" + slug_tf + "/"

    gbr_url = urls.get(k.get("gambar", ""), "")
    gelap = idx in (1,)
    bg = NAVY if gelap else (LATAR_ABU if idx == 2 else PUTIH)
    warna_judul = PUTIH if gelap else INK
    warna_teks = PUTIH if gelap else ABU_TEKS
    warna_kicker = LIME if gelap else NAVY
    warna_angka = LIME if gelap else NAVY
    btn_bg = LIME if gelap else NAVY
    btn_fg = DARK if gelap else PUTIH

    anak = []
    if gbr_url:
        anak.append(
            be.widget(
                "image",
                image={"url": gbr_url, "id": "", "alt": k["nama"]},
                image_size="full",
                width={"unit": "%", "size": 100, "sizes": []},
                height=px(220),
                height_mobile=px(190),
                image_border_radius=sudut(10),
                _title="Gambar " + k["nama"],
                **{"object-fit": "cover"},
            )
        )

    kicker_txt = "KBK · " + k["singkatan"] if k.get("singkatan") else "Kelompok Bidang Keahlian"
    anak.append(
        heading(kicker_txt, "span", "Barlow", (12, 12, 12), "600", 1.4, warna_kicker, align="center", spasi=0.8, kapital=True)
    )
    anak.append(
        heading(k["nama"], "h3", "Plus Jakarta Sans", (22, 22, 20), "500", 1.3, warna_judul, align="center", spasi=-0.01)
    )
    anak.append(
        teks_editor(
            f"<p>{bp.esc(k.get('ringkasan') or '')}</p>",
            warna_teks,
            ukuran=(17, 16, 16),
            baris=1.6,
            align="center",
        )
    )

    ketua = k.get("ketua") or {}
    if ketua.get("nama"):
        link_clr = LIME if gelap else NAVY
        anak.append(
            teks_editor(
                f'<p>Koordinator: <a href="{bp.esc(ketua["url"])}" style="color:{link_clr};font-weight:600;text-decoration:none">{bp.esc(ketua["nama"])}</a></p>',
                warna_teks,
                ukuran=(14, 14, 14),
                baris=1.55,
                align="center",
            )
        )

    info26 = p26_kbk.get(kode) or {}
    stat = k.get("statistik") or {}
    dosen_n = str(info26.get("jumlah_dosen") or stat.get("dosen") or "–")
    ru_n = str(len(info26.get("riset_unggulan") or []) or stat.get("tema") or "–")
    stat_row = be.container(
        [
            be.container(
                [
                    heading(dosen_n, "div", "Plus Jakarta Sans", (40, 34, 28), "800", 1.1, warna_angka, align="center", spasi=-0.02),
                    heading("Dosen Anggota", "span", "Barlow", (12, 12, 12), "400", 1.5, warna_teks, align="center"),
                ],
                content_width="full",
                flex_direction="column",
                flex_align_items="center",
                flex_gap=be.gap(4),
                padding=ruang(0),
                width={"unit": "%", "size": 46, "sizes": []},
                _flex_size="none",
                _title="Statistik Dosen",
            ),
            be.container(
                [
                    heading(ru_n, "div", "Plus Jakarta Sans", (40, 34, 28), "800", 1.1, warna_angka, align="center", spasi=-0.02),
                    heading("Riset Unggulan", "span", "Barlow", (12, 12, 12), "400", 1.5, warna_teks, align="center"),
                ],
                content_width="full",
                flex_direction="column",
                flex_align_items="center",
                flex_gap=be.gap(4),
                padding=ruang(0),
                width={"unit": "%", "size": 46, "sizes": []},
                _flex_size="none",
                _title="Statistik Riset Unggulan",
            ),
        ],
        content_width="full",
        flex_direction="row",
        flex_justify_content="center",
        flex_align_items="center",
        flex_gap=be.gap(16),
        padding=ruang(12, 0, 12, 0),
        _title="Statistik KBK",
    )
    anak.append(stat_row)
    anak.append(tombol("Lihat KBK →", target_url, btn_bg, btn_fg, align="center"))

    settings = {
        "content_width": "full",
        "flex_direction": "column",
        "flex_justify_content": "space-between",
        "flex_gap": be.gap(14),
        "width": {"unit": "%", "size": 48.5, "sizes": []},
        "width_tablet": {"unit": "%", "size": 48.5, "sizes": []},
        "width_mobile": {"unit": "%", "size": 100, "sizes": []},
        "_flex_size": "none",
        "background_background": "classic",
        "background_color": bg,
        "border_radius": sudut(16),
        "padding": ruang(24),
        "padding_mobile": ruang(20),
        "_title": "Kartu KBK: " + k["nama"],
    }
    if not gelap:
        settings.update(
            border_border="solid",
            border_width=ruang(1),
            border_color=GARIS,
        )
    return be.container(anak, **settings)


def seksi_peta_departemen(dept):
    img_url = CDN_PETA + dept["gambar"]
    kepala = be.container(
        [
            heading(
                "Arah Pengembangan Penelitian 2026–2043",
                "span",
                "Barlow",
                (12, 12, 12),
                "600",
                1.4,
                NAVY,
                align="center",
                spasi=0.8,
                kapital=True,
            ),
            heading(
                "Peta Jalan Penelitian Departemen",
                "h2",
                "Plus Jakarta Sans",
                (36, 30, 28),
                "400",
                1.2,
                INK,
                align="center",
                spasi=-0.02,
            ),
            teks_editor(
                f"<p>{bp.esc(dept['intro'][0])}</p>",
                ABU_TEKS,
                ukuran=(17, 16, 16),
                baris=1.6,
                align="center",
            ),
        ],
        content_width="full",
        flex_direction="column",
        flex_align_items="center",
        flex_gap=be.gap(12),
        padding=ruang(0),
        _title="Judul Peta Jalan Departemen",
    )

    kartu_peta = be.container(
        [
            be.widget(
                "image",
                image={"url": img_url, "id": "", "alt": dept.get("caption") or "Peta Jalan Penelitian DTNTF"},
                image_size="full",
                link_to="custom",
                link={"url": img_url, "is_external": "on", "nofollow": "", "custom_attributes": ""},
                width={"unit": "%", "size": 100, "sizes": []},
                image_border_radius=sudut(10),
                _title="Gambar Peta Jalan Penelitian DTNTF",
            ),
            teks_editor(
                f"<p>{bp.esc(dept.get('caption') or 'Peta Jalan Penelitian DTNTF')} · <em>Klik gambar untuk memperbesar</em></p>",
                ABU_TEKS,
                ukuran=(14, 14, 14),
                baris=1.55,
                align="center",
            ),
        ],
        content_width="full",
        flex_direction="column",
        flex_gap=be.gap(12),
        background_background="classic",
        background_color=PUTIH,
        border_border="solid",
        border_width=ruang(1),
        border_color=GARIS,
        border_radius=sudut(16),
        padding=ruang(24),
        padding_mobile=ruang(16),
        _title="Kartu Peta Jalan Departemen",
    )

    catatan = teks_editor(
        f"<p>{bp.esc(dept['intro'][1])}</p>",
        ABU_TEKS,
        ukuran=(16, 15, 15),
        baris=1.6,
        align="center",
    )

    return be.container(
        [kepala, kartu_peta, catatan],
        content_width="boxed",
        boxed_width=px(1180),
        flex_direction="column",
        flex_gap=be.gap(28),
        background_background="classic",
        background_color=LATAR_ABU,
        padding=ruang(60, 24, 60, 24),
        padding_mobile=ruang(40, 16, 40, 16),
        _title="Bagian Peta Jalan Penelitian Departemen",
    )


def main():
    kbk_data = json.loads(KBK_JSON.read_text())["kbk"]
    p26 = json.loads(PETA26_JSON.read_text())
    urls = json.loads(URLS_TF.read_text())
    peta = json.loads(PETA.read_text())

    kepala = be.container(
        [
            heading(
                "Departemen Teknik Nuklir dan Teknik Fisika",
                "span",
                "Barlow",
                (12, 12, 12),
                "600",
                1.4,
                NAVY,
                align="center",
                spasi=0.8,
                kapital=True,
            ),
            heading(
                "Empat Kelompok Bidang Keahlian",
                "h2",
                "Plus Jakarta Sans",
                (36, 30, 28),
                "400",
                1.2,
                INK,
                align="center",
                spasi=-0.02,
            ),
        ],
        content_width="full",
        flex_direction="column",
        flex_align_items="center",
        flex_gap=be.gap(10),
        padding=ruang(0),
        _title="Judul Bagian KBK",
    )

    kartu = [kartu_kbk(k, p26["kbk"], urls, peta, i) for i, k in enumerate(kbk_data)]
    grid = be.container(
        kartu,
        content_width="full",
        flex_direction="row",
        flex_direction_mobile="column",
        flex_wrap="wrap",
        flex_justify_content="space-between",
        flex_align_items="stretch",
        flex_gap=be.gap(24),
        padding=ruang(0),
        _title="Grid 2 Kolom KBK",
    )

    badan = be.container(
        [kepala, grid],
        content_width="boxed",
        boxed_width=px(1180),
        flex_direction="column",
        flex_gap=be.gap(40),
        padding=ruang(60, 24, 60, 24),
        padding_mobile=ruang(40, 16, 40, 16),
        _title="Daftar KBK",
    )

    peta_dept = seksi_peta_departemen(p26["departemen_penelitian"])

    OUT.write_text(
        json.dumps({"elements": [banner(), badan, peta_dept], "custom_css": ""}, ensure_ascii=False, indent=1),
        encoding="utf-8",
    )
    print(f"Tersimpan {OUT} ({len(kartu)} kartu KBK + Peta Jalan Departemen, 100% native Elementor).")


if __name__ == "__main__":
    main()
