(function(){function __go(){

(function () {
  var akar = null
          || document.querySelector('.kt-data:not([data-kt-siap])');
  if (!akar || akar.dataset.ktSiap) return;
  akar.dataset.ktSiap = '1';
  var BASE = (akar.getAttribute('data-base') || '').replace(/\/$/, '');
  var esc = function (s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  };
  var num = function (n) { return (n == null) ? '–' : Number(n).toLocaleString('id-ID'); };
  var ambil = function (u) {
    return fetch(u, { cache: 'no-cache' }).then(function (r) {
      if (!r.ok) throw new Error('HTTP ' + r.status); return r.json();
    });
  };
  // PENANDA: teks lorem ipsum = datanya belum diisi (kelas .kt-lorem, atribut data-lorem)
  var LOREM = 'Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.';
  var LOREM_PENDEK = 'Lorem ipsum dolor sit amet';
  var lorem = function (pendek) { return '<span class="kt-lorem" data-lorem="1">' + (pendek ? LOREM_PENDEK : LOREM) + '</span>'; };
  var loremP = function () { return '<p class="kt-lorem" data-lorem="1">' + LOREM + '</p>'; };

  var KODE = (akar.getAttribute('data-kbk') || '').trim().toLowerCase();
  if (!KODE) { akar.innerHTML = '<div class="kt-galat">Isi data-kbk (kode KBK, mis. enet).</div>'; return; }
  ambil(BASE + '/kbk/kbk.json').then(function (d) {
    var k = (d.kbk || []).filter(function (x) { return x.kode === KODE; })[0];
    if (!k) throw new Error('KBK "' + KODE + '" tidak ada di kbk.json');
    render(k);
  }).catch(function (e) { akar.innerHTML = '<div class="kt-galat">Data KBK belum tersedia. (' + esc(e.message) + ')</div>'; });

  function orang(o) { return o ? '<a href="' + esc(o.url) + '">' + esc(o.nama) + (o.gelar ? ', ' + esc(o.gelar) : '') + '</a>' : lorem(true); }
  function sec(judul, isi, no) {
    return '<section class="kt-sec"><div class="kt-sec-kepala">' + (no ? '<span class="kt-no">' + no + '</span>' : '') + '<h2 class="kt-h2">' + judul + '</h2></div>' + isi + '</section>';
  }
  function stat(kelas, angka, label) {
    return '<div class="kt-tile ' + kelas + ' s3"><span class="kt-kicker" style="margin:0">' + label + '</span><div class="kt-angka sedang">' + (angka ? num(angka) : '–') + '</div></div>';
  }
  function kartu(a, ketua) {
    var peran = a.peran || (ketua && ketua.slug === a.slug ? 'Ketua' : '');
    return '<a class="kt-kartu" href="' + esc(a.url) + '"><div class="kt-kartu-foto">' +
      (a.foto_url ? '<img src="' + esc(a.foto_url) + '" alt="' + esc(a.nama) + '" loading="lazy">' : '') +
      (peran ? '<span class="kt-lencana">' + esc(peran) + '</span>' : '') + '</div>' +
      '<div class="kt-kartu-isi"><h3>' + esc(a.nama) + '</h3>' + (a.gelar ? '<span style="font-size:14px">' + esc(a.gelar) + '</span>' : '') +
      '<p>' + (a.keahlian ? esc(a.keahlian) : lorem(true)) + '</p><span class="kt-lanjut">Selengkapnya →</span></div></a>';
  }
  function kartuLorem() {
    return '<div class="kt-kartu"><div class="kt-kartu-foto"></div><div class="kt-kartu-isi"><h3>' + lorem(true) + '</h3><p>' + lorem(true) + '</p></div></div>';
  }
  function tema(t) {
    var li = function (x) { return '<li>' + esc(x) + '</li>'; };
    var lp = function (p) {
      var doi = p.doi && /^10\./.test(p.doi) ? ' <a href="https://doi.org/' + esc(p.doi) + '" target="_blank" rel="noopener">DOI ↗</a>' : '';
      return '<li>' + esc(p.sitasi) + doi + '</li>';
    };
    var dana = (t.pendanaan || []).map(function (d) { return '<li class="kt-dana"><b>' + esc(d.judul) + '</b>' + esc(d.periode) + ' · ' + esc(d.sumber) + '</li>'; });
    if (!dana.length) dana = (t.riset || []).map(li);                         // data lama: daftar "riset terkait" = pendanaan
    var pub = (t.publikasi || []).map(lp);
    var paten = (t.paten || []).map(function (x) { return '<li class="kt-paten"><b>' + esc(x.judul) + '</b>' + esc(x.jenis) + ' ' + esc(x.nomor) + (x.tahun ? ' · ' + esc(x.tahun) : '') + '</li>'; });
    var tim = (t.tim || []).map(function (d) { return d.url ? '<a href="' + esc(d.url) + '">' + esc(d.nama) + '</a>' : esc(d.nama); });
    var paras = (t.deskripsi_lengkap && t.deskripsi_lengkap.length) ? t.deskripsi_lengkap : (t.deskripsi ? [t.deskripsi] : []);
    var foto = t.gambar ? '<div class="kt-tema-foto"><img src="' + esc(BASE + '/' + t.gambar) + '" alt="' + esc(t.judul || 'Dokumentasi penelitian') + '" loading="lazy"></div>' : '';
    var kolom = function (judul, daftar) { return '<div><span class="kt-kicker" style="margin:0">' + judul + '</span><ul>' + (daftar.length ? daftar.join('') : '<li>' + lorem() + '</li>') + '</ul></div>'; };
    var lengkap = '<div class="kt-tema-isi satu">' + kolom('Pendanaan', dana) + (paten.length ? kolom('Paten', paten) : '') + kolom('Publikasi terpilih', pub) + '</div>';
    return '<div class="kt-tile putih kt-tema" style="min-height:0;display:block"><div class="kt-tema-kepala"><h3 class="kt-h3">' + (t.no ? '<span class="kt-no" style="margin-right:10px;vertical-align:middle">' + t.no + '</span>' : '') +
      (t.judul ? esc(t.judul) : lorem(true)) + '</h3>' + (t.jumlah_publikasi || pub.length ? '<span class="kt-tag">' + num(t.jumlah_publikasi || pub.length) + ' publikasi</span>' : '') + '</div>' +
      '<div class="kt-tema-atas' + (foto ? ' berfoto' : '') + '"><div>' + (tim.length ? '<p class="kt-tim"><span class="kt-kicker" style="margin:0 8px 0 0">Tim</span>' + tim.join(', ') + '</p>' : '') +
      (paras.length ? '<p style="margin:0">' + esc(paras[0]) + '</p>' : loremP()) +
      '</div>' + foto + '</div>' +
      '<details class="kt-lipat"><summary>Baca selengkapnya</summary>' + paras.slice(1).map(function (x) { return '<p style="margin:10px 0 0;max-width:900px">' + esc(x) + '</p>'; }).join('') + lengkap + '</details></div>';
  }

  var POLA = { 3: [[8, 2], [4, 1], [4, 1]], 4: [[6, 2], [6, 1], [3, 1], [3, 1]], 5: [[6, 2], [3, 1], [3, 1], [3, 1], [3, 1]],
               6: [[6, 2], [3, 1], [3, 1], [3, 1], [3, 1], [12, 1]], 7: [[6, 2], [3, 1], [3, 1], [3, 1], [3, 1], [4, 1], [4, 1], [4, 1]] };
  function galeri(g) {
    var n = Math.min(g.length, 8), pola = POLA[n >= 8 ? 7 : n];
    if (!pola) return '';
    var pakai = g.slice(0, n >= 8 ? 8 : n);
    if (n >= 8) pola = [[6, 2], [3, 1], [3, 1], [3, 1], [3, 1], [4, 1], [4, 1], [4, 1]];
    return '<div class="kt-galeri">' + pakai.slice(0, pola.length).map(function (x, i) {
      return '<figure class="kt-gal' + (i === 0 ? ' besar' : '') + '" style="grid-column:span ' + pola[i][0] + ';grid-row:span ' + pola[i][1] + '">' +
        '<img src="' + esc(BASE + '/' + x.gambar) + '" alt="' + esc(x.judul || 'Dokumentasi riset') + '" loading="lazy">' +
        (x.contoh ? '<span class="kt-contoh" data-lorem="1">Gambar contoh</span>' : '') +
        (x.judul ? '<figcaption>' + esc(x.judul) + '</figcaption>' : '') + '</figure>';
    }).join('') + '</div>';
  }

  function render(k) {
    var st = k.statistik || {}, h = [];
    // a. hero: teks di kiri, visual KBK di kanan
    var gbr = k.gambar ? '<div class="kt-hero-gambar"><img src="' + esc(BASE + '/' + k.gambar) + '" alt="' + esc(k.nama || 'KBK') + '"></div>'
                       : '<div class="kt-hero-gambar kt-lorem" data-lorem="1"><span>Gambar KBK</span></div>';
    h.push('<div class="kt-tile navy pola kt-hero" style="display:grid"><div class="kt-hero-teks"><span class="kt-kicker">Kelompok Bidang Keahlian · Departemen Teknik Nuklir dan Teknik Fisika</span>' +
      '<h1 class="kt-h1">' + (k.nama ? esc(k.nama) : lorem(true)) + '</h1>' +
      '<p class="kt-ketua">Ketua / koordinator: ' + orang(k.ketua) + '</p>' +
      '<span class="kt-kicker" style="margin-top:8px">Sekilas</span>' + (k.sekilas ? '<p>' + esc(k.sekilas) + '</p>' : loremP()) + '</div>' + gbr + '</div>');
    // b. statistik bento
    h.push('<div class="kt-grid" style="margin-top:16px">' + stat('lime pola', st.dosen, 'Dosen anggota') + stat('putih', st.kompetensi, 'Bidang kompetensi') +
      stat('abu', st.tema, 'Tema penelitian') + stat('navy pola', st.publikasi, 'Publikasi terpilih') + '</div>');
    if (k.galeri && k.galeri.length >= 3) h.push(sec('Galeri riset', galeri(k.galeri)));
    // c. kompetensi
    var bdg = k.bidang || [];
    var dosenLink = function (d) { return d.url ? '<a href="' + esc(d.url) + '">' + esc(d.nama) + '</a>' : esc(d.nama); };
    var kp = (k.kompetensi || []).map(function (c) {
      var daftar = bdg.filter(function (b) { return b.subkbk === c.judul; });
      if (daftar.length) {
        return '<div class="kt-tile putih"><div class="kt-angka">' + c.no + '</div><h3>' + esc(c.judul) + '</h3><p>' + (c.deskripsi ? esc(c.deskripsi) : '') + '</p>' +
          '<ul class="kt-bidang">' + daftar.map(function (b) {
            return '<li><b>' + esc(b.bidang) + '</b>' + (b.en ? '<em>' + esc(b.en) + '</em>' : '') + '<span class="kt-dosen">' + (b.dosen || []).map(dosenLink).join(', ') + '</span></li>';
          }).join('') + '</ul></div>';
      }
      return '<div class="kt-tile putih"><div class="kt-angka">' + c.no + '</div><h3>' + esc(c.judul) + '</h3><p>' + (c.deskripsi ? esc(c.deskripsi) : lorem()) + '</p></div>';
    }).join('') || [1, 2, 3].map(function (n) { return '<div class="kt-tile putih"><div class="kt-angka">' + n + '</div><h3>' + lorem(true) + '</h3><p>' + lorem() + '</p></div>'; }).join('');
    h.push(sec('Kompetensi &amp; keahlian', '<div class="kt-komp' + (bdg.length ? ' kt-komp-bidang' : '') + '">' + kp + '</div>'));
    // d. anggota
    var ag = (k.anggota || []).map(function (a) { return kartu(a, k.ketua); }).join('') || kartuLorem() + kartuLorem() + kartuLorem();
    h.push(sec('Anggota', '<div class="kt-anggota">' + ag + '</div>'));
    if (k.peta_jalan && k.peta_jalan.gambar) {
      var pj = k.peta_jalan, lain = pj.lainnya || [];
      h.push(sec('Peta jalan penelitian', '<figure class="kt-peta"><img src="' + esc(BASE + '/' + pj.gambar) + '" alt="' + esc(pj.alt || pj.judul || 'Peta jalan penelitian') + '" loading="lazy"></figure>' +
        (lain.length ? '<div class="kt-peta-lain">' + lain.map(function (x) {
          return '<a class="kt-peta-kartu" href="' + esc(BASE + '/' + x.gambar) + '" target="_blank" rel="noopener"><img src="' + esc(BASE + '/' + x.gambar) + '" alt="' + esc(x.judul) + '" loading="lazy"><span>' + esc(x.judul) + '</span></a>';
        }).join('') + '</div>' : '')));
    }
    // e. tema penelitian
    var tm = (k.tema || []).length ? k.tema.map(tema).join('') : tema({ no: 1 }) + tema({ no: 2 });
    h.push(sec('Tema penelitian', tm));
    akar.innerHTML = h.join('');
  }

})();

}
function __jalan(){var n=document.querySelectorAll('.kt-data').length;for(var i=0;i<Math.max(1,n);i++){__go()}}
if(document.readyState==='loading'){document.addEventListener('DOMContentLoaded',__jalan)}else{__jalan()}})();

;(function(){var M={"/kbk/": "/kbk-v2/", "/kbk-proses-nuklir/": "/kbk-proses-nuklir-v2/", "/kbk-multifisika/": "/kbk-multifisika-v2/", "/kbk-instrumentasi/": "/kbk-instrumentasi-v2/", "/pengurus-departemen/": "/pengurus-departemen-v2/", "/ferdiansjah/": "/ferdiansjah-v2/", "/nopriadi/": "/nopriadi-v2/"};var t=0;function fix(){document.querySelectorAll('.dtntf-kt a[href]').forEach(function(a){var h=a.getAttribute('href')||'';var p=h.replace(/^https?:\/\/tf\.ugm\.ac\.id/,'');if(M[p])a.setAttribute('href',M[p])})}function plan(){clearTimeout(t);t=setTimeout(fix,200)}new MutationObserver(plan).observe(document.documentElement,{childList:true,subtree:true});plan()})();
