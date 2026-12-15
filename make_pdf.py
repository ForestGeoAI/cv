#!/usr/bin/env python3
"""Print the CV page to a PDF — the file behind the page's "Download PDF" button.

Usage:  python3 make_pdf.py [cv.html] [cv.pdf]
        with no arguments: dist/cv.html (written by build_cv.py)  ->  ../cv.pdf

Needs:  pip install playwright  &&  python3 -m playwright install chromium
The deploy workflow (.github/workflows/) runs this on every push, so the PDF always matches the page.

The page is printed with its print styles and every folded list opened. The run stops with an
error, rather than writing a PDF in fallback fonts, if the web fonts could not be loaded.
"""
import pathlib
import re
import sys
import urllib.parse

from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
SRC = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE / "dist" / "cv.html"
OUT = pathlib.Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else HERE.parent / "cv.pdf"
TRIES = 3

LOADED_FAMILIES = """async () => {
  await document.fonts.ready;
  const loaded = [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family.replace(/["']/g, ''));
  return [...new Set(loaded)];
}"""


def wanted_families(html_text):
    """Font families the page asks Google Fonts for."""
    fams = []
    for href in re.findall(r'href="(https://fonts\.googleapis\.com/css2?\?[^"]+)"', html_text):
        query = urllib.parse.urlparse(href.replace("&amp;", "&")).query
        fams += [f.split(":")[0] for f in urllib.parse.parse_qs(query).get("family", [])]
    return fams


def main():
    if not SRC.is_file():
        sys.exit(f"make_pdf: {SRC} not found — run build_cv.py first")
    wanted = wanted_families(SRC.read_text(encoding="utf-8"))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        missing = wanted
        for attempt in range(1, TRIES + 1):
            page = browser.new_page()
            page.goto(SRC.as_uri(), wait_until="networkidle")
            page.wait_for_timeout(800)
            loaded = page.evaluate(LOADED_FAMILIES)
            missing = [f for f in wanted if f not in loaded]
            if not missing:
                break
            print(f"make_pdf: attempt {attempt}/{TRIES} — fonts not loaded: {', '.join(missing)}", file=sys.stderr)
            page.close()
            page = None
        if missing:
            browser.close()
            sys.exit("make_pdf: web fonts did not load, so no PDF was written. Re-run the job; "
                     "if it keeps failing, check that fonts.googleapis.com is reachable.")
        page.emulate_media(media="print")
        page.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)")
        page.wait_for_timeout(200)
        page.pdf(path=str(OUT), format="A4", print_background=True, prefer_css_page_size=True)
        browser.close()
    data = OUT.read_bytes()
    pages = len(re.findall(rb"/Type\s*/Page[^s]", data))
    if not data.startswith(b"%PDF") or len(data) < 50_000:
        sys.exit(f"make_pdf: {OUT} looks wrong ({len(data)} bytes)")
    print(f"make_pdf: {OUT.name} written — {pages} pages, {len(data) // 1024} KB, fonts: {', '.join(wanted) or 'none requested'}")


if __name__ == "__main__":
    main()
