#!/usr/bin/env python3
"""Generator halaman Prawara Box.

Menghasilkan enam halaman HTML statis dari satu sumber sehingga navigasi, footer,
dan SEO dasar konsisten. Jalankan dari root project:

    python3 tools/build_pages.py

Tidak ada domain yang dikarang: canonical dan og:url sengaja tidak dipasang
sampai domain final tersedia. Sitemap dibuat oleh tools/build_sitemap.py.
"""
import json
import os
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Domain publik: GitHub Pages repo syinergydev/CV-Prawara-Merdeka-Grafika
BASE = "https://syinergydev.github.io/CV-Prawara-Merdeka-Grafika/"
ICONS = json.load(open(os.path.join(ROOT, "tools", "icons.json"), encoding="utf8"))

WA_NUM = "6287789852340"
WA_TEXT = {
    "umum": "Halo Prawara Box, saya ingin konsultasi custom packaging.",
    "gratis": "Halo Prawara Box, saya ingin konsultasi gratis untuk custom packaging.",
    "hardbox": "Halo Prawara Box, saya ingin konsultasi custom Hardbox.",
    "softbox": "Halo Prawara Box, saya ingin konsultasi custom Softbox.",
    "innerbox": "Halo Prawara Box, saya ingin konsultasi custom Innerbox.",
    "paperbag": "Halo Prawara Box, saya ingin konsultasi custom Paper Bag.",
    "corrugated": "Halo Prawara Box, saya ingin konsultasi custom Corrugated.",
    "flipbox": "Halo Prawara Box, saya ingin konsultasi custom Flipbox.",
    "parfum": "Halo Prawara Box, saya ingin konsultasi custom box parfum.",
    "kontak": "Halo Prawara Box, saya punya pertanyaan tentang custom packaging.",
    "proses": "Halo Prawara Box, saya ingin memulai konsultasi dari awal sampai produksi.",
    "portofolio": "Halo Prawara Box, saya ingin kemasan seperti contoh di portofolio.",
}


def wa(key):
    from urllib.parse import quote
    return "https://wa.me/%s?text=%s" % (WA_NUM, quote(WA_TEXT[key]))


def icon(name, cls="ico"):
    i = ICONS[name]
    return ('<svg class="%s" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
            '<path fill="currentColor" d="%s"/></svg>') % (cls, i["path"])


# ---------------------------------------------------------------- navigasi
PAGES = [
    ("beranda", "Beranda", "index.html"),
    ("tentang", "Tentang Kami", "tentang-kami.html"),
    ("produk", "Produk", "produk.html"),
    ("portofolio", "Portofolio", "portofolio.html"),
    ("proses", "Proses Produksi", "proses-produksi.html"),
    ("kontak", "Kontak", "kontak.html"),
]


def nav(active):
    links = []
    for key, label, href in PAGES:
        cur = ' aria-current="page"' if key == active else ""
        links.append('<a href="%s"%s>%s</a>' % (href, cur, label))
    mlinks = []
    for key, label, href in PAGES:
        cur = ' aria-current="page"' if key == active else ""
        mlinks.append('<a href="%s"%s>%s</a>' % (href, cur, label))
    return (
        '<header class="nav">\n'
        '  <div class="nav__bar">\n'
        '    <a class="brand" href="index.html" aria-label="Prawara Box, beranda">'
        '<img src="assets/img/logo-lockup.png" width="243" height="88" alt="Prawara Box"></a>\n'
        '    <nav class="nav__links" aria-label="Menu utama">' + "".join(links) + '</nav>\n'
        '    <a class="btn btn--sm nav__cta" href="%s" target="_blank" rel="noopener">%s Konsultasi WhatsApp</a>\n'
        '    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="mnav" aria-label="Buka menu">'
        '<span></span><span></span></button>\n'
        '  </div>\n'
        '</header>\n'
        '<div class="mnav" id="mnav" aria-hidden="true">\n'
        '  <nav aria-label="Menu seluler"><div class="mnav__list">' + "".join(mlinks) + '</div></nav>\n'
        '  <div class="mnav__foot">\n'
        '    <a class="btn" href="%s" target="_blank" rel="noopener">%s Konsultasi via WhatsApp</a>\n'
        '    <p class="small">Sidoarjo, Jawa Timur</p>\n'
        '  </div>\n'
        '</div>\n'
    ) % (wa("umum"), icon("whatsapp"), wa("gratis"), icon("whatsapp"))


def footer():
    return (
        '<footer class="footer">\n'
        '  <div class="wrap">\n'
        '    <div class="footer__grid">\n'
        '      <div>\n'
        '        <span class="footer__logo"><img src="assets/img/logo-lockup.png" width="243" height="88" alt="Prawara Box"></span>\n'
        '        <p style="margin-top:18px;max-width:40ch">Prawara Box merupakan lini bisnis dari CV Prawara Merdeka Grafika yang berfokus pada pembuatan custom product packaging.</p>\n'
        '      </div>\n'
        '      <nav aria-label="Menu footer">\n'
        '        <h3>Halaman</h3>\n'
        '        <ul>' + "".join('<li><a href="%s">%s</a></li>' % (h, l) for _, l, h in PAGES) + '</ul>\n'
        '      </nav>\n'
        '      <div>\n'
        '        <h3>Hubungi &amp; ikuti</h3>\n'
        '        <ul>\n'
        '          <li><a class="icon-row" href="%s" target="_blank" rel="noopener">%s<span>WhatsApp 0877-8985-2340</span></a></li>\n'
        '          <li><a class="icon-row" href="https://www.instagram.com/prawara.box/" target="_blank" rel="noopener">%s<span>Instagram @prawara.box</span></a></li>\n'
        '          <li><a class="icon-row" href="https://www.threads.com/@prawara.box" target="_blank" rel="noopener">%s<span>Threads @prawara.box</span></a></li>\n'
        '          <li><a class="icon-row" href="https://share.google/yqPW4oKQ6PnHvt2pF" target="_blank" rel="noopener">%s<span>Google Maps</span></a></li>\n'
        '        </ul>\n'
        '      </div>\n'
        '    </div>\n'
        '    <div class="footer__bottom">\n'
        '      <span>&copy; 2026 CV Prawara Merdeka Grafika. Prawara Box.</span>\n'
        '      <span>Grand East Residence Blok A1 No. 24, Sidoarjo</span>\n'
        '    </div>\n'
        '  </div>\n'
        '</footer>\n'
    ) % (wa("umum"), icon("whatsapp"), icon("instagram"), icon("threads"), icon("googlemaps"))


