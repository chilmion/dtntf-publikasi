#!/usr/bin/env python3
"""
Bangun 38 halaman profil dosen hibrida ke deploy/halaman/profil-<slug>.json dan daftarkan di deploy/peta.json:
- Bagian 1-5 (Data diri, Riwayat pendidikan, Sertifikat kompetensi, Organisasi profesi, Pengalaman kerjasama)
  = 100% widget native Elementor (bisa diedit langsung di Elementor, tersambung ke Global Fonts/Colors di v1,
  nilai literal token.json di tf).
- Bagian 6-9 + Penelitian, Pengabdian, Statistik, Grafik, Metrik
  = widget publikasi otomatis (stub HTML aman tf dengan data-mode="luaran" + eael_custom_js).
- PRIVASI: tidak pernah menampilkan alamat rumah, HP pribadi, tanggal lahir, NIP/NIDN, jabatan fungsional,
  institusi, telepon, riwayat pekerjaan, atau penghargaan.

Jalankan: python3 scripts/buat_native_profil.py
"""
import csv
import glob
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import buat_elementor as be  # noqa: E402
import buat_profil_dosen as bp  # noqa: E402

ROOT = be.ROOT
DEPLOY = ROOT / "deploy"
OUT_DIR = DEPLOY / "halaman"
PETA_PATH = DEPLOY / "peta.json"

NAVY = "#073C64"
DARK = "#1A2C43"
LIME = "#C8E86D"
INK = "#161616"
ABU_TEKS = "#636363"
GARIS = "#E3E3E3"
LATAR_ABU = "#F5F5F5"
PUTIH = "#FFFFFF"
LOREM_BG = "#FFF6D6"
LOREM_FG = "#7A5D00"
LOREM_BORDER = "#D9B84A"

LOREM = "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua."
LOREM_S = "Lorem ipsum dolor sit amet"
DATA_BASE = "https://chilmion.github.io/dtntf-publikasi/data"
EAEL_LOADER = (
    "(function(){var d=document;var l=d.createElement('link');l.rel='stylesheet';"
    "l.href='https://cdn.jsdelivr.net/gh/chilmion/dtntf-publikasi@paket-deploy/deploy/profil-luaran.css';"
    "d.head.appendChild(l);var s=d.createElement('script');"
    "s.src='https://cdn.jsdelivr.net/gh/chilmion/dtntf-publikasi@paket-deploy/deploy/profil-luaran.js';"
    "d.head.appendChild(s)})();"
)

SLUGS_V2_TF = {"ferdiansjah": "ferdiansjah-v2", "nopriadi": "nopriadi-v2"}
BATAS_KJ = 10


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
    return be.widget(
        "heading",
        title=teks,
        header_size=tag,
        align=align,
        title_color=warna,
        typography_typography="custom",
        typography_font_family=font,
        typography_font_weight=str(tebal),
        typography_font_size=px(ukuran[0]),
        typography_font_size_tablet=px(ukuran[1]),
        typography_font_size_mobile=px(ukuran[2]),
        typography_line_height=em(baris),
        typography_word_spacing=px(0),
        typography_letter_spacing=px(spasi) if kapital else em(spasi),
        typography_text_transform="uppercase" if kapital else "none",
    )


