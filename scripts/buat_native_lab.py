#!/usr/bin/env python3
"""
Halaman Laboratorium (100% widget native Elementor, tanpa HTML/style/svg/script).
Versi sampel standar baru diterapkan pada Lab TEN (lab-ten):
  1. Sekilas (Hero card navy 2 kolom: deskripsi kiri + video kanan, bergaya KBK)
  2. Aktivitas (3 kartu: Pendidikan, Penelitian, Pengabdian Masyarakat)
  3. Fasilitas dan Peralatan Utama (grid 2x2 alat/fasilitas dengan foto)
  4. Pengurus Laboratorium (Kepala Lab & Laboran, kartu sama seperti v1)
  5. Layanan Laboratorium (grid kartu unduh SOP bergaya Panduan Akademik/Kurikulum)
  6. Galeri (grid foto 3 kolom)

Jalankan: python3 scripts/buat_native_lab.py --ten  -> menulis deploy/halaman/lab-ten.json & elementor/native/lab-ten.json
"""
import csv
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import buat_elementor as be  # noqa: E402
import buat_profil_dosen as bp  # noqa: E402
import buat_native_orang as bo  # noqa: E402
import native_tipografi as nt  # noqa: E402

ROOT = be.ROOT
U = "https://tf.ugm.ac.id/wp-content/uploads/sites/7/2026/11/"
NAVY = "#073C64"
DARK = "#1A2C43"
LIME = "#C8E86D"
INK = "#161616"
ABU_TEKS = "#636363"
GARIS = "#E3E3E3"
LATAR_ABU = "#F5F5F5"
PUTIH = "#FFFFFF"
esc = bp.esc