def wa_float():
    return ('<a class="wa-float" href="%s" target="_blank" rel="noopener" aria-label="Konsultasi via WhatsApp">%s</a>\n'
            % (wa("umum"), icon("whatsapp")))


# ---------------------------------------------------------------- SEO & head
ORG_LD = {
    "@context": "https://schema.org",
    "@type": "Organization",
    "name": "CV Prawara Merdeka Grafika",
    "alternateName": "Prawara Box",
    "url": BASE,
    "logo": BASE + "assets/img/logo-monogram.webp",
    "telephone": "+62-857-9185-4916",
    "contactPoint": [{"@type": "ContactPoint", "telephone": "+62-877-8985-2340",
                      "contactType": "sales", "availableLanguage": "Indonesian"}],
    "address": {"@type": "PostalAddress",
                "streetAddress": "Grand East Residence Blok A1 No. 24, Masangan Wetan, Kec. Sukodono",
                "addressLocality": "Kabupaten Sidoarjo", "addressRegion": "Jawa Timur",
                "postalCode": "61258", "addressCountry": "ID"},
    "sameAs": ["https://www.instagram.com/prawara.box/", "https://www.threads.com/@prawara.box",
               "https://share.google/yqPW4oKQ6PnHvt2pF"],
}

FAQ = [
    ("Apakah bisa custom desain packaging?",
     "Bisa. Prawara Box membuat custom packaging untuk berbagai kebutuhan, mulai dari hardbox, softbox, innerbox, hingga paper bag."),
    ("Apakah tersedia konsultasi desain?",
     "Ya. Konsultasi desain tersedia dan disampaikan gratis. Hubungi admin melalui WhatsApp untuk memulai."),
    ("Apakah bisa membuat hardbox parfum?",
     "Bisa. Portofolio Prawara Box memuat hardbox parfum, termasuk hardbox magnet dengan fancy paper, hotprint emas, dan spon busa."),
    ("Apakah tersedia proof dummy?",
     "Ya. Proof dummy disiapkan sebelum produksi agar bentuk dan detail kemasan dapat Anda periksa."),
    ("Apakah bisa memilih finishing?",
     "Bisa. Pilihan finishing yang tercantum antara lain hotprint foil dengan beberapa warna, emboss, dan laminasi doff."),
    ("Bagaimana cara memesan?",
     "Hubungi admin melalui WhatsApp di 0877-8985-2340. Sampaikan jenis produk, ukuran, jumlah, dan finishing yang diinginkan."),
    ("Bagaimana mengetahui harga dan minimum order?",
     "Harga dan minimum order bergantung pada spesifikasi produk. Informasinya belum dicantumkan di website, jadi konsultasikan langsung dengan admin."),
]


def head(title, desc, ld_extra=None, url=None):
    graphs = [ORG_LD]
    if ld_extra:
        graphs.append(ld_extra)
    ld = json.dumps(graphs if len(graphs) > 1 else graphs[0], ensure_ascii=False, indent=2)
    return (
        '<!DOCTYPE html>\n<html lang="id">\n<head>\n'
        '  <meta charset="utf-8">\n'
        '  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
        '  <title>%s</title>\n'
        '  <meta name="description" content="%s">\n'
        '  <meta name="author" content="CV Prawara Merdeka Grafika">\n'
        '  <meta name="theme-color" content="#E2193D">\n'
        '  <meta property="og:type" content="website">\n'
        '  <meta property="og:site_name" content="Prawara Box">\n'
        '  <meta property="og:locale" content="id_ID">\n'
        '  <link rel="canonical" href="%s">\n'
        '  <meta property="og:url" content="%s">\n'
        '  <meta property="og:image" content="%s">\n'
        '  <meta property="og:title" content="%s">\n'
        '  <meta property="og:description" content="%s">\n'
        '  <meta name="twitter:card" content="summary_large_image">\n'
        '  <meta name="twitter:image" content="%s">\n'
        '  <meta name="twitter:title" content="%s">\n'
        '  <meta name="twitter:description" content="%s">\n'
        '  <link rel="icon" href="assets/img/logo-monogram.webp" type="image/webp">\n'
        '  <link rel="preload" href="assets/fonts/outfit-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>\n'
        '  <link rel="stylesheet" href="assets/css/styles.css">\n'
        '  <script type="application/ld+json">\n%s\n  </script>\n'
        '</head>\n'
    ) % (escape(title), escape(desc), url, url, BASE + "assets/img/hero/desk-h1.webp", escape(title), escape(desc), BASE + "assets/img/hero/desk-h1.webp", escape(title), escape(desc), ld)


def page(active, title, desc, body, ld_extra=None):
    fname = dict((k, f) for k, _, f in PAGES)[active]
    url = BASE + ('' if fname == 'index.html' else fname)
    return (head(title, desc, ld_extra, url)
            + '<body>\n'
            + '<a class="sr-only" href="#main">Lewati ke konten utama</a>\n'
            + nav(active)
            + '<main id="main">\n' + body + '</main>\n'
            + footer()
            + wa_float()
            + '<script src="assets/js/main.js" defer></script>\n'
            + '</body>\n</html>\n')


CTA_BG = {
    "gratis": "assets/img/hero/desk-h1.webp",
    "umum": "assets/img/hero/desk-h2.webp",
    "kontak": "assets/img/hero/desk-h3.webp",
    "proses": "assets/img/hero/desk-h2.webp",
    "portofolio": "assets/img/hero/desk-h1.webp",
    "produk": "assets/img/hero/desk-h3.webp",
}


def cta_band(title, text, key="umum", label="Konsultasi Gratis via WhatsApp"):
    bg = CTA_BG.get(key, CTA_BG["umum"])
    return ('<section class="section" aria-labelledby="cta-h">\n'
            '  <div class="wrap">\n'
            '    <div class="cta reveal">\n'
            '      <img class="cta__bg" src="%s" width="1920" height="1080" alt="" loading="lazy" decoding="async">\n'
            '      <div class="cta__copy">\n'
            '        <h2 id="cta-h">%s</h2>\n'
            '        <p>%s</p>\n'
            '        <a class="btn btn--light" href="%s" target="_blank" rel="noopener">%s %s</a>\n'
            '      </div>\n'
            '    </div>\n'
            '  </div>\n'
            '</section>\n') % (bg, title, text, wa(key), icon("whatsapp"), label)


def crumb(current):
    return ('<p class="crumb"><a href="index.html">Beranda</a> / <span aria-current="page">%s</span></p>' % current)


