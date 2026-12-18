#!/usr/bin/env python3
"""Builds ar/index.html (https://mohamadd.me/ar/) from index.html.

Edit index.html only, then run:   python3 tools/build-ar.py
Check it is up to date with:      python3 tools/build-ar.py --check
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TITLE = "محمد الدرساني — مطوّر واجهات أمامية في جدة"
ABOUT = "محمد الدرساني، مطوّر واجهات أمامية في جدة. أبني منتجات ثنائية اللغة بالعربية والإنجليزية باستخدام React وTypeScript، من الفكرة حتى الإطلاق."

# (text in index.html, text in ar/index.html): each must appear exactly once.
SWAPS = [
    ('<html lang="en" dir="ltr"', '<html lang="ar" dir="rtl"'),
    ("<title>Mohamad Dersani — Frontend Developer</title>", f"<title>{TITLE}</title>"),
    ('<link rel="canonical" href="https://mohamadd.me/">', '<link rel="canonical" href="https://mohamadd.me/ar/">'),
    ('<meta property="og:locale" content="en_US">', '<meta property="og:locale" content="ar_SA">'),
    ('<meta property="og:locale:alternate" content="ar_SA">', '<meta property="og:locale:alternate" content="en_US">'),
    ('<meta property="og:url" content="https://mohamadd.me/">', '<meta property="og:url" content="https://mohamadd.me/ar/">'),
    ('"url": "https://mohamadd.me/",\n  "inLanguage": "en"', '"url": "https://mohamadd.me/ar/",\n  "inLanguage": "ar"'),
    ('"name": "Mohamad Dersani",\n    "alternateName": "محمد الدرساني",\n    "jobTitle": "Frontend Developer"',
     '"name": "محمد الدرساني",\n    "alternateName": "Mohamad Dersani",\n    "jobTitle": "مطوّر واجهات أمامية"'),
]
# Meta tags whose whole content changes.
META = {
    'name="description"': ABOUT,
    'property="og:title"': TITLE,
    'property="og:description"': ABOUT,
    'property="og:site_name"': "محمد الدرساني",
    'property="og:image"': "https://mohamadd.me/og-image-ar.png",
    'property="og:image:alt"': TITLE,
    'name="twitter:image"': "https://mohamadd.me/og-image-ar.png",
    'name="twitter:title"': TITLE,
    'name="twitter:description"': ABOUT,
}


def build() -> str:
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    for old, new in SWAPS:
        if html.count(old) != 1:
            sys.exit(f"Expected exactly one match in index.html for: {old}")
        html = html.replace(old, new)
    for key, value in META.items():
        start = f'<meta {key} content="'
        if html.count(start) != 1:
            sys.exit(f"Expected exactly one tag in index.html: {start}")
        a = html.index(start) + len(start)
        html = html[:a] + value + html[html.index('"', a):]
    return html.replace("<head>\n", "<head>\n<!-- Generated from /index.html by tools/build-ar.py. Do not edit here. -->\n", 1)


out = ROOT / "ar" / "index.html"
page = build()
if "--check" in sys.argv:
    if not out.exists() or out.read_text(encoding="utf-8") != page:
        sys.exit("ar/index.html is out of date: run python3 tools/build-ar.py")
    print("ar/index.html is up to date")
else:
    out.parent.mkdir(exist_ok=True)
    out.write_text(page, encoding="utf-8")
    print("Wrote ar/index.html")
