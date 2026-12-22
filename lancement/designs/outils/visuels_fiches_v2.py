#!/usr/bin/env python3
"""Petite Truffe : visuels supplémentaires des fiches produits (prompt maître, partie 8.1).

Pour chacun des 7 produits Printful, écrit dans ../maquettes-printful/v2/<handle>/ :
  - <handle>-planche-3-modeles.jpg   les 3 modèles côte à côte (photos Printful + notre design) ;
  - <handle>-comment-ca-marche.jpg   infographie en 4 étapes ;
  - <handle>-dimensions.jpg          dimensions écrites (d'après la fiche Printful) + carte bancaire à l'échelle ;
  - <handle>-avant-apres.jpg         produits avec photo : animal illustré -> maquette (« Exemple illustré ») ;
  - mug-portrait-animal-noir-ou-blanc.jpg  comparaison honnête mug noir / blanc intérieur rose.

Règles : les seuls produits montrés sont les photos officielles Printful des produits vierges
(maquettes_printful.py) avec notre design ; l'animal est un DESSIN fait en code
(illustrations_animaux.py), jamais une photo ni une image IA. Chaque image porte « Maquette ».
Mug noir : rendu volontairement pessimiste (sans encre blanche, couleurs plus sombres).

Usage : python3 visuels_fiches_v2.py [--photos /chemin/pfimg]
Sortie : JPG 1600 x 1600 px, < 400 Ko (qualité réduite automatiquement si besoin).
"""
import argparse, io, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import cairosvg
import petite_truffe_designs as d
import maquettes_printful as mp
import illustrations_animaux as ia

OUT = os.path.join(mp.OUT, "v2")
LANCEMENT = os.path.dirname(d.ROOT)
FONTS = os.path.join(LANCEMENT, "boutique", "maquette", "fonts")
S = 1600                      # côté des images
MAX_OCTETS = 400 * 1024
# Couleurs de PRÉSENTATION (palette A, 22/12/2026 ; l'ancienne crème/terracotta/sauge est abandonnée).
# Elles ne s'appliquent qu'à la mise en page (fond, cartes, titres, pastilles, bandeau) : les designs
# imprimés gardent leurs couleurs (petite_truffe_designs.py), l'image montre ce qui est livré.
NUIT, ROSE, ROSE_PALE, BLANC, GRIS = mp.NUIT, mp.ROSE, mp.ROSE_PALE, mp.BLANC, mp.GRIS
CREME_RGB = (255, 255, 255)   # fond des visuels (nom historique : c'était la crème)
CARTE_RGB = (252, 239, 243)   # fond des cartes, rose très pâle #FCEFF3 (les photos Printful y sont fondues)
TERRA_FONCE = GRIS            # petites notes : gris texte secondaire (5,96:1 sur blanc), jamais de rose
BANDE = 64

M_MAQ = "Maquette : photo du produit Printful + notre design (animal illustré, prénom d'exemple)"
M_MAQ_SIMPLE = "Maquette : photo du produit Printful + notre design (prénom d'exemple)"
M_INFO = "Maquette : infographie Petite Truffe, ce n'est pas une photo du produit"
M_DIM = "Maquette : photo du produit Printful + notre design · dimensions d'après la fiche Printful"
M_COMP = "Maquette (simulation) : photos des mugs Printful + notre design, rendu du mug noir estimé"


def police(nom, taille):
    return ImageFont.truetype(os.path.join(FONTS, nom), taille)


F_TITRE = lambda s: police("Fraunces-600.ttf", s)
F_TEXTE = lambda s: police("Inter-Regular.otf", s)
F_GRAS = lambda s: police("Inter-SemiBold.otf", s)
F_MAIN = lambda s: police("Caveat-700.ttf", s)

# ---------------------------------------------------------------------------- animaux d'exemple
_cache = {}
def animal(nom):
    if nom not in _cache:
        svg = ia.chien_svg() if nom == "Biscuit" else ia.chat_svg()
        _cache[nom] = (svg, ia.b64(svg))
    return _cache[nom]

# modèle -> animal d'exemple (le chat montre qu'on fait aussi les chats)
ANIMAL_MODELE = ["Biscuit", "Caramel", "Biscuit"]


def affiche(i, nom=None):
    nom = nom or ANIMAL_MODELE[i]
    svg, *_ = mp.AFF_FN[i](nom, "final", animal(nom)[1])
    return d.render_png(svg, d.AW, d.AH, 1240).convert("RGB")


def mug_txt(i, prefix, nom="Biscuit"):
    fn = mp.MUG_FN[i][0]
    svg, *_ = fn(nom, "apercu", prefix=prefix)
    return d.render_png(svg, d.MW, d.MH)