def page_hero(title, lead, img_html, label):
    return ('<section class="page-hero" aria-labelledby="ph-h">\n'
            '  <div class="wrap split">\n'
            '    <div class="copy">\n'
            '      %s\n'
            '      <h1 id="ph-h">%s</h1>\n'
            '      <p class="lead">%s</p>\n'
            '    </div>\n'
            '    <div class="media-frame">%s</div>\n'
            '  </div>\n'
            '</section>\n') % (crumb(label), title, lead, img_html)


def img(src, alt, w, h, loading="lazy", extra=""):
    return ('<img src="%s" width="%d" height="%d" alt="%s" loading="%s" decoding="async"%s>'
            % (src, w, h, escape(alt, quote=True), loading, (" " + extra) if extra else ""))


def vid(src, poster, label, autoplay=True, sound=False):
    ap = " data-autoplay" if autoplay else ""
    pre = "" if autoplay else ' preload="none"'
    sd = " data-sound" if sound else ""
    html = ('<video muted loop playsinline%s%s poster="%s" aria-label="%s"%s><source src="%s" type="video/mp4"></video>'
            % (ap, sd, poster, escape(label, quote=True), pre, src))
    if sound:
        html += ('<button class="snd" type="button" aria-pressed="false">'
                 'Aktifkan suara</button>')
    return html


# ==================================================================== BERANDA
def build_beranda():
    slides = [
        ("assets/img/hero/desk-h1.webp", "assets/img/hero/mob-h1.webp",
         "Hardbox parfum Signature Mystery Girl dan Your Man dari Prawara Box"),
        ("assets/img/hero/desk-h2.webp", "assets/img/hero/mob-h2.webp",
         "Susunan hardbox parfum Signature dari Prawara Box"),
        ("assets/img/hero/desk-h3.webp", "assets/img/hero/mob-h3.webp",
         "Hardbox hot print foil emas J83 dari Prawara Box"),
    ]
    slide_html = []
    for i, (d, m, alt) in enumerate(slides):
        active = " is-active" if i == 0 else ""
        hidden = "false" if i == 0 else "true"
        loading = "eager" if i == 0 else "lazy"
        fp = ' fetchpriority="high"' if i == 0 else ""
        slide_html.append(
            '<div class="hero__slide%s" aria-hidden="%s"><picture>'
            '<source media="(max-width: 767px), (max-aspect-ratio: 1/1)" srcset="%s">'
            '<img src="%s" width="1920" height="1080" alt="%s" loading="%s" decoding="async"%s></picture></div>'
            % (active, hidden, m, d, escape(alt, quote=True), loading, fp))

    hero = (
        '<section class="hero" aria-labelledby="hero-title">\n'
        '  <div class="hero__slides">' + "".join(slide_html) + '</div>\n'
        '  <div class="hero__overlay" aria-hidden="true"></div>\n'
        '  <div class="hero__inner wrap">\n'
        '    <div class="hero__copy">\n'
        '      <p class="hero__tagline">More than a box, it\'s your brand identity.</p>\n'
        '      <h1 id="hero-title">Custom Packaging<br>for Your Brand</h1>\n'
        '      <p class="lead">Solusi kemasan custom untuk memperkuat identitas brand Anda, dari desain hingga produksi.</p>\n'
        '      <div class="btn-row">\n'
        '        <a class="btn" href="%s" target="_blank" rel="noopener">%s Konsultasi Gratis via WhatsApp</a>\n'
        '        <a class="btn btn--on-dark" href="produk.html">Lihat Produk</a>\n'
        '      </div>\n'
        '    </div>\n'
        '  </div>\n'
        '</section>\n'
    ) % (wa("gratis"), icon("whatsapp"))

    tentang = (
        '<section class="section" aria-labelledby="tentang-h">\n'
        '  <div class="wrap split">\n'
        '    <div class="media-frame reveal">%s</div>\n'
        '    <div class="info reveal">\n'
        '      <p class="eyebrow">Tentang Prawara Box</p>\n'
        '      <h2 id="tentang-h">Kemasan yang kokoh, estetis, dan fungsional</h2>\n'
        '      <p class="lead">Prawara Box merupakan lini bisnis dari CV Prawara Merdeka Grafika yang berfokus pada pembuatan custom product packaging.</p>\n'
        '      <p>Dengan semangat <strong>&ldquo;The Excellence of Packaging Expertise&rdquo;</strong>, Prawara Box membantu brand menghadirkan kemasan yang kokoh, estetis, dan fungsional.</p>\n'
        '      <details class="more" open>\n'
        '      <summary>Lihat keunggulan layanan</summary>\n'
        '      <div><ul class="checklist">\n'
        '        <li><strong>Konsultasi desain.</strong> Diskusi kebutuhan dan konsep kemasan sebelum produksi.</li>\n'
        '        <li><strong>Proof dummy sebelum produksi.</strong> Gambaran bentuk kemasan sebelum dicetak.</li>\n'
        '        <li><strong>Custom ukuran dan struktur.</strong> Inner dan bentuk box disesuaikan dengan produk Anda.</li>\n'
        '        <li><strong>Pilihan material dan finishing.</strong> Carton board, fancy paper, hotprint foil, emboss, dan laminasi doff.</li>\n'
        '      </ul></div>\n'
        '      </details>\n'
        '      <a class="link-arrow" href="tentang-kami.html">Profil lengkap perusahaan</a>\n'
        '    </div>\n'
        '  </div>\n'
        '</section>\n'
    ) % vid("assets/video/produksi-mesin.mp4", "assets/img/poster-produksi-mesin.webp",
            "Mesin cetak Prawara Box sedang berproduksi", sound=True)

    cats = [
        ("Hardbox", "produk.html#hardbox", "Box kaku untuk parfum dan produk berkesan eksklusif."),
        ("Softbox", "produk.html#softbox", "Box lipat dengan inner yang dibentuk mengikuti botol."),
        ("Innerbox", "produk.html#innerbox", "Inner spon busa, kertas, atau tray untuk melindungi produk."),
        ("Paper Bag", "produk.html#paperbag", "Paper bag custom dengan tali pita dan cetak full colour."),
        ("Corrugated", "produk.html#corrugated", "Layanan tersedia. Konsultasikan spesifikasi dengan admin."),
        ("Flipbox", "produk.html#flipbox", "Layanan tersedia. Konsultasikan spesifikasi dengan admin."),
    ]
    rows = "".join('<a href="%s"><h3>%s</h3><p>%s</p><span class="go">Lihat</span></a>' % (h, n, d)
                   for n, h, d in cats)
    kategori = (
        '<section class="section section--paper" aria-labelledby="kat-h">\n'
        '  <div class="wrap">\n'
        '    <div class="head reveal"><p class="eyebrow">Produk</p><h2 id="kat-h">Kategori packaging</h2></div>\n'
        '    <div class="cat-list reveal">' + rows + '</div>\n'
        '  </div>\n'
        '</section>\n'
    )

    body = hero + tentang + kategori + cta_band(
        "Ceritakan kebutuhan kemasan Anda",
        "Konsultasi desain gratis. Admin kami membantu menyusun spesifikasi dan menjelaskan langkah produksi.",
        "gratis", "Konsultasi Gratis via WhatsApp")
    return page("beranda",
                "Prawara Box | Custom Packaging Hardbox dan Paper Bag Sidoarjo",
                "Custom packaging hardbox, softbox, innerbox, dan paper bag dari Prawara Box, CV Prawara Merdeka Grafika di Sidoarjo. Konsultasi desain gratis via WhatsApp.",
                body)


