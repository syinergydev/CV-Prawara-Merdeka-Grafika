# Audit Website Prawara Box (revisi)

Acuan: skill website-quality-audit (keep, improve, remove, add; hierarki; konten yang
bisa dibuktikan; responsif; aksesibilitas; performa) dan brief revisi total.

## Penilaian umum

Versi sebelumnya adalah satu halaman panjang dengan marquee, video melayang di hero,
badge, nomor dekoratif, dan kartu berulang. Itu terasa ramai dan belum meyakinkan
sebagai perusahaan packaging. Revisi ini memecahnya menjadi enam halaman dengan satu
CTA utama per area, satu H1 per halaman, dan foto yang sesuai dengan namanya.

## Temuan per bagian

| Bagian | Keputusan | Prioritas | Alasan |
|---|---|---|---|
| Marquee produk berjalan | REMOVE | Tinggi | Dekoratif, mengganggu membaca, diminta dihapus |
| Video kecil melayang di hero | REMOVE | Tinggi | Visual berlebihan, diminta dihapus |
| Badge di atas foto | REMOVE | Sedang | Dekoratif, menumpuk |
| Nomor 01–04 dekoratif | REMOVE | Sedang | Tidak membantu informasi |
| Parallax dan zoom berlebihan | REMOVE | Sedang | Diminta dihapus, mengganggu |
| Hero | IMPROVE | Tinggi | Diganti carousel 3 foto asli, layar penuh, navigasi floating; foto potret disusun ulang agar produk tidak terpotong |
| Section Tentang setelah hero | IMPROVE | Tinggi | Video produksi asli di kiri, informasi di kanan, 50:50 di semua layar |
| Katalog | IMPROVE | Tinggi | Dipisah per kategori dengan foto yang sesuai; Corrugated dan Flipbox tanpa foto pengganti |
| Portofolio | IMPROVE | Sedang | Tidak ada tombol konsultasi berulang per foto; filter sederhana; lightbox dengan video yang bisa diputar |
| Proses produksi | IMPROVE | Sedang | Video gudang dipangkas agar tidak menampilkan produk klien lain; tanpa ilustrasi kartun |
| Kalkulator | ADD | Sedang | Spesifikasi box untuk admin; tidak menghitung harga |
| Footer dan kontak | IMPROVE | Tinggi | Ikon resmi WhatsApp, Google Maps, Instagram, Threads; nomor sesuai data |
| FAQ | IMPROVE | Rendah | Pindah ke halaman Kontak; jawaban hanya dari data yang tersedia |
| Visi dan misi | ADD (draf) | Sedang | Ditandai sebagai draf untuk review owner |
| Member of, partner, logo klien | TIDAK DITAMPILKAN | Tinggi | Tidak ada bukti dalam aset sumber |

## Hal yang sengaja tidak dikerjakan

- Domain: memakai https://syinergydev.github.io/CV-Prawara-Merdeka-Grafika/ (dari repo owner).
  Canonical, og:url, sitemap, dan robots dibuat dari domain ini.
- Harga dan minimum order tidak ditampilkan dan tidak dihitung di website.
- Kalkulator neon dari ZIP Rejeki Cetak tidak dipakai. Tarif dan nomor WhatsApp di
  dalamnya milik perusahaan lain.
- Tidak ada GSAP. Animasi cukup crossfade dan reveal CSS.

## Hasil pengujian yang sudah dijalankan

- Audit otomatis di enam halaman dan sepuluh lebar (320–1920px): nol overflow
  horizontal, nol error console, nol gambar rusak, satu H1 per halaman, font minimum
  13px pada label kecil.
- Uji interaksi: carousel berganti tiap 5 detik, navigasi dan aria-current, validasi
  kalkulator, pesan WhatsApp, filter dan lightbox, menu HP, reduced motion.

## Risiko yang masih terbuka

- Beberapa foto produk sumbernya 360 px. Di layar lebar tampak sedikit lembut.
- Alamat memakai teks dari brief ("Blok A1 No. 24"), sedangkan Google Maps mencantumkan
  "Grand East Residence-A1 24". Perlu konfirmasi.
- Beberapa video dan foto portofolio memperlihatkan merek klien. Perlu izin tampil.
