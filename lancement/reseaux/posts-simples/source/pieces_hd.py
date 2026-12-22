#!/usr/bin/env python3
"""Posts simples : mugs et toile en haute définition (photo Printful agrandie, design posé net).
   python3 pieces_hd.py DOSSIER_PHOTOS   -> écrit hd/*.png (photos : voir outils/pieces.py --photos)"""
import os, sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
from scipy.interpolate import PchipInterpolator
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, "..", "..", "outils"))
import pieces as P
mp, d, ia = P.mp, P.d, P.ia
K = 3


def masque(photos):
    """Masque du mug blanc vierge, x K : corps tracé sur la photo (courbes lisses), anse relevée sur l'image."""
    v = Image.open(os.path.join(photos, mp.MUGS["blanc"]["photo"])).convert("RGB")
    w, h = v.size
    v = np.asarray(v.resize((w * K, h * K), Image.BICUBIC)).min(axis=2).astype(float)
    v = ndimage.gaussian_filter(v, 1.5)
    yy, xx = np.mgrid[0:h * K, 0:w * K] / K
    def courbe(pts, x):                               # lissage monotone entre les points relevés (x, y)
        px, py = zip(*pts); return PchipInterpolator(px, py, extrapolate=True)(np.clip(x, px[0], px[-1]))
    x = np.arange(w * K) / K
    haut = courbe(HAUT, x); bas = courbe(BAS, x); anse_bas = courbe(ANSE_BAS, x)
    droite = courbe([(280, 601.6), (700, 598.6), (730, 598.2)], np.arange(h * K) / K)[:, None]
    corps = (xx >= 213.6) & (xx <= droite) & (yy >= haut) & (yy <= bas)
    lab, n = ndimage.label(v >= 250)
    t = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
    dehors = np.isin(lab, 1 + np.flatnonzero(t > 2500 * K * K))
    anse = ndimage.binary_fill_holes(~dehors & (xx < 216) & (yy > 300) & (yy <= anse_bas) & (xx > 30)) & ~dehors
    m = ndimage.binary_opening(anse, iterations=5) | corps
    m = ndimage.gaussian_filter((m * 255).astype(float), 3.2)
    return Image.fromarray(np.clip((m - 128) * 2.4 + 112, 0, 255).astype(np.uint8))


HAUT = [(213, 286), (214.5, 281), (218, 278), (225, 276), (260, 272.5), (310, 270), (360, 268.5), (410, 268), (460, 269), (510, 271), (560, 274), (590, 276.8), (599, 280.5), (602, 287)]
BAS = [(213, 727), (216, 730), (225, 736), (242, 742), (270, 749), (310, 755.5), (360, 758.7), (410, 759.6), (460, 758.6), (510, 755), (550, 748), (580, 738), (597, 729), (602, 724)]
ANSE_BAS = [(30, 1000), (48, 1000), (57, 614), (72.5, 636), (92, 660.5), (117.5, 681), (142.5, 691.5), (167.5, 695), (190, 694), (205, 692.5), (210, 694), (213.6, 700), (216, 706)]


def mug_hd(photos, design, cu, miroir=False):
    g0 = dict(mp.MUGS["blanc"]); charge = mp.load
    def load(ph, nom):
        im = charge(ph, nom); im = im.resize((im.width * K, im.height * K), Image.LANCZOS)
        return im.transpose(Image.FLIP_LEFT_RIGHT) if miroir else im
    g = {k: v * K if isinstance(v, int) else v for k, v in g0.items()}
    if miroir:
        g["x0"], g["x1"] = 700 * K - g["x1"], 700 * K - g["x0"]
    mp.load, mp.MUGS["blanc"] = load, g
    try:
        im = mp.mug(photos, "blanc", design, cu).convert("RGBA")
    finally:
        mp.load, mp.MUGS["blanc"] = charge, g0
    al = masque(photos)
    if miroir:
        al = al.transpose(Image.FLIP_LEFT_RIGHT)
    im.putalpha(al)
    return im.crop(al.getbbox())


def main(photos):
    os.makedirs(os.path.join(ICI, "hd"), exist_ok=True)
    lum = mp.lum                                      # reflets adoucis : pas de moirage JPEG sur les aplats bleu nuit
    mp.lum = lambda im: ndimage.gaussian_filter(lum(im), 9 if im.width == 700 * K else 0)
    def sauver(im, nom):
        im.save(os.path.join(ICI, "hd", nom + ".png")); print(nom, im.size)
    for t, i, nom, mir in (("maman", 0, "Biscuit", False), ("maman", 0, "Caramel", False), ("papa", 0, "Caramel", True)):
        fn, pm, pp, cu = mp.MUG_FN[i]
        svg, *_ = fn(nom, "apercu", prefix=pm if t == "maman" else pp)
        sauver(mug_hd(photos, d.render_png(svg, d.MW, d.MH), cu, mir), f"mug-{t}-{['classique', 'badge'][i]}-{nom.lower()}")
    svg, *_ = mp.AFF_FN[1]("Caramel", "final", ia.b64(ia.chat_svg()))
    aff = d.render_png(svg, d.AW, d.AH, 2000).convert("RGB")
    sauver(mp.canvas(photos, aff, k=K).crop(tuple(v * K for v in (112, 224, 571, 776))), "toile-medaillon-caramel")


if __name__ == "__main__":
    main(sys.argv[1])