# ============================================================== TENTANG KAMI
def build_tentang():
    hero = page_hero(
        "Tentang Kami",
        "CV Prawara Merdeka Grafika menjalankan brand Prawara Box untuk kebutuhan custom product packaging, dari konsultasi desain hingga kemasan siap dipakai.",
        img("assets/img/hero/page-tentang.webp", "Hardbox parfum Signature dari Prawara Box", 1200, 1100, loading="eager"),
        "Tentang Kami")

    profil = (
        '<section class="section" aria-labelledby="profil-h">\n'
        '  <div class="wrap split">\n'
        '    <div class="info">\n'
        '      <p class="eyebrow">Profil perusahaan</p>\n'
        '      <h2 id="profil-h">CV Prawara Merdeka Grafika</h2>\n'
        '      <p class="lead">Prawara Box merupakan lini bisnis dari CV Prawara Merdeka Grafika yang berfokus pada pembuatan custom product packaging.</p>\n'
        '      <p>Didukung tim yang berpengalaman, kami membantu brand menghadirkan kemasan yang kokoh, estetis, dan fungsional. Kami berlokasi di Sidoarjo, Jawa Timur.</p>\n'
        '    </div>\n'
        '    <div class="media-frame">%s</div>\n'
        '  </div>\n'
        '</section>\n'
    ) % img("assets/img/hero/mob-h2.webp", "Susunan hardbox parfum Signature dari Prawara Box", 1080, 1920)

    fokus = (
        '<section class="section section--paper" aria-labelledby="fokus-h">\n'
        '  <div class="wrap">\n'
        '    <div class="head"><p class="eyebrow">Fokus bisnis</p><h2 id="fokus-h">Packaging custom untuk berbagai produk</h2></div>\n'
        '    <dl class="facts">\n'
        '      <div><dt>Hardbox</dt><dd>Box kaku untuk parfum dan produk berkesan eksklusif.</dd></div>\n'
        '      <div><dt>Softbox</dt><dd>Box lipat dengan inner yang dibentuk mengikuti botol.</dd></div>\n'
        '      <div><dt>Innerbox</dt><dd>Inner spon busa, kertas, atau tray untuk melindungi produk.</dd></div>\n'
        '      <div><dt>Paper Bag</dt><dd>Paper bag custom dengan tali pita dan cetak full colour.</dd></div>\n'
        '      <div><dt>Corrugated, Flipbox</dt><dd>Tersedia sebagai layanan. Konsultasikan spesifikasi dengan admin.</dd></div>\n'
        '    </dl>\n'
        '  </div>\n'
        '</section>\n'
    )

    keunggulan = (
        '<section class="section" aria-labelledby="keu-h">\n'
        '  <div class="wrap split">\n'
        '    <div class="info">\n'
        '      <p class="eyebrow">Keunggulan</p>\n'
        '      <h2 id="keu-h">Yang Anda dapatkan saat bekerja dengan kami</h2>\n'
        '    </div>\n'
        '    <dl class="facts">\n'
        '      <div><dt>Tim berpengalaman</dt><dd>Didukung tim profesional yang berpengalaman.</dd></div>\n'
        '      <div><dt>Kualitas terjaga</dt><dd>Kualitas menjadi nilai utama dalam setiap pesanan.</dd></div>\n'
        '      <div><dt>Finishing beragam</dt><dd>Hotprint foil, emboss, dan laminasi doff.</dd></div>\n'
        '      <div><dt>Hasil konsisten</dt><dd>Hasil cetak dijaga dari desain hingga produksi.</dd></div>\n'
        '    </dl>\n'
        '  </div>\n'
        '</section>\n'
    )

    material = (
        '<section class="section section--paper" aria-labelledby="mat-h">\n'
        '  <div class="wrap">\n'
        '    <div class="head"><p class="eyebrow">Material dan finishing</p><h2 id="mat-h">Pilihan yang tersedia</h2></div>\n'
        '    <ul class="chips" style="gap:10px">\n'
        '      <li class="chip">Carton Board</li><li class="chip">Fancy Paper</li><li class="chip">Spon Busa</li>\n'
        '      <li class="chip">Custom Inner</li><li class="chip chip--red">Hotprint Foil</li>\n'
        '      <li class="chip chip--red">Emboss</li><li class="chip chip--red">Laminasi Doff</li>\n'
        '    </ul>\n'
        '    <p class="small" style="margin-top:18px">Warna foil hotprint yang tersedia: emas, silver, merah, dan hijau.</p>\n'
        '  </div>\n'
        '</section>\n'
    )

    target = (
        '<section class="section" aria-labelledby="target-h">\n'
        '  <div class="wrap split">\n'
        '    <div class="info">\n'
        '      <p class="eyebrow">Target industri</p>\n'
        '      <h2 id="target-h">Brand yang kami bantu</h2>\n'
        '      <p>Contoh pekerjaan kami mencakup kemasan parfum, skincare dan kosmetik, serta makanan dan minuman. Brand dari industri lain juga dapat berkonsultasi.</p>\n'
        '    </div>\n'
        '    <ul class="chips" style="align-content:center">\n'
        '      <li class="chip">Parfum</li><li class="chip">Skincare &amp; kosmetik</li>\n'
        '      <li class="chip">Makanan &amp; minuman</li><li class="chip">Produk retail</li>\n'
        '    </ul>\n'
        '  </div>\n'
        '</section>\n'
    )

    visi = (
        '<section class="section section--paper" aria-labelledby="visi-h">\n'
        '  <div class="wrap split">\n'
        '    <div class="info">\n'
        '      <span class="draft-tag">Draf untuk review owner</span>\n'
        '      <h2 id="visi-h">Visi dan misi</h2>\n'
        '      <p class="small">Rumusan berikut disusun dari materi riset dan belum merupakan pernyataan resmi perusahaan. Mohon konfirmasi sebelum dipublikasikan.</p>\n'
        '    </div>\n'
        '    <div class="info">\n'
        '      <p><strong>Visi.</strong> Menjadi mitra kemasan custom yang membantu brand tampil kuat, rapi, dan konsisten dari desain hingga produksi.</p>\n'
        '      <p><strong>Misi.</strong></p>\n'
        '      <ul class="checklist">\n'
        '        <li>Membantu brand menentukan bentuk dan fungsi kemasan melalui konsultasi desain.</li>\n'
        '        <li>Memeriksa bentuk kemasan melalui proof dummy sebelum produksi.</li>\n'
        '        <li>Menawarkan pilihan material dan finishing yang sesuai kebutuhan produk.</li>\n'
        '      </ul>\n'
        '    </div>\n'
        '  </div>\n'
        '</section>\n'
    )

    body = hero + profil + fokus + keunggulan + material + target + visi + cta_band(
        "Diskusikan kebutuhan kemasan Anda",
        "Konsultasi awal dilakukan melalui WhatsApp admin. Harga dan minimum order dikonfirmasi sesuai spesifikasi.",
        "umum", "Konsultasi via WhatsApp")
    return page("tentang",
                "Tentang Kami | CV Prawara Merdeka Grafika dan Prawara Box",
                "Profil CV Prawara Merdeka Grafika, brand Prawara Box di Sidoarjo: fokus custom product packaging, material, finishing, dan target industri.",
                body)


