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
      const r = await fetch('/wp-json/wp/v2/' + path, {
        method: body ? 'POST' : 'GET',
        headers: { 'X-WP-Nonce': nonce, 'Content-Type': 'application/json' },
        body: body && JSON.stringify(body)
      });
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
    if (Array.isArray(o)) return o.map(x => untukV1(x, ganti));
    if (o && typeof o === 'object') {
      const h = {};
      for (const k in o) h[k] = untukV1(o[k], ganti);
      // Bawaan padding kontainer: tf 10px, v1 30px.
      if (h.elType === 'container') {
        if (Array.isArray(h.settings)) h.settings = {};
        if (!h.settings.padding) h.settings.padding = { unit: 'px', top: '10', right: '10', bottom: '10', left: '10', isLinked: true };
      }
      if (typeof h.url === 'string' && h.url.includes('tf.ugm.ac.id/wp-content') && 'id' in h) h.id = '';
      return h;
    }
    if (typeof o !== 'string') return o;
    for (const [a, b] of ganti) {
      if (o === a || o === 'https://tf.ugm.ac.id' + a) return b;
      o = o.split('href="' + a + '"').join('href="' + b + '"');
    }
    return o;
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
    const antrian = situs === 'tf' ? await ambil('antrian.json') : {};
    kunci = kunci || Object.keys(antrian);
    const ganti = Object.values(peta).map(p => ['/' + p.slug_tf + '/', '/' + p.slug_v1 + '/'])
      .concat([['/new/', '/'], ['/ferdiansjah-v2/', '/ferdiansjah/'], ['/nopriadi-v2/', '/nopriadi/']])
      .filter(([a, b]) => a !== b);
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
        const data = JSON.stringify(isi.elements);
        if (coba) { hasil.push([k, 'siap']); continue; }
        // Cadangan di browser; kalau gagal disimpan, halaman tidak disentuh.
        // Dijalankan ulang dengan isi sama: cadangan asli jangan tertimpa.
        if (lama.meta._elementor_data !== data) localStorage.setItem('__dtntf_cad_' + id, JSON.stringify(lama.meta));
        const meta = { _elementor_data: data, _elementor_edit_mode: 'builder' };
        if (isi.custom_css) meta._elementor_page_settings = Object.assign({}, Array.isArray(lama.meta._elementor_page_settings) ? {} : lama.meta._elementor_page_settings, { custom_css: isi.custom_css });
        await api('pages/' + id, { meta, template: 'elementor_header_footer' });
        const baru = await api('pages/' + id + '?context=edit&_fields=meta');
        hasil.push([k, baru.meta._elementor_data === data ? 'ok' : 'BEDA setelah disimpan, cek halaman', id]);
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

  return { pasang, pulihkan };
})();
