#!/usr/bin/env python3
"""Fabrique les fichiers provisoires « À PERSONNALISER » : un par variante reliée.
Ils ne doivent JAMAIS être imprimés : on les remplace, commande par commande, par le fichier du client."""
import os, sys
from PIL import Image, ImageDraw, ImageFont
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, "..", "designs", "outils"))
from rendu_svg import chemin_police
from correspondance import ARTICLES, BRODERIE

def police(px): return ImageFont.truetype(chemin_police("Inter-SemiBold.otf"), int(px))

def centre(d, texte, y, larg_max, W, px, coul):
    f = police(px)
    while d.textlength(texte, font=f) > larg_max: px *= .95; f = police(px)
    d.text((W / 2, y), texte, font=f, fill=coul, anchor="mm")

for sku, a in ARTICLES.items():
    W, H = a["taille"]; brode = a["variante"] in BRODERIE
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0) if brode else "white"); d = ImageDraw.Draw(im); u = min(W, H)
    c1, c2 = BRODERIE[a["variante"]]["fils"] if brode else ("#C0264B", "#1B2A4A")
    if brode:
        d.fontmode = "1"   # aplats nets, deux couleurs de fil exactement
        centre(d, "À PERSONNALISER", H * .42, W * .92, W, u * .2, c1); centre(d, sku, H * .6, W * .7, W, u * .1, c2)
    else:
        m = u * .05; d.rectangle([m, m, W - m, H - m], outline=c1, width=int(u * .012))
        centre(d, "À PERSONNALISER", H * .36, W * .8, W, u * .17, c1)
        centre(d, "NE PAS IMPRIMER CE FICHIER", H * .5, W * .8, W, u * .075, c2)
        centre(d, f"{a['nom']} · modèle {a['modele']}", H * .62, W * .8, W, u * .06, c2)
        centre(d, sku, H * .72, W * .8, W, u * .05, c2)
    if not brode: im = im.convert("P", palette=Image.ADAPTIVE, colors=32)
    im.save(os.path.join(ICI, "fichiers", sku + ".png"), dpi=(300, 300), optimize=True)
print(len(ARTICLES), "fichiers")