# ==================================================================== PRODUK
CAT_BLOCKS = [
    {
        "id": "hardbox", "name": "Hardbox", "key": "hardbox",
        "media": vid("assets/video/hardbox-parfum-ar.mp4", "assets/img/poster-hardbox-parfum-ar.webp",
                     "Video hardbox magnet parfum AR dengan fancy paper, hotprint emas, dan spon busa"),
        "desc": "Box kaku dengan kesan premium, cocok untuk parfum dan produk berkesan eksklusif.",
        "facts": [("Material", "Carton Board, Fancy Paper"),
                  ("Finishing", "Hotprint foil: emas, silver, merah, hijau"),
                  ("Inner", "Spon busa untuk produk parfum"),
                  ("Aplikasi", "Parfum, produk berkesan eksklusif")],
    },
    {
        "id": "softbox", "name": "Softbox", "key": "softbox",
        "media": img("assets/img/softbox-linen.webp", "Softbox Room and Linen Spray dengan inner yang dibentuk mengikuti botol", 360, 640),
        "desc": "Box lipat dengan inner yang dapat dibentuk mengikuti botol produk Anda.",
        "facts": [("Inner", "Dapat dibentuk mengikuti bentuk botol"),
                  ("Bentuk", "Variasi bentuk dan kuncian"),
                  ("Aplikasi", "Skincare, kosmetik, dan wewangian")],
    },
    {
        "id": "innerbox", "name": "Innerbox", "key": "innerbox",
        "media": vid("assets/video/innerbox-demo.mp4", "assets/img/poster-innerbox-demo.webp",
                     "Demo inner box Prawara Box", sound=True),
        "desc": "Inner pelindung yang menahan produk di dalam box, dari spon busa hingga tray untuk botol.",
        "facts": [("Jenis", "Spon busa, inner kertas dibentuk sesuai botol, tray botol"),
                  ("Fungsi", "Menahan dan melindungi produk di dalam box")],
    },
    {
        "id": "paperbag", "name": "Paper Bag", "key": "paperbag",
        "media": img("assets/img/paperbag-pink.webp", "Paper bag pink dengan tali pita", 360, 640),
        "desc": "Paper bag custom dengan tali pita dan cetak full colour blocking.",
        "facts": [("Tali", "Tali pita"),
                  ("Cetak", "Full colour blocking, warna tajam dan stabil")],
    },
]

SERVICES = [
    ("corrugated", "Corrugated", "Layanan custom corrugated tersedia. Sampaikan ukuran, jumlah, dan fungsi kemasan Anda kepada admin untuk mendapatkan spesifikasi dan penawaran.", "corrugated"),
    ("flipbox", "Flipbox", "Layanan custom flipbox tersedia. Sampaikan bentuk, ukuran, dan kebutuhan kemasan Anda kepada admin untuk mendapatkan spesifikasi dan penawaran.", "flipbox"),
]


def cat_block(c):
    facts = "".join("<div><dt>%s</dt><dd>%s</dd></div>" % (k, v) for k, v in c["facts"])
    return (
        '<article class="cat-block split" id="%s" aria-labelledby="%s-h">\n'
        '  <div class="media-frame reveal">%s</div>\n'
        '  <div class="info reveal">\n'
        '    <p class="eyebrow">Kategori</p>\n'
        '    <h2 id="%s-h">%s</h2>\n'
        '    <p class="lead">%s</p>\n'
        '    <details class="more" open><summary>Detail produk</summary><div><dl class="facts">%s</dl></div></details>\n'
        '    <div class="btn-row" style="margin-top:6px">\n'
        '      <a class="btn btn--sm" href="%s" target="_blank" rel="noopener">%s Konsultasi %s</a>\n'
        '    </div>\n'
        '  </div>\n'
        '</article>\n'
    ) % (c["id"], c["id"], c["media"], c["id"], c["name"], c["desc"], facts,
         wa(c["key"]), icon("whatsapp"), c["name"])


def service_block(sid, name, text, key):
    return (
        '<article class="cat-block split" id="%s" aria-labelledby="%s-h">\n'
        '  <div class="service-panel reveal" aria-hidden="true">\n'
        '    <p class="eyebrow" style="color:var(--red-2)">Layanan tersedia</p>\n'
        '    <span class="name">%s</span>\n'
        '    <p>Foto contoh belum ditampilkan. Spesifikasi disusun bersama admin.</p>\n'
        '  </div>\n'
        '  <div class="info reveal">\n'
        '    <p class="eyebrow">Layanan</p>\n'
        '    <h2 id="%s-h">%s</h2>\n'
        '    <p class="lead">%s</p>\n'
        '    <div class="btn-row" style="margin-top:6px">\n'
        '      <a class="btn btn--sm" href="%s" target="_blank" rel="noopener">%s Konsultasi %s</a>\n'
        '    </div>\n'
        '  </div>\n'
        '</article>\n'
    ) % (sid, sid, name, sid, name, text, wa(key), icon("whatsapp"), name)


