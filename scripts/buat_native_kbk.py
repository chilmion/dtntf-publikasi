#!/usr/bin/env python3
"""
4 halaman detail KBK (ENET, Proses Nuklir, Multifisika, Instrumentasi),
100% widget native Elementor (tanpa HTML/style/svg/script):
  1. Deskripsi / Hero card navy (sama seperti sebelumnya)
  2. Peta Jalan Penelitian KBK 2026-2031 (tepat di bawah hero card)
  3. Statistik ringkas (Dosen Anggota, Sub-KBK, Riset Unggulan)
  4. (Galeri & Kompetensi dihapus)
  5. Riset Unggulan dalam bentuk dropdown (nested-accordion; klik judul -> tampil detail lengkap + peta jalan riset)

Sumber data: data/kbk/kbk.json + data/kbk/peta-jalan-2026.json (Buku Peta Jalan P2M DTNTF 2026-2031).
Jalankan: python3 scripts/buat_native_kbk.py
  -> menulis deploy/halaman/kbk-<kode>.json DAN elementor/native/kbk-<kode>.json
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import buat_elementor as be  # noqa: E402
import buat_profil_dosen as bp  # noqa: E402
import native_tipografi as nt  # noqa: E402

ROOT = be.ROOT
U = ROOT / "data" / "kbk" / "urls-tf.json"
URLS = json.loads(U.read_text()) if U.exists() else {}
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


def img_hero(path):
    return URLS.get(path, f"https://raw.githubusercontent.com/chilmion/dtntf-publikasi/main/data/{path}")


def gambar(url, alt, tinggi=None, judul=None, klik_penuh=False):
    s = dict(
        image={"url": url, "id": "", "alt": alt},
        image_size="full",
        width=be.ukuran(100, "%"),
        image_border_radius=bp.sudut(10),
        _title=judul or ("Gambar: " + alt[:40]),
    )
    if tinggi:
        s.update(height=be.ukuran(tinggi, "px"), height_mobile=be.ukuran(min(tinggi, 240), "px"))
        s["object-fit"] = "cover"
    if klik_penuh:
        s["link_to"] = "custom"
        s["link"] = {"url": url, "is_external": "on", "nofollow": "", "custom_attributes": ""}
    return be.widget("image", **s)


def h(tek, ukur, warna=INK, tag="h3", bobot="400", spasi=-1.3, font="Plus Jakarta Sans"):
    return be.widget(
        "heading",
        title=tek,
        header_size=tag,
        title_color=warna,
        typography_typography="custom",
        typography_font_family=font,
        typography_font_weight=bobot,
        typography_font_size=be.ukuran_(ukur),
        typography_font_size_mobile=be.ukuran_(min(ukur, max(18, ukur * 0.6))),
        typography_line_height={"unit": "em", "size": 1.2, "sizes": []},
        typography_letter_spacing={"unit": "px", "size": spasi, "sizes": []},
    )


def kol(anak, lebar=None, judul=None, **kw):
    s = dict(
        content_width="full",
        flex_direction="column",
        flex_gap=be.gap(12),
        padding=bp.ruang(0),
        _title=judul or "Kolom",
    )
    if lebar:
        s.update(width=be.ukuran(lebar, "%"), width_mobile=be.ukuran(100, "%"))
    s.update(kw)
    return be.container(anak, **s)


def baris(anak, judul="Baris", gap=16, **kw):
    s = dict(
        content_width="full",
        flex_direction="row",
        flex_wrap="wrap",
        flex_gap=be.gap(gap),
        flex_direction_mobile="column",
        padding=bp.ruang(0),
        _title=judul,
    )
    s.update(kw)
    return be.container(anak, **s)


def link_orang(o):
    if o.get("url"):
        return f'<a href="{esc(o["url"])}" style="color:{NAVY};font-weight:600;text-decoration:none">{esc(o["nama"])}</a>'
    return esc(o["nama"])


def seksi(judul, isi, nama=None):
    return kol([h(judul, 36, tag="h2", spasi=-1.2)] + isi, judul=nama or ("Bagian: " + judul), flex_gap=be.gap(18))


def hero(k):
    ketua = k.get("ketua")
    kt = (
        f'Ketua / koordinator: <a href="{esc(ketua["url"])}" style="color:#C8E86D;text-decoration:none">'
        f'{esc(ketua["nama"])}{", " + esc(ketua["gelar"]) if ketua.get("gelar") else ""}</a>'
        if ketua
        else ""
    )
    t = h(k["nama"], 56, PUTIH, "h1", "400", -2.5)
    teks_anak = [
        bp.kicker("Kelompok Bidang Keahlian · Departemen Teknik Nuklir dan Teknik Fisika", LIME),
        t,
    ]
    if kt:
        teks_anak.append(bp.teks(f"<p>{kt}</p>", PUTIH, 16, None))
    teks_anak.append(bp.kicker("Sekilas", LIME))
    teks_anak.append(bp.teks(f"<p>{esc(k.get('sekilas') or k.get('ringkasan') or '')}</p>", PUTIH, 17, None))

    teks = kol(teks_anak, lebar=55, judul="Teks hero", flex_gap=be.gap(14), justify_content="center")
    anak = [teks]
    if k.get("gambar"):
        anak.append(kol([gambar(img_hero(k["gambar"]), k["nama"], 400, "Gambar hero")], lebar=45, judul="Gambar hero"))
    return be.container(
        anak,
        content_width="full",
        flex_direction="row",
        flex_direction_mobile="column",
        flex_gap=be.gap(32),
        flex_align_items="center",
        background_background="classic",
        background_color=NAVY,
        border_radius=bp.sudut(12),
        padding=bp.ruang(40),
        padding_mobile=bp.ruang(24),
        _title="Hero KBK",
    )


def seksi_peta_jalan(info26):
    pj = info26["peta_jalan"]
    img_url = CDN_PETA + pj["gambar"]
    isi = []
    if pj.get("intro"):
        isi.append(bp.teks("".join(f"<p>{esc(p)}</p>" for p in pj["intro"]), ABU_TEKS, 17, None))
    bingkai = be.container(
        [
            gambar(img_url, pj.get("caption") or "Peta Jalan Penelitian KBK 2026–2031", None, "Peta Jalan KBK", klik_penuh=True),
            bp.teks(
                f'<p style="text-align:center">{esc(pj.get("caption") or "Peta Jalan Penelitian 2026–2031")} · <em>Klik gambar untuk memperbesar</em></p>',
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
        _title="Bingkai Peta Jalan KBK",
    )
    isi.append(bingkai)
    return seksi("Peta Jalan Penelitian 2026–2031", isi, "Bagian: Peta Jalan Penelitian")


def tile_ringkas(kelas, angka, label, keterangan=""):
    bg = {"lime": LIME, "putih": PUTIH, "navy": NAVY}[kelas]
    ink = PUTIH if kelas == "navy" else DARK
    sub_clr = PUTIH if kelas == "navy" else ABU_TEKS
    kicker_clr = LIME if kelas == "navy" else NAVY
    isi = [
        bp.kicker(label, kicker_clr),
        h(str(angka), 40, ink, "div", "800", -1.2),
    ]
    if keterangan:
        isi.append(bp.teks(f"<p>{esc(keterangan)}</p>", sub_clr, 13, None))
    t = bp.tile(isi, bg, 31.8, garis=(kelas == "putih"))
    t["settings"]["width_tablet"] = be.ukuran(31.8, "%")
    t["settings"]["padding"] = bp.ruang(20)
    t["settings"]["_title"] = "Statistik: " + label
    return t


def seksi_statistik(info26):
    sub_list = ", ".join(info26.get("sub_kbk") or [])
    return baris(
        [
            tile_ringkas("lime", info26["jumlah_dosen"], "Dosen Anggota", "Bidang keilmuan aktif"),
            tile_ringkas("putih", len(info26.get("sub_kbk") or []), "Sub-KBK", sub_list),
            tile_ringkas("navy", len(info26.get("riset_unggulan") or []), "Riset Unggulan", "Peta jalan 2026–2031"),
        ],
        judul="Statistik Ringkas",
        gap=18,
        flex_justify_content="space-between",
    )


def detail_ru(ru):
    anak = []
    pj_list = ru.get("penanggung_jawab") or []
    tim = ru.get("tim") or []
    meta_parts = []
    if pj_list:
        meta_parts.append("<strong>Penanggung jawab:</strong> " + ", ".join(link_orang(o) for o in pj_list))
    if tim:
        meta_parts.append("<strong>Tim peneliti:</strong> " + ", ".join(link_orang(o) for o in tim))
    if meta_parts:
        anak.append(bp.teks("<p>" + "<br>".join(meta_parts) + "</p>", INK, 15, None))

    if ru.get("deskripsi"):
        anak.append(bp.teks("".join(f"<p>{esc(p)}</p>" for p in ru["deskripsi"]), ABU_TEKS, 16, None))

    if ru.get("peta_gambar"):
        p_url = CDN_PETA + ru["peta_gambar"]
        cap = ru.get("peta_caption") or f"Peta Jalan Penelitian {ru['judul']}"
        anak.append(bp.kicker("Peta Jalan Riset", NAVY))
        anak.append(gambar(p_url, cap, None, cap[:45], klik_penuh=True))
        anak.append(
            bp.teks(
                f'<p style="text-align:center">{esc(cap)} · <em>Klik gambar untuk memperbesar</em></p>',
                ABU_TEKS,
                13,
                None,
            )
        )

    # Data tambahan (hanya jika tersedia — tanpa lorem ipsum)
    dana = ru.get("pendanaan") or []
    riset_lama = ru.get("riset") or []
    if dana:
        li = "".join(
            f"<li><strong>{esc(d['judul'])}</strong><br>{esc(d.get('periode', ''))} · {esc(d.get('sumber', ''))}</li>"
            for d in dana
        )
        anak.append(bp.kicker("Pendanaan", NAVY))
        anak.append(bp.teks(f"<ul>{li}</ul>", ABU_TEKS, 15, None))
    elif riset_lama:
        li = "".join(f"<li>{esc(x)}</li>" for x in riset_lama)
        anak.append(bp.kicker("Riset & Pendanaan Terkait", NAVY))
        anak.append(bp.teks(f"<ul>{li}</ul>", ABU_TEKS, 15, None))

    paten = ru.get("paten") or []
    if paten:
        li = "".join(
            f"<li><strong>{esc(x['judul'])}</strong><br>{esc(x.get('jenis', ''))} {esc(x.get('nomor', ''))}"
            f"{' · ' + esc(x['tahun']) if x.get('tahun') else ''}</li>"
            for x in paten
        )
        anak.append(bp.kicker("Paten & HKI", NAVY))
        anak.append(bp.teks(f"<ul>{li}</ul>", ABU_TEKS, 15, None))

    pub = ru.get("publikasi") or []
    if pub:
        def lp(p):
            doi = (
                f' <a href="https://doi.org/{esc(p["doi"])}" target="_blank" rel="noopener">DOI ↗</a>'
                if p.get("doi") and p["doi"].startswith("10.")
                else ""
            )
            return f"<li>{esc(p['sitasi'])}{doi}</li>"

        anak.append(bp.kicker(f"Publikasi Terpilih ({len(pub)})", NAVY))
        anak.append(bp.teks("<ul>" + "".join(lp(p) for p in pub) + "</ul>", ABU_TEKS, 14, None))

    return kol(
        anak,
        judul=f"Rincian RU {ru['no']:02d}",
        flex_gap=be.gap(14),
        padding=bp.ruang(20),
        padding_mobile=bp.ruang(14),
        background_background="classic",
        background_color=PUTIH,
    )


def seksi_riset_unggulan(info26):
    rus = info26.get("riset_unggulan") or []
    items = []
    panels = []
    for ru in rus:
        iid = be.eid()[:7]
        items.append({"item_title": f"{ru['no']:02d}  {ru['judul']}", "_id": iid, "element_css_id": ""})
        panels.append(detail_ru(ru))

    acc = be.widget(
        "nested-accordion",
        items=items,
        title_tag="h3",
        default_state="all_collapsed",
        max_items_expended="one",
        accordion_item_title_position_horizontal="stretch",
        accordion_item_title_icon_position="end",
        accordion_item_title_icon={"value": "fas fa-chevron-down", "library": "fa-solid"},
        accordion_item_title_icon_active={"value": "fas fa-chevron-up", "library": "fa-solid"},
        accordion_item_title_space_between=be.ukuran_(10),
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
        title_typography_font_size=be.ukuran_(18),
        title_typography_font_size_mobile=be.ukuran_(16),
        title_typography_line_height={"unit": "em", "size": 1.35, "sizes": []},
        normal_title_color=INK,
        hover_title_color=PUTIH,
        active_title_color=PUTIH,
        normal_icon_color=NAVY,
        hover_icon_color=LIME,
        active_icon_color=LIME,
        _title="Daftar Riset Unggulan",
    )
    acc["elements"] = panels

    pengantar = bp.teks(
        "<p>Klik judul riset unggulan di bawah untuk melihat deskripsi, penanggung jawab, peta jalan penelitian, serta capaian riset.</p>",
        ABU_TEKS,
        16,
        None,
    )
    return seksi("Riset Unggulan", [pengantar, acc], "Bagian: Riset Unggulan")


def halaman(k, info26):
    anak = [
        bp.teks(
            f'<p><a href="/new/" style="color:{NAVY};text-decoration:none">Beranda</a> › '
            f'<a href="/kbk-v2/" style="color:{NAVY};text-decoration:none">KBK</a> › {esc(k["nama"])}</p>',
            ABU_TEKS,
            14,
            None,
        ),
        hero(k),
        seksi_peta_jalan(info26),
        seksi_statistik(info26),
        seksi_riset_unggulan(info26),
    ]
    top = be.halaman_katur(anak)
    top["settings"]["_title"] = "KBK " + k["nama"]
    top["settings"]["flex_gap"] = be.gap(40)
    return top


def main():
    d = json.loads((ROOT / "data" / "kbk" / "kbk.json").read_text())
    p26 = json.loads(PETA26_JSON.read_text())["kbk"]
    for k in d["kbk"]:
        kode = k["kode"]
        be._n[0] = 0
        hh = halaman(k, p26[kode])
        nt.terapkan(hh)
        # Simpan format elementor/native/ (export) dan deploy/halaman/ (paket deploy)
        s_exp = json.dumps(
            {"version": "0.4", "title": "KBK " + k["nama"], "type": "container", "content": [hh], "page_settings": []},
            ensure_ascii=False,
        )
        assert "<style" not in s_exp and "<svg" not in s_exp and "<script" not in s_exp and '"widgetType": "html"' not in s_exp
        (ROOT / "elementor" / "native" / f"kbk-{kode}.json").write_text(s_exp, encoding="utf-8")

        s_dep = json.dumps({"elements": [hh], "custom_css": ""}, ensure_ascii=False, indent=1)
        (ROOT / "deploy" / "halaman" / f"kbk-{kode}.json").write_text(s_dep, encoding="utf-8")
        print(f"ok kbk-{kode}: {len(p26[kode]['riset_unggulan'])} riset unggulan ({len(s_dep):,} bytes)")


if __name__ == "__main__":
    main()