TEN_DATA = {
    "kode": "ten",
    "slug": "lab-teknologi-energi-nuklir",
    "nama": "Lab Teknologi Energi Nuklir (TEN)",
    "kepala": "Kepala Laboratorium Teknologi Energi Nuklir",
    "poster": U + "Lab-TEN.jpg",
    "video": "https://tf.ugm.ac.id/wp-content/uploads/sites/7/2022/11/lv_0_20221118104528-1.mp4",
    "deskripsi": [
        "Laboratorium Teknologi Energi Nuklir (TEN) mempelajari fenomena dasar kenukliran yang berkaitan dengan interaksi radiasi nuklir dengan materi, cara mendeteksinya serta aplikasinya. Di samping itu juga dipelajari cara-cara untuk menangani sumber radioaktif dalam skala kecil dari aspek proteksi dan keselamatan kerja di lingkungan radiasi.",
        "Selain aspek di atas, pengembangan sistem energi nuklir juga dilakukan di Laboratorium TEN. Reaktor nuklir maju (advanced reactors) baik berskala besar, menengah, kecil maupun mikro telah dipelajari dan dikembangkan di laboratorium ini. Analisis keselamatan, keamanan, dan ekonomi juga dilakukan agar diperoleh sistem reaktor nuklir yang lebih aman dan ekonomis.",
    ],
    "teknisi": [
        ("Ardina Mei Devinta Suryana, S.S.T.", "Lab. Teknologi Energi Nuklir", "WhatsApp-Image-2026-10-08-at-15.36.52-394x510-1.jpg"),
    ],
    "aktivitas": [
        {
            "no": "01",
            "judul": "Pendidikan",
            "gaya": "putih",
            "poin": [
                "Praktikum Deteksi dan Pengukuran Radiasi yang dilaksanakan setiap semester.",
                "Praktikum Radiokimia setiap semester genap.",
                "Praktikum Sistem Pengukuran setiap semester genap.",
            ],
        },
        {
            "no": "02",
            "judul": "Penelitian",
            "gaya": "abu",
            "paragraf": "Riset yang dilakukan sebagian besar bersifat numerik berkaitan dengan pengembangan desain reaktor nuklir maju (advanced nuclear reactor), serta riset komposisi agregat beton tahan radiasi menggunakan bahan-bahan lokal.",
        },
        {
            "no": "03",
            "judul": "Pengabdian Masyarakat",
            "gaya": "navy",
            "poin": [
                "Pemetaan Paparan Radiasi di Instalasi Radiologi Rumah Sakit Akademik Universitas Gadjah Mada.",
                "Pemetaan Paparan Radiasi di Ruang Rontgen RSU Islam Klaten.",
                "Pelatihan Dasar-dasar Keselamatan Radiasi untuk Proteksi Diri Satuan Kimia Biologi Radiasi (KBR).",
                "Pemetaan Paparan Radiasi di Ruang CT-Scan RSU Islam Klaten.",
            ],
        },
    ],
    "fasilitas": [
        {
            "judul": "Sumber Radiasi Standar",
            "ket": "Sumber radiasi jenis Co-60, Cs-137, Am-241, Sr-90, Na-22, Ra-226, dan Th-232 untuk praktikum interaksi radiasi dan kalibrasi detektor.",
            "foto": U + "Lab-TEN.jpg",
        },
        {
            "judul": "Detektor Radiasi Nuklir & Elektronika Pendukung",
            "ket": "Detektor radiasi nuklir jenis Geiger-Müller (GM), Surface Barrier Detector, dan Detektor Sintilasi NaI(Tl) beserta peralatan elektronis pendukungnya.",
            "foto": U + "dtntf-mitra-suco-pelatihan.jpg",
        },
        {
            "judul": "Peralatan Proteksi & Pemantauan Radiasi",
            "ket": "Mini X-Ray, surveymeter analog dan digital, pocket dosimeter, serta perisai radiasi berbahan Pb, aluminium, stainless steel, dan beton.",
            "foto": U + "dtntf-mitra-sinar-x-lapas.jpg",
        },
        {
            "judul": "Komputasi Reaktor & Fluida Dinamik",
            "ket": "Komputer kerja dengan piranti lunak perhitungan reaksi nuklir dan fluida dinamik (SRAC) untuk pemodelan serta analisis keselamatan reaktor maju.",
            "foto": U + "Lab-KMF-1.jpeg",
        },
    ],
    "layanan": [
        {
            "judul": "POS Bebas Laboratorium",
            "ket": "Prosedur pengurusan surat keterangan bebas fasilitas dan peminjaman alat Laboratorium TEN.",
            "url": "https://tf.ugm.ac.id/wp-content/uploads/sites/7/2026/10/POS-Surat-Bebas-Fasilitas-Laboratorium-DTNTF-Final.pdf",
        },
        {
            "judul": "POS Peminjaman Alat Laboratorium",
            "ket": "Prosedur peminjaman dan pengembalian peralatan praktikum maupun penelitian di Laboratorium TEN.",
            "url": "https://drive.google.com/file/d/16_WQ56pxQIMJY9jr_49ZeodfnkWFbbCd/view?usp=sharing",
        },
        {
            "judul": "POS Pendaftaran Praktikum DPR",
            "ket": "Prosedur pendaftaran dan pelaksanaan Praktikum Deteksi dan Pengukuran Radiasi (DPR).",
            "url": "https://drive.google.com/file/d/1-luJ5bzyFnhcPg2YOR_vDrIc_fzZ43zI/view?usp=sharing",
        },
        {
            "judul": "POS Penggunaan Ruang dan Fasilitas",
            "ket": "Prosedur penggunaan ruang kerja, instrumen, dan fasilitas praktikum/penelitian laboratorium.",
            "url": "https://drive.google.com/file/d/14T0mRar_IODk7UAex42x6avpn52_GBca/view?usp=sharing",
        },
        {
            "judul": "POS Kunjungan Laboratorium",
            "ket": "Prosedur permohonan dan tata tertib kunjungan akademik, sekolah, maupun instansi mitra.",
            "url": "https://drive.google.com/file/d/1MsO7J9J-46eWA1nkcwQ2f7N4e6QrQwQ5/view?usp=sharing",
        },
    ],
    "galeri": [
        (U + "Lab-TEN.jpg", "Ruang Laboratorium Teknologi Energi Nuklir"),
        (U + "dtntf-mitra-rontgen-klaten.jpg", "Evaluasi Keselamatan Radiasi RSU Islam Klaten"),
        (U + "dtntf-mitra-sinar-x-lapas.jpg", "Purwarupa Perisai Pesawat Sinar-X"),
        (U + "dtntf-mitra-suco-pelatihan.jpg", "Pelatihan Pengenalan Teknologi Nuklir"),
        (U + "RSI-Klaten-1024x768-1.jpg", "Pemetaan Paparan Radiasi Fasilitas Medis"),
        (U + "5-1024x670-1.jpg", "Kegiatan Praktikum dan Pengujian Laboratorium"),
    ],
}


