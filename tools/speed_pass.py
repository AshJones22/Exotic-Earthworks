"""Speed pass: run AFTER tools/gen_pages_v3.py. Safe to run twice.
- Google Fonts stylesheet no longer blocks first paint (text shows in a fallback font, then swaps)
- Below-the-fold images load lazily (the logo and the first N images per page stay eager)
"""
import re, sys
ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
EAGER = {"public/index.html": 1, "public/services/index.html": 3, "public/contact/index.html": 0, "public/excavator-hire/index.html": 0}
FONT = re.compile(r'<link href="(https://fonts\.googleapis\.com/css2[^"]+)" rel="stylesheet">')
IMG = re.compile(r'<img\b[^>]*>')

for rel, keep in EAGER.items():
    p = f"{ROOT}/{rel}"
    s = open(p, encoding="utf-8").read()
    s = FONT.sub(lambda m: f'<link rel="preload" as="style" href="{m[1]}" onload="this.onload=null;this.rel=\'stylesheet\'">'
                           f'<noscript><link rel="stylesheet" href="{m[1]}"></noscript>', s)
    seen = [0]
    def lazy(m):
        t = m[0]
        if "logo-img" in t or "fetchpriority" in t or "loading=" in t:
            return t
        seen[0] += 1
        if seen[0] <= keep:
            return t
        return t[:-1] + ' loading="lazy" decoding="async">'
    s = IMG.sub(lazy, s)
    open(p, "w", encoding="utf-8").write(s)
    print(rel, "lazy-loaded:", max(0, seen[0] - keep))
