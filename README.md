# Prawara Box — website statis

Website company profile dan katalog packaging custom untuk CV Prawara Merdeka Grafika.
HTML, CSS, dan JavaScript tanpa framework atau dependency npm. Path relatif, siap GitHub Pages.

## Preview lokal

    cd Prawara-Box
    python3 -m http.server 8000

Buka http://localhost:8000. Halaman utama: `index.html`.

## Halaman

- `index.html` — Beranda (hero carousel, tentang 50:50, kategori, CTA)
- `tentang-kami.html` — profil, fokus, keunggulan, material, target industri, visi misi (draf)
- `produk.html` — hardbox, softbox, innerbox, paper bag, corrugated, flipbox, kalkulator spesifikasi
- `portofolio.html` — galeri dengan filter dan lightbox
- `proses-produksi.html` — alur konsultasi sampai produksi
- `kontak.html` — kontak, alamat, media sosial, FAQ

## Membangun ulang halaman

Halaman dihasilkan dari `tools/build_pages.py` (sumber konten dan SEO). Jalankan:

    python3 tools/build_pages.py

## Sebelum publish

1. Domain saat ini: https://syinergydev.github.io/CV-Prawara-Merdeka-Grafika/ (BASE di `tools/build_pages.py`).
   Jika pindah ke domain lain, ubah BASE lalu jalankan ulang `build_pages.py` dan `build_sitemap.py <domain>`.
2. Konfirmasi alamat, visi dan misi, serta izin tampil untuk merek klien di foto portofolio.
3. Push ke GitHub hanya setelah persetujuan owner.

## Struktur

- `assets/css/styles.css` — sistem visual, layout 50:50, responsif, reduced motion
- `assets/js/main.js` — carousel, navigasi, galeri, lightbox, kalkulator
- `assets/img/hero/` — komposisi hero dan halaman internal dari foto asli
- `assets/video/` — video produksi dan produk asli (tanpa audio)
- `assets/fonts/` — Outfit (lokal)
- `tools/` — generator halaman, generator sitemap, dan data ikon resmi
