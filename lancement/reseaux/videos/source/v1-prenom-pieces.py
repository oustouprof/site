#!/usr/bin/env python3
"""v1-prenom : pièces de la vidéo (mug vierge détouré, encre de chaque lettre déformée comme sur le mug, animaux).
Même formule de courbure que maquettes_printful.mug, vrai design mug_classique.
  python3 v1-prenom-pieces.py DOSSIER_PHOTOS_PRINTFUL"""
import json, math, os, sys
import numpy as np
from PIL import Image, ImageFilter
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, "..", "..", "outils"))
import pieces as pc
import petite_truffe_designs as d
import maquettes_printful as mp
import illustrations_animaux as ia

PHOTOS, OUT = sys.argv[1], os.path.join(ICI, "v1-prenom")
NOMS = ["Moka", "Caramel", "Pixel", "Gribouille"]
S = 3                                    # sur-échantillonnage de l'encre par rapport à la photo 700 x 1000
g = mp.MUGS["blanc"]
CX, R, PH = (g["x0"] + g["x1"]) / 2, (g["x1"] - g["x0"]) / 2, g["y1"] - g["y0"]

pc.MUG_BAS["blanc"] = (745, 693)          # bas réel de l'anse (690 la coupait à plat)
vide = Image.new("RGBA", (d.MW, d.MH), (0, 0, 0, 0))
mug = pc.mug_net(PHOTOS, "blanc", vide, 675)
photo = np.asarray(mp.load(PHOTOS, g["photo"])).astype(int)
m = np.asarray(mug).astype(int); h, w = m.shape[:2]
plein = m[..., 3] == 255
ox, oy = min(((x, y) for x in range(700 - w + 1) for y in range(180, 1000 - h + 1)),
             key=lambda p: np.abs(photo[p[1]:p[1] + h:9, p[0]:p[0] + w:9] - m[::9, ::9, :3])[plein[::9, ::9]].mean())
print("mug", w, h, "origine", ox, oy)
grand = mug.resize((w * 3, h * 3), Image.LANCZOS)      # contour lissé : flou puis seuil adouci, un peu à l'intérieur
al = np.asarray(mug.getchannel("A").resize(grand.size, Image.BICUBIC).filter(ImageFilter.GaussianBlur(7))).astype(float)
grand.putalpha(Image.fromarray(((al - 140) * 6).clip(0, 255).astype(np.uint8)))
grand.save(os.path.join(OUT, "mug.png"))


def encre(svg_corps):
    """Dessin à plat 2700 x 1050 -> encre courbée, dans le repère du mug détouré (x S)."""
    des = np.asarray(d.render_png(d.svg_doc(d.MW, d.MH, "", svg_corps, ""), d.MW, d.MH)).astype(np.float32)
    des[..., :3] *= des[..., 3:] / 255
    K = 2 * S                            # calcul au double puis réduction
    xs = np.clip(((np.arange(w * K) + .5) / K + ox - CX) / R, -.9999, .9999)
    th = np.arcsin(xs)
    u = np.clip(675 + th / (math.pi / 2) * 675, 0, d.MW - 1).astype(int)
    yy = (np.arange(h * K) + .5) / K + oy - g["y0"]
    v = (yy[:, None] - g["curve"] * np.cos(th)[None, :]) * d.MH / PH
    ok = (v >= 0) & (v < d.MH)
    c = des[np.clip(v, 0, d.MH - 1).astype(int), np.broadcast_to(u, v.shape)] * ok[..., None]
    a = c[..., 3:]
    c[..., :3] = np.where(a > 0, c[..., :3] * 255 / np.maximum(a, 1), 0)
    c = c.clip(0, 255).astype(np.uint8)
    return Image.fromarray(c, "RGBA").resize((w * S, h * S), Image.BOX)


