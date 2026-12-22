#!/usr/bin/env python3
"""Carrousels 01 à 03 : images préparées en code (animaux sans fond, bougé, pixels, produits nets) -> img/
   python3 images_carrousels.py DOSSIER_PHOTOS_PRINTFUL   (photos : voir ../../outils/pieces.py --photos)"""
import os, shutil, sys
import numpy as np
from PIL import Image, ImageFilter
ICI = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(ICI, "..", "..")
sys.path[:0] = [os.path.join(RES, "outils"), os.path.join(RES, "..", "designs", "outils")]
import pieces as P
mp, d, ia = P.mp, P.d, P.ia
IMG = os.path.join(ICI, "img"); os.makedirs(IMG, exist_ok=True)
out = lambda n: os.path.join(IMG, n)

chien, chat = ia.chien_svg(None), ia.chat_svg(None)
robes = {   # mêmes dessins, autres robes : la pellicule du téléphone n'a pas qu'un seul animal
    "chien": (chien, {}), "chat": (chat, {}),
    "chien-brun": (chien, {"#D59A5F": "#6E4A35", "#B97C45": "#54362A", "#9A5F33": "#432A20", "#F4E6D2": "#E9D3B8"}),
    "chien-noir": (chien, {"#D59A5F": "#3B3F4A", "#B97C45": "#C98F57", "#9A5F33": "#262932", "#F4E6D2": "#F3EFEA"}),
    "chat-gris": (chat, {"#E08A47": "#8C94A3", "#B9612C": "#5F6777", "#F6E7D3": "#F1F2F5", "#8DB35A": "#D9A441"}),
    "chat-noir": (chat, {"#E08A47": "#343843", "#B9612C": "#22252E", "#F6E7D3": "#4A4F5C", "#8DB35A": "#D9B24A"}),
}
for nom, (svg, m) in robes.items():
    for a, b in m.items():
        svg = svg.replace(a, b)
    open(out(nom + ".svg"), "w").write(svg)

# Caramel qui bouge : traînée horizontale, avec deux images fantômes
im = ia.png(chat, 1100); g = Image.new("RGBA", (1900, 1100)); g.paste(im, (400, 0))
a = np.asarray(g).astype(float); a[..., :3] *= a[..., 3:] / 255
somme = np.zeros_like(a); poids = 0
for dx in range(-150, 151, 3):
    w = 1 + 7 * np.exp(-((dx + 95) / 16) ** 2) + 9 * np.exp(-((dx - 70) / 13) ** 2)
    somme += w * np.roll(np.roll(a, dx, axis=1), int(dx * .12), axis=0); poids += w
a = somme / poids; al = np.maximum(a[..., 3:], 1e-3); a[..., :3] = a[..., :3] / al * 255
Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3)).save(out("chat-bouge.png"))

# Biscuit net / compressé / en gros pixels, sur fond rose pâle
plein = ia.png(ia.chien_svg("#FCEFF3").replace('opacity="0.18"', 'opacity="0"').replace('opacity="0.15"', 'opacity="0"'), 1600).convert("RGB")
plein.save(out("net.jpg"), quality=94)
for n, c in (("pixels-1", 80), ("pixels-2", 26)):
    plein.resize((c, c), Image.BOX).resize((1600, 1600), Image.NEAREST).save(out(n + ".png"))

# designs d'affiche et produits en haute définition
b = {"Biscuit": ia.b64(ia.chien_svg()), "Caramel": ia.b64(ia.chat_svg())}
for i, nom, s in ((0, "Biscuit", "arche"), (1, "Caramel", "medaillon"), (2, "Biscuit", "geometrique")):
    svg, *_ = mp.AFF_FN[i](nom, "final", b[nom])
    d.render_png(svg, d.AW, d.AH, 1100).convert("RGB").save(out(f"design-{s}.png"))
for n in ("mug-maman-classique-biscuit", "mug-papa-badge-caramel", "toile-medaillon-caramel"):
    if not os.path.exists(out(n + ".png")):       # fabriquées par posts-simples/source/pieces_hd.py
        shutil.copy(os.path.join(RES, "posts-simples", "source", "hd", n + ".png"), out(n + ".png"))
print(sorted(os.listdir(IMG)))
