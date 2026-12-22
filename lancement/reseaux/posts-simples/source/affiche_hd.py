#!/usr/bin/env python3
"""Affiche Arche (Biscuit) tenue en main, cadrée du cou à la taille, sans visage, fond transparent.
   python3 affiche_hd.py DOSSIER_PHOTOS  -> hd/affiche-arche-biscuit.png"""
import os, sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, "..", "..", "outils"))
import pieces as P
v3, d, ia = P.v3, P.d, P.ia
photos = sys.argv[1]
svg, *_ = d.affiche40_svg(d.AFF_MODELES[0][1], "Biscuit", "final", ia.b64(ia.chien_svg()))
a40 = d.render_png(svg, d.A4W, d.A4H, 1600).convert("RGB")
im = v3.poser(v3.charger(photos, v3.AFF40["photo"]), tuple(v * 2 for v in v3.AFF40["box"]), a40, papier=True)
C = (30 * 2, 345 * 2, 670 * 2, 1000 * 2)
im = im.crop(C).convert("RGB")
a = np.asarray(im).astype(int)
x0, y0, x1, y1 = (2 * v3.AFF40["box"][0] - C[0], 2 * v3.AFF40["box"][1] - C[1], 2 * v3.AFF40["box"][2] - C[0], 2 * v3.AFF40["box"][3] - C[1])
# personne et mains : tout ce qui n'est ni blanc ni lueur claire du fond ; plus grand ensemble, trous bouchés
sat = a.max(axis=2) - a.min(axis=2)
m = (a.min(axis=2) < 226) & ~((a.min(axis=2) > 205) & (sat < 25))
m[y0:y1, x0:x1] = True
m = ndimage.binary_opening(m, iterations=2)
lab, n = ndimage.label(m)
m = lab == 1 + np.argmax(ndimage.sum(m, lab, range(1, n + 1)))
m = ndimage.binary_fill_holes(m)
al = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.1))
im = im.convert("RGBA"); im.putalpha(al); im = im.crop(al.getbbox())
im.save(os.path.join(ICI, "hd", "affiche-arche-biscuit.png")); print(im.size)
