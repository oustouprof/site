#!/usr/bin/env python3
"""Calques des vidéos v5 et v6 : modèles d'affiche vides (sans photo ni prénom) et doigts détourés.
Usage : python3 -B v5-v6-calques.py   -> v5-v6-calques/*.png"""
import os, re, sys
import numpy as np
from PIL import Image, ImageFilter
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, "..", "..", "..", "designs", "outils"))
import petite_truffe_designs as d
S = os.path.join(ICI, "v5-v6-calques")
os.makedirs(S, exist_ok=True)
for nom, fn in (("arche", d.aff_arche), ("medaillon", d.aff_medaillon), ("geometrique", d.aff_geometrique)):
    svg, *_ = fn(" ", "template")
    vide = r'\1<rect width="2480" height="3543" fill="#F6DDE5"/></g>'
    svg, n = re.subn(r'(<g id="zone-photo"[^>]*>).*?</text></g>', vide, svg, flags=re.S)
    assert n == 1
    d.render_png(svg, d.AW, d.AH, 1100).convert("RGB").save(f"{S}/vide-{nom}.png")
# doigts : au-dessus de l'affiche tenue
im = Image.open(os.path.join(ICI, "..", "..", "pieces", "affiche-medaillon.png")).convert("RGBA")
a = np.asarray(im).astype(int); r, g, b, al = (a[..., i] for i in range(4))
papier = (abs(r - 27) < 14) & (abs(g - 42) < 14) & (abs(b - 74) < 14) & (al > 200)
ys, xs = np.where(papier)
x0, x1 = np.percentile(xs, [.05, 99.95]).astype(int); y0, y1 = np.percentile(ys, [.05, 99.95]).astype(int)
print("papier", im.size, x0, y0, x1, y1, (x1 - x0) / (y1 - y0), 2480 / 3543)
yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
peau = (r > b + 12) & (r > 95) & ((xx < x0 + 75) | (xx > x1 - 75)) & (yy > 200) & (yy < 700)
m = Image.fromarray((peau * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.GaussianBlur(.7))
o = im.copy(); o.putalpha(Image.fromarray(np.minimum(np.asarray(m), al).astype(np.uint8))); o.save(f"{S}/doigts.png")
