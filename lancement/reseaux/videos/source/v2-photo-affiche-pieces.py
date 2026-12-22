#!/usr/bin/env python3
"""Vidéo v2-photo-affiche : pièces.
1. v2-tuiles.html : les « photos » de la galerie (dessins vectoriels, mêmes animaux que illustrations_animaux.py), puis
   node ../../outils/rendu.cjs images v2-tuiles.html v2-pieces
2. v2-pieces/tenue-vierge.png : l'affiche tenue en main, feuille vidée (le design est redessiné en vectoriel par la page).
   ATTENTION : c'est la 30 × 40 cm (44,90 €). La page utilise maintenant tenue21-vierge.png (21 × 30 cm, 34,90 €), faite par affiche21-pieces.py.
"""
import os, re, sys
import numpy as np
from PIL import Image
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, "..", "..", "..", "designs", "outils"))
import illustrations_animaux as ia

N, R, P, P2, B, G1, N2, E = "#1B2A4A", "#E8A0B4", "#FCEFF3", "#F6DDE5", "#FFFFFF", "#D5DBE8", "#33456E", "#2B2622"

def corps(svg):
    return re.sub(r"^<svg[^>]*>|</svg>$", "", svg)
CH, CT = corps(ia.chien_svg(None)), corps(ia.chat_svg(None))

def dormir(s, chien):
    trait = f'fill="none" stroke="{E}" stroke-width="11" stroke-linecap="round"'
    if chien:
        s = re.sub(r'<ellipse cx="(412|588)" cy="405"[^>]*/>', "", s)
        s = re.sub(r'<circle cx="\d+" cy="(393|417)"[^>]*/>', "", s)
        s = re.sub(r'<path d="M472 592.*?/>|<path d="M500 598.*?/>', "", s)
        return s + f'<path d="M380 402 Q412 432 444 402 M556 402 Q588 432 620 402" {trait}/>'
    s = re.sub(r'<path d="M(348|528) 470[^>]*/>', "", s)
    s = re.sub(r'<ellipse cx="(410|590)" cy="470"[^>]*/>|<circle cx="(428|608)" cy="455"[^>]*/>', "", s)
    return s + f'<path d="M352 468 Q410 512 468 468 M532 468 Q590 512 648 468" {trait}/>'

def dos(s, chien):
    """Vu de dos : ni visage, ni poitrail clair, ni médaille."""
    s = s[:s.index('<path d="M500 262' if chien else '<ellipse cx="455" cy="590"')]
    s = re.sub(r'<path d="M(380|400) 1000.*?/>', "", s, count=1)
    s = re.sub(r'<circle [^>]*/>', "", s)
    if not chien:
        s = re.sub(r'<path d="M330 360.*?/>|<path d="M670 360.*?/>', "", s)
    return s

def f(c): return f'<rect x="-400" y="-400" width="1900" height="1900" fill="{c}"/>'
def g(t, s): return f'<g transform="{t}">{s}</g>'
def boule(c, r, chien):
    """Roulé en boule sur un coussin."""
    queue = f'<path d="M790 560 C880 700 700 800 470 770" fill="none" stroke="{r}" stroke-width="78" stroke-linecap="round"/>'
    if chien:
        tete = (f'<g transform="translate(300 610) rotate(-14)"><ellipse rx="150" ry="118" fill="{c}"/><ellipse cx="-70" cy="34" rx="92" ry="66" fill="#F4E6D2"/>'
                f'<ellipse cx="-138" cy="12" rx="34" ry="26" fill="{E}"/><path d="M60 -100 C150 -110 180 20 120 90 C70 80 40 -20 60 -100 Z" fill="{r}"/>'
                f'<path d="M-30 -30 Q0 0 34 -30" fill="none" stroke="{E}" stroke-width="11" stroke-linecap="round"/></g>')
    else:
        tete = (f'<g transform="translate(310 610) rotate(-10)"><path d="M-110 -60 L-100 -190 L10 -100 Z M110 -60 L104 -190 L0 -100 Z" fill="{c}"/><ellipse rx="148" ry="120" fill="{c}"/>'
                f'<path d="M-40 -112 V-60 M0 -118 V-50 M40 -112 V-60" stroke="{r}" stroke-width="16" stroke-linecap="round"/><ellipse cy="48" rx="72" ry="44" fill="#F6E7D3"/>'
                f'<path d="M-90 -8 Q-58 18 -26 -8 M26 -8 Q58 18 90 -8" fill="none" stroke="{E}" stroke-width="10" stroke-linecap="round"/><path d="M-16 22 H16 L0 42 Z" fill="#EFA3A0"/></g>')
    return (f'<ellipse cx="510" cy="740" rx="440" ry="190" fill="{N}"/><ellipse cx="510" cy="700" rx="400" ry="150" fill="{N2}"/>'
            f'<ellipse cx="530" cy="560" rx="310" ry="225" fill="{c}"/>{queue}{tete}')