def teks_editor(html, warna=ABU_TEKS, ukuran=(17, 16, 16), tebal="400", baris=1.6):
    return be.widget(
        "text-editor",
        editor=html,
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


def tombol(teks, url, bg, fg, eksternal=True):
    return be.widget(
        "button",
        text=teks,
        link={
            "url": url,
            "is_external": "on" if eksternal else "",
            "nofollow": "",
            "custom_attributes": "",
        },
        align="left",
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
        text_padding=ruang(10, 18, 10, 18),
    )


def lorem_box(pendek=False):
    isi = LOREM_S if pendek else LOREM
    return be.container(
        [teks_editor(f"<p><em>{isi}</em></p>", LOREM_FG, ukuran=(14, 14, 14), baris=1.55)],
        content_width="full",
        flex_direction="column",
        background_background="classic",
        background_color=LOREM_BG,
        border_border="dashed",
        border_width=ruang(1),
        border_color=LOREM_BORDER,
        border_radius=sudut(10),
        padding=ruang(10, 14, 10, 14),
        _title="Placeholder (belum diisi)",
    )


def bagian_native(no, judul, anak_isi):
    badge = be.container(
        [
            heading(
                str(no),
                "div",
                "Plus Jakarta Sans",
                (22, 22, 20),
                "700",
                1.0,
                NAVY,
                align="center",
            )
        ],
        content_width="full",
        width=px(44),
        min_height=px(44),
        flex_direction="column",
        flex_justify_content="center",
        flex_align_items="center",
        background_background="classic",
        background_color=LIME,
        border_radius=sudut(999),
        padding=ruang(0),
        _flex_size="none",
        _title=f"Nomor {no}",
    )
    kepala = be.container(
        [
            badge,
            heading(judul, "h2", "Plus Jakarta Sans", (36, 30, 28), "400", 1.2, INK, spasi=-0.02),
        ],
        content_width="full",
        flex_direction="row",
        flex_align_items="center",
        flex_gap=be.gap(14),
        padding=ruang(0),
        _title=f"Judul: {judul}",
    )
    kartu = be.container(
        anak_isi,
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
        padding_mobile=ruang(20),
        _title=f"Kartu: {judul}",
    )
    return be.container(
        [kepala, kartu],
        content_width="full",
        flex_direction="column",
        flex_gap=be.gap(14),
        padding=ruang(0),
        _title=f"{no}. {judul}",
    )


def buat_data_diri(r, d, info):
    cv = d.get("cv") or {}
    ident = cv.get("identitas") or {}
    nama_lengkap = (ident.get("nama_lengkap") or "").strip() or (
        r["nama"].strip() + (", " + r["gelar"].strip() if (r.get("gelar") or "").strip() else "")
    )
    bidang = (ident.get("bidang_kepakaran") or "").strip() or (info.get("bidang_ilmu") or "").strip()
    email = (r.get("email") or d.get("email") or "").strip()

    def kv(label, nilai_widget, penuh=False):
        return be.container(
            [
                heading(label, "span", "Barlow", (12, 12, 12), "600", 1.4, ABU_TEKS, spasi=0.8, kapital=True),
                nilai_widget,
            ],
            content_width="full",
            flex_direction="column",
            flex_gap=be.gap(4),
            width={"unit": "%", "size": 100 if penuh else 47, "sizes": []},
            width_mobile={"unit": "%", "size": 100, "sizes": []},
            padding=ruang(0),
            _flex_size="none",
            _title=label,
        )

    w_nama = heading(nama_lengkap, "h4", "Plus Jakarta Sans", (18, 18, 17), "700", 1.35, INK, spasi=-0.01)
    baris_items = []
    if bidang:
        w_bidang = teks_editor(f"<p>{bp.esc(bidang)}</p>", INK, ukuran=(17, 16, 16), baris=1.5)
        baris_items.append(kv("Bidang kepakaran", w_bidang))
    if email:
        w_email = teks_editor(
            f'<p><a href="mailto:{bp.esc(email)}" style="color:{NAVY};text-decoration:none">{bp.esc(email)}</a></p>',
            NAVY,
            ukuran=(17, 16, 16),
            baris=1.5,
        )
        baris_items.append(kv("Email", w_email))

    hasil = [kv("Nama lengkap", w_nama, penuh=True)]
    if baris_items:
        hasil.append(
            be.container(
                baris_items,
                content_width="full",
                flex_direction="row",
                flex_direction_mobile="column",
                flex_wrap="wrap",
                flex_gap=be.gap(20),
                padding=ruang(0),
                _title="Kepakaran dan Email",
            )
        )
    return hasil


def buat_riwayat(items):
    if not items:
        return [lorem_box(pendek=False)]
    baris = []
    for idx, x in enumerate(items):
        th = (x.get("tahun") or "").strip()
        ket = (x.get("keterangan") or "").strip()
        kol_th = be.container(
            [
                heading(
                    th or "–",
                    "span",
                    "Barlow",
                    (14, 14, 14),
                    "700",
                    1.5,
                    NAVY,
                )
            ],
            content_width="full",
            width=px(140),
            width_mobile={"unit": "%", "size": 100, "sizes": []},
            padding=ruang(0),
            _flex_size="none",
            _title="Tahun",
        )
        kol_ket = be.container(
            [teks_editor(f"<p>{bp.esc(ket)}</p>", INK, ukuran=(17, 16, 16), baris=1.55)],
            content_width="full",
            padding=ruang(0),
            _flex_size="grow",
            _title="Keterangan",
        )
        s = dict(
            content_width="full",
            flex_direction="row",
            flex_direction_mobile="column",
            flex_align_items="flex-start",
            flex_gap=be.gap(16),
            flex_gap_mobile=be.gap(4),
            padding=ruang(12 if idx else 0, 0, 0, 0),
            _title=f"Item {idx + 1}",
        )
        if idx:
            s.update(
                border_border="solid",
                border_width=ruang(1, 0, 0, 0),
                border_color=GARIS,
            )
        baris.append(be.container([kol_th, kol_ket], **s))
    return baris


def buat_baris_kerjasama(no, x, garis_atas):
    riset = (x.get("riset") or "").strip()
    tahun = (x.get("tahun") or "").strip()
    ket = (x.get("keterangan") or "").strip()
    meta_parts = [p for p in (tahun, ket) if p]
    meta_txt = " · ".join(meta_parts)

    kol_no = be.container(
        [heading(str(no), "span", "Barlow", (14, 14, 14), "700", 1.5, NAVY)],
        content_width="full",
        width=px(36),
        width_mobile=px(32),
        padding=ruang(0),
        _flex_size="none",
        _title="No",
    )
    isi_anak = [teks_editor(f"<p>{bp.esc(riset)}</p>", INK, ukuran=(17, 16, 16), baris=1.5)]
    if meta_txt:
        isi_anak.append(teks_editor(f"<p>{bp.esc(meta_txt)}</p>", ABU_TEKS, ukuran=(14, 14, 14), baris=1.5))
    kol_isi = be.container(
        isi_anak,
        content_width="full",
        flex_direction="column",
        flex_gap=be.gap(4),
        padding=ruang(0),
        _flex_size="grow",
        _title="Riset",
    )
    s = dict(
        content_width="full",
        flex_direction="row",
        flex_align_items="flex-start",
        flex_gap=be.gap(12),
        padding=ruang(12 if garis_atas else 0, 0, 0, 0),
        _title=f"Kerjasama {no}",
    )
    if garis_atas:
        s.update(border_border="solid", border_width=ruang(1, 0, 0, 0), border_color=GARIS)
    return be.container([kol_no, kol_isi], **s)


def buat_kerjasama(items):
    if not items:
        return [lorem_box(pendek=False)]
    utama = [buat_baris_kerjasama(i + 1, x, i > 0) for i, x in enumerate(items[:BATAS_KJ])]
    sisa = items[BATAS_KJ:]
    if not sisa:
        return utama
    konten_sisa = [buat_baris_kerjasama(BATAS_KJ + i + 1, x, i > 0) for i, x in enumerate(sisa)]
    panel_sisa = be.container(
        konten_sisa,
        content_width="full",
        flex_direction="column",
        flex_gap=be.gap(12),
        padding=ruang(12, 0, 0, 0),
        _title="Daftar kerjasama lanjutan",
    )
    akordeon = {
        "id": be.eid(),
        "elType": "widget",
        "widgetType": "nested-accordion",
        "isInner": False,
        "settings": {
            "items": [{"item_title": f"Tampilkan {len(sisa)} pengalaman kerjasama lainnya", "_id": be.eid()}],
            "default_state": "all_collapsed",
            "accordion_item_title_position_horizontal": "stretch",
            "accordion_item_title_icon_position": "end",
            "normal_title_color": NAVY,
            "active_title_color": NAVY,
            "hover_title_color": DARK,
            "accordion_background_normal_background": "classic",
            "accordion_background_normal_color": LATAR_ABU,
            "accordion_background_active_background": "classic",
            "accordion_background_active_color": LATAR_ABU,
            "accordion_border_normal_border": "solid",
            "accordion_border_normal_width": ruang(1),
            "accordion_border_normal_color": GARIS,
            "accordion_border_radius": sudut(10),
            "title_typography_typography": "custom",
            "title_typography_font_family": "Barlow",
            "title_typography_font_weight": "600",
            "title_typography_font_size": px(14),
            "title_typography_font_size_tablet": px(14),
            "title_typography_font_size_mobile": px(14),
            "title_typography_line_height": em(1.4),
        },
        "elements": [panel_sisa],
    }
    return utama + [akordeon]


def bangun_profil(r, d, info):
    be._n[0] = 0
    slug = r["slug"].strip()
    nama = r["nama"].strip()
    gelar = (r.get("gelar") or "").strip()
    sid = (r.get("sinta_id") or "").strip()
    kel = bp.kelompok_info(info)
    foto_url = (r.get("foto_url") or "").strip()
    cv = d.get("cv") or {}

    remah = teks_editor(
        f'<p><a href="/new/" style="color:{NAVY};text-decoration:none">Beranda</a> › '
        f'<a href="/daftar-dosen-departemen-teknik-nuklir-dan-teknik-fisika-ft-ugm/" style="color:{NAVY};text-decoration:none">Dosen Tetap</a> › '
        f"{bp.esc(nama)}</p>",
        ABU_TEKS,
        ukuran=(14, 14, 14),
        baris=1.55,
    )

    # Kolom kiri: foto seragam 4:5 + kartu tautan
    kiri_anak = []
    if foto_url:
        kiri_anak.append(
            be.widget(
                "image",
                image={"url": foto_url, "id": "", "alt": nama},
                image_size="full",
                width={"unit": "%", "size": 100, "sizes": []},
                image_border_radius=sudut(16),
                _title="Foto " + nama,
                **{"object-fit": "cover"},
            )
        )

    tautan_anak = [heading("Tautan", "span", "Barlow", (12, 12, 12), "600", 1.4, LIME, spasi=0.8, kapital=True)]
    extra_links = []
    for pasang in (info.get("tautan") or "").split(" ;; "):
        if "::" in pasang:
            lb, u = pasang.split("::", 1)
            extra_links.append((lb.strip(), u.strip()))
    scholar_url = ((d.get("tautan") or {}).get("scholar") or "").strip()
    if scholar_url and not any("scholar.google" in u for _, u in extra_links):
        extra_links.append(("Google Scholar", scholar_url))

    if extra_links:
        html_t = "<p>" + "<br>".join(
            f'<a href="{bp.esc(u)}" target="_blank" rel="noopener" style="color:#FFFFFF;text-decoration:underline">{bp.esc(lb)} ↗</a>'
            for lb, u in extra_links
        ) + "</p>"
        tautan_anak.append(teks_editor(html_t, PUTIH, ukuran=(14, 14, 14), baris=1.7))

    if sid:
        tautan_anak.append(
            tombol(
                "Profil SINTA ↗",
                f"https://sinta.kemdiktisaintek.go.id/authors/profile/{sid}",
                LIME,
                DARK,
                eksternal=True,
            )
        )

    if len(tautan_anak) > 1:
        kiri_anak.append(
            be.container(
                tautan_anak,
                content_width="full",
                flex_direction="column",
                flex_gap=be.gap(12),
                background_background="classic",
                background_color=NAVY,
                border_radius=sudut(16),
                padding=ruang(24),
                _title="Kartu Tautan",
            )
        )

    kiri = be.container(
        kiri_anak,
        content_width="full",
        flex_direction="column",
        flex_gap=be.gap(16),
        width={"unit": "%", "size": 28, "sizes": []},
        width_tablet={"unit": "%", "size": 34, "sizes": []},
        width_mobile={"unit": "%", "size": 100, "sizes": []},
        padding=ruang(0),
        _flex_size="none",
        _title="Kolom Foto & Tautan",
    )

    # Kolom kanan: header nama + Bagian 1-5 native + Bagian 6-9 otomatis
    kanan_anak = [
        heading(kel, "span", "Barlow", (12, 12, 12), "600", 1.4, NAVY, spasi=0.8, kapital=True),
        heading(nama, "h1", "Plus Jakarta Sans", (64, 48, 36), "400", 1.15, INK, spasi=-0.025),
    ]
    if gelar:
        kanan_anak.append(teks_editor(f"<p>{bp.esc(gelar)}</p>", ABU_TEKS, ukuran=(17, 16, 16), baris=1.5))

    no_bag = 1
    kanan_anak.append(bagian_native(no_bag, "Data diri", buat_data_diri(r, d, info)))
    no_bag += 1
    if cv.get("pendidikan"):
        kanan_anak.append(bagian_native(no_bag, "Riwayat pendidikan", buat_riwayat(cv["pendidikan"])))
        no_bag += 1
    if cv.get("sertifikat"):
        kanan_anak.append(bagian_native(no_bag, "Sertifikat kompetensi", buat_riwayat(cv["sertifikat"])))
        no_bag += 1
    if cv.get("organisasi"):
        kanan_anak.append(bagian_native(no_bag, "Organisasi profesi", buat_riwayat(cv["organisasi"])))
        no_bag += 1
    if cv.get("kerjasama"):
        kanan_anak.append(bagian_native(no_bag, "Pengalaman kerjasama", buat_kerjasama(cv["kerjasama"])))
        no_bag += 1
    kanan_anak.append(
        be.widget(
            "html",
            html=(
                f'<div class="dtntf-kt kt-data" data-mode="luaran" data-start="{no_bag}" data-base="{DATA_BASE}" '
                f'data-slug="{slug}" data-tampil="statistik,grafik,metrik">\n'
                f'  <div class="kt-memuat">Memuat daftar publikasi…</div>\n'
                f"</div>"
            ),
            _title="Daftar Publikasi Otomatis (SINTA)",
        )
    )

    kanan = be.container(
        kanan_anak,
        content_width="full",
        flex_direction="column",
        flex_gap=be.gap(28),
        width={"unit": "%", "size": 68, "sizes": []},
        width_tablet={"unit": "%", "size": 62, "sizes": []},
        width_mobile={"unit": "%", "size": 100, "sizes": []},
        padding=ruang(0),
        _flex_size="grow",
        _title="Kolom Profil & CV",
    )

    baris_utama = be.container(
        [kiri, kanan],
        content_width="full",
        flex_direction="row",
        flex_direction_tablet="row",
        flex_direction_mobile="column",
        flex_align_items="flex-start",
        flex_gap=be.gap(32),
        padding=ruang(0),
        _title="Isi Profil Dosen",
    )

    akar = be.container(
        [remah, baris_utama],
        content_width="boxed",
        boxed_width=px(1180),
        flex_direction="column",
        flex_gap=be.gap(24),
        padding=ruang(48, 24, 72, 24),
        padding_mobile=ruang(28, 16, 48, 16),
        _title=f"Profil {nama}",
    )

    return {
        "elements": [akar],
        "custom_css": "",
        "eael_custom_js": EAEL_LOADER,
    }


def cari_id_halaman(dosen):
    tf_files = sorted(glob.glob(str(ROOT / "backup" / "tf-2026-11-20" / "*.json")))
    v1_files = sorted(glob.glob(str(ROOT / "backup" / "v1-2026-11-20" / "*.json")))
    hasil = {}
    for r in dosen:
        sl = r["slug"].strip()
        v1_m = [f for f in v1_files if f.split("/")[-1].endswith("-" + sl + ".json")]
        v1_id = int(v1_m[0].split("/")[-1].split("-")[0])
        tf_id = 0
        for f in tf_files:
            pid = int(f.split("/")[-1].split("-")[0])
            if pid < 16000:
                continue
            t = pathlib.Path(f).read_text(encoding="utf-8", errors="ignore")
            if f'data-slug=\\"{sl}\\"' in t or f'data-slug="{sl}"' in t:
                tf_id = pid
                break
        assert v1_id and tf_id, f"ID tidak ditemukan untuk {sl}: v1={v1_id}, tf={tf_id}"
        hasil[sl] = {
            "tf": tf_id,
            "v1": v1_id,
            "slug_tf": SLUGS_V2_TF.get(sl, sl),
            "slug_v1": sl,
        }
    return hasil


def main():
    with open(ROOT / "dosen.csv", newline="", encoding="utf-8") as f:
        dosen = list(csv.DictReader(f))
    with open(ROOT / "manual" / "dosen-info.csv", newline="", encoding="utf-8") as f:
        info = {x["slug"].strip(): x for x in csv.DictReader(f)}

    ids = cari_id_halaman(dosen)
    peta = json.loads(PETA_PATH.read_text(encoding="utf-8"))
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    for r in dosen:
        sl = r["slug"].strip()
        d = json.loads((ROOT / "data" / f"{sl}.json").read_text(encoding="utf-8"))
        halaman = bangun_profil(r, d, info.get(sl, {}))
        (OUT_DIR / f"profil-{sl}.json").write_text(
            json.dumps(halaman, ensure_ascii=False, indent=1), encoding="utf-8"
        )
        peta[f"profil-{sl}"] = ids[sl]

    PETA_PATH.write_text(json.dumps(peta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"Tersimpan {len(dosen)} profil dosen di {OUT_DIR} dan terdaftar di {PETA_PATH} (total {len(peta)} halaman).")


if __name__ == "__main__":
    main()
