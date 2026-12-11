// Pasang halaman dari deploy/ ke v1.katur.online atau tf.ugm.ac.id.
// Dijalankan di tab wp-admin yang SUDAH login. Lihat deploy/README.md.
window.DTNTF = (() => {
  const situs = location.hostname === 'tf.ugm.ac.id' ? 'tf' : location.hostname === 'v1.katur.online' ? 'v1' : null;
  const tidur = ms => new Promise(r => setTimeout(r, ms));
  let nonce, dasarUrl;

  async function api(path, body) {
    if (!nonce) {
      nonce = (await (await fetch('/wp-admin/admin-ajax.php?action=rest-nonce')).text()).trim();
      if (!/^[0-9a-f]+$/.test(nonce)) { nonce = null; throw new Error('Belum login admin di ' + location.hostname); }
    }
    for (let i = 1; ; i++) {
      let r;
      try {
        r = await fetch(path.startsWith('/') ? path : '/wp-json/wp/v2/' + path, {
        signal: AbortSignal.timeout(90000),
        method: body ? 'POST' : 'GET',
        headers: { 'X-WP-Nonce': nonce, 'Content-Type': 'application/json' },
        body: body && JSON.stringify(body)
        });
      } catch (e) {
        if (i === 4 || path === 'pages') throw e;
        continue;
      }
      if (r.ok) return r.json();
      if (r.status < 500 || i === 4) throw new Error(path + ' -> HTTP ' + r.status);
      await tidur(10000);
    }
  }

  const ambil = async f => {
    const r = await fetch(dasarUrl + f);
    if (!r.ok) throw new Error(f + ' -> HTTP ' + r.status);
    return r.json();
  };

  // Untuk v1: tautan antarhalaman memakai slug v1, dan id gambar milik tf dikosongkan
  // supaya Elementor v1 tidak mengambil lampiran lain yang kebetulan ber-id sama.
  function untukV1(o, ganti) {
    if (Array.isArray(o)) return o.filter(x => !(x && x.id === 'd7f3a002' && x.elType === 'container' && x.settings?._title === 'Footer DTNTF (halaman new)')).map(x => untukV1(x, ganti));
    if (o && typeof o === 'object') {
      const h = {};
      for (const k in o) h[k] = untukV1(o[k], ganti);
      // Bawaan padding kontainer: tf 10px, v1 30px.
      if (h.elType === 'container') {
        if (Array.isArray(h.settings)) h.settings = {};
        if (!h.settings.padding) h.settings.padding = { unit: 'px', top: '10', right: '10', bottom: '10', left: '10', isLinked: true };
      }
      // Widget berita/agenda ElementsKit: ID kategori tf (328=Agenda, 8=Berita) belum tentu ada di v1 -> pakai kategori Berita v1 (10).
      if (h.widgetType === 'elementskit-blog-posts' && Array.isArray(h.settings?.ekit_blog_posts_cats)) {
        h.settings.ekit_blog_posts_cats = h.settings.ekit_blog_posts_cats.map(c => (String(c) === '328' || String(c) === '8') ? '10' : c);
      }
      // Widget publikasi otomatis profil dosen: muat CSS+JS dari SHA paket aktif di v1.
      if (h.widgetType === 'html' && typeof h.settings?.html === 'string' && h.settings.html.includes('data-mode="luaran"') && !h.settings.html.includes('profil-luaran.js')) {
        h.settings.html += '\n<link rel="stylesheet" href="' + dasarUrl + 'profil-luaran.css">\n<script src="' + dasarUrl + 'profil-luaran.js"></script>';
      }
      if (typeof h.url === 'string' && h.url.includes('tf.ugm.ac.id/wp-content') && 'id' in h) h.id = '';
      return h;
    }
    if (typeof o !== 'string') return o;
    for (const [a, b] of ganti) {
      if (o === 'https://tf.ugm.ac.id' + a) return b;
      if (a !== b && o === a) return b;
      if (a !== b) o = o.split('href="' + a + '"').join('href="' + b + '"');
      o = o.split('href="https://tf.ugm.ac.id' + a + '"').join('href="' + b + '"');
    }
    return o;
  }

  const px = n => ({ unit: 'px', size: n, sizes: [] });
  const em = n => ({ unit: 'em', size: n, sizes: [] });

  // Nilai huruf satu gaya dari token.json, dengan awalan pengaturan Elementor.
  function nilaiHuruf(t, awal) {
    const o = {
      typography: 'custom', font_family: t.font, font_weight: t.tebal,
      font_size: px(t.ukuran[0]), font_size_tablet: px(t.ukuran[1]), font_size_mobile: px(t.ukuran[2]),
      line_height: em(t.baris), word_spacing: px(0),
      letter_spacing: t.spasi_px ? px(t.spasi_px) : em(t.spasi || 0),
      text_transform: t.kapital ? 'uppercase' : 'none'
    };
    return Object.fromEntries(Object.entries(o).map(([k, v]) => [awal + k, v]));
  }

  function gaya(widget, font, ukuran, tebal, kapital) {
    if (widget === 'button') return 'tombol';
    if (font === 'Plus Jakarta Sans') {
      if (tebal >= 800 && ukuran >= 24) return 'angka';
      return ukuran >= 44 ? 'h1' : ukuran >= 26 ? 'h2' : ukuran >= 19 ? 'h3' : 'h4';
    }
    if (ukuran >= 16) return tebal >= 600 ? 'subjudul' : 'isi';
    if (ukuran >= 13) return tebal >= 600 ? 'keciltebal' : 'kecil';
    return kapital ? 'label' : 'keterangan';
  }

  // Samakan huruf dan warna ke design system. Di v1 ditautkan ke Global; di tf ditulis angkanya
  // (kit tf dipakai bersama halaman UGM lain, jadi tidak diubah).
  function rapikan(o, token, global, widget) {
    if (Array.isArray(o)) { o.forEach(x => rapikan(x, token, global, widget)); return; }
    if (!o || typeof o !== 'object') return;
    widget = o.widgetType || widget;
    Object.values(o).forEach(v => rapikan(v, token, global, widget));
    const tautan = {};
    for (const k of Object.keys(o)) {
      if (k.endsWith('typography') && o[k] === 'custom') {
        const awal = k.slice(0, -'typography'.length);
        const ukuran = o[awal + 'font_size']?.size;
        if (!ukuran || !/Jakarta|Barlow/.test(o[awal + 'font_family'])) continue;
        const nama = gaya(widget, o[awal + 'font_family'], ukuran, Number(o[awal + 'font_weight'] || 400), o[awal + 'text_transform'] === 'uppercase');
        const nilai = nilaiHuruf(token.huruf[nama], awal);
        for (const x of Object.keys(o)) if (x !== k && x in nilai) delete o[x];
        if (global) { delete o[k]; tautan[k] = 'globals/typography?id=dtntf' + nama; }
        else Object.assign(o, nilai);
      } else if (typeof o[k] === 'string' && /^#[0-9a-f]{6}$/i.test(o[k])) {
        const hex = token.samakan[o[k].toUpperCase()] || o[k].toUpperCase();
        o[k] = hex;
        if (global && token.warna[hex]) { tautan[k] = 'globals/colors?id=' + token.warna[hex].id; o[k] = ''; }
      }
    }
    if (Object.keys(tautan).length) o.__globals__ = Object.assign({}, o.__globals__, tautan);
  }

  // v1: daftarkan gaya huruf ke Site Settings > Global Fonts (warna sudah ada di kit).
  async function sistem(sha) {
    if (situs !== 'v1') throw new Error('Global hanya dipasang di v1');
    dasarUrl = 'https://cdn.jsdelivr.net/gh/chilmion/dtntf-publikasi@' + sha + '/deploy/';
    const token = await ambil('token.json');
    const ada = (await api('/wp-json/elementor/v1/globals')).typography;
    const hasil = [];
    for (const [nama, t] of Object.entries(token.huruf)) {
      const id = 'dtntf' + nama;
      try {
        if (!ada[id]) await api('/wp-json/elementor/v1/globals/typography/' + id, { id, title: 'DTNTF ' + t.nama, value: nilaiHuruf(t, 'typography_') });
        hasil.push(nama + ':' + (ada[id] ? 'sudah ada' : 'dibuat'));
      } catch (e) { hasil.push(nama + ':GAGAL ' + e.message); }
    }
    return hasil.join(', ');
  }

  async function bersihkanCache() {
    try {
      const h = await (await fetch('/wp-admin/admin.php?page=elementor-tools')).text();
      const d = new DOMParser().parseFromString(h, 'text/html');
      const n = d.querySelector('#elementor-clear-cache-button')?.dataset.nonce;
      if (!n) return 'GAGAL: buka Elementor > Tools > Regenerate CSS secara manual';
      const r = await fetch('/wp-admin/admin-ajax.php', { method: 'POST', body: new URLSearchParams({ action: 'elementor_clear_cache', _nonce: n }) });
      return (await r.json()).success ? 'ok' : 'GAGAL';
    } catch (e) { return 'GAGAL: ' + e.message; }
  }

  // sha = commit di GitHub. kunci = daftar nama halaman; kosong = isi antrian.json (tf).
  async function pasang(sha, kunci, { paksa = false, coba = false } = {}) {
    if (!situs) throw new Error('Buka dulu wp-admin tf atau v1');
    dasarUrl = 'https://cdn.jsdelivr.net/gh/chilmion/dtntf-publikasi@' + sha + '/deploy/';
    const peta = await ambil('peta.json');
    const token = await ambil('token.json');
    const antrian = situs === 'tf' ? await ambil('antrian.json') : {};
    kunci = kunci || Object.keys(antrian);
    const ganti = Object.values(peta).map(p => ['/' + p.slug_tf + '/', p.slug_v1 ? '/' + p.slug_v1 + '/' : '/'])
      .concat([['/new/', '/'], ['/kbk/', '/kbk/'], ['/publikasi-dan-riset/', '/publikasi-dan-riset/'],
        ['/ferdiansjah-v2/', '/ferdiansjah/'], ['/nopriadi-v2/', '/nopriadi/']]);
    const hasil = [];
    for (const k of kunci) {
      try {
        const p = peta[k];
        if (!p) throw new Error('tidak ada di peta.json');
        let id = p[situs];
        if (!id) {
          const ada = await api('pages?slug=' + p.slug_v1 + '&status=publish,draft,private');
          if (ada.length) id = ada[0].id;
          else if (coba) { hasil.push([k, 'akan dibuat']); continue; }
          else id = (await api('pages', { title: 'Mitra Pengabdian', slug: p.slug_v1, status: 'publish', template: 'elementor_header_footer' })).id;
        }
        const lama = await api('pages/' + id + '?context=edit&_fields=modified_gmt,meta');
        if (situs === 'tf' && !paksa && lama.modified_gmt !== antrian[k]?.dasar) {
          hasil.push([k, 'DILEWATI: halaman berubah sejak disiapkan (' + lama.modified_gmt + ')']);
          continue;
        }
        let isi = await ambil('halaman/' + k + '.json');
        if (situs === 'v1') isi = untukV1(isi, ganti);
        rapikan(isi.elements, token, situs === 'v1');
        const data = JSON.stringify(isi.elements).split('@paket-deploy').join('@' + sha);
        if (coba) { hasil.push([k, 'siap']); continue; }
        if (lama.meta._elementor_data === data) { hasil.push([k, 'sudah sama', id]); continue; }
        // Cadangan di browser; kalau gagal disimpan, halaman tidak disentuh.
        localStorage.setItem('__dtntf_cad_' + id, JSON.stringify(lama.meta));
        const meta = { _elementor_data: data, _elementor_edit_mode: 'builder' };
        const ps = Object.assign({}, Array.isArray(lama.meta._elementor_page_settings) ? {} : lama.meta._elementor_page_settings);
        let psChanged = false;
        if (isi.custom_css !== undefined && isi.custom_css !== '') { ps.custom_css = isi.custom_css; psChanged = true; }
        if (isi.eael_custom_js) { ps.eael_custom_js = isi.eael_custom_js.split('@paket-deploy').join('@' + sha); psChanged = true; }
        if (psChanged) meta._elementor_page_settings = ps;
        await api('pages/' + id, { meta, template: 'elementor_header_footer' });
        const baru = await api('pages/' + id + '?context=edit&_fields=meta');
        hasil.push([k, baru.meta._elementor_data === data ? 'ok' : 'BEDA setelah disimpan, cek halaman', id]);
        console.log('DTNTF', hasil.length + '/' + kunci.length, k);
        await tidur(situs === 'tf' ? 4000 : 500);
      } catch (e) { hasil.push([k, 'GAGAL: ' + e.message]); }
    }
    return { situs, hasil, cache: coba ? 'tidak disentuh' : await bersihkanCache() };
  }

  async function pulihkan(id) {
    const meta = JSON.parse(localStorage.getItem('__dtntf_cad_' + id));
    if (!meta) throw new Error('Tidak ada cadangan untuk ' + id);
    const m = { _elementor_data: meta._elementor_data };
    if (meta._elementor_page_settings && !Array.isArray(meta._elementor_page_settings)) m._elementor_page_settings = meta._elementor_page_settings;
    await api('pages/' + id, { meta: m });
    return bersihkanCache();
  }

  return { pasang, pulihkan, sistem };
})();
