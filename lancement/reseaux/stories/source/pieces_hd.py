#!/usr/bin/env python3
"""Stories : trois mugs « Maman de Moka » en haute définition et animaux dessinés sans fond.
   Reprend la méthode de ../../posts-simples/source/pieces_hd.py (photo Printful agrandie, design posé net).
   python3 pieces_hd.py DOSSIER_PHOTOS   -> écrit hd/*.png"""
import os, sys
from scipy import ndimage
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, "..", "..", "posts-simples", "source"))
import pieces_hd as H
mp, d, ia, K = H.mp, H.d, H.ia, H.K
photos = sys.argv[1]
lum = mp.lum
mp.lum = lambda im: ndimage.gaussian_filter(lum(im), 9 if im.width == 700 * K else 0)
for i, s in enumerate(["classique", "badge", "etoiles"]):
    fn, pm, pp, cu = mp.MUG_FN[i]
    svg, *_ = fn("Moka", "apercu", prefix=pm)
    im = H.mug_hd(photos, d.render_png(svg, d.MW, d.MH), cu)
    im.save(os.path.join(ICI, "hd", f"mug-maman-{s}-moka.png")); print(s, im.size)