def h(tek, ukur, warna=INK, tag="h2", bobot="500", spasi=-0.8, font="Plus Jakarta Sans", align="left"):
    return be.widget(
        "heading",
        title=tek,
        header_size=tag,
        align=align,
        title_color=warna,
        typography_typography="custom",
        typography_font_family=font,
        typography_font_weight=bobot,
        typography_font_size=be.ukuran_(ukur),
        typography_font_size_mobile=be.ukuran_(min(ukur, max(18, int(ukur * 0.72)))),
        typography_line_height={"unit": "em", "size": 1.25, "sizes": []},
        typography_letter_spacing={"unit": "px", "size": spasi, "sizes": []},
    )


def tombol(teks, url, bg=NAVY, fg=PUTIH, eksternal=True, outline=False):
    s = dict(
        text=teks,
        link={"url": url, "is_external": "on" if eksternal else "", "nofollow": "", "custom_attributes": ""},
        align="left",
        background_background="classic",
        background_color="rgba(0,0,0,0)" if outline else bg,
        button_text_color=fg,
        border_radius=bp.sudut(999),
        typography_typography="custom",
        typography_font_family="Barlow",
        typography_font_weight="600",
        typography_font_size=be.ukuran_(14),
        text_padding={"unit": "px", "top": "10", "right": "18", "bottom": "10", "left": "18", "isLinked": False},
    )
    if outline:
        s.update(
            border_border="solid",
            border_width={"unit": "px", "top": "1", "right": "1", "bottom": "1", "left": "1", "isLinked": True},
            border_color=fg,
        )
    return be.widget("button", **s)


def seksi_wrap(judul, subjudul, isi, bg=PUTIH, nama=None):
    kepala = [h(judul, 36, INK, "h2", "400", -1.2)]
    if subjudul:
        kepala.append(bp.teks(f"<p>{esc(subjudul)}</p>", ABU_TEKS, 16, None))
    return be.container(
        kepala + isi,
        content_width="full",
        flex_direction="column",
        flex_gap=be.gap(22),
        background_background="classic",
        background_color=bg,
        border_radius=bp.sudut(12),
        padding=bp.ruang(36),
        padding_mobile=bp.ruang(20),
        _title=nama or ("Bagian: " + judul),
    )


def seksi_sekilas(L):
    """1. Sekilas (atas-bawah): Judul Lab -> Video full landscape -> Sekilas deskripsi."""
    kepala = be.container(
        [
            bp.kicker("Laboratorium · Departemen Teknik Nuklir dan Teknik Fisika", LIME),
            h(L["nama"], 52, PUTIH, "h1", "400", -2.2),
        ],
        content_width="full",
        flex_direction="column",
        flex_gap=be.gap(10),
        padding=bp.ruang(0),
        _title="Judul Laboratorium",
    )

    vid = be.widget(
        "video",
        video_type="hosted",
        hosted_url={"url": L["video"], "id": ""},
        controls="yes",
        poster={"url": L["poster"], "id": ""},
        aspect_ratio="169",
        _title="Video Full Landscape Lab TEN",
    )
    bungkus_vid = be.container(
        [vid],
        content_width="full",
        width=be.ukuran(100, "%"),
        padding=bp.ruang(0),
        border_radius=bp.sudut(12),
        overflow="hidden",
        _title="Video Full Landscape",
    )

    sekilas = be.container(
        [
            bp.kicker("Sekilas", LIME),
            bp.teks("".join(f"<p>{esc(p)}</p>" for p in L["deskripsi"]), PUTIH, 17, None),
            tombol("← Semua laboratorium", "/laboratorium-v2/", bg=LIME, fg=LIME, eksternal=False, outline=True),
        ],
        content_width="full",
        flex_direction="column",
        flex_gap=be.gap(14),
        padding=bp.ruang(0),
        _title="Sekilas Deskripsi",
    )

    return be.container(
        [kepala, bungkus_vid, sekilas],
        content_width="full",
        flex_direction="column",
        flex_gap=be.gap(24),
        background_background="classic",
        background_color=NAVY,
        border_radius=bp.sudut(14),
        padding=bp.ruang(40),
        padding_mobile=bp.ruang(24),
        _title="Sekilas (Judul + Video Full Landscape + Deskripsi)",
    )