def calculator():
    opt_jenis = "".join('<option value="%s">%s</option>' % (v, n) for v, n in [
        ("hardbox", "Hardbox"), ("softbox", "Softbox"), ("innerbox", "Innerbox"),
        ("paperbag", "Paper Bag"), ("corrugated", "Corrugated"), ("flipbox", "Flipbox")])
    return (
        '<section class="section section--paper" id="kalkulator" aria-labelledby="calc-h">\n'
        '  <div class="wrap">\n'
        '    <div class="head reveal">\n'
        '      <p class="eyebrow">Kalkulator spesifikasi</p>\n'
        '      <h2 id="calc-h">Susun spesifikasi kemasan Anda</h2>\n'
        '      <p class="lead">Isi ukuran dan pilihan Anda, lalu kirim ringkasannya ke admin WhatsApp. Website tidak menghitung harga otomatis. Admin menghitung setelah spesifikasi diterima.</p>\n'
        '    </div>\n'
        '    <div class="calc">\n'
        '      <form id="spec-form" novalidate class="reveal" aria-describedby="calc-note">\n'
        '        <div class="field">\n'
        '          <label for="jenis">Jenis kemasan</label>\n'
        '          <select id="jenis" class="select">%s</select>\n'
        '        </div>\n'
        '        <fieldset class="fieldset">\n'
        '          <legend>Ukuran (cm)</legend>\n'
        '          <div class="dims">\n'
        '            <div class="field"><label for="dim-p">Panjang</label><input id="dim-p" class="input" type="text" inputmode="decimal" placeholder="mis. 12" aria-describedby="dim-p-err"><span class="err" id="dim-p-err"></span></div>\n'
        '            <div class="field"><label for="dim-l">Lebar</label><input id="dim-l" class="input" type="text" inputmode="decimal" placeholder="mis. 8" aria-describedby="dim-l-err"><span class="err" id="dim-l-err"></span></div>\n'
        '            <div class="field"><label for="dim-t">Tinggi</label><input id="dim-t" class="input" type="text" inputmode="decimal" placeholder="mis. 4" aria-describedby="dim-t-err"><span class="err" id="dim-t-err"></span></div>\n'
        '          </div>\n'
        '          <p class="hint">Isi dalam cm, antara 1 dan 100.</p>\n'
        '        </fieldset>\n'
        '        <div class="field">\n'
        '          <label for="qty">Jumlah (pcs)</label>\n'
        '          <input id="qty" class="input" type="text" inputmode="numeric" placeholder="opsional" aria-describedby="qty-err">\n'
        '          <span class="err" id="qty-err"></span>\n'
        '        </div>\n'
        '        <fieldset class="fieldset">\n'
        '          <legend>Material</legend>\n'
        '          <div class="opt-group">\n'
        '            <label class="opt"><input type="radio" name="material" value="Carton Board"><span>Carton Board</span></label>\n'
        '            <label class="opt"><input type="radio" name="material" value="Fancy Paper"><span>Fancy Paper</span></label>\n'
        '          </div>\n'
        '        </fieldset>\n'
        '        <fieldset class="fieldset">\n'
        '          <legend>Inner</legend>\n'
        '          <div class="opt-group">\n'
        '            <label class="opt"><input type="radio" name="inner" value="none"><span>Tanpa inner</span></label>\n'
        '            <label class="opt"><input type="radio" name="inner" value="foam"><span>Spon busa</span></label>\n'
        '            <label class="opt"><input type="radio" name="inner" value="paper"><span>Inner kertas</span></label>\n'
        '          </div>\n'
        '        </fieldset>\n'
        '        <fieldset class="fieldset">\n'
        '          <legend>Finishing</legend>\n'
        '          <div class="opt-group">\n'
        '            <label class="opt"><input type="checkbox" name="finish" value="hotprint"><span>Hotprint foil</span></label>\n'
        '            <label class="opt"><input type="checkbox" name="finish" value="emboss"><span>Emboss</span></label>\n'
        '            <label class="opt"><input type="checkbox" name="finish" value="doff"><span>Laminasi doff</span></label>\n'
        '          </div>\n'
        '        </fieldset>\n'
        '        <div class="field">\n'
        '          <label for="foil-color">Warna foil (jika hotprint dipilih)</label>\n'
        '          <select id="foil-color" class="select"><option>Emas</option><option>Silver</option><option>Merah</option><option>Hijau</option></select>\n'
        '        </div>\n'
        '        <div class="field">\n'
        '          <label for="catatan">Catatan</label>\n'
        '          <textarea id="catatan" class="textarea" maxlength="400" placeholder="Bentuk khusus, kebutuhan logo, atau hal lain"></textarea>\n'
        '        </div>\n'
        '        <p id="form-errors" class="err" role="alert" hidden></p>\n'
        '        <div class="btn-row">\n'
        '          <button class="btn" type="submit">%s Kirim spesifikasi ke WhatsApp</button>\n'
        '          <button class="btn btn--ghost" type="reset" id="reset-spec">Atur ulang</button>\n'
        '        </div>\n'
        '      </form>\n'
        '      <aside class="summary-box reveal" aria-labelledby="sum-h">\n'
        '        <h3 id="sum-h">Ringkasan spesifikasi</h3>\n'
        '        <div id="spec-preview" aria-hidden="false"><p class="note" style="padding:40px 0;text-align:center">Sketsa proporsi muncul setelah ukuran diisi.</p></div>\n'
        '        <div id="spec-summary" aria-live="polite"></div>\n'
        '        <p class="note" id="calc-note"><strong>Harga tidak ditampilkan di website.</strong> Admin menghitung harga dan minimum order setelah spesifikasi diterima. Sketsa hanya menggambarkan proporsi ukuran.</p>\n'
        '      </aside>\n'
        '    </div>\n'
        '  </div>\n'
        '</section>\n'
    ) % (opt_jenis, icon("whatsapp"))


