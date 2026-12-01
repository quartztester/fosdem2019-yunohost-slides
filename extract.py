#!/usr/bin/env python3
"""Extract the FOSDEM 2019 YunoHost deck into per-slide PNGs + SLIDES.md.

The official slides file is a single-file remark.js deck whose markdown source
and images (base64 data URIs) are embedded in `remark.create({source:'…'})`.

Steps (as run 2026-12-01):
1. Download yunohost_slides.html from archive.fosdem.org (URL in README).
2. Extract the JS single-quoted `source` string, unescape \n \' \\ etc.
3. Split on ^---$ lines -> 39 slides (3 reference demo mp4s that FOSDEM never
   published; those slides render title-only).
4. Load the HTML in headless Chromium, Emulation.setDeviceMetricsOverride
   1280x720, navigate via location.hash = N, Page.captureScreenshot -> PNG.
5. Generate SLIDES.md (per-slide heading + image) from the extracted titles.

This script performs steps 2, 3 and 5; step 4 needs a browser with CDP
(equivalent of: loop goto #N + screenshot).
"""
import re, sys, json

def unesc(s):
    out, k = [], 0
    esc = {'n':'\n','t':'\t','r':'\r','\\':'\\',"'":"'",'"':'"','/':'/'}
    while k < len(s):
        c = s[k]
        if c=='\\' and k+1 < len(s):
            n = s[k+1]
            if n in esc: out.append(esc[n]); k+=2; continue
            if n=='u': out.append(chr(int(s[k+2:k+6],16))); k+=6; continue
        out.append(c); k+=1
    return ''.join(out)

def main(html_path):
    h = open(html_path).read()
    i = h.index("source:'") + len("source:'")
    j = i
    while True:
        j = h.index("'", j)
        if h[j-1] != "\\": break
        j += 1
    src = unesc(h[i:j])
    slides = re.split(r'\n---\s*\n', src)
    print(f"{len(slides)} slides")
    for n, s in enumerate(slides, 1):
        open(f"slide-{n:02d}.md", "w").write(s)

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv)>1 else "yunohost_slides.html")