def seksi_aktivitas(L):
    """2. Aktivitas: 3 card sejajar (Pendidikan, Penelitian, Pengabdian Masyarakat)."""
    kartu = []
    for a in L["aktivitas"]:
        gaya = a["gaya"]
        gelap = gaya == "navy"
        bg = NAVY if gelap else (LATAR_ABU if gaya == "abu" else PUTIH)
        clr_kicker = LIME if gelap else NAVY
        clr_h = PUTIH if gelap else INK
        clr_t = PUTIH if gelap else ABU_TEKS

        anak = [
            bp.kicker(f"{a['no']} · AKTIVITAS", clr_kicker),
            h(a["judul"], 24, clr_h, "h3", "600", -0.5),
        ]
        if a.get("poin"):
            li = "".join(f"<li style='margin-bottom:8px'>{esc(p)}</li>" for p in a["poin"])
            anak.append(bp.teks(f"<ul style='padding-left:18px;margin:0'>{li}</ul>", clr_t, 15, None))
        elif a.get("paragraf"):
            anak.append(bp.teks(f"<p>{esc(a['paragraf'])}</p>", clr_t, 15, None))

        s = dict(
            content_width="full",
            flex_direction="column",
            flex_gap=be.gap(12),
            width=be.ukuran(31.8, "%"),
            width_tablet=be.ukuran(100, "%"),
            width_mobile=be.ukuran(100, "%"),
            _flex_size="none",
            background_background="classic",
            background_color=bg,
            border_radius=bp.sudut(14),
            padding=bp.ruang(24),
            padding_mobile=bp.ruang(20),
            _title="Kartu Aktivitas: " + a["judul"],
        )
        if not gelap:
            s.update(
                border_border="solid",
                border_width={"unit": "px", "top": "1", "right": "1", "bottom": "1", "left": "1", "isLinked": True},
                border_color=GARIS,
            )
        kartu.append(be.container(anak, **s))

    grid = be.container(
        kartu,
        content_width="full",
        flex_direction="row",
        flex_direction_mobile="column",
        flex_wrap="wrap",
        flex_justify_content="space-between",
        flex_align_items="stretch",
        flex_gap=be.gap(18),
        padding=bp.ruang(0),
        _title="Grid 3 Kartu Aktivitas",
    )
    return seksi_wrap(
        "Aktivitas",
        "Kegiatan tridharma yang dilaksanakan di Laboratorium Teknologi Energi Nuklir.",
        [grid],
        PUTIH,
        "Bagian: Aktivitas",
    )


