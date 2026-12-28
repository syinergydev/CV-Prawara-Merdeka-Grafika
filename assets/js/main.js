/* Prawara Box — interaksi.
   Tanpa scroll hijacking, tanpa marquee. Video selalu muted dan hanya diputar saat terlihat.
   Harga tidak dihitung di website; kalkulator hanya menyusun spesifikasi untuk admin. */
(function () {
  'use strict';

  var doc = document;
  var root = doc.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var WA = 'https://wa.me/6287789852340?text=';

  function $(s, c) { return (c || doc).querySelector(s); }
  function $$(s, c) { return Array.prototype.slice.call((c || doc).querySelectorAll(s)); }
  function waLink(text) { return WA + encodeURIComponent(text); }

  /* ---------- navigasi: bayangan saat scroll ---------- */
  var bar = $('.nav__bar');
  if (bar) {
    var onScroll = function () { bar.classList.toggle('is-scrolled', window.scrollY > 10); };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  /* ---------- menu mobile ---------- */
  var btn = $('.menu-btn');
  var mnav = $('.mnav');
  function setMenu(open) {
    if (!btn || !mnav) return;
    btn.setAttribute('aria-expanded', String(open));
    btn.setAttribute('aria-label', open ? 'Tutup menu' : 'Buka menu');
    mnav.classList.toggle('is-open', open);
    mnav.setAttribute('aria-hidden', String(!open));
    doc.body.style.overflow = open ? 'hidden' : '';
  }
  if (btn && mnav) {
    btn.addEventListener('click', function () { setMenu(btn.getAttribute('aria-expanded') !== 'true'); });
    $$('a', mnav).forEach(function (a) { a.addEventListener('click', function () { setMenu(false); }); });
    doc.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && btn.getAttribute('aria-expanded') === 'true') { setMenu(false); btn.focus(); }
    });
    window.matchMedia('(min-width: 1100px)').addEventListener('change', function (m) { if (m.matches) setMenu(false); });
  }

  /* ---------- hero carousel: ganti foto otomatis tiap 5 detik ---------- */
  var slides = $$('.hero__slide');
  if (slides.length > 1 && !reduce) {
    var idx = 0;
    var timer = null;
    var show = function (i) {
      slides.forEach(function (s, n) {
        var on = n === i;
        s.classList.toggle('is-active', on);
        s.setAttribute('aria-hidden', String(!on));
      });
    };
    var start = function () { if (!timer) timer = setInterval(function () { idx = (idx + 1) % slides.length; show(idx); }, 5000); };
    var stop = function () { clearInterval(timer); timer = null; };
    show(0);
    start();
    doc.addEventListener('visibilitychange', function () { doc.hidden ? stop() : start(); });
  }

  /* ---------- detail yang bisa dibuka: tertutup di HP, terbuka di desktop ---------- */
  var mores = $$('details.more');
  if (mores.length) {
    var narrow = window.matchMedia('(max-width: 767px)');
    var syncMore = function () {
      mores.forEach(function (d) { if (narrow.matches) d.removeAttribute('open'); else d.setAttribute('open', ''); });
    };
    syncMore();
    narrow.addEventListener('change', syncMore);
  }

  /* ---------- reveal saat masuk viewport ---------- */
  var reveals = $$('.reveal');
  if (reveals.length && 'IntersectionObserver' in window && !reduce) {
    root.classList.add('js');
    var rObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('is-visible'); rObs.unobserve(e.target); }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
    reveals.forEach(function (el) { rObs.observe(el); });
  }

  /* ---------- video: autoplay muted, pause saat keluar viewport ---------- */
  var vids = $$('video[data-autoplay]');
  if (reduce) {
    vids.forEach(function (v) { v.removeAttribute('autoplay'); v.pause(); });
  } else if ('IntersectionObserver' in window) {
    var vObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        var v = e.target;
        if (e.isIntersecting) { v.muted = v.getAttribute('data-user-sound') !== '1'; var p = v.play(); if (p && p.catch) p.catch(function () {}); }
        else { v.pause(); }
      });
    }, { threshold: 0.25 });
    vids.forEach(function (v) { vObs.observe(v); });
  }

  /* ---------- tombol suara: video dengan audio, dinyalakan oleh pengguna ---------- */
  $$('button.snd').forEach(function (b) {
    b.addEventListener('click', function () {
      var v = b.parentElement.querySelector('video');
      if (!v) return;
      var on = b.getAttribute('aria-pressed') !== 'true';
      b.setAttribute('aria-pressed', String(on));
      b.textContent = on ? 'Matikan suara' : 'Aktifkan suara';
      v.setAttribute('data-user-sound', on ? '1' : '0');
      v.muted = !on;
      var p = v.play(); if (p && p.catch) p.catch(function () {});
    });
  });

  /* ---------- portofolio: filter dan lightbox ---------- */
  var filters = $$('.filter');
  var items = $$('.g-item');
  filters.forEach(function (f) {
    f.addEventListener('click', function () {
      var key = f.getAttribute('data-filter');
      filters.forEach(function (x) { x.setAttribute('aria-pressed', String(x === f)); });
      items.forEach(function (it) {
        var cats = (it.getAttribute('data-cats') || '').split(' ');
        it.hidden = !(key === 'all' || cats.indexOf(key) !== -1);
        it.classList.remove('is-in');
        if (!it.hidden) { void it.offsetWidth; it.classList.add('is-in'); }
      });
      var n = items.filter(function (i) { return !i.hidden; }).length;
      var status = $('#filter-status');
      if (status) status.textContent = n + ' contoh ditampilkan';
    });
  });

  var dlg = $('#lightbox');
  var lbMedia = $('#lb-media');
  var lbTitle = $('#lb-title');
  var lbDesc = $('#lb-desc');
  var lbMeta = $('#lb-meta');
  var lbPrev = $('#lb-prev');
  var lbNext = $('#lb-next');
  var list = [];
  var cur = 0;
  var trigger = null;

  function readItem(el) {
    var cap = el.querySelector('.g-item__cap');
    var tEl = cap ? cap.querySelector('.g-item__t') : null;
    var title = tEl ? tEl.textContent.trim() : '';
    var sub = cap && cap.querySelector('small') ? cap.querySelector('small').textContent.trim() : '';
    var v = el.querySelector('video');
    var img = el.querySelector('img');
    if (v) {
      var s = v.querySelector('source');
      return { t: 'video', src: s ? s.getAttribute('src') : '', poster: v.getAttribute('poster') || '', alt: v.getAttribute('aria-label') || title, title: title, sub: sub };
    }
    return { t: 'img', src: img.getAttribute('src'), alt: img.getAttribute('alt') || title, title: title, sub: sub };
  }
  function visibleItems() { return items.filter(function (i) { return !i.hidden; }); }
  function render(i) {
    if (!list.length) return;
    cur = (i + list.length) % list.length;
    var d = list[cur].data;
    lbMedia.innerHTML = '';
    var el;
    if (d.t === 'video') {
      el = doc.createElement('video');
      el.controls = true; el.muted = false; el.playsInline = true; el.loop = true; el.preload = 'metadata';
      el.poster = d.poster; el.setAttribute('aria-label', d.alt);
      var s = doc.createElement('source'); s.src = d.src; s.type = 'video/mp4';
      el.appendChild(s);
    } else {
      el = doc.createElement('img'); el.src = d.src; el.alt = d.alt; el.decoding = 'async';
    }
    lbMedia.appendChild(el);
    lbTitle.textContent = d.title;
    lbDesc.textContent = d.sub;
    lbMeta.textContent = (cur + 1) + ' / ' + list.length;
    lbPrev.disabled = list.length < 2;
    lbNext.disabled = list.length < 2;
  }
  function open(el) {
    trigger = el;
    list = visibleItems().map(function (x) { return { el: x, data: readItem(x) }; });
    var i = list.findIndex(function (x) { return x.el === el; });
    if (i < 0) return;
    render(i);
    if (typeof dlg.showModal === 'function') dlg.showModal(); else dlg.setAttribute('open', '');
  }
  items.forEach(function (el) { el.addEventListener('click', function () { open(el); }); });
  if (dlg) {
    lbPrev.addEventListener('click', function () { render(cur - 1); });
    lbNext.addEventListener('click', function () { render(cur + 1); });
    doc.addEventListener('keydown', function (e) {
      if (!dlg.open) return;
      if (e.key === 'ArrowLeft') render(cur - 1);
      if (e.key === 'ArrowRight') render(cur + 1);
    });
    dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
    dlg.addEventListener('close', function () {
      lbMedia.innerHTML = '';
      if (trigger) trigger.focus({ preventScroll: true });
    });
  }

  /* ---------- kalkulator spesifikasi: tanpa harga ---------- */
  var form = $('#spec-form');
  if (form) {
    var JENIS = { hardbox: 'Hardbox', softbox: 'Softbox', innerbox: 'Innerbox', paperbag: 'Paper Bag', corrugated: 'Corrugated', flipbox: 'Flipbox' };
    var INNER = { none: 'Tanpa inner', foam: 'Spon busa', paper: 'Inner kertas dibentuk sesuai produk' };
    var fields = { p: $('#dim-p'), l: $('#dim-l'), t: $('#dim-t'), qty: $('#qty') };
    var jenis = $('#jenis');
    var sumBox = $('#spec-summary');
    var preview = $('#spec-preview');
    var errSummary = $('#form-errors');

    function num(v) { var n = parseFloat(String(v).replace(',', '.')); return isFinite(n) ? n : NaN; }

    function validate() {
      var ok = true, first = null;
      function check(input, msg, cond) {
        var errEl = $('#' + input.id + '-err');
        if (!cond) {
          ok = false; input.setAttribute('aria-invalid', 'true');
          errEl.textContent = msg; if (!first) first = input;
        } else {
          input.removeAttribute('aria-invalid'); errEl.textContent = '';
        }
      }
      ['p', 'l', 't'].forEach(function (k) {
        var v = num(fields[k].value);
        check(fields[k], 'Isi ukuran dalam cm, antara 1 dan 100.', v >= 1 && v <= 100);
      });
      var q = fields.qty.value.trim();
      check(fields.qty, 'Jumlah harus bilangan bulat, minimal 1.', q === '' || (/^\d+$/.test(q) && parseInt(q, 10) >= 1));
      return { ok: ok, first: first };
    }

    function collect() {
      var j = jenis.value;
      var mat = $('input[name="material"]:checked');
      var inner = $('input[name="inner"]:checked');
      var fin = $$('input[name="finish"]:checked').map(function (c) { return c.value; });
      var foil = $('#foil-color').value;
      var finLabels = fin.map(function (f) {
        if (f === 'hotprint') return 'Hotprint foil (' + foil + ')';
        if (f === 'emboss') return 'Emboss';
        if (f === 'doff') return 'Laminasi doff';
        return f;
      });
      return {
        jenis: JENIS[j] || j,
        p: num(fields.p.value), l: num(fields.l.value), t: num(fields.t.value),
        qty: fields.qty.value.trim(),
        material: mat ? mat.value : 'Belum dipilih',
        inner: inner ? INNER[inner.value] : 'Belum dipilih',
        finishing: finLabels.length ? finLabels.join(', ') : 'Belum dipilih',
        catatan: $('#catatan').value.trim()
      };
    }

    function drawBox(d) {
      // proyeksi isometrik sederhana; skala relatif terhadap dimensi terbesar
      var P = d.p, L = d.l, T = d.t;
      if (!(P > 0 && L > 0 && T > 0)) { preview.innerHTML = '<p class="note" style="padding:40px 0;text-align:center">Sketsa proporsi muncul setelah ukuran diisi.</p>'; return; }
      var W = 360, H = 240, cx = W / 2;
      var maxd = Math.max(P, L, T);
      var s = 120 / maxd;
      var c = Math.cos(Math.PI / 6), sn = 0.5;
      function pt(x, y, z) { return [cx + (x - y) * c * s, 150 + (x + y) * sn * s - z * s]; }
      // sudut dasar depan (0,0,0) ke (P,0,0), (P,L,0), (0,L,0)
      var A = pt(0, 0, T), B = pt(P, 0, T), C = pt(P, L, T), D = pt(0, L, T);
      var E = pt(P, 0, 0), F = pt(P, L, 0), G = pt(0, L, 0);
      function poly(pts, fill) { return '<polygon points="' + pts.map(function (q) { return q[0].toFixed(1) + ',' + q[1].toFixed(1); }).join(' ') + '" fill="' + fill + '" stroke="#17111A" stroke-opacity=".35" stroke-width="1"/>'; }
      var svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="Sketsa isometrik kemasan ' + P + ' x ' + L + ' x ' + T + ' cm">'
        + poly([A, B, C, D], '#FFFFFF')
        + poly([B, E, F, C], '#EDE9E6')
        + poly([D, C, F, G], '#F7F5F3')
        + '</svg>';
      preview.innerHTML = svg;
    }

    function fmt(n) { return String(Math.round(n * 10) / 10).replace('.', ','); }

    function refresh() {
      var d = collect();
      var dimsOk = d.p > 0 && d.l > 0 && d.t > 0;
      sumBox.innerHTML =
        '<dl>'
        + '<div><dt>Jenis</dt><dd>' + d.jenis + '</dd></div>'
        + '<div><dt>Ukuran (P×L×T)</dt><dd>' + (dimsOk ? fmt(d.p) + ' × ' + fmt(d.l) + ' × ' + fmt(d.t) + ' cm' : 'Belum lengkap') + '</dd></div>'
        + '<div><dt>Jumlah</dt><dd>' + (d.qty ? d.qty + ' pcs' : 'Belum diisi') + '</dd></div>'
        + '<div><dt>Material</dt><dd>' + d.material + '</dd></div>'
        + '<div><dt>Inner</dt><dd>' + d.inner + '</dd></div>'
        + '<div><dt>Finishing</dt><dd>' + d.finishing + '</dd></div>'
        + '</dl>';
      drawBox(d);
    }

    function message() {
      var d = collect();
      var lines = [
        'Halo Prawara Box, saya ingin meminta konsultasi spesifikasi custom packaging.',
        '',
        'Jenis: ' + d.jenis,
        'Ukuran (P×L×T): ' + fmt(d.p) + ' × ' + fmt(d.l) + ' × ' + fmt(d.t) + ' cm',
        'Jumlah: ' + (d.qty ? d.qty + ' pcs' : 'belum ditentukan'),
        'Material: ' + d.material,
        'Inner: ' + d.inner,
        'Finishing: ' + d.finishing
      ];
      if (d.catatan) lines.push('Catatan: ' + d.catatan);
      lines.push('', 'Mohon info harga dan minimum order. Terima kasih.');
      return lines.join('\n');
    }

    ['input', 'change'].forEach(function (ev) {
      form.addEventListener(ev, function () { refresh(); });
    });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var v = validate();
      if (!v.ok) {
        errSummary.textContent = 'Periksa kembali ukuran kemasan. Ukuran wajib diisi dalam cm.';
        errSummary.hidden = false;
        if (v.first) v.first.focus();
        return;
      }
      errSummary.hidden = true;
      refresh();
      window.open(waLink(message()), '_blank', 'noopener');
    });
    $('#reset-spec').addEventListener('click', function () {
      setTimeout(function () {
        ['p', 'l', 't', 'qty'].forEach(function (k) { fields[k].removeAttribute('aria-invalid'); });
        $$('.err', form).forEach(function (el) { el.textContent = ''; });
        errSummary.hidden = true;
        refresh();
      }, 0);
    });
    refresh();
  }
})();
