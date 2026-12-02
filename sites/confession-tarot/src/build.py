#!/usr/bin/env python3
"""Build ../index.html from template.html: inline the Strategist (moon) SVG untouched,
and cut the two OFL fonts down to the glyphs this page uses.

Run with the fonts venv (has fontTools + brotli):
  /Users/sssaikyo/attunely/_design-explorations/website-redesign/foundations/fonts/.venv/bin/python3 -I build.py
"""
import pathlib, re, shutil, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
SITE = HERE.parent
SHARED = SITE.parent.parent / "shared"
FONTSRC = pathlib.Path("/Users/sssaikyo/attunely/_design-explorations/website-redesign/foundations/fonts/src")

tpl = (HERE / "template.html").read_text()
svg = (SHARED / "cast" / "moon.svg").read_text().strip()
svg = re.sub(r'\swidth="[^"]+"\sheight="[^"]+"', "", svg, count=1)  # size comes from CSS; pixels untouched
html = tpl.replace("<!--MOON-->", svg)
(SITE / "index.html").write_text(html)

# every character that can appear on screen (copy lives in the HTML and the JS strings)
text = re.sub(r"<svg.*?</svg>", "", html, flags=re.S)
chars = {c for c in text if ord(c) > 32}
chars |= set("0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz ，。、！？：；「」『』（）⋯—…·")
(SITE / "fonts").mkdir(exist_ok=True)
glyphs = "".join(sorted(chars))
(HERE / "glyphs.txt").write_text(glyphs)

def cut(src, out):
    subprocess.run([sys.executable, "-m", "fontTools.subset", str(src), f"--text-file={HERE / 'glyphs.txt'}",
                    "--flavor=woff2", f"--output-file={SITE / 'fonts' / out}", "--layout-features=*",
                    "--name-IDs=*", "--name-legacy", "--name-languages=*"], check=True)

cut(FONTSRC / "noto-serif-tc" / "NotoSerifTC[wght].ttf", "tarot-serif.woff2")
cut(FONTSRC / "lxgw-wenkai-tc" / "LXGWWenKaiTC-Medium.ttf", "tarot-hand.woff2")
shutil.copy(FONTSRC / "noto-serif-tc" / "OFL.txt", SITE / "fonts" / "OFL-NotoSerifTC.txt")
shutil.copy(FONTSRC / "lxgw-wenkai-tc" / "OFL.txt", SITE / "fonts" / "OFL-LXGWWenKaiTC.txt")
for f in sorted((SITE / "fonts").iterdir()):
    print(f.name, f.stat().st_size)
print("index.html", (SITE / "index.html").stat().st_size, "glyphs", len(glyphs))