def poser(im, nom):
    b = im.getchannel("A").getbbox()
    im.crop(b).save(os.path.join(OUT, nom + ".png"))
    return dict(f=nom + ".png", x=b[0] / S, y=b[1] / S, w=(b[2] - b[0]) / S, h=(b[3] - b[1]) / S)


def xmug(u):
    return CX + R * math.sin((u - 675) / 675 * math.pi / 2) - ox


face, *_ = d.mug_face_classique(675, " ", "Maman de")
papa, *_ = d.mug_face_classique(675, " ", "Papa de")
data = dict(w=w, h=h, maman=poser(encre(face[0]), "maman-de"), papa=poser(encre(papa[0]), "papa-de"),
            pattes=poser(encre("".join(face[2:])), "pattes"), noms=[])
for nom in NOMS:
    (l,), taille, ok = d.fit_name(nom, "Fraunces", "bold", 300, 130, 1020)
    assert ok
    f = d.font("Fraunces", "bold"); k = taille / 1000
    x0 = 675 - f.getlength(nom) * k / 2
    lettres = []
    for i, c in enumerate(nom):
        x = x0 + (f.getlength(nom[:i + 1]) - f.getlength(c)) * k
        p = poser(encre(d.text_el([c], x, 640, "Fraunces", "bold", taille, d.NUIT, anchor="start")), f"{nom.lower()}-{i}")
        p["fin"] = xmug(x0 + f.getlength(nom[:i + 1]) * k + 14)
        lettres.append(p)
    data["noms"].append(dict(nom=nom, debut=xmug(x0 - 14), taille=taille, l=lettres))
    # contrôle : lettres assemblées = design complet
    tout = encre(d.text_el([nom], 675, 640, "Fraunces", "bold", taille, d.NUIT))
    ass = Image.new("RGBA", tout.size)
    for p in lettres:
        t = Image.new("RGBA", tout.size); t.paste(Image.open(os.path.join(OUT, p["f"])), (round(p["x"] * S), round(p["y"] * S)))
        ass = Image.alpha_composite(ass, t)
    print(nom, taille, "écart", np.abs(np.asarray(ass)[..., 3].astype(int) - np.asarray(tout)[..., 3]).mean().round(3))
open(os.path.join(OUT, "donnees.js"), "w").write("window.MUG=" + json.dumps(data) + ";\n")

"""Animaux dessinés, à fond transparent : deux chiens, deux chats, recolorés pour les distinguer."""


def teindre(svg, couleurs):
    for a, b in couleurs.items():
        svg = svg.replace(a, b)
    return svg


moka = teindre(ia.chien_svg(None), {"#D59A5F": "#8F5E40", "#B97C45": "#6A4129", "#F4E6D2": "#EBD8C3", "#9A5F33": "#5F3B27"})
pixel = teindre(ia.chien_svg(None), {"#D59A5F": "#D3D7E0", "#B97C45": "#99A0B0", "#F4E6D2": "#FFFFFF", "#9A5F33": "#7C8496",
                                     ia.NUIT: ia.ROSE, ia.ROSE: ia.BLANC})
noir = teindre(ia.chat_svg(None), {"#E08A47": "#2E3038", "#B9612C": "#484C5A", "#F6E7D3": "#6B6F7E", "#EFA3A0": "#E8A0B4",
                                   "#8DB35A": "#F0CC72"})
# Gribouille : l'épi gribouillé sur la tête
epi = ('<path d="M452 292 C420 210 470 150 508 176 C548 204 478 262 462 222 C446 176 540 112 572 158 C600 200 512 270 506 232 '
       'C500 190 590 150 604 196 C612 230 560 262 548 296" fill="none" stroke="#2E3038" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"/>')
noir = noir.replace("</svg>", epi + "</svg>")
for nom, svg in dict(moka=moka, caramel=ia.chat_svg(None), pixel=pixel, gribouille=noir).items():
    ia.png(svg, 1000).save(os.path.join(OUT, "animal-" + nom + ".png"))
