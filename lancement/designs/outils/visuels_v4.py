#!/usr/bin/env python3
"""Visuels v4 (22/12/2026) : mêmes schémas que v2 / v3 (dimensions, avant / après, étapes, tailles),
mais SANS bandeau « Maquette / Printful » et avec une photo d'animal réaliste à la place du dessin.
Demande du fondateur du 22/12/2026. Les photos en situation viennent du générateur officiel de
Printful (voir mockups_printful.py) : elles montrent le vrai produit livré.
Usage : python3 visuels_v4.py [--photos DOSSIER_v2] [--photos3 DOSSIER_v3]
Sortie : ../maquettes-printful/v4/<handle>/*.jpg"""
import argparse, base64, io, os
from PIL import Image, ImageDraw
import illustrations_animaux as ia
import maquettes_printful as mp
import visuels_fiches_v2 as vf
import maquettes_v3 as m3

ICI = os.path.dirname(os.path.abspath(__file__))
PH = os.path.join(ICI, "..", "photos-exemple")
OUT = os.path.abspath(os.path.join(ICI, "..", "maquettes-printful", "v4"))
BAS = 24   # marge du bas, à la place du bandeau

# --- photos à la place des dessins
def _photo(nom, taille):
    return Image.open(os.path.join(PH, nom + ".jpg")).convert("RGB").resize((taille, taille), Image.LANCZOS)
def _b64(nom, taille=2000):
    b = io.BytesIO(); _photo(nom, taille).save(b, "JPEG", quality=93)
    return base64.b64encode(b.getvalue()).decode()
ia.chien_svg = lambda *a, **k: "biscuit"
ia.chat_svg = lambda *a, **k: "caramel"
ia.png = lambda nom, taille=1000: _photo(nom, taille).convert("RGBA")
ia.b64 = lambda nom, taille=2000: _b64(nom)

# --- textes : plus de « maquette », « Printful », « exemple illustré »
SUPPR = ("Exemple illustré", "(ici, un dessin", "Rendu du mug noir estimé", "Broderie simulée", "Dimensions d'après la fiche")
REMPL = [(" (maquette)", ""), (" (d'après Printful)", ""), (" d'après Printful", ""), ("Schéma à l'échelle : même", "Même"),
         ("Avant : la photo de votre animal", "Votre photo"), ("Après : ", ""), ("le coussin intérieur (dessin)", "le coussin intérieur")]
_text = ImageDraw.ImageDraw.text
def text(self, xy, t, *a, **k):
    if isinstance(t, str):
        if t.startswith(SUPPR): return
        for x, y in REMPL: t = t.replace(x, y)
        if t and t[0].islower() and "Après" not in t and t.startswith(("l'affiche", "la toile", "le mug", "affiche +", "toile +")): t = t[0].upper() + t[1:]
    return _text(self, xy, t, *a, **k)
ImageDraw.ImageDraw.text = text
_past = vf.pastille
vf.pastille = lambda dr, cx, cy, t, *a, **k: None if t.startswith("Exemple") else _past(dr, cx, cy, t, *a, **k)

def ecrire(img, handle, nom):
    p = os.path.join(OUT, handle, nom); os.makedirs(os.path.dirname(p), exist_ok=True)
    img.convert("RGB").save(p, "JPEG", quality=90, optimize=True, progressive=True)
    print("écrit", handle, nom)
# mug noir : la zone d'impression est blanche (Printful), les couleurs claires ressortent
_mug = mp.mug
mp.mug = lambda photos, kind, des, cu, ink=False: _mug(photos, kind, des, cu, True)
vf.mug_noir_honnete = lambda photos, des, cu=675: _mug(photos, "noir", des, cu, True)
vf.BANDE = m3.BANDE = BAS
vf.finir = lambda img, mention, *c: ecrire(img, c[0], c[-1])
m3.finir = lambda img, mention, handle, nom, alt: ecrire(img, handle, nom)

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--photos", required=True); ap.add_argument("--photos3", required=True)
    a = ap.parse_args()
    vf.comparaison_mugs = lambda photos: None     # remplacée par galerie/noir-ou-blanc.jpg
    vf.main(a.photos); m3.INDEX = {}
    for f in (m3.affiche_30x40, m3.housse, m3.tote, m3.plaid, m3.souvenir): f(a.photos3)