def mug_noir_honnete(photos, design_rgba, center_u=675):
    """Mug noir SANS encre blanche : on assombrit encore le design (x 0,55) avant le rendu de
    maquettes_printful (qui applique déjà x 0,55). Rendu volontairement prudent."""
    a = np.asarray(design_rgba).astype(np.float32).copy()
    a[..., :3] *= 0.55
    return mp.mug(photos, "noir", Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA"), center_u, False)

# ---------------------------------------------------------------------------- mise en page
def toile_vierge(titre, sous_titre=None):
    img = Image.new("RGB", (S, S), CREME_RGB)
    dr = ImageDraw.Draw(img)
    dr.text((S // 2, 92), titre, font=F_TITRE(62), fill=NUIT, anchor="mm")
    y = 150
    if sous_titre:
        dr.text((S // 2, 158), sous_titre, font=F_TEXTE(32), fill=NUIT, anchor="mm")
        y = 200
    return img, dr, y


def pastille(dr, cx, cy, texte, fond=NUIT, couleur=BLANC, f=None):
    f = f or F_GRAS(30)
    w = f.getlength(texte)
    dr.rounded_rectangle([cx - w / 2 - 28, cy - 30, cx + w / 2 + 28, cy + 30], 30, fill=fond)
    dr.text((cx, cy), texte, font=f, fill=couleur, anchor="mm")


def finir(img, mention, *chemin):
    dr = ImageDraw.Draw(img)
    dr.rectangle([0, S - BANDE, S, S], fill=NUIT)
    f = F_TEXTE(26)
    while f.getlength(mention) > S - 60:
        f = F_TEXTE(f.size - 1)
    dr.text((S // 2, S - BANDE // 2), mention, font=f, fill=BLANC, anchor="mm")
    p = os.path.join(OUT, *chemin)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    for q in (88, 84, 80, 76, 72, 68, 64, 60):
        buf = io.BytesIO()
        img.save(buf, "JPEG", quality=q, optimize=True, progressive=True)
        if buf.tell() <= MAX_OCTETS:
            break
    open(p, "wb").write(buf.getvalue())
    print(f"écrit {os.path.relpath(p, d.ROOT)} ({buf.tell() // 1024} Ko, qualité {q})")
    return p


def contenir(piece, w, h):
    r = min(w / piece.width, h / piece.height)
    return piece.resize((max(1, int(piece.width * r)), max(1, int(piece.height * r))), Image.LANCZOS)


def coller(img, piece, box):
    """Colle piece (contenue) centrée dans box = (x0, y0, x1, y1). Renvoie le rectangle occupé."""
    x0, y0, x1, y1 = box
    p = contenir(piece, x1 - x0, y1 - y0)
    x, y = x0 + (x1 - x0 - p.width) // 2, y0 + (y1 - y0 - p.height) // 2
    if p.mode == "RGBA":
        img.paste(p, (x, y), p)
    else:
        img.paste(p, (x, y))
    return (x, y, x + p.width, y + p.height)


def sur_creme(im, bg=CARTE_RGB):
    """Fond l'arrière-plan blanc de la photo Printful dans la couleur de la carte. Seul le blanc
    relié au bord de l'image est teinté : le blanc du produit (affiche, mug, design à fond blanc)
    reste blanc, pour montrer ce qui sera livré."""
    prot = im.info.get("protege")
    im = im.convert("RGB")
    a = np.asarray(im).astype(np.float32)
    clair = a.min(axis=2) > 235
    if prot is not None and prot.shape == clair.shape:
        clair &= ~prot
    m = Image.fromarray((clair * 255).astype(np.uint8)).copy()   # copie : floodfill sur une image modifiable
    w, h = m.size
    for x, y in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1), (w // 2, 0), (w // 2, h - 1), (0, h // 2), (w - 1, h // 2)]:
        if m.getpixel((x, y)) == 255:
            ImageDraw.floodfill(m, (x, y), 128)
    fond = (np.asarray(m) == 128)
    # bord adouci : on étend d'un pixel pour les pixels d'anticrénelage
    fond = np.asarray(Image.fromarray((fond * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3))) > 0
    wgt = np.clip((a.min(axis=2, keepdims=True) - 235) / 20, 0, 1) * fond[..., None]
    out = a * (1 - wgt) + np.array(bg, np.float32) * wgt
    return Image.fromarray(out.astype(np.uint8))


def legende(dr, cx, y, lignes, tailles=(34, 27)):
    dr.text((cx, y), lignes[0], font=F_GRAS(tailles[0]), fill=NUIT, anchor="mm")
    for k, l in enumerate(lignes[1:]):
        dr.text((cx, y + 42 + k * 34), l, font=F_TEXTE(tailles[1]), fill=NUIT, anchor="mm")


def ecrire_paragraphe(dr, x, y, texte, f, largeur, couleur=NUIT, interligne=1.3, centre=False):
    texte = texte.replace(" :", "\u00a0:").replace(" ?", "\u00a0?")  # pas de « : » seul en début de ligne
    mots, ligne, lignes = texte.split(" "), "", []
    for m in mots:
        t = (ligne + " " + m).strip()
        if f.getlength(t) <= largeur:
            ligne = t
        else:
            lignes.append(ligne); ligne = m
    lignes.append(ligne)
    for k, l in enumerate(lignes):
        yy = y + k * f.size * interligne
        if centre:
            dr.text((x + largeur / 2, yy), l, font=f, fill=couleur, anchor="ma")
        else:
            dr.text((x, yy), l, font=f, fill=couleur)
    return y + len(lignes) * f.size * interligne

# ---------------------------------------------------------------------------- produits (rendus)
def poster_m(photos, aff, serre=True, k=1):
    """k > 1 : photo Printful agrandie k fois avant de poser le design (planches en grand format)."""
    im = mp.poster(photos, aff, k)                     # recadré : affiche et mains
    return im.crop(tuple(v * k for v in (105, 25, 465, 455))) if serre else im  # cadrage serré sur l'affiche


def toile_m(photos, aff, k=1):
    """Toile recadrée. La face et la tranche (blanches sur les modèles à fond blanc) sont notées dans
    info["protege"] pour que sur_creme ne les teinte pas comme le fond de la photo."""
    im = mp.canvas(photos, aff, k)
    g = mp.CANVAS
    prot = np.zeros((im.height, im.width), bool)
    prot[g["y0"] * k:g["y1"] * k, g["side"][0] * k:g["x1"] * k] = True
    a = np.asarray(im.convert("L"))
    ys, xs = np.where(a < 250)
    pad = 30 * k
    box = (max(xs.min() - pad, 0), max(ys.min() - pad, 0), min(xs.max() + pad, im.width), min(ys.max() + pad, im.height))
    out = im.crop(box)
    out.info["protege"] = prot[box[1]:box[3], box[0]:box[2]]
    return out


def mug_m(photos, kind, design, cu=675, honnete=True):
    if kind == "noir" and honnete:
        return mp.trim(mug_noir_honnete(photos, design, cu))
    return mp.trim(mp.mug(photos, kind, design, cu))

# ---------------------------------------------------------------------------- (a) planches
def planche(handle, titre, colonnes, mention, note=None):
    """colonnes : liste de (liste d'images empilées, légende). Les cartes s'adaptent au contenu."""
    img, dr, y0 = toile_vierge(titre, "Choisissez votre modèle : le prénom est celui de votre animal")
    n = len(colonnes)
    marge, gouttiere, pad, ecart = 50, 30, 18, 16
    cw = (S - 2 * marge - (n - 1) * gouttiere) // n
    bas_max = S - BANDE - (170 if note else 130)
    h_max = bas_max - (y0 + 30)
    # hauteur de chaque pièce une fois mise à la largeur de la carte, puis réduction commune si besoin
    hauteurs = [sum(p.height * (cw - 2 * pad) / p.width for p in pieces) + ecart * (len(pieces) - 1) + 2 * pad
                for pieces, _ in colonnes]
    k = min(1.0, h_max / max(hauteurs))
    ch = int(max(hauteurs) * k)
    top = y0 + 30 + (h_max - ch) // 2
    for c, (pieces, leg) in enumerate(colonnes):
        x0 = marge + c * (cw + gouttiere)
        dr.rounded_rectangle([x0, top, x0 + cw, top + ch], 24, fill=CARTE_RGB)
        y = top + pad
        for p in pieces:
            ph = int(p.height * (cw - 2 * pad) / p.width * k)
            coller(img, sur_creme(p), (x0 + pad, y, x0 + cw - pad, y + ph))
            y += ph + ecart
        f = F_GRAS(34)
        while f.getlength(leg) > cw:
            f = F_GRAS(f.size - 1)
        dr.text((x0 + cw // 2, top + ch + 44), leg, font=f, fill=NUIT, anchor="mm")
    if note:
        dr.text((S // 2, top + ch + 104), note, font=F_TEXTE(27), fill=TERRA_FONCE, anchor="mm")
    return finir(img, mention, handle, f"{handle}-planche-3-modeles.jpg")


def legende_num(dr, cx, cy, leg, largeur):
    """« 1 · Arche » : numéro dans une pastille rose poudré (chiffre bleu nuit), nom en bleu nuit."""
    num, nom = leg.split(" · ", 1)
    f = F_GRAS(38)
    while f.getlength(nom) > largeur - 90 and f.size > 22:
        f = F_GRAS(f.size - 1)
    w = 60 + 16 + f.getlength(nom)
    x = cx - w / 2
    dr.ellipse([x, cy - 30, x + 60, cy + 30], fill=ROSE)
    dr.text((x + 30, cy), num, font=F_TITRE(36), fill=NUIT, anchor="mm")
    dr.text((x + 76, cy), nom, font=f, fill=NUIT, anchor="lm")


def _carte(img, dr, piece, box, pad=14):
    x0, y0, x1, y1 = (int(v) for v in box)
    dr.rounded_rectangle([x0, y0, x1, y1], 24, fill=CARTE_RGB)
    coller(img, sur_creme(piece), (x0 + pad, y0 + pad, x1 - pad, y1 - pad))


def planche_vedette(handle, titre, items, mention, note=None):
    """Produits portrait (affiche, toile) : modèle 1 en grand à gauche, modèles 2 et 3 empilés à
    droite. Les produits occupent presque tout le carré (lisible en vignette mobile ~180 px)."""
    img, dr, y0 = toile_vierge(titre, "Choisissez votre modèle : le prénom est celui de votre animal")
    marge, gap, LEG, pad = 30, 22, 66, 14
    top, bas = y0 + 6, S - BANDE - (58 if note else 14)
    a = items[0][0].width / items[0][0].height            # rapport largeur / hauteur du produit
    hs = (bas - top - gap - 2 * LEG) / 2                   # cartes de droite
    ws = (hs - 2 * pad) * a + 2 * pad
    xs = S - marge - ws
    hero = (marge, top, xs - gap, bas - LEG)
    boxes = [hero, (xs, top, S - marge, top + hs), (xs, top + hs + LEG + gap, S - marge, top + 2 * hs + LEG + gap)]
    for (piece, leg), b in zip(items, boxes):
        _carte(img, dr, piece, b, pad)
        legende_num(dr, (b[0] + b[2]) / 2, b[3] + LEG / 2 + 2, leg, b[2] - b[0])
    if note:
        dr.text((S // 2, bas + 30), note, font=F_TEXTE(27), fill=TERRA_FONCE, anchor="mm")
    return finir(img, mention, handle, f"{handle}-planche-3-modeles.jpg")


def planche_1_2(handle, titre, items, mention, note=None):
    """Produits plus larges que hauts (mugs) : 1 en haut, 2 en bas, trois cartes de même taille."""
    img, dr, y0 = toile_vierge(titre, "Choisissez votre modèle : le prénom est celui de votre animal")
    marge, gap, LEG, pad = 30, 22, 66, 14
    top, bas = y0 + 6, S - BANDE - (58 if note else 14)
    ch = (bas - top - gap - 2 * LEG) / 2
    cw = (S - 2 * marge - gap) / 2
    a = max(p.width / p.height for p, _ in items)
    cw = min(cw, (ch - 2 * pad) * a + 2 * pad + 40)       # pas de carte plus large que le produit
    y2 = top + ch + LEG + gap
    boxes = [(S / 2 - cw / 2, top, S / 2 + cw / 2, top + ch),
             (S / 2 - gap / 2 - cw, y2, S / 2 - gap / 2, y2 + ch),
             (S / 2 + gap / 2, y2, S / 2 + gap / 2 + cw, y2 + ch)]
    for (piece, leg), b in zip(items, boxes):
        _carte(img, dr, piece, b, pad)
        legende_num(dr, (b[0] + b[2]) / 2, b[3] + LEG / 2 + 2, leg, b[2] - b[0])
    if note:
        dr.text((S // 2, bas + 30), note, font=F_TEXTE(27), fill=TERRA_FONCE, anchor="mm")
    return finir(img, mention, handle, f"{handle}-planche-3-modeles.jpg")


def planche_lignes(handle, titre, lignes, mention, note=None):
    """lignes : liste de (liste d'images côte à côte, légende). Une ligne par modèle, pour les
    produits plus larges que hauts (mugs)."""
    img, dr, y0 = toile_vierge(titre, "Choisissez votre modèle : le prénom est celui de votre animal")
    marge, ecart, pad = 50, 24, 14
    bas = S - BANDE - (90 if note else 40)
    n = len(lignes)
    lh = (bas - y0 - 20 - (n - 1) * ecart) // n
    zone_w = 1060
    for r, (pieces, leg) in enumerate(lignes):
        y = y0 + 20 + r * (lh + ecart)
        dr.rounded_rectangle([marge, y, S - marge, y + lh], 24, fill=CARTE_RGB)
        pw = (zone_w - 2 * pad) // len(pieces)
        for j, p in enumerate(pieces):
            coller(img, sur_creme(p), (marge + pad + j * pw, y + pad, marge + pad + (j + 1) * pw, y + lh - pad))
        num, nom = leg.split(" · ", 1)
        cx = (marge + zone_w + S - marge) // 2
        dr.ellipse([cx - 40, y + lh // 2 - 95, cx + 40, y + lh // 2 - 15], fill=ROSE)
        dr.text((cx, y + lh // 2 - 55), num, font=F_TITRE(50), fill=NUIT, anchor="mm")
        f = F_TITRE(46)
        while f.getlength(nom) > S - marge - zone_w - 60:
            f = F_TITRE(f.size - 1)
        dr.text((cx, y + lh // 2 + 40), nom, font=f, fill=NUIT, anchor="mm")
    if note:
        dr.text((S // 2, bas + 45), note, font=F_TEXTE(27), fill=TERRA_FONCE, anchor="mm")
    return finir(img, mention, handle, f"{handle}-planche-3-modeles.jpg")


def planches(photos):
    affs = [affiche(i) for i in range(3)]
    note_illu = "Exemple illustré : sur votre commande, c'est la photo de votre animal."
    leg_aff = [f"{i+1} · {mp.NOMS_AFF[i]}" for i in range(3)]
    leg_mug = [f"{i+1} · {mp.NOMS_MUG[i]}" for i in range(3)]
    # planches agrandies (22/12/2026) : les produits remplissent le carré, photo Printful agrandie 3 fois
    planche_vedette("affiche-portrait-animal", "Affiche 21 × 30 cm : 3 modèles",
            [(poster_m(photos, affs[i], k=3), leg_aff[i]) for i in range(3)], M_MAQ, note_illu)
    planche_vedette("toile-portrait-animal", "Toile 20 × 25 cm : 3 modèles",
            [(toile_m(photos, affs[i], k=3), leg_aff[i]) for i in range(3)], M_MAQ, note_illu)
    planche_1_2("mug-portrait-animal", "Mug portrait : 3 modèles",
            [(mug_m(photos, "rose", mp.portrait_mug_design(affs[i]), 2025), leg_aff[i]) for i in range(3)], M_MAQ,
            "Exemple illustré, sur le mug blanc intérieur rose. Mug noir : voir la comparaison.")
    mugs_m = [mug_m(photos, "blanc", mug_txt(i, mp.MUG_FN[i][1]), mp.MUG_FN[i][3]) for i in range(3)]
    mugs_p = [mug_m(photos, "blanc", mug_txt(i, mp.MUG_FN[i][2]), mp.MUG_FN[i][3]) for i in range(3)]
    planche_1_2("mug-maman-de", "Mug « Maman de » : 3 modèles",
            [(mugs_m[i], leg_mug[i]) for i in range(3)], M_MAQ_SIMPLE, "Prénom d'exemple : Biscuit. Aucune photo à envoyer.")
    planche_lignes("duo-mugs-maman-papa", "Duo de mugs : 3 modèles",
            [([mugs_m[i], mugs_p[i]], leg_mug[i]) for i in range(3)], M_MAQ_SIMPLE, "« Maman de » et « Papa de », prénom d'exemple : Biscuit.")
    leg_cof = [f"{i+1} · {mp.NOMS_AFF[i]} + {mp.NOMS_MUG[i]}" for i in range(3)]
    # coffrets : le prénom du mug suit l'animal de l'affiche ou de la toile (Caramel pour le Médaillon)
    mugs_c = [mug_m(photos, "blanc", mug_txt(i, mp.MUG_FN[i][1], ANIMAL_MODELE[i]), mp.MUG_FN[i][3]) for i in range(3)]
    planche("coffret-affiche-mug", "Coffret affiche + mug : 3 duos assortis",
            [([poster_m(photos, affs[i]), mugs_c[i]], leg_cof[i]) for i in range(3)], M_MAQ, note_illu)
    planche("coffret-toile-mug", "Coffret toile + mug : 3 duos assortis",
            [([toile_m(photos, affs[i]), mugs_c[i]], leg_cof[i]) for i in range(3)], M_MAQ, note_illu)
    return affs, mugs_m, mugs_p

# ---------------------------------------------------------------------------- (b) comment ça marche
def icone_svg(kind):
    T, G, C, E = ROSE, NUIT, BLANC, NUIT   # pictos : palette A
    trait = f'fill="none" stroke="{E}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"'
    if kind == "modeles":
        b = (f'<path d="M14 176 L14 96 A34 34 0 0 1 82 96 L82 176 Z" fill="{T}"/>'
             f'<circle cx="132" cy="136" r="40" fill="{G}"/>'
             f'<rect x="96" y="20" width="84" height="64" rx="16" fill="{E}" opacity="0.85"/>')
    elif kind == "prenom":
        b = (f'<rect x="12" y="62" width="176" height="76" rx="18" fill="#FFFFFF" stroke="{E}" stroke-width="7"/>'
             f'<text x="30" y="116" font-family="Fraunces" font-weight="bold" font-size="44" fill="{E}">Aa</text>'
             f'<path d="M112 78 L112 122" stroke="{T}" stroke-width="7" stroke-linecap="round"/>'
             f'<path d="M140 30 l6 14 14 6 -14 6 -6 14 -6 -14 -14 -6 14 -6 Z" fill="{G}"/>')
    elif kind == "photo":
        b = (f'<rect x="16" y="56" width="168" height="118" rx="12" fill="#FFFFFF" stroke="{E}" stroke-width="7"/>'
             f'<path d="M16 64 L100 128 L184 64" {trait}/>'
             f'<g transform="rotate(-8 110 52)"><rect x="70" y="10" width="86" height="76" rx="8" fill="{G}" stroke="{E}" stroke-width="6"/>'
             f'<circle cx="113" cy="50" r="16" fill="{C}"/><circle cx="101" cy="40" r="5" fill="{C}"/></g>')
    elif kind == "valider":
        b = (f'<circle cx="100" cy="100" r="80" fill="{G}"/>'
             f'<path d="M62 102 L90 130 L142 74" fill="none" stroke="{C}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>')
    elif kind == "mug":
        b = (f'<rect x="34" y="40" width="110" height="128" rx="14" fill="#FFFFFF" stroke="{E}" stroke-width="7"/>'
             f'<path d="M144 70 C186 70 186 138 144 138" {trait}/>'
             f'<path d="M89 92 C80 78 60 82 62 98 C64 112 82 120 89 130 C96 120 114 112 116 98 C118 82 98 78 89 92 Z" fill="{T}"/>')
    else:  # colis
        b = (f'<path d="M30 70 L100 40 L170 70 L170 150 L100 180 L30 150 Z" fill="{T}"/>'
             f'<path d="M30 70 L100 100 L170 70 M100 100 L100 180" fill="none" stroke="{C}" stroke-width="7" stroke-linejoin="round"/>'
             f'<path d="M64 56 L134 86" stroke="{C}" stroke-width="7"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200">{b}</svg>'


def icone(kind, taille):
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=icone_svg(kind).encode(), output_width=taille,
                                                  output_height=taille))).convert("RGBA")


ETAPES_PHOTO = [
    ("modeles", "Choisissez le modèle", "Arche, Médaillon ou Géométrique : regardez la planche des 3 modèles."),
    ("prenom", "Tapez son prénom", "14 caractères maximum. Relisez-le bien : nous gardons votre orthographe."),
    ("photo", "Ajoutez sa photo", "Sur la fiche du produit, ou après la commande en répondant à l'e-mail de confirmation."),
    ("valider", "Validez l'aperçu", "Vous recevez un aperçu par e-mail avant l'impression : dites-nous OK ou ce qu'il faut changer."),
]
ETAPES_TEXTE = [
    ("modeles", "Choisissez le modèle", "Classique, Badge et pattes ou Étoiles : regardez la planche des 3 modèles."),
    ("prenom", "Tapez son prénom", "14 caractères maximum. Relisez-le bien : nous gardons votre orthographe."),
    ("mug", "Rien d'autre à envoyer", "Pas de photo pour ce produit : on place le prénom dans le modèle choisi."),
    ("colis", "Fabriqué à la demande, puis expédié", "Vous recevez un e-mail avec le numéro de suivi dès l'expédition."),
]


def comment_ca_marche(handle, produit, photo, choix=None):
    etapes = [list(e) for e in (ETAPES_PHOTO if photo else ETAPES_TEXTE)]
    if choix:
        etapes[0][2] = choix
    img, dr, y0 = toile_vierge("Comment ça marche", produit)
    marge, g = 60, 36
    cw = (S - 2 * marge - g) // 2
    ch = 500
    top = y0 + 40
    for k, (ic, titre, texte) in enumerate(etapes):
        x = marge + (k % 2) * (cw + g)
        y = top + (k // 2) * (ch + g)
        dr.rounded_rectangle([x, y, x + cw, y + ch], 28, fill=CARTE_RGB)
        dr.ellipse([x + 30, y + 30, x + 110, y + 110], fill=ROSE)
        dr.text((x + 70, y + 70), str(k + 1), font=F_TITRE(52), fill=NUIT, anchor="mm")
        ico = icone(ic, 170)
        img.paste(ico, (x + cw - 200, y + 24), ico)
        yy = ecrire_paragraphe(dr, x + 36, y + 215, titre, F_TITRE(44), cw - 72, interligne=1.15)
        ecrire_paragraphe(dr, x + 36, yy + 18, texte, F_TEXTE(31), cw - 72, interligne=1.35)
    yb = top + 2 * ch + g + 62
    if photo:
        pastille(dr, S // 2, yb, "Aperçu envoyé avant impression", fond=NUIT, f=F_GRAS(36))
    delai = "Délais indicatifs : fabrication 2 à 5 jours ouvrés, puis livraison 4 à 10 jours ouvrés le plus souvent"
    dr.text((S // 2, yb + (68 if photo else 0)), delai, font=F_TEXTE(26), fill=NUIT, anchor="mm")
    return finir(img, M_INFO, handle, f"{handle}-comment-ca-marche.jpg")


def infographies():
    comment_ca_marche("affiche-portrait-animal", "Affiche portrait 21 × 30 cm", True)
    comment_ca_marche("toile-portrait-animal", "Toile portrait 20 × 25 cm", True)
    comment_ca_marche("mug-portrait-animal", "Mug portrait 11 oz", True,
                      "Arche, Médaillon ou Géométrique, sur mug noir ou blanc intérieur rose.")
    comment_ca_marche("coffret-affiche-mug", "Coffret affiche + mug", True,
                      "Un duo assorti : l'affiche et le mug du même numéro de modèle.")
    comment_ca_marche("coffret-toile-mug", "Coffret toile + mug", True,
                      "Un duo assorti : la toile et le mug du même numéro de modèle.")
    comment_ca_marche("mug-maman-de", "Mug « Maman de » 11 oz", False)
    comment_ca_marche("duo-mugs-maman-papa", "Duo de mugs « Maman de » et « Papa de »", False)

# ---------------------------------------------------------------------------- (c) dimensions
# Géométrie relevée sur les photos Printful 700 x 1000 (voir maquettes_printful.py) et cotes
# de la fiche Printful (api.printful.com/products/{19,300,403,3,268}, relevé du 21/12/2026).
MUG_COTES = {  # bas du mug sur la photo (px), hauteur et diamètre en cm, côté de l'anse
    "blanc": dict(bas=752, h=9.6, diam=8.2),
    "noir": dict(bas=738, h=9.8, diam=8.5),
    "rose": dict(bas=768, h=9.6, diam=8.3),
}
CARTE = (8.56, 5.4)  # carte bancaire ISO 7810 ID-1, en cm


def fleche(dr, a, b, texte, f, k=1.0, vertical=False, pos="centre"):
    """Cote avec flèches aux deux bouts. pos : étiquette au centre du trait, ou à droite/gauche
    d'une cote verticale (pour ne pas masquer le produit)."""
    (x0, y0), (x1, y1) = a, b
    w = max(3, int(4 * k))
    dr.line([a, b], fill=NUIT, width=w)
    t = 14 * k
    if vertical:
        dr.polygon([(x0, y0), (x0 - t * 0.6, y0 + t), (x0 + t * 0.6, y0 + t)], fill=NUIT)
        dr.polygon([(x1, y1), (x1 - t * 0.6, y1 - t), (x1 + t * 0.6, y1 - t)], fill=NUIT)
    else:
        dr.polygon([(x0, y0), (x0 + t, y0 - t * 0.6), (x0 + t, y0 + t * 0.6)], fill=NUIT)
        dr.polygon([(x1, y1), (x1 - t, y1 - t * 0.6), (x1 - t, y1 + t * 0.6)], fill=NUIT)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    tw = f.getlength(texte)
    if vertical and pos == "droite":
        cx += tw / 2 + 26
    elif vertical and pos == "gauche":
        cx -= tw / 2 + 26
    dr.rounded_rectangle([cx - tw / 2 - 14, cy - f.size * 0.75, cx + tw / 2 + 14, cy + f.size * 0.75], 12, fill=BLANC,
                         outline=NUIT, width=2)
    dr.text((cx, cy), texte, font=f, fill=NUIT, anchor="mm")


class Piece:
    """Image d'un produit + son échelle (px par cm sur l'image) + ses cotes (en px sur l'image)."""
    def __init__(self, img, px_cm, cotes):
        self.img, self.px_cm, self.cotes = img, px_cm, cotes


def piece_mug(photos, kind, design, cu=675):
    g, c = mp.MUGS[kind], MUG_COTES[kind]
    full = mug_noir_honnete(photos, design, cu) if kind == "noir" else mp.mug(photos, kind, design, cu)
    px_cm = (g["x1"] - g["x0"]) / c["diam"]
    haut = c["bas"] - c["h"] * px_cm
    cote_x = g["x1"] + 34 if g["handle"] == "gauche" else g["x0"] - 34
    cotes = [("v", (cote_x, haut), (cote_x, c["bas"]), f"{c['h']:.1f} cm".replace(".", ","),
              "droite" if g["handle"] == "gauche" else "gauche"),
             ("h", (g["x0"], c["bas"] + 40), (g["x1"], c["bas"] + 40), f"Ø {c['diam']:.1f} cm".replace(".", ","), "centre")]
    box = (20, int(haut) - 70, 690, c["bas"] + 90)
    return _recadrer(full, px_cm, cotes, box)


def piece_toile(photos, aff):
    g = mp.CANVAS
    full = mp.canvas(photos, aff)
    px_cm = (g["x1"] - g["x0"]) / 20.3
    cotes = [("h", (g["x0"], g["y0"] - 34), (g["x1"], g["y0"] - 34), "20,3 cm", "centre"),
             ("v", (g["x1"] + 40, g["y0"]), (g["x1"] + 40, g["y1"]), "25,4 cm", "droite")]
    return _recadrer(full, px_cm, cotes, (80, g["y0"] - 90, 660, g["y1"] + 60))


def piece_affiche(photos, aff):
    g = mp.POSTER
    full = mp.poster(photos, aff)               # déjà recadré par g["crop"]
    ox, oy = g["crop"][0], g["crop"][1]
    x0, x1, y0, y1 = g["x0"] - ox, g["x1"] - ox, g["y0"] - oy, g["y1"] - oy
    px_cm = (x1 - x0) / 21.0
    cotes = [("h", (x0, y0 - 26), (x1, y0 - 26), "21 cm", "centre"),
             ("v", (x1 + 70, y0), (x1 + 70, y1), "30 cm", "centre")]
    return Piece(full, px_cm, cotes)


def _recadrer(full, px_cm, cotes, box):
    x0, y0 = box[0], box[1]
    im = full.crop(box)
    cotes = [(s, (a[0] - x0, a[1] - y0), (b[0] - x0, b[1] - y0), t, pos) for s, a, b, t, pos in cotes]
    return Piece(im, px_cm, cotes)


def poser(img, piece, x, y, k, f):
    """Pose la pièce à l'échelle k (px du canevas par px de l'image) et dessine ses cotes."""
    im = sur_creme(piece.img, CREME_RGB).resize((int(piece.img.width * k), int(piece.img.height * k)), Image.LANCZOS)
    img.paste(im, (int(x), int(y)))
    dr = ImageDraw.Draw(img)
    for s, a, b, t, pos in piece.cotes:
        A = (x + a[0] * k, y + a[1] * k)
        B = (x + b[0] * k, y + b[1] * k)
        fleche(dr, A, B, t, f, k=1.6, vertical=(s == "v"), pos=pos)
    return im.size


def carte(img, x, y, px_cm):
    """Carte bancaire dessinée à la même échelle que les produits (repère de taille)."""
    dr = ImageDraw.Draw(img)
    w, h = CARTE[0] * px_cm, CARTE[1] * px_cm
    dr.rounded_rectangle([x, y, x + w, y + h], int(0.35 * px_cm), fill=ROSE_PALE, outline=GRIS, width=4)
    dr.rounded_rectangle([x + 0.8 * px_cm, y + 1.6 * px_cm, x + 2.0 * px_cm, y + 2.5 * px_cm], 6, fill="#C9B88F")
    f = F_TEXTE(max(18, int(0.62 * px_cm)))
    dr.text((x + w / 2, y + h + 14), "carte bancaire", font=f, fill=NUIT, anchor="ma")
    dr.text((x + w / 2, y + h + 14 + f.size * 1.2), "8,6 × 5,4 cm", font=f, fill=NUIT, anchor="ma")
    return w, h


def dimensions(handle, titre, pieces, infos, mention=M_DIM):
    """pieces : liste de Piece posées côte à côte à la MÊME échelle (cm), + une carte bancaire."""
    img, dr, y0 = toile_vierge(titre, "Dimensions d'après la fiche Printful, schéma à l'échelle")
    zone_h = S - BANDE - y0 - 80 - 60 * len(infos) - 40
    marge = 70
    # échelle commune c (px du canevas par cm) ; ESPACE px réservés après chaque pièce pour les
    # étiquettes de cotes, GAUCHE px avant la première si son étiquette est à gauche.
    ESPACE = 180
    gauche = 170 if any(pos == "gauche" for *_, pos in pieces[0].cotes) else 0
    larg_cm = sum(p.img.width / p.px_cm for p in pieces) + CARTE[0]
    haut_cm = max(p.img.height / p.px_cm for p in pieces)
    dispo = S - 2 * marge - gauche - ESPACE * len(pieces)
    c = min(dispo / larg_cm, zone_h / haut_cm)
    x = marge + gauche + (dispo - c * larg_cm) / 2
    base = y0 + 30 + (zone_h + c * haut_cm) / 2   # bas commun, bloc centré verticalement
    f = F_GRAS(30)
    for p in pieces:
        k = c / p.px_cm
        w, h = int(p.img.width * k), int(p.img.height * k)
        poser(img, p, x, base - h, k, f)
        x += w + ESPACE
    cw, ch = carte(img, x, base - CARTE[1] * c - 120, c)
    yy = base + 50
    for t in infos:
        dr.text((S // 2, yy), t, font=F_TEXTE(32), fill=NUIT, anchor="mm")
        yy += 60
    return finir(img, mention, handle, f"{handle}-dimensions.jpg")


def toutes_dimensions(photos, affs):
    aff = affs[0]
    dm = mug_txt(0, "Maman de")
    dimensions("affiche-portrait-animal", "Affiche : 21 × 30 cm", [piece_affiche(photos, aff)],
               ["Format 21 × 30 cm (proche du A4), papier mat épais 189 g/m²", "Livrée sans cadre"], M_DIM)
    dimensions("toile-portrait-animal", "Toile : 20 × 25 cm (8 × 10 po)", [piece_toile(photos, aff)],
               ["Châssis en bois de 3,2 cm d'épaisseur, attaches de fixation fournies",
                "Toile en coton et polyester (d'après Printful)"])
    dimensions("mug-maman-de", "Mug 11 oz (environ 33 cl)", [piece_mug(photos, "blanc", dm)],
               ["Hauteur 9,6 cm, diamètre 8,2 cm", "Céramique blanche brillante, contenance 11 oz (environ 33 cl)"])
    dimensions("duo-mugs-maman-papa", "Duo : 2 mugs de 11 oz (environ 33 cl)",
               [piece_mug(photos, "blanc", dm), piece_mug(photos, "blanc", mug_txt(0, "Papa de"))],
               ["Chaque mug : hauteur 9,6 cm, diamètre 8,2 cm", "Céramique blanche brillante, 11 oz (environ 33 cl)"])
    pd = mp.portrait_mug_design(aff)
    dimensions("mug-portrait-animal", "Mug portrait 11 oz (environ 33 cl)",
               [piece_mug(photos, "rose", pd, 2025), piece_mug(photos, "noir", pd, 675)],
               ["Blanc intérieur rose : hauteur 9,6 cm, diamètre 8,3 cm", "Noir brillant : hauteur 9,8 cm, diamètre 8,5 cm"])
    dimensions("coffret-affiche-mug", "Coffret : affiche 21 × 30 cm + mug 11 oz",
               [piece_affiche(photos, aff), piece_mug(photos, "blanc", dm)],
               ["Affiche 21 × 30 cm, livrée sans cadre", "Mug : hauteur 9,6 cm, diamètre 8,2 cm (environ 33 cl)"])
    dimensions("coffret-toile-mug", "Coffret : toile 20 × 25 cm + mug 11 oz",
               [piece_toile(photos, aff), piece_mug(photos, "blanc", dm)],
               ["Toile 20,3 × 25,4 cm, châssis de 3,2 cm", "Mug : hauteur 9,6 cm, diamètre 8,2 cm (environ 33 cl)"])

# ---------------------------------------------------------------------------- (d) mug noir / blanc
def comparaison_mugs(photos):
    aff = affiche(1, "Caramel")
    pd = mp.portrait_mug_design(aff)
    noir = mp.trim(mug_noir_honnete(photos, pd, 675))
    rose = mp.trim(mp.mug(photos, "rose", pd, 2025))
    img, dr, y0 = toile_vierge("Mug noir ou blanc intérieur rose ?", "Le même design, deux rendus différents")
    marge, g = 50, 30
    cw = (S - 2 * marge - g) // 2
    bas = 1040
    for k, (m, titre, lignes) in enumerate([
            (noir, "Noir brillant", ["Imprimé sans encre blanche :", "les clairs ne ressortent pas,", "les couleurs sont plus sombres."]),
            (rose, "Blanc, intérieur rose", ["Couleurs les plus fidèles", "au design choisi.", "Notre conseil pour un portrait."])]):
        x = marge + k * (cw + g)
        dr.rounded_rectangle([x, y0 + 20, x + cw, bas + 300], 26, fill=CARTE_RGB)
        coller(img, sur_creme(m), (x + 20, y0 + 50, x + cw - 20, bas))
        dr.text((x + cw // 2, bas + 60), titre, font=F_TITRE(48), fill=NUIT, anchor="mm")
        for j, l in enumerate(lignes):
            dr.text((x + cw // 2, bas + 130 + j * 48), l, font=F_TEXTE(34), fill=NUIT, anchor="mm")
    dr.text((S // 2, bas + 360), "Rendu du mug noir estimé avec prudence : il sera confirmé sur une vraie commande.",
            font=F_TEXTE(28), fill=TERRA_FONCE, anchor="mm")
    dr.text((S // 2, bas + 410), "Exemple illustré : sur votre mug, c'est la photo de votre animal.",
            font=F_TEXTE(28), fill=NUIT, anchor="mm")
    return finir(img, M_COMP, "mug-portrait-animal", "mug-portrait-animal-noir-ou-blanc.jpg")

# ---------------------------------------------------------------------------- (e) avant / après
def avant_apres(handle, titre, apres, leg_apres, nom="Biscuit"):
    img, dr, y0 = toile_vierge(titre)
    pastille(dr, S // 2, y0 + 10, "Exemple illustré", fond=ROSE, couleur=NUIT, f=F_GRAS(34))
    top = y0 + 80
    marge = 50
    gw, dw = 600, S - 2 * marge - 600 - 120
    bas = S - BANDE - 230
    # avant : l'illustration
    dr.rounded_rectangle([marge, top, marge + gw, bas], 26, fill=CARTE_RGB)
    ill = ia.png(animal(nom)[0], gw - 80)
    msk = Image.new("L", ill.size, 0)
    ImageDraw.Draw(msk).rounded_rectangle([0, 0, ill.width, ill.height], 24, fill=255)
    yi = top + (bas - top - ill.height) // 2 - 30
    img.paste(ill.convert("RGB"), (marge + 40, yi), msk)
    dr.text((marge + gw // 2, yi + ill.height + 50), "Avant : la photo de votre animal", font=F_GRAS(30), fill=NUIT, anchor="mm")
    dr.text((marge + gw // 2, yi + ill.height + 92), "(ici, un dessin d'exemple)", font=F_TEXTE(28), fill=NUIT, anchor="mm")
    # flèche
    ax = marge + gw + 60
    ay = (top + bas) // 2
    dr.line([(ax - 40, ay), (ax + 30, ay)], fill=ROSE, width=14)
    dr.polygon([(ax + 50, ay), (ax + 18, ay - 30), (ax + 18, ay + 30)], fill=ROSE)
    # après : la maquette
    x2 = marge + gw + 120
    dr.rounded_rectangle([x2, top, x2 + dw, bas], 26, fill=CARTE_RGB)
    if isinstance(apres, list):  # coffret : la toile ou l'affiche en grand, le mug en dessous
        parts = [0.58, 0.42] if len(apres) == 2 else [1 / len(apres)] * len(apres)
        y = top + 20
        for a, part in zip(apres, parts):
            h = int((bas - top - 140) * part)
            coller(img, sur_creme(a), (x2 + 20, y, x2 + dw - 20, y + h - 10))
            y += h
    else:
        coller(img, sur_creme(apres), (x2 + 20, top + 20, x2 + dw - 20, bas - 120))
    dr.text((x2 + dw // 2, bas - 62), leg_apres, font=F_GRAS(30), fill=NUIT, anchor="mm")
    ecrire_paragraphe(dr, marge, bas + 40, "Avec votre vraie photo, le rendu dépend de sa qualité : on vous envoie un aperçu "
                      "avant impression, et on vous prévient si la photo ne convient pas.", F_TEXTE(30), S - 2 * marge,
                      centre=True)
    return finir(img, M_MAQ, handle, f"{handle}-avant-apres.jpg")


def tous_avant_apres(photos, affs, mugs_m):
    a0 = affs[0]
    avant_apres("affiche-portrait-animal", "De la photo à l'affiche", poster_m(photos, a0), "Après : l'affiche (maquette)")
    avant_apres("toile-portrait-animal", "De la photo à la toile", toile_m(photos, a0), "Après : la toile (maquette)")
    a1 = affiche(1, "Caramel")
    avant_apres("mug-portrait-animal", "De la photo au mug", mug_m(photos, "rose", mp.portrait_mug_design(a1), 2025),
                "Après : le mug (maquette)", nom="Caramel")
    avant_apres("coffret-affiche-mug", "De la photo au coffret", [poster_m(photos, a0), mugs_m[0]],
                "Après : affiche + mug (maquette)")
    avant_apres("coffret-toile-mug", "De la photo au coffret", [toile_m(photos, a0), mugs_m[0]],
                "Après : toile + mug (maquette)")


def main(photos):
    affs, mugs_m, _ = planches(photos)
    infographies()
    toutes_dimensions(photos, affs)
    comparaison_mugs(photos)
    tous_avant_apres(photos, affs, mugs_m)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--photos", default="/tmp/claude-0/s/037292072717/scratchpad/pfimg",
                    help="dossier des photos Printful des produits vierges (voir maquettes_printful.py)")
    main(ap.parse_args().photos)
