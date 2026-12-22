#!/usr/bin/env python3
"""Affiche 21 × 30 cm tenue en main (34,90 €), pour les vidéos v2 et v6.
Part de pieces/affiche21-arche.png (la plus propre) :
  v2-pieces/tenue21-vierge.png : feuille blanche, mains gardées (v2-photo-affiche.js redessine le design par-dessus)
  pieces/affiche21-medaillon.png : même photo, design médaillon posé dans la feuille, sans liseré clair
Usage : python3 -B affiche21-pieces.py"""
import os, numpy as np
from PIL import Image, ImageFilter
ICI = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(ICI, "..", "..", "pieces")
X0, Y0, X1, Y1 = 211, 109, 710, 817                      # la feuille dans la photo
im = Image.open(os.path.join(P, "affiche21-arche.png")).convert("RGBA"); a = np.asarray(im).copy()
v = a.copy(); v[Y0+3:Y1-3, 226:692, :3] = 255
Image.fromarray(v).save(os.path.join(ICI, "v2-pieces", "tenue21-vierge.png"))
# bord : les pixels clairs restés juste hors de la feuille prennent la couleur du pull
for x in (210, 709, 710):
    k = (a[:, x, :3].min(1) > 150) & ((np.arange(a.shape[0]) < 300) | (np.arange(a.shape[0]) > 440)); a[k, x, :3] = (22, 22, 23)
# doigts : peau seulement, bord rongé d'un pixel (sinon il garde le blanc de la feuille), et leur ombre
c = a[..., :3].astype(int); yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]
bord = ((xx < 226) | (xx > 691)) & (yy > 280) & (yy < 460)
peau = Image.fromarray(((bord & (c[..., 0] > c[..., 2]+22) & (c[..., 0] > 95))*255).astype(np.uint8)).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.MinFilter(9))
m = np.asarray(peau.filter(ImageFilter.GaussianBlur(.8)))/255
o = np.asarray(peau.filter(ImageFilter.GaussianBlur(5)))/255*.45
d = np.asarray(Image.open(os.path.join(P, "design-affiche-medaillon.png")).convert("RGB").resize((X1-X0, Y1-Y0), Image.LANCZOS)).astype(float)
f = a[Y0:Y1, X0:X1, :3].astype(float); mm, oo = m[Y0:Y1, X0:X1, None], o[Y0:Y1, X0:X1, None]
a[Y0:Y1, X0:X1, :3] = np.round(d*(1-oo)*(1-mm) + f*mm)
Image.fromarray(a).save(os.path.join(P, "affiche21-medaillon.png"))