def build_produk():
    hero = page_hero(
        "Produk Packaging Custom",
        "Hardbox, softbox, innerbox, dan paper bag custom untuk berbagai produk. Corrugated dan flipbox tersedia sebagai layanan. Setiap kategori menampilkan contoh pekerjaan kami.",
        img("assets/img/hero/page-produk.webp", "Susunan hardbox parfum Signature dari Prawara Box", 1200, 1100, loading="eager"),
        "Produk")
    jump = (
        '<nav class="wrap" aria-label="Pintasan kategori" style="padding-bottom:8px">'
        '<ul class="chips">'
        + "".join('<li><a class="chip" href="#%s">%s</a></li>' % (c["id"], c["name"]) for c in CAT_BLOCKS)
        + "".join('<li><a class="chip" href="#%s">%s</a></li>' % (s[0], s[1]) for s in SERVICES)
        + '<li><a class="chip chip--red" href="#kalkulator">Kalkulator spesifikasi</a></li>'
        + '</ul></nav>\n'
    )
    blocks = "".join(cat_block(c) for c in CAT_BLOCKS) + "".join(service_block(*s) for s in SERVICES)
    body = (hero + jump
            + '<section class="section" style="padding-top:0"><div class="wrap">' + blocks + '</div></section>\n'
            + calculator()
            + cta_band("Butuh kemasan di luar kategori ini?",
                       "Sampaikan kebutuhan Anda. Admin kami membantu menentukan jenis, bentuk, dan finishing yang sesuai.",
                       "umum", "Konsultasi via WhatsApp"))
    return page("produk",
                "Produk Packaging Custom | Hardbox, Softbox, Innerbox, Paper Bag | Prawara Box",
                "Katalog packaging custom Prawara Box: hardbox, softbox, innerbox, dan paper bag dengan contoh asli, serta kalkulator spesifikasi untuk konsultasi.",
                body)


# ============================================================== PORTOFOLIO
GALLERY = [
    ("video", "assets/video/hardbox-parfum-ar.mp4", "assets/img/poster-hardbox-parfum-ar.webp",
     "Hardbox parfum AR", "Fancy paper, hotprint emas, spon busa", "hardbox parfum", "Video hardbox magnet parfum AR", "4 / 5"),
    ("img", "assets/img/signature-1.webp", None,
     "Signature Mystery Girl / Your Man", "Hardbox parfum portofolio", "hardbox parfum", "Hardbox parfum Signature Mystery Girl dan Your Man", None),
    ("img", "assets/img/hotprint-j83.webp", None,
     "Hardbox hot print J83", "Foil emas", "hardbox", "Hardbox hot print J83 dengan foil emas", None),
    ("video", "assets/video/skincare-klt.mp4", "assets/img/poster-skincare-klt.webp",
     "Packaging skincare KLT", "Variasi bentuk dan kuncian", "skincare", "Video box skincare KLT", None),
    ("img", "assets/img/softbox-linen.webp", None,
     "Room &amp; Linen Spray", "Softbox, inner dibentuk botol", "softbox", "Softbox Room and Linen Spray", None),
    ("video", "assets/video/paperbag-leveine.mp4", "assets/img/poster-paperbag-leveine.webp",
     "Paper Bag pink", "Dengan tali pita", "paperbag", "Paper bag pink dengan tali pita", None),
    ("img", "assets/img/makanan-jelly.webp", None,
     "Packaging jelly", "Makanan kesehatan", "makanan", "Packaging jelly kesehatan", None),
    ("img", "assets/img/box-deenay.webp", None,
     "Box Deenay", "Contoh rebranding packaging", "hardbox", "Box deenay hasil rebranding packaging", None),
]


def build_portofolio():
    hero = page_hero(
        "Portofolio",
        "Contoh hasil cetak Prawara Box. Pilih filter untuk melihat kategori tertentu, lalu klik foto atau video untuk melihat lebih besar.",
        img("assets/img/hero/page-portofolio.webp", "Hardbox hot print foil emas J83 dari Prawara Box", 1200, 1100, loading="eager"),
        "Portofolio")
    filt = [("all", "Semua"), ("hardbox", "Hardbox"), ("parfum", "Parfum"), ("softbox", "Softbox"),
            ("skincare", "Skincare"), ("paperbag", "Paper Bag"), ("makanan", "Makanan")]
    filters = ('<div class="wrap"><div class="filters" role="group" aria-label="Filter portofolio">'
               + "".join('<button class="filter" type="button" data-filter="%s" aria-pressed="%s">%s</button>'
                         % (k, "true" if k == "all" else "false", l) for k, l in filt)
               + '</div><p class="small" id="filter-status" aria-live="polite">%d contoh ditampilkan</p></div>' % len(GALLERY))
    items = []
    for kind, src, poster, title, sub, cats, alt, _ in GALLERY:
        if kind == "video":
            media = ('<video muted loop playsinline preload="none" poster="%s" aria-label="%s">'
                     '<source src="%s" type="video/mp4"></video>') % (poster, escape(alt, quote=True), src)
        else:
            media = img(src, alt, 720, 900)
        items.append(
            '<button class="g-item reveal" type="button" data-cats="%s"><span class="sr-only">Perbesar</span>%s'
            '<span class="g-item__cap"><span class="g-item__t">%s</span><small>%s</small></span></button>'
            % (cats, media, title, sub))
    gallery = '<div class="wrap"><div class="gallery">' + "".join(items) + '</div></div>'
    lightbox = (
        '<dialog class="lightbox" id="lightbox" aria-labelledby="lb-title">\n'
        '  <div class="lb">\n'
        '    <div class="lb__media" id="lb-media"></div>\n'
        '    <div class="lb__info">\n'
        '      <h3 id="lb-title"></h3>\n'
        '      <p id="lb-desc"></p>\n'
        '      <p class="lb__meta" id="lb-meta"></p>\n'
        '      <div class="lb__nav">\n'
        '        <button class="lb__btn" type="button" id="lb-prev">Sebelumnya</button>\n'
        '        <button class="lb__btn" type="button" id="lb-next">Berikutnya</button>\n'
        '      </div>\n'
        '    </div>\n'
        '  </div>\n'
        '  <form method="dialog"><button class="lb__close" type="submit" aria-label="Tutup">&times;</button></form>\n'
        '</dialog>\n'
    )
    body = (hero
            + '<section class="section" style="padding-top:0"><div class="wrap">' + filters + '</div>'
            + gallery + '</section>\n'
            + lightbox
            + cta_band("Kemasan serupa untuk produk Anda?",
                       "Kirim foto produk dan ukurannya. Admin kami membantu menyusun spesifikasi awal.",
                       "portofolio", "Konsultasi via WhatsApp"))
    return page("portofolio",
                "Portofolio Packaging Custom | Prawara Box Sidoarjo",
                "Portofolio hardbox parfum, softbox, innerbox, dan paper bag custom dari Prawara Box, dengan filter kategori dan pratinjau foto atau video.",
                body)