def patte(x, c, r=0):
    return f'<g transform="translate({x} 0) rotate({r} 0 500)"><path d="M-95 1100 V520 C-95 400 95 400 95 520 V1100 Z" fill="{c}"/><path d="M-32 440 V510 M32 440 V510" stroke="{E}" stroke-width="10" stroke-linecap="round" opacity=".55"/></g>'

def serie(chien):
    A = CH if chien else CT
    c, r = ("#D59A5F", "#9A5F33") if chien else ("#E08A47", "#B9612C")
    d = dormir(A, chien)
    ysz = 405 if chien else 470
    t = {
     # vue : (contenu, viewBox, flou)
     "dodo": (f(N) + g("rotate(90 500 500) translate(0 -20)", d), "40 60 880 880", ""),
     "truffe": (f(P) + A, "340 380 320 320" if chien else "350 440 300 300", ""),
     "flou": (f(R) + g("translate(40 40)", A), "0 60 940 940", "flou"),
     "coupe": (f(G1) + A, "470 180 760 760", ""),
     "envers": (f(P2) + g("rotate(180 500 500)", A), "60 2 880 880", ""),
     "table": (f(G1) + g(f"translate(0 {250 if chien else 200})", A) + f'<rect x="-400" y="800" width="1900" height="700" fill="{N}"/><ellipse cx="190" cy="836" rx="200" ry="38" fill="{B}"/><path d="M80 830 C80 720 300 720 300 830 Z" fill="{R}"/>', "0 130 1000 1000", ""),
     "plaid": (f(P2) + f'<rect x="60" y="150" width="880" height="620" rx="150" fill="{B}"/>' + g("translate(0 20)", d) + f'<path d="M-400 760 Q500 650 1500 760 V1500 H-400 Z" fill="{N2}"/><path d="M-400 760 Q500 650 1500 760 V850 Q500 740 -400 850 Z" fill="{R}"/>', "0 110 1000 1000", ""),
     "nuit": (f("#101A31") + (A if False else g("", dos(A, chien).replace(c, "#1D2A48").replace(r, "#18233E").replace("#B9612C", "#18233E"))) + "".join(f'<circle cx="{x}" cy="{ysz}" r="38" fill="{B}"/><circle cx="{x}" cy="{ysz}" r="20" fill="{R}"/>' for x in (412, 588)), "60 60 880 880", ""),
     "dos": (f(P) + f'<path d="M-200 820 H1200 V1300 H-200 Z" fill="{R}"/>' + (f'<path d="M760 960 C900 900 900 760 850 660" fill="none" stroke="{c}" stroke-width="60" stroke-linecap="round"/>' if chien else f'<path d="M740 960 C930 960 960 760 860 690 C800 650 770 720 820 750" fill="none" stroke="{c}" stroke-width="56" stroke-linecap="round"/>') + dos(A, chien), "20 60 960 960", ""),
     "boule": (f(P) + boule(c, r, chien), "30 100 940 940", ""),
     "pattes": (f(B) + "".join(f'<path d="M-200 {y} H1200" stroke="{G1}" stroke-width="10"/>' for y in (120, 340, 560, 780, 1000)) + patte(350, c, -5) + patte(630, c, 6), "0 80 960 960", ""),
     "loin": (f(R) + f'<ellipse cx="520" cy="620" rx="470" ry="300" fill="{P}"/><ellipse cx="520" cy="620" rx="380" ry="235" fill="none" stroke="{R}" stroke-width="14"/>' + g("translate(330 370) scale(.36)", A), "0 60 1000 1000", ""),
     "penche": (f(N2) + g("rotate(-20 500 620) translate(0 60)", A), "60 60 860 860", ""),
     "oreille": (f(P) + A, "120 250 300 300" if chien else "280 150 240 240", ""),
    }
    if chien:
        t["fauteuil"] = (f(P) + f'<rect x="80" y="300" width="840" height="560" rx="120" fill="{N}"/>' + g("translate(190 250) scale(.62)", d) + f'<rect x="30" y="640" width="940" height="260" rx="90" fill="{N2}"/><path d="M360 640 q50 70 100 0 M540 640 q50 70 100 0" fill="{c}" stroke="{c}" stroke-width="50" stroke-linecap="round" stroke-linejoin="round"/>', "0 80 1000 1000", "")
    else:
        t["carton"] = (f(P2) + g("translate(110 80) scale(.78)", A) + f'<path d="M110 620 H890 L850 1200 H150 Z" fill="{B}" stroke="{N}" stroke-width="12"/><path d="M110 620 L-20 720 L140 760 Z M890 620 L1020 720 L860 760 Z" fill="{G1}" stroke="{N}" stroke-width="12" stroke-linejoin="round"/><path d="M430 625 H570 V760 H430 Z" fill="{R}"/>', "0 60 1000 1000", "")
    return t