def seksi_fasilitas(L):
    """3. Fasilitas dan Peralatan Utama: list alat/fasilitas dengan foto (grid 2x2)."""
    kartu = []
    for idx, f in enumerate(L["fasilitas"], 1):
        foto_box = be.container(
            [be.widget("spacer", space=be.ukuran(220, "px"), space_mobile=be.ukuran(190, "px"))],
            content_width="full",
            width=be.ukuran(100, "%"),
            background_background="classic",
            background_image={"url": f["foto"], "id": "", "size": "", "source": "library"},
            background_position="center center",
            background_size="cover",
            background_repeat="no-repeat",
            border_radius=bp.sudut(10),
            padding=bp.ruang(0),
            _title="Foto " + f["judul"],
        )
        card = be.container(
            [
                foto_box,
                bp.kicker(f"FASILITAS {idx:02d}", NAVY),
                h(f["judul"], 20, INK, "h3", "600", -0.3),
                bp.teks(f"<p>{esc(f['ket'])}</p>", ABU_TEKS, 15, None),
            ],
            content_width="full",
            flex_direction="column",
            flex_gap=be.gap(10),
            width=be.ukuran(48.5, "%"),
            width_tablet=be.ukuran(48.5, "%"),
            width_mobile=be.ukuran(100, "%"),
            _flex_size="none",
            background_background="classic",
            background_color=PUTIH,
            border_border="solid",
            border_width={"unit": "px", "top": "1", "right": "1", "bottom": "1", "left": "1", "isLinked": True},
            border_color=GARIS,
            border_radius=bp.sudut(14),
            padding=bp.ruang(20),
            _title="Alat: " + f["judul"],
        )
        kartu.append(card)

    grid = be.container(
        kartu,
        content_width="full",
        flex_direction="row",
        flex_direction_mobile="column",
        flex_wrap="wrap",
        flex_justify_content="space-between",
        flex_align_items="stretch",
        flex_gap=be.gap(20),
        padding=bp.ruang(0),
        _title="Grid Fasilitas dan Peralatan",
    )
    return seksi_wrap(
        "Fasilitas dan Peralatan Utama",
        "Peralatan eksperimen, deteksi radiasi, proteksi, dan perangkat komputasi pendukung praktikum serta penelitian.",
        [grid],
        LATAR_ABU,
        "Bagian: Fasilitas dan Peralatan Utama",
    )


def seksi_pengurus(L):
    """4. Pengurus Lab (Kepala dan Laboran — sama persis seperti di v1 sekarang)."""
    peng = {r["jabatan"]: r for r in csv.DictReader(open(ROOT / "manual" / "pengurus.csv", newline="", encoding="utf-8"))}
    foto = {r["slug"]: (r.get("foto_url") or "").strip() for r in csv.DictReader(open(ROOT / "dosen.csv", newline="", encoding="utf-8"))}
    k = peng[L["kepala"]]
    main, _, gel = k["nama_lengkap"].partition(", ")
    kep = bo.kartu(
        foto.get(k["slug"]) or "https://placehold.co/400x500/E8EEF4/073C64?text=Foto",
        main,
        "Kepala Laboratorium",
        main,
        gel,
        k["email"],
        "peng",
        3,
        False,
        True,
    )
    tek = [
        bo.kartu(U + f, n, "Teknisi / Laboran", n.split(", ")[0], n.partition(", ")[2], "", "peng", 3, False, True)
        for n, _, f in L["teknisi"]
    ]
    return bo.bagian("Pengurus Laboratorium", [kep] + tek, PUTIH, True)


def seksi_layanan(L):
    """5. Layanan Lab: Grid download SOP bergaya halaman Panduan Akademik / Kurikulum."""
    kartu = []
    for s_item in L["layanan"]:
        atas = be.container(
            [
                bp.kicker("POS · LAB TEN", NAVY),
                h(s_item["judul"], 20, NAVY, "h3", "600", -0.3),
                bp.teks(f"<p>{esc(s_item['ket'])}</p>", ABU_TEKS, 14, None),
            ],
            content_width="full",
            flex_direction="column",
            flex_gap=be.gap(8),
            padding=bp.ruang(0),
            _flex_size="grow",
            _title="Isi kartu SOP",
        )
        btn = tombol("Unduh SOP", s_item["url"], bg=NAVY, fg=PUTIH, eksternal=True)
        card = be.container(
            [atas, btn],
            content_width="full",
            flex_direction="column",
            flex_justify_content="space-between",
            flex_gap=be.gap(16),
            width=be.ukuran(31.5, "%"),
            width_tablet=be.ukuran(48.5, "%"),
            width_mobile=be.ukuran(100, "%"),
            _flex_size="none",
            background_background="classic",
            background_color=PUTIH,
            border_border="solid",
            border_width={"unit": "px", "top": "1", "right": "1", "bottom": "1", "left": "1", "isLinked": True},
            border_color=GARIS,
            border_radius=bp.sudut(16),
            padding=bp.ruang(24),
            _title="Kartu SOP: " + s_item["judul"],
        )
        kartu.append(card)

    grid = be.container(
        kartu,
        content_width="full",
        flex_direction="row",
        flex_direction_mobile="column",
        flex_wrap="wrap",
        flex_justify_content="center",
        flex_align_items="stretch",
        flex_gap=be.gap(20),
        padding=bp.ruang(0),
        _title="Grid Layanan SOP Lab",
    )
    return seksi_wrap(
        "Layanan Laboratorium",
        "Prosedur Operasional Standar (POS/SOP) peminjaman alat, praktikum, penggunaan ruang, kunjungan, dan surat bebas laboratorium.",
        [grid],
        LATAR_ABU,
        "Bagian: Layanan Laboratorium",
    )


