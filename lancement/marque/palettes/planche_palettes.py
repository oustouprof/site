#!/usr/bin/env python3
"""Planche de comparaison : 4 palettes appliquées au logo et à une maquette de page d'accueil."""
import os
from PIL import Image, ImageDraw, ImageFont
ICI = os.path.dirname(os.path.abspath(__file__))
L = os.path.dirname(os.path.dirname(ICI))
F = os.path.join(L, "boutique/maquette/fonts")
def f(n, s): return ImageFont.truetype(os.path.join(F, n), s)
LOGO = Image.open(os.path.join(L, "marque/logo.png")).convert("RGBA")
import glob
_c = sorted(glob.glob(os.path.join(L, "designs/maquettes-printful/v3/plaid-portrait-animal/*modele-1*.jpg")))
AMB = Image.open(_c[0]).convert("RGB") if _c else None

PALETTES = [
    ("A. Bleu nuit & rose poudré", "Doux, cadeau, haut de gamme", dict(fond="#FFFFFF", texte="#1B2A4A", accent="#E8A0B4", bouton="#1B2A4A", bouton_txt="#FFFFFF", bande="#1B2A4A", bande_txt="#FFFFFF", carte="#FCEFF3")),
    ("B. Vert sapin & moutarde", "Nature, chic, rassurant", dict(fond="#FFFFFF", texte="#1E3B32", accent="#E3A83B", bouton="#1E3B32", bouton_txt="#FFFFFF", bande="#1E3B32", bande_txt="#FFFFFF", carte="#EEF3EF")),
    ("C. Noir & jaune soleil", "Pop, énergique, très réseaux", dict(fond="#FFFFFF", texte="#141414", accent="#FFD23F", bouton="#141414", bouton_txt="#FFFFFF", bande="#FFD23F", bande_txt="#141414", carte="#FFF6D6")),
    ("D. Bleu roi & ciel", "Frais, moderne, net", dict(fond="#FFFFFF", texte="#14213D", accent="#2F5BFF", bouton="#2F5BFF", bouton_txt="#FFFFFF", bande="#14213D", bande_txt="#FFFFFF", carte="#EAF0FF")),
]

def hexa(h): h = h.lstrip("#"); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def logo_recolore(icone, texte, hauteur):
    im = LOGO.copy(); px = im.load(); w, h = im.size
    ti, tt = hexa(icone), hexa(texte)
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a == 0: continue
            px[x, y] = (*(ti if r > 120 and r - b > 40 else tt), a)
    return im.resize((int(w * hauteur / h), hauteur), Image.LANCZOS)

def maquette(nom, sous, p):
    W, H = 900, 1100
    im = Image.new("RGB", (W, H), hexa(p["fond"])); d = ImageDraw.Draw(im)
    d.text((40, 30), nom, font=f("Inter-Bold.otf", 34), fill=hexa(p["texte"]))
    d.text((40, 76), sous, font=f("Inter-Regular.otf", 24), fill=(110, 110, 110))
    lg = logo_recolore(p["accent"] if nom[0] != "C" else "#141414", p["texte"], 70)
    im.paste(lg, (40, 130), lg)
    # bandeau code
    d.rectangle([0, 230, W, 290], fill=hexa(p["bande"]))
    d.text((W // 2, 260), "−10 % sur votre 1re commande avec BIENVENUE10", font=f("Inter-SemiBold.otf", 24), fill=hexa(p["bande_txt"]), anchor="mm")
    # bannière
    y0 = 310
    if AMB is not None:
        a = AMB.copy(); r = max(W / a.width, 420 / a.height); a = a.resize((int(a.width * r) + 1, int(a.height * r) + 1)); im.paste(a.crop((0, 0, W, 420)), (0, y0))
    d.rounded_rectangle([40, y0 + 40, 500, y0 + 380], 18, fill=hexa(p["fond"]))
    d.text((70, y0 + 70), "Son portrait,\nsur un objet unique", font=f("Fraunces-600.ttf", 40), fill=hexa(p["texte"]), spacing=8)
    d.text((70, y0 + 190), "Affiche, mug, coussin, plaid…\nAperçu avant impression.", font=f("Inter-Regular.otf", 22), fill=hexa(p["texte"]), spacing=6)
    d.rounded_rectangle([70, y0 + 290, 330, y0 + 346], 28, fill=hexa(p["bouton"]))
    d.text((200, y0 + 318), "Je personnalise", font=f("Inter-SemiBold.otf", 22), fill=hexa(p["bouton_txt"]), anchor="mm")
    # cartes produits
    y1 = y0 + 450
    for i, (t, prix) in enumerate([("Affiche 30×40", "49,90 €"), ("Mug « Maman de »", "32,90 €"), ("Plaid portrait", "82,90 €")]):
        x = 40 + i * 280
        d.rounded_rectangle([x, y1, x + 260, y1 + 230], 14, fill=hexa(p["carte"]))
        d.text((x + 16, y1 + 160), t, font=f("Inter-SemiBold.otf", 21), fill=hexa(p["texte"]))
        d.text((x + 16, y1 + 192), prix, font=f("Inter-Regular.otf", 21), fill=hexa(p["texte"]))
    # pastilles
    y2 = H - 70
    for i, k in enumerate(["fond", "texte", "accent", "carte"]):
        x = 40 + i * 210
        d.rounded_rectangle([x, y2, x + 40, y2 + 40], 8, fill=hexa(p[k]), outline=(200, 200, 200))
        d.text((x + 50, y2 + 20), p[k].upper(), font=f("Inter-Regular.otf", 20), fill=(90, 90, 90), anchor="lm")
    return im

cartes = [maquette(*x) for x in PALETTES]
planche = Image.new("RGB", (1800 + 60, 2200 + 60), (225, 225, 225))
for i, c in enumerate(cartes):
    planche.paste(c, (20 + (i % 2) * 920, 20 + (i // 2) * 1120))
planche.save(os.path.join(ICI, "planche-palettes.jpg"), quality=88)
for i, (nom, _, p) in enumerate(PALETTES):
    lg = logo_recolore(p["accent"] if nom[0] != "C" else "#141414", p["texte"], 352)
    lg.save(os.path.join(ICI, f"logo-option-{nom[0].lower()}.png"))
print("ok")