COMMUN = {
 "cafe": (f(G1) + f'<circle cx="480" cy="520" r="350" fill="{B}"/><path d="M690 330 L900 180" stroke="{N}" stroke-width="80" stroke-linecap="round"/><circle cx="480" cy="520" r="250" fill="{N}"/><circle cx="480" cy="520" r="205" fill="#8A5A3C"/><path d="M480 620 C340 530 380 430 450 440 C470 443 480 465 480 480 C480 465 490 443 510 440 C580 430 620 530 480 620 Z" fill="{P}"/>', "0 20 1000 1000", ""),
 "plante": (f(P) + f'<path d="M500 700 V300 M500 560 C360 540 280 440 270 330 C400 330 490 420 500 560 Z M500 480 C640 460 720 350 730 230 C600 230 510 330 500 480 Z M500 640 C620 640 720 580 760 490 C640 470 540 530 500 640 Z" fill="{N2}" stroke="{N2}" stroke-width="16" stroke-linejoin="round"/><path d="M330 680 H670 L630 960 H370 Z" fill="{R}"/>', "0 80 1000 1000", ""),
 "gamelle": (f(B) + f'<path d="M-200 640 H1200 V1300 H-200 Z" fill="{G1}"/><path d="M190 560 H810 L890 860 H110 Z" fill="{N}"/><ellipse cx="500" cy="560" rx="310" ry="72" fill="{N2}"/><path d="M500 800 C420 750 440 690 482 697 C494 699 500 712 500 720 C500 712 506 699 518 697 C560 690 580 750 500 800 Z" fill="{R}"/>', "0 180 1000 1000", ""),
}

tuiles = []
for k, chien in (("chien", True), ("chat", False)):
    for nom, v in {**serie(chien), **COMMUN}.items():
        tuiles.append((f"{k}-{nom}", *v))
html = ['<!doctype html><meta charset="utf-8"><title>v2 : tuiles de la galerie</title><link rel="stylesheet" href="../../outils/base.css">',
        '<style>body{display:flex;flex-wrap:wrap;gap:10px;width:1200px}.visuel{width:480px;height:480px}svg{display:block}.flou svg{filter:url(#bouge)}</style>',
        '<svg width="0" height="0" style="position:absolute"><filter id="bouge" x="-20%" width="140%"><feGaussianBlur stdDeviation="26 3"/></filter></svg>']
for nom, s, vb, cl in tuiles:
    html.append(f'<section class="visuel {cl}" data-nom="{nom}"><svg width="480" height="480" viewBox="{vb}">{s}</svg></section>')
open(os.path.join(ICI, "v2-tuiles.html"), "w").write("\n".join(html))

# feuille vierge : on remplace la zone imprimée par le papier (blanc de la feuille, relevé sur la pièce)
im = Image.open(os.path.join(ICI, "..", "..", "pieces", "affiche-arche.png")).convert("RGBA")
a = np.asarray(im).copy()
x0, y0, x1, y1 = 300, 130, 830, 985
g0, d0 = a[y0:y1, x0 - 6:x0, :3].mean(axis=1, keepdims=True), a[y0:y1, x1:x1 + 6, :3].mean(axis=1, keepdims=True)
u = np.linspace(0, 1, x1 - x0)[None, :, None]
a[y0:y1, x0:x1, :3] = np.round(g0 * (1 - u) + d0 * u)
# papier uniforme : blanc franc, seules restent les ombres des mains
f = a[78:1022, 210:916, :3].astype(float)
a[78:1022, 210:916, :3] = np.clip(np.round(f * 255 / 249), 0, 255)
Image.fromarray(a).save(os.path.join(ICI, "v2-pieces", "tenue-vierge.png"))

# {chien,chat}-affiche.jpg (l'affiche rangée dans la galerie) : recadrage de la dernière image de la vidéo, pour que la boucle soit exacte :
#   node ../../outils/rendu.cjs video v2-photo-affiche-chien.html X.mp4 --images 11.2   puis carré de 234 px à (181, V.tel + 122 + 484)