def seksi_galeri(L):
    """6. Galeri: Grid gambar 3 kolom dengan ukuran kotak foto seragam 100% (background-size: cover)."""
    kartu = []
    for url, cap in L["galeri"]:
        foto_box = be.container(
            [be.widget("spacer", space=be.ukuran(220, "px"), space_mobile=be.ukuran(190, "px"))],
            content_width="full",
            width=be.ukuran(100, "%"),
            background_background="classic",
            background_image={"url": url, "id": "", "size": "", "source": "library"},
            background_position="center center",
            background_size="cover",
            background_repeat="no-repeat",
            border_radius=bp.sudut(10),
            padding=bp.ruang(0),
            _title="Foto: " + cap[:35],
        )
        item = be.container(
            [foto_box, bp.teks(f"<p>{esc(cap)}</p>", ABU_TEKS, 14, None)],
            content_width="full",
            flex_direction="column",
            flex_gap=be.gap(8),
            width=be.ukuran(31.8, "%"),
            width_tablet=be.ukuran(48.5, "%"),
            width_mobile=be.ukuran(100, "%"),
            _flex_size="none",
            background_background="classic",
            background_color=PUTIH,
            border_border="solid",
            border_width={"unit": "px", "top": "1", "right": "1", "bottom": "1", "left": "1", "isLinked": True},
            border_color=GARIS,
            border_radius=bp.sudut(12),
            padding=bp.ruang(12),
            _title="Galeri: " + cap[:30],
        )
        kartu.append(item)

    grid = be.container(
        kartu,
        content_width="full",
        flex_direction="row",
        flex_direction_mobile="column",
        flex_wrap="wrap",
        flex_justify_content="space-between",
        flex_align_items="stretch",
        flex_gap=be.gap(18),
        padding=bp.ruang(0),
        _title="Grid Galeri Lab",
    )
    return seksi_wrap(
        "Galeri",
        "Dokumentasi fasilitas, praktikum, pelatihan, dan kegiatan pengabdian Laboratorium TEN.",
        [grid],
        PUTIH,
        "Bagian: Galeri",
    )


def bangun_sampel_ten():
    L = TEN_DATA
    be._n[0] = 0
    crumb = bp.teks(
        f'<p><a href="/new/" style="color:{NAVY};text-decoration:none">Beranda</a> › '
        f'<a href="/laboratorium-v2/" style="color:{NAVY};text-decoration:none">Laboratorium</a> › {esc(L["nama"])}</p>',
        ABU_TEKS,
        14,
        None,
    )
    anak = [
        crumb,
        seksi_sekilas(L),
        seksi_aktivitas(L),
        seksi_fasilitas(L),
        seksi_pengurus(L),
        seksi_layanan(L),
        seksi_galeri(L),
    ]
    top = be.halaman_katur(anak)
    top["settings"]["_title"] = L["nama"]
    top["settings"]["flex_gap"] = be.gap(32)
    nt.terapkan(top)

    s_exp = json.dumps(
        {"version": "0.4", "title": L["nama"], "type": "container", "content": [top], "page_settings": []},
        ensure_ascii=False,
    )
    assert "<style" not in s_exp and "<svg" not in s_exp and "<script" not in s_exp and '"widgetType": "html"' not in s_exp
    (ROOT / "elementor" / "native" / "lab-ten.json").write_text(s_exp, encoding="utf-8")

    s_dep = json.dumps({"elements": [top], "custom_css": ""}, ensure_ascii=False, indent=1)
    (ROOT / "deploy" / "halaman" / "lab-ten.json").write_text(s_dep, encoding="utf-8")
    print(f"ok lab-ten (sampel template lab): {len(s_dep):,} bytes")


if __name__ == "__main__":
    bangun_sampel_ten()
