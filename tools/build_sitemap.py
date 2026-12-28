#!/usr/bin/env python3
"""Membuat sitemap.xml setelah domain final tersedia.

    python3 tools/build_sitemap.py https://domain-final.example

Tanpa argumen domain, skrip berhenti. Domain tidak dikarang di dalam project.
"""
import os
import sys
from datetime import date

PAGES = ["index.html", "tentang-kami.html", "produk.html", "portofolio.html",
         "proses-produksi.html", "kontak.html"]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

if len(sys.argv) != 2 or not sys.argv[1].startswith("https://"):
    sys.exit("Pakai: python3 tools/build_sitemap.py https://domain-final")

base = sys.argv[1].rstrip("/") + "/"
today = date.today().isoformat()
urls = []
for p in PAGES:
    loc = base + ("" if p == "index.html" else p)
    prio = "1.0" if p == "index.html" else "0.8"
    urls.append("  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n    <priority>%s</priority>\n  </url>" % (loc, today, prio))
xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
       '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
       + "\n".join(urls) + "\n</urlset>\n")
open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf8").write(xml)
open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf8").write(
    "User-agent: *\nAllow: /\n\nSitemap: %ssitemap.xml\n" % base)
print("sitemap.xml dan robots.txt ditulis untuk", base)