# ============================================================== PROSES
def build_proses():
    hero = page_hero(
        "Proses Produksi",
        "Dari konsultasi kebutuhan sampai produksi dan finishing. Setiap tahap dijelaskan agar Anda tahu apa yang terjadi pada kemasan Anda.",
        img("assets/img/poster-produksi-gudang.webp", "Proses cetak custom product packaging di Prawara Box", 720, 1280, loading="eager"),
        "Proses Produksi")
    steps = [
        ("Konsultasi kebutuhan", "Sampaikan jenis produk, ukuran, jumlah, dan finishing yang diinginkan melalui WhatsApp admin."),
        ("Desain packaging", "Konsultasi desain tersedia untuk membantu menyiapkan konsep kemasan Anda."),
        ("Proof dummy", "Proof dummy disiapkan sebelum produksi agar bentuk dan detail kemasan dapat Anda periksa."),
        ("Produksi dan finishing", "Box dicetak dan diproses sesuai material serta finishing yang dipilih, lalu siap dikirim."),
    ]
    steps_html = "".join('<li class="reveal"><h3>%s</h3><p>%s</p></li>' % (t, d) for t, d in steps)
    alur = (
        '<section class="section section--dark" aria-labelledby="alur-h">\n'
        '  <div class="wrap split">\n'
        '    <div class="media-frame reveal" style="aspect-ratio:3/4;background:#2a0b19">%s</div>\n'
        '    <div class="info reveal">\n'
        '      <p class="eyebrow">Alur kerja</p>\n'
        '      <h2 id="alur-h">Empat tahap dari konsultasi sampai produksi</h2>\n'
        '      <ol class="steps">%s</ol>\n'
        '      <div class="tags"><span>Hotprint foil</span><span>Emboss</span><span>Laminasi doff</span></div>\n'
        '    </div>\n'
        '  </div>\n'
        '</section>\n'
    ) % (vid("assets/video/produksi-gudang.mp4", "assets/img/poster-produksi-gudang.webp",
             "Proses produksi Prawara Box: mesin cetak dan pengiriman", sound=True), steps_html)
    body = hero + alur + cta_band(
        "Mulai dari konsultasi",
        "Ceritakan kebutuhan kemasan Anda. Konsultasi desain dan proof dummy membantu memastikan hasil sesuai rencana.",
        "proses", "Konsultasi via WhatsApp")
    return page("proses",
                "Proses Produksi Packaging | Konsultasi, Desain, Proof Dummy | Prawara Box",
                "Alur kerja Prawara Box dari konsultasi kebutuhan, desain packaging, proof dummy, hingga produksi dan finishing.",
                body)


# ============================================================== KONTAK
def build_kontak():
    hero = page_hero(
        "Kontak",
        "Hubungi admin Prawara Box untuk konsultasi, pemesanan, dan informasi harga. Harga dan minimum order dikonfirmasi sesuai spesifikasi.",
        img("assets/img/hero/page-kontak.webp", "Hardbox parfum Signature Mystery Girl dari Prawara Box", 1200, 1100, loading="eager"),
        "Kontak")
    contact = (
        '<section class="section" aria-labelledby="info-h">\n'
        '  <div class="wrap">\n'
        '    <h2 id="info-h" class="sr-only">Informasi kontak</h2>\n'
        '    <div class="contact-grid">\n'
        '      <div class="contact-item reveal"><h3>WhatsApp admin</h3>'
        '<a class="val" href="%s" target="_blank" rel="noopener">0877-8985-2340</a>'
        '<span class="small">Untuk konsultasi dan pemesanan</span></div>\n'
        '      <div class="contact-item reveal"><h3>Telepon</h3>'
        '<a class="val" href="tel:+6285791854916">0857-9185-4916</a>'
        '<span class="small">Nomor sesuai Google Maps</span></div>\n'
        '      <div class="contact-item reveal"><h3>Alamat</h3>'
        '<p class="val">Grand East Residence Blok A1 No. 24, Masangan Wetan, Kec. Sukodono, Kabupaten Sidoarjo, Jawa Timur 61258</p>'
        '<a class="icon-row" href="https://share.google/yqPW4oKQ6PnHvt2pF" target="_blank" rel="noopener">%s<span>Buka di Google Maps</span></a></div>\n'
        '      <div class="contact-item reveal"><h3>Jam operasional</h3>'
        '<p class="val">Senin 08.00&ndash;17.00</p>'
        '<span class="small">Sesuai informasi Google Maps. Untuk hari lain, hubungi WhatsApp admin.</span></div>\n'
        '    </div>\n'
        '    <div class="social" style="margin-top:22px" aria-label="Media sosial">\n'
        '      <a href="https://www.instagram.com/prawara.box/" target="_blank" rel="noopener">%s Instagram @prawara.box</a>\n'
        '      <a href="https://www.threads.com/@prawara.box" target="_blank" rel="noopener">%s Threads @prawara.box</a>\n'
        '    </div>\n'
        '  </div>\n'
        '</section>\n'
    ) % (wa("kontak"), icon("googlemaps"), icon("instagram"), icon("threads"))

    faq_html = "".join(
        '<details><summary>%s</summary><div><p>%s</p></div></details>' % (q, escape(a))
        for q, a in FAQ)
    faq = (
        '<section class="section section--paper" aria-labelledby="faq-h">\n'
        '  <div class="wrap split">\n'
        '    <div class="info">\n'
        '      <p class="eyebrow">Pertanyaan umum</p>\n'
        '      <h2 id="faq-h">Yang sering ditanyakan</h2>\n'
        '      <p>Belum menemukan jawaban? Tanyakan langsung ke admin melalui WhatsApp.</p>\n'
        '    </div>\n'
        '    <div class="faq">%s</div>\n'
        '  </div>\n'
        '</section>\n'
    ) % faq_html

    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ],
    }
    body = hero + contact + faq + cta_band(
        "Konsultasi gratis via WhatsApp",
        "Hubungi admin untuk konsultasi desain dan informasi pemesanan.",
        "kontak", "Konsultasi Gratis via WhatsApp")
    return page("kontak",
                "Kontak dan Konsultasi | Prawara Box Sidoarjo",
                "Hubungi Prawara Box di Sidoarjo untuk konsultasi custom packaging. WhatsApp admin, telepon, alamat, dan jam operasional.",
                body, ld_extra=faq_ld)


# ==================================================================== main
def write(name, html):
    path = os.path.join(ROOT, name)
    with open(path, "w", encoding="utf8") as f:
        f.write(html)
    print("ditulis", name, len(html) // 1024, "KB")


if __name__ == "__main__":
    write("index.html", build_beranda())
    write("tentang-kami.html", build_tentang())
    write("produk.html", build_produk())
    write("portofolio.html", build_portofolio())
    write("proses-produksi.html", build_proses())
    write("kontak.html", build_kontak())
