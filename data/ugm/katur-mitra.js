(function(){function __go(){

(function () {
  var akar = null
          || document.querySelector('.kt-mitra:not([data-kt-siap])');
  if (!akar || akar.dataset.ktSiap) return;
  akar.dataset.ktSiap = '1';
  var BASE = (akar.getAttribute('data-base') || '').replace(/\/$/, '');
  var esc = function (s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  };
  var ambil = function (u) {
    return fetch(u, { cache: 'no-cache' }).then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); });
  };
  var BULAN = ['Januari', 'Februari', 'Maret', 'April', 'Mei', 'Juni', 'Juli', 'Agustus', 'September', 'Oktober', 'November', 'Desember'];
  var tgl = function (s) { var p = String(s || '').split('-'); return p.length === 3 ? (+p[2]) + ' ' + BULAN[+p[1] - 1] + ' ' + p[0] : ''; };
  var PANAH = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17L17 7M8 7h9v9"/></svg>';

  Promise.all([ambil(BASE + '/mitra/mitra.json'), ambil(BASE + '/mitra/artikel.json')]).then(function (r) { render(r[0], r[1]); })
    .catch(function (e) { akar.innerHTML = '<div class="kt-galat">Data mitra belum tersedia. (' + esc(e.message) + ')</div>'; });

  function render(m, a) {
    var h = [];
    h.push('<section class="kt-blok"><h2 class="kt-h2">Mitra kerja sama</h2><p class="kt-lead">Industri, lembaga pemerintah, dan perguruan tinggi yang bekerja sama dengan DTNTF dalam pendidikan, penelitian, dan pengabdian.</p>' +
      '<div class="kt-logo-grid">' + (m.logo || []).map(function (l) {
        return '<div class="kt-logo" title="' + esc(l.nama) + '">' + (l.gambar ? '<img src="' + esc(BASE + '/' + l.gambar) + '" alt="' + esc(l.nama) + '" loading="lazy">' : '<span>' + esc(l.nama) + '</span>') + '</div>';
      }).join('') + '</div></section>');

    h.push('<section class="kt-blok"><h2 class="kt-h2">Sorotan kerja sama</h2><p class="kt-lead">Kerja sama yang sedang berjalan dan hasil yang sudah terlihat.</p><div class="kt-sorot">' +
      (m.sorotan || []).map(function (s) {
        var kelas = 'kt-so' + (s.gambar ? ' foto' : '') + (s.ukuran === 'besar' ? ' besar' : '') + (s.lebar === 4 ? ' l4' : '') + (s.warna ? ' ' + s.warna : '');
        var judul = s.url ? '<a href="' + esc(s.url) + '" target="_blank" rel="noopener">' + esc(s.judul) + '</a>' : esc(s.judul);
        return '<div class="' + kelas + '">' + (s.gambar ? '<img class="kt-so-foto" src="' + esc(BASE + '/' + s.gambar) + '" alt="" loading="lazy">' : '') +
          (s.logo ? '<span class="kt-so-logo"><img src="' + esc(BASE + '/' + s.logo) + '" alt=""></span>' : '') +
          (s.url ? '<span class="kt-so-panah" aria-hidden="true">' + PANAH + '</span>' : '') +
          '<h3>' + judul + '</h3><p>' + esc(s.ket) + '</p></div>';
      }).join('') + '</div></section>');

    h.push('<section class="kt-blok"><h2 class="kt-h2">Kabar kerja sama</h2><p class="kt-lead">Kegiatan terbaru bersama mitra.</p><div class="kt-kabar">' +
      (a.artikel || []).map(function (x) {
        return '<a class="kt-kb" href="' + esc(x.url) + '" target="_blank" rel="noopener"><div class="kt-kb-foto"><img src="' + esc(BASE + '/' + x.gambar) + '" alt="" loading="lazy"></div>' +
          '<div class="kt-kb-isi"><time datetime="' + esc(x.tanggal) + '">' + tgl(x.tanggal) + '</time><h3>' + esc(x.judul) + '</h3><span class="kt-baca">Baca selengkapnya</span></div></a>';
      }).join('') + '</div></section>');
    akar.innerHTML = h.join('');
  }
})();

}
function __jalan(){var n=document.querySelectorAll('.kt-mitra').length;for(var i=0;i<Math.max(1,n);i++){__go()}}
if(document.readyState==='loading'){document.addEventListener('DOMContentLoaded',__jalan)}else{__jalan()}})();

;(function(){var M={"/kbk/": "/kbk-v2/", "/kbk-proses-nuklir/": "/kbk-proses-nuklir-v2/", "/kbk-multifisika/": "/kbk-multifisika-v2/", "/kbk-instrumentasi/": "/kbk-instrumentasi-v2/", "/pengurus-departemen/": "/pengurus-departemen-v2/", "/ferdiansjah/": "/ferdiansjah-v2/", "/nopriadi/": "/nopriadi-v2/"};var t=0;function fix(){document.querySelectorAll('.dtntf-kt a[href]').forEach(function(a){var h=a.getAttribute('href')||'';var p=h.replace(/^https?:\/\/tf\.ugm\.ac\.id/,'');if(M[p])a.setAttribute('href',M[p])})}function plan(){clearTimeout(t);t=setTimeout(fix,200)}new MutationObserver(plan).observe(document.documentElement,{childList:true,subtree:true});plan()})();
