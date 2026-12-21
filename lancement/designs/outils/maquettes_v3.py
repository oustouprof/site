#!/usr/bin/env python3
"""Petite Truffe : visuels des 5 produits du catalogue v3 (maquettes sur les VRAIES photos Printful).

Produits (handles Shopify, un dossier chacun dans ../maquettes-printful/v3/) :
  affiche-portrait-animal-30x40   affiche 30 x 40 cm (Printful 268 / 8948), modèles 1 Arche, 2 Médaillon, 3 Géométrique
  housse-coussin-portrait-animal  housse de coussin 45 x 45 cm sans garnissage (Printful 89 / 4568)
  tote-bag-brode-maman-de         tote bag brodé « Maman de » coton naturel (Printful 1553 / 49323), modèles 1 Chien, 2 Chat, 3 Pattes
  plaid-portrait-animal           plaid 76 x 102 cm (Printful 395 / 22609)
  affiche-souvenir-animal         affiche souvenir 21 x 30 et 30 x 40 cm (Printful 268 / 8947, 8948), modèles 1 Étoiles, 2 Arc discret

Méthode (la même que maquettes_printful.py) : photo officielle Printful du produit VIERGE, champ
« image » de la variante dans l'API publique https://api.printful.com/products/{id} (sans clé),
puis notre fichier d'impression posé dessus avec l'ombrage de la photo. L'animal est un DESSIN fait
en code (illustrations_animaux.py : chien « Biscuit », chat « Caramel »), jamais une photo ni une
image IA. La broderie du tote est SIMULÉE (points et léger relief dessinés en code).
Plaid : Printful publie la même photo pour le 76 x 102 et le 127 x 152 cm (proportions 5:6) ; la
photo est ramenée en largeur aux proportions 3:4 du 76 x 102 cm pour ne pas déformer le design.

Usage :
  python3 maquettes_v3.py --telecharger            # télécharge les 5 photos Printful dans --photos
  python3 maquettes_v3.py [--photos DOSSIER]       # écrit les JPG + ../maquettes-printful/v3/INDEX.md
Sortie : JPG 1600 x 1600 px, moins de 300 Ko (qualité réduite automatiquement si besoin).
"""
import argparse, io, json, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import cairosvg
import petite_truffe_designs as d
import maquettes_printful as mp
import visuels_fiches_v2 as vf
import illustrations_animaux as ia
import souvenir as sv

OUT = os.path.join(mp.OUT, "v3")
S, BANDE = vf.S, vf.BANDE
MAX_OCTETS = 300 * 1024
PHOTOS_DEF = "/tmp/claude-0/s/037292072717/scratchpad/pfv3"
M_MAQ = "Maquette : photo du produit Printful + notre design (animal illustré, prénom d'exemple)"
M_INFO = "Maquette : infographie Petite Truffe, ce n'est pas une photo du produit"
NOTE_ILLU = "Exemple illustré : sur votre commande, c'est la photo de votre animal."

# photo -> (produit, variante) dans l'API publique Printful
SOURCES = {"raw_268_8947.jpg": (268, 8947), "raw_268_8948.jpg": (268, 8948), "raw_89_4568.jpg": (89, 4568),
           "raw_1553_49323.jpg": (1553, 49323), "raw_395_22609.jpg": (395, 22609)}

# Géométrie relevée sur les photos 700 x 1000 px (21/12/2026) : bords du produit (x0, y0, x1, y1)
AFF40 = dict(photo="raw_268_8948.jpg", box=(170, 383, 526, 857), crop=(30, 345, 670, 905))   # feuille 30 x 40
HOUSSE = dict(photo="raw_89_4568.jpg", box=(107, 258, 593, 736), cm=45.7)                    # 18 x 18 po
PLAID = dict(photo="raw_395_22609.jpg", box=(94, 187, 611, 815), cm=(76.2, 101.6))           # 30 x 40 po
TOTE = dict(photo="raw_1553_49323.jpg", corps=(118, 415, 578, 920), cm=(38, 42), centre=(348, 640))

NOMS = ["Arche", "Médaillon", "Géométrique"]
SLUGS = ["arche", "medaillon", "geometrique"]
ANIMAL = ["Biscuit", "Caramel", "Biscuit"]            # modèle -> animal d'exemple (le 2 montre un chat)
INDEX = {}                                          # handle -> [(fichier, texte alternatif)]


# ---------------------------------------------------------------------------- photos Printful
def telecharger(dossier):
    os.makedirs(dossier, exist_ok=True)
    for nom, (pid, vid) in SOURCES.items():
        js = subprocess.run(["curl", "-s", f"https://api.printful.com/products/{pid}"], capture_output=True, check=True).stdout
        url = next(v["image"] for v in json.loads(js)["result"]["variants"] if v["id"] == vid)
        subprocess.run(["curl", "-s", "-o", os.path.join(dossier, nom), url], check=True)
        print("téléchargé", nom, url)


def charger(photos, nom, ss=2):
    im = Image.open(os.path.join(photos, nom)).convert("RGB")
    return im.resize((im.width * ss, im.height * ss), Image.LANCZOS)


def lum(a):
    return a[..., 0] * 0.299 + a[..., 1] * 0.587 + a[..., 2] * 0.114


def poser(base, box, design, papier=False):
    """Pose design (RGB) sur la zone box de base (RGB, déjà sur-échantillonnée) avec l'ombrage de la
    photo. papier=True : masque de la feuille (les doigts restent devant) ; sinon masque du produit
    (fond blanc pur de la photo exclu)."""
    x0, y0, x1, y1 = box
    res = np.asarray(base).astype(np.float32).copy()
    reg = res[y0:y1, x0:x1]
    L = lum(reg)
    ref = np.percentile(L, 90)
    if papier:
        # feuille = pixels neutres (gris, même à l'ombre) et assez clairs ; la peau des doigts est
        # nettement plus rouge que bleue et reste au premier plan
        rb = reg[..., 0] - reg[..., 2]
        m = np.clip((22 - rb) / 10, 0, 1) * np.clip((L - 90) / 40, 0, 1)
    else:
        m = np.clip((253.5 - L) / 6, 0, 1)
    m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.0))).astype(np.float32)[..., None] / 255
    face = np.asarray(design.convert("RGB").resize((x1 - x0, y1 - y0), Image.LANCZOS)).astype(np.float32)
    shade = np.clip(L / ref, 0, 1.0)[..., None]
    spec = np.clip((L - ref) / (255 - ref + 1e-3), 0, 1)[..., None] * 0.35
    out = face * shade
    out = out + (255 - out) * spec
    res[y0:y1, x0:x1] = reg * (1 - m) + out * m
    im = Image.fromarray(res.clip(0, 255).astype(np.uint8))
    # zone du produit, gardée blanche par vf.sur_creme (fonds de design blancs : ce qui sera livré)
    prot = np.zeros((im.height, im.width), bool)
    prot[y0:y1, x0:x1] = True
    im.info["protege"] = prot
    return im


def _crop(im, box):
    """Recadre en gardant la zone protégée (info["protege"]) alignée."""
    out = im.crop(box)
    prot = im.info.get("protege")
    if prot is not None:
        x0, y0, x1, y1 = box
        p = np.zeros((y1 - y0, x1 - x0), bool)
        sx0, sy0, sx1, sy1 = max(x0, 0), max(y0, 0), min(x1, im.width), min(y1, im.height)
        p[sy0 - y0:sy1 - y0, sx0 - x0:sx1 - x0] = prot[sy0:sy1, sx0:sx1]
        out.info["protege"] = p
    return out


def _trim(im, pad):
    a = np.asarray(im.convert("L"))
    ys, xs = np.where(a < 250)
    return _crop(im, (max(xs.min() - pad, 0), max(ys.min() - pad, 0), min(xs.max() + pad, im.width), min(ys.max() + pad, im.height)))


# ---------------------------------------------------------------------------- designs (rendus)
_anim = {}
def animal_b64(nom):
    if nom not in _anim:
        _anim[nom] = ia.b64(ia.chien_svg() if nom == "Biscuit" else ia.chat_svg())
    return _anim[nom]


def rendu(svg, w, h, largeur):
    return d.render_png(svg, w, h, largeur).convert("RGB")


def design_affiche40(i):
    nom = ANIMAL[i]
    svg, *_ = d.affiche40_svg(d.AFF_MODELES[i][1], nom, "final", animal_b64(nom))
    return rendu(svg, d.A4W, d.A4H, 1200)


def design_housse(i):
    nom = ANIMAL[i]
    svg, *_ = d.HOUSSE_MODELES[i][1](nom, "final", animal_b64(nom))
    im = rendu(svg, d.HS, d.HS, 1425)
    c = int(d.HCOUTURE * 1425 / d.HS)             # la couture (75 px) n'est pas visible : on la retire
    return im.crop((c, c, im.width - c, im.height - c))


def design_plaid(i):
    nom = ANIMAL[i]
    svg, *_ = d.plaid_svg(i + 1, nom, "final", animal_b64(nom))
    return rendu(svg, d.PLW, d.PLH, 1200)


def design_souvenir(modele, taille, dates):
    nom = "Biscuit" if modele == 1 else "Caramel"
    n, dep = ("2011", "2025") if dates else (None, None)
    svg, *_ = d.souvenir_svg(modele, nom, "final", animal_b64(nom), n, dep, taille)
    w, h = (d.A4W, d.A4H) if taille == "30x40" else (d.AW, d.AH)
    return rendu(svg, w, h, 1200)


def broderie(modele, taille_px):
    nom = "Caramel" if modele == 2 else "Biscuit"
    svg, *_ = d.tote_svg(modele, nom)
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(), output_width=taille_px,
                                                  output_height=taille_px))).convert("RGBA")


# ---------------------------------------------------------------------------- produits (maquettes)
def m_affiche40(photos, design, serre=True):
    base = charger(photos, AFF40["photo"])
    im = poser(base, tuple(v * 2 for v in AFF40["box"]), design, papier=True)
    c = AFF40["crop"] if not serre else (120, 360, 575, 880)
    return _crop(im, tuple(v * 2 for v in c))


def m_affiche21(photos, design):
    """Affiche 21 x 30 sur la photo Printful 268 / 8947 (géométrie de maquettes_printful.POSTER),
    avec le même masque papier / doigts que le 30 x 40, cadrage serré comme visuels_fiches_v2."""
    g = mp.POSTER
    base = charger(photos, g["photo"])
    im = poser(base, tuple(v * 2 for v in (g["x0"], g["y0"], g["x1"], g["y1"])), design, papier=True)
    return _crop(im, tuple(v * 2 for v in (165, 405, 525, 835)))


def m_housse(photos, design):
    base = charger(photos, HOUSSE["photo"])
    im = poser(base, tuple(v * 2 for v in HOUSSE["box"]), design)
    return _trim(im, 40)


def plaid_base(photos):
    """Photo Printful ramenée aux proportions 3:4 du plaid 76 x 102 cm (largeur réduite)."""
    base = Image.open(os.path.join(photos, PLAID["photo"])).convert("RGB")
    x0, y0, x1, y1 = PLAID["box"]
    f = ((y1 - y0) * 0.75) / (x1 - x0)
    base = base.resize((round(base.width * f), base.height), Image.LANCZOS)
    box = (round(x0 * f), y0, round(x1 * f), y1)
    return base.resize((base.width * 2, base.height * 2), Image.LANCZOS), tuple(v * 2 for v in box)


def m_plaid(photos, design):
    base, box = plaid_base(photos)
    return _trim(poser(base, box, design), 40), box


def simuler_broderie(base, emb, cx, cy):
    """Broderie simulée : texture de points en biais, ombre portée et liseré clair (léger relief),
    couleur du fil modulée par l'ombrage du tissu."""
    a = np.asarray(emb).astype(np.float32)
    al = a[..., 3] / 255
    rgb = a[..., :3]
    h, w = al.shape
    yy, xx = np.mgrid[0:h, 0:w]
    tex = 0.86 + 0.14 * (0.5 + 0.5 * np.sin((xx * 0.8 + yy) * 2 * np.pi / 4.2))
    up = np.roll(np.roll(al, 2, 0), 2, 1)                     # alpha décalé vers le bas-droite
    reflet = np.clip(al - up, 0, 1)[..., None]               # bords haut-gauche : plus clairs
    creux = np.clip(up - al, 0, 1)[..., None]
    ombre = np.asarray(Image.fromarray((al * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3)))
    ombre = np.roll(np.roll(ombre.astype(np.float32) / 255, 4, 0), 3, 1)
    res = np.asarray(base).astype(np.float32).copy()
    x0, y0 = int(cx - w / 2), int(cy - h / 2)
    reg = res[y0:y0 + h, x0:x0 + w]
    L = lum(reg)
    shade = np.clip(L / np.percentile(L, 80), 0.85, 1.03)[..., None]
    fil = rgb * tex[..., None] * shade
    fil = fil + (255 - fil) * reflet * 0.45 - fil * creux * 0.3
    reg = reg * (1 - 0.28 * ombre[..., None] * (1 - al[..., None]))
    res[y0:y0 + h, x0:x0 + w] = reg * (1 - al[..., None]) + fil * al[..., None]
    return Image.fromarray(res.clip(0, 255).astype(np.uint8))


def m_tote(photos, modele, ss=4):
    base = charger(photos, TOTE["photo"], ss)
    px_cm = (TOTE["corps"][2] - TOTE["corps"][0]) / TOTE["cm"][0]
    t = int(round(d.BS / d.BDPI * 2.54 * px_cm * ss))       # 1200 px à 300 dpi = 10,16 cm
    cx, cy = (v * ss for v in TOTE["centre"])
    return simuler_broderie(base, broderie(modele, t), cx, cy), ss, t


# ---------------------------------------------------------------------------- mise en page
def entete(titre, sous_titre=None):
    """Comme visuels_fiches_v2.toile_vierge, mais le titre rétrécit s'il est trop long."""
    img = Image.new("RGB", (S, S), vf.CREME_RGB)
    dr = ImageDraw.Draw(img)
    f = vf.F_TITRE(62)
    while f.getlength(titre) > S - 120:
        f = vf.F_TITRE(f.size - 2)
    dr.text((S // 2, 92), titre, font=f, fill=vf.NUIT, anchor="mm")
    if sous_titre:
        dr.text((S // 2, 158), sous_titre, font=vf.F_TEXTE(32), fill=vf.NUIT, anchor="mm")
        return img, dr, 200
    return img, dr, 150


def finir(img, mention, handle, nom, alt):
    assert 80 <= len(alt) <= 160 and alt.endswith("(maquette Petite Truffe)"), (len(alt), alt)
    dr = ImageDraw.Draw(img)
    dr.rectangle([0, S - BANDE, S, S], fill=vf.NUIT)
    f = vf.F_TEXTE(26)
    while f.getlength(mention) > S - 60:
        f = vf.F_TEXTE(f.size - 1)
    dr.text((S // 2, S - BANDE // 2), mention, font=f, fill=vf.BLANC, anchor="mm")
    p = os.path.join(OUT, handle, nom)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    for q in (88, 84, 80, 76, 72, 68, 64, 60, 55, 50):
        buf = io.BytesIO()
        img.convert("RGB").save(buf, "JPEG", quality=q, optimize=True, progressive=True)
        if buf.tell() <= MAX_OCTETS:
            break
    open(p, "wb").write(buf.getvalue())
    INDEX.setdefault(handle, []).append((nom, alt))
    print(f"écrit {os.path.relpath(p, d.ROOT)} ({buf.tell() // 1024} Ko, qualité {q})")


def maquette(handle, nom, titre, sous_titre, piece, alt, lignes=(), note=NOTE_ILLU, mention=M_MAQ, couleur_note=None):
    img, dr, y0 = entete(titre, sous_titre)
    bas = S - BANDE - 40 - 52 * len(lignes) - (56 if note else 0)
    dr.rounded_rectangle([60, y0 + 20, S - 60, bas], 28, fill=vf.CARTE_RGB)
    vf.coller(img, vf.sur_creme(piece), (90, y0 + 45, S - 90, bas - 25))
    y = bas + 48
    for l in lignes:
        dr.text((S // 2, y), l, font=vf.F_GRAS(32), fill=vf.NUIT, anchor="mm")
        y += 52
    if note:
        dr.text((S // 2, y + 4), note, font=vf.F_TEXTE(28), fill=couleur_note or vf.TERRA_FONCE, anchor="mm")
    finir(img, mention, handle, nom, alt)


def crop_blanc(img, box):
    """Recadre en complétant de blanc ce qui dépasse de la photo (fond blanc pur des photos Printful)."""
    x0, y0, x1, y1 = box
    out = Image.new("RGB", (x1 - x0, y1 - y0), (255, 255, 255))
    out.paste(img.crop((max(x0, 0), max(y0, 0), min(x1, img.width), min(y1, img.height))), (max(-x0, 0), max(-y0, 0)))
    return out


def cote_img(img, px_cm, cotes, infos, handle, nom, titre, sous_titre, alt, carte=True, mention=M_MAQ):
    """Image de dimensions : photo (avec cotes en px de la photo) + carte bancaire à la même échelle."""
    canvas, dr, y0 = entete(titre, sous_titre)
    zone_h = S - BANDE - y0 - 70 - 58 * len(infos)
    piece = vf.Piece(img, px_cm, cotes)
    larg_cm = img.width / px_cm + (vf.CARTE[0] + 3 if carte else 0)
    c = min((S - 2 * 80 - 200) / larg_cm, zone_h / (img.height / px_cm))
    k = c / px_cm
    w, h = int(img.width * k), int(img.height * k)
    x = (S - (w + (vf.CARTE[0] * c + 200 if carte else 0))) / 2
    yb = y0 + 30 + (zone_h + h) / 2
    vf.poser(canvas, piece, x, yb - h, k, vf.F_GRAS(30))
    if carte:
        vf.carte(canvas, x + w + 200, yb - vf.CARTE[1] * c - 110, c)
    yy = yb + 50
    for t in infos:
        dr.text((S // 2, yy), t, font=vf.F_TEXTE(31), fill=vf.NUIT, anchor="mm")
        yy += 58
    finir(canvas, mention, handle, nom, alt)


def ombre_portee(img, piece, x, y, r=14):
    sh = Image.new("RGBA", (piece.width + 80, piece.height + 80), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle([40, 40, piece.width + 40, piece.height + 40], fill=(27, 42, 74, 60))   # ombre bleu nuit
    sh = sh.filter(ImageFilter.GaussianBlur(r))
    img.paste(sh, (int(x) - 30, int(y) - 28), sh)
    img.paste(piece, (int(x), int(y)))


def comparaison_tailles(handle, nom, titre, d21, d40, infos, alt):
    """Deux affiches dessinées à la même échelle (cm), avec cotes et carte bancaire. Infographie."""
    img, dr, y0 = entete(titre, "Schéma à l'échelle : même modèle, deux formats")
    c = 19.0                                     # px par cm
    zone_bas = S - BANDE - 70 - 56 * len(infos)
    w21, h21, w40, h40 = 21 * c, 30 * c, 30 * c, 40 * c
    cw = vf.CARTE[0] * c
    gap = 190                                    # place pour la cote verticale à droite de chaque affiche
    x = (S - (w21 + w40 + cw + 2 * gap)) / 2
    base = zone_bas - 120
    f = vf.F_GRAS(30)
    for (wd, hd, des, lw, lh, leg) in [(w21, h21, d21, "21 cm", "30 cm", "21 × 30 cm"),
                                       (w40, h40, d40, "30 cm", "40 cm", "30 × 40 cm")]:
        p = des.resize((int(wd), int(hd)), Image.LANCZOS)
        ombre_portee(img, p, x, base - hd)
        vf.fleche(dr, (x, base - hd - 30), (x + wd, base - hd - 30), lw, f, k=1.6)
        vf.fleche(dr, (x + wd + 34, base - hd), (x + wd + 34, base), lh, f, k=1.6, vertical=True, pos="droite")
        dr.text((x + wd / 2, base + 50), leg, font=vf.F_TITRE(40), fill=vf.NUIT, anchor="mm")
        x += wd + gap
    vf.carte(img, x, base - vf.CARTE[1] * c - 60, c)
    yy = zone_bas + 10
    for t in infos:
        dr.text((S // 2, yy), t, font=vf.F_TEXTE(31), fill=vf.NUIT, anchor="mm")
        yy += 56
    finir(img, M_INFO, handle, nom, alt)


# ---------------------------------------------------------------------------- 1. affiche 30 x 40
def affiche_30x40(photos):
    h = "affiche-portrait-animal-30x40"
    alts = [
        "Affiche portrait animal personnalisée 30 × 40 cm, modèle Arche avec un chien illustré et le prénom Biscuit, tenue à deux mains (maquette Petite Truffe)",
        "Affiche portrait animal personnalisée 30 × 40 cm, modèle Médaillon sur fond bleu nuit avec un chat roux illustré et le prénom Caramel (maquette Petite Truffe)",
        "Affiche portrait animal personnalisée 30 × 40 cm, modèle Géométrique avec un chien illustré et le prénom BISCUIT en capitales (maquette Petite Truffe)",
    ]
    for i in range(3):
        des = design_affiche40(i)
        maquette(h, f"affiche-30x40-modele-{i+1}-{SLUGS[i]}.jpg", f"Affiche 30 × 40 cm · Modèle {i+1} {NOMS[i]}",
                 f"Prénom d'exemple : {ANIMAL[i]}", m_affiche40(photos, des), alts[i])
    d21 = rendu(d.aff_arche("Biscuit", "final", animal_b64("Biscuit"))[0], d.AW, d.AH, 900)
    comparaison_tailles(h, "affiche-30x40-comparaison-tailles.jpg", "Affiche : 21 × 30 cm ou 30 × 40 cm ?",
                        d21, design_affiche40(0),
                        ["30 × 40 cm : presque deux fois la surface du 21 × 30 cm (1 200 cm² contre 630 cm²)",
                         "Même papier mat épais 189 g/m², livrée sans cadre"],
                        "Schéma à l'échelle comparant l'affiche portrait animal 21 × 30 cm et 30 × 40 cm, modèle Arche, à côté d'une carte bancaire (maquette Petite Truffe)")


# ---------------------------------------------------------------------------- 2. housse
def coussin_dessin(w):
    """Dessin simple d'un coussin intérieur (garnissage), barré : il n'est pas fourni."""
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">'
           f'<path d="M40 60 C120 40 280 40 360 60 C380 140 380 260 360 340 C280 360 120 360 40 340 C20 260 20 140 40 60 Z" '
           f'fill="#FFFFFF" stroke="{vf.NUIT}" stroke-width="5" stroke-dasharray="14 10"/>'
           f'<path d="M120 120 C160 150 240 150 280 120 M120 280 C160 250 240 250 280 280" fill="none" stroke="#C9CED8" stroke-width="5"/>'
           f'<path d="M60 60 L340 340 M340 60 L60 340" stroke="{vf.ROSE}" stroke-width="22" stroke-linecap="round"/></svg>')
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(), output_width=w, output_height=w))).convert("RGBA")


def housse(photos):
    h = "housse-coussin-portrait-animal"
    sous = "Housse seule : le coussin intérieur n'est pas fourni"
    alts = [
        "Housse de coussin 45 × 45 cm personnalisée, modèle Arche avec un chien illustré et le prénom Biscuit, posée à plat, sans coussin (maquette Petite Truffe)",
        "Housse de coussin 45 × 45 cm personnalisée, modèle Médaillon sur fond bleu nuit avec un chat roux illustré et le prénom Caramel (maquette Petite Truffe)",
        "Housse de coussin 45 × 45 cm personnalisée, modèle Géométrique avec un chien illustré et le prénom BISCUIT en capitales (maquette Petite Truffe)",
    ]
    pieces = [m_housse(photos, design_housse(i)) for i in range(3)]
    maquette(h, "housse-modele-1-arche.jpg", "Housse de coussin 45 × 45 cm · Modèle 1 Arche", sous, pieces[0], alts[0])
    # image « housse seule »
    img, dr, y0 = entete("Housse seule", "Le coussin intérieur n'est pas fourni")
    marge, g = 60, 40
    cw = (S - 2 * marge - g) // 2
    top = y0 + 30
    bas = top + cw + 120
    for k in range(2):
        x = marge + k * (cw + g)
        dr.rounded_rectangle([x, top, x + cw, bas], 28, fill=vf.CARTE_RGB)
    vf.coller(img, vf.sur_creme(pieces[0]), (marge + 25, top + 25, marge + cw - 25, bas - 145))
    ill = coussin_dessin(cw - 200)
    vf.coller(img, ill, (marge + cw + g + 100, top + 70, S - marge - 100, bas - 170))
    vf.legende(dr, marge + cw // 2, bas - 92, ["Vous recevez", "la housse 45 × 45 cm imprimée"])
    vf.legende(dr, marge + cw + g + cw // 2, bas - 92, ["Non fourni", "le coussin intérieur (dessin), à prévoir"])
    vf.pastille(dr, S // 2, bas + 75, "Housse seule : coussin intérieur non fourni", fond=vf.NUIT, f=vf.F_GRAS(38))
    vf.ecrire_paragraphe(dr, marge, bas + 150, "Glissez votre propre coussin de 45 × 45 cm par la fermeture éclair "
                         "dissimulée.", vf.F_TEXTE(31), S - 2 * marge, centre=True)
    finir(img, M_MAQ, h, "housse-seule-coussin-non-fourni.jpg",
          "Housse de coussin personnalisée seule : à gauche la housse 45 × 45 cm imprimée, à droite un coussin intérieur barré, non fourni (maquette Petite Truffe)")
    for i in (1, 2):
        maquette(h, f"housse-modele-{i+1}-{SLUGS[i]}.jpg", f"Housse de coussin 45 × 45 cm · Modèle {i+1} {NOMS[i]}",
                 sous, pieces[i], alts[i])
    # dimensions (photo pleine, cotes sur les bords de la housse)
    base = poser(charger(photos, HOUSSE["photo"]), tuple(v * 2 for v in HOUSSE["box"]), design_housse(0))
    x0, y0b, x1, y1 = (v * 2 for v in HOUSSE["box"])
    crop = (x0 - 70, y0b - 90, x1 + 200, y1 + 40)
    im = crop_blanc(base, crop)
    ox, oy = crop[0], crop[1]
    px_cm = (x1 - x0) / HOUSSE["cm"]
    cotes = [("h", (x0 - ox, y0b - oy - 45), (x1 - ox, y0b - oy - 45), "45 cm", "centre"),
             ("v", (x1 - ox + 55, y0b - oy), (x1 - ox + 55, y1 - oy), "45 cm", "droite")]
    cote_img(im, px_cm, cotes, ["18 × 18 po (45,7 cm) d'après Printful, pour un coussin intérieur de 45 × 45 cm",
                                "100 % polyester 250 g/m², fermeture éclair dissimulée",
                                "Recto imprimé, verso de couleur unie assortie, lavable en machine"],
             h, "housse-dimensions.jpg", "Housse de coussin : 45 × 45 cm", sous,
             "Dimensions de la housse de coussin personnalisée : 45 × 45 cm, comparée à une carte bancaire à la même échelle, coussin non fourni (maquette Petite Truffe)")


# ---------------------------------------------------------------------------- 3. tote brodé
def tote(photos):
    h = "tote-bag-brode-maman-de"
    noms = ["Chien", "Chat", "Pattes"]
    sous = "Broderie « Maman de » + prénom, 2 couleurs de fil"
    note = "Broderie simulée sur la photo : le relief réel des points peut varier."
    alts = [
        "Tote bag en coton naturel brodé d'une silhouette de chien rose, de « Maman de » en rose et du prénom Biscuit en bleu marine (maquette Petite Truffe)",
        "Tote bag en coton naturel brodé d'une silhouette de chat bleu marine, de « Maman de » en rose et du prénom Caramel en bleu marine (maquette Petite Truffe)",
        "Tote bag en coton naturel brodé de trois empreintes de pattes roses, de « Maman de » en rose et du prénom Biscuit en bleu marine (maquette Petite Truffe)",
    ]
    rendus = []
    for m in (1, 2, 3):
        im, ss, t = m_tote(photos, m)
        rendus.append((im, ss, t))
        x0, y0, x1, y1 = TOTE["corps"]
        # corps du sac et départ des anses : cadrage resserré (22/12/2026) pour une broderie plus lisible en vignette
        piece = im.crop((105 * ss, 345 * ss, 591 * ss, 930 * ss))
        maquette(h, f"tote-modele-{m}-{noms[m-1].lower()}.jpg", f"Tote bag brodé « Maman de » · Modèle {m} {noms[m-1]}",
                 sous, piece, alts[m - 1], note=note)
    # gros plan sur la broderie du modèle 1
    im, ss, t = rendus[0]
    cx, cy = (v * ss for v in TOTE["centre"])
    r = int(t * 0.85)
    maquette(h, "tote-broderie-gros-plan.jpg", "Gros plan sur la broderie", "Modèle 1 Chien, environ 10 × 10 cm",
             im.crop((cx - r, cy - r, cx + r, cy + r)),
             "Gros plan sur la broderie du tote : silhouette de chien et « Maman de » en fil rose, prénom Biscuit en fil bleu marine, coton naturel (maquette Petite Truffe)",
             note=note)
    # dimensions
    ss = 2
    base = simuler_broderie(charger(photos, TOTE["photo"], ss), broderie(1, int(t * ss / 4)), *(v * ss for v in TOTE["centre"]))
    x0, y0, x1, y1 = (v * ss for v in TOTE["corps"])
    crop = (x0 - 90, 60 * ss, x1 + 230, y1 + 30)
    ox, oy = crop[0], crop[1]
    px_cm = (x1 - x0) / TOTE["cm"][0]
    ecx, ecy = (v * ss for v in TOTE["centre"])
    e = t * ss / 4 / 2
    cotes = [("h", (x0 - ox, y0 - oy - 40), (x1 - ox, y0 - oy - 40), "38 cm", "centre"),
             ("v", (x1 - ox + 60, y0 - oy), (x1 - ox + 60, y1 - oy), "42 cm", "droite"),
             ("h", (ecx - e - ox, ecy + e + 55 - oy), (ecx + e - ox, ecy + e + 55 - oy), "≈ 10 cm", "centre")]
    cote_img(crop_blanc(base, crop), px_cm, cotes, ["Tote 38 × 42 cm, anses de 67 cm, contenance 10 litres",
                                            "100 % coton naturel 140 g/m² (d'après Printful)",
                                            "Broderie sur le devant, environ 10 × 10 cm"],
             h, "tote-dimensions.jpg", "Tote bag : 38 × 42 cm", "Dimensions d'après la fiche Printful, schéma à l'échelle",
             "Dimensions du tote bag brodé « Maman de » : 38 × 42 cm, anses de 67 cm, broderie d'environ 10 cm, à côté d'une carte bancaire (maquette Petite Truffe)")


# ---------------------------------------------------------------------------- 4. plaid
def plaid(photos):
    h = "plaid-portrait-animal"
    sous = "Imprimé sur une face, verso blanc"
    alts = [
        "Plaid personnalisé 76 × 102 cm étendu à plat, modèle Arche avec un chien illustré et le prénom Biscuit sur fond blanc (maquette Petite Truffe)",
        "Plaid personnalisé 76 × 102 cm étendu à plat, modèle Médaillon sur fond bleu nuit avec un chat roux illustré et le prénom Caramel (maquette Petite Truffe)",
        "Plaid personnalisé 76 × 102 cm étendu à plat, modèle Géométrique avec un chien illustré et le prénom BISCUIT en capitales (maquette Petite Truffe)",
    ]
    for i in range(3):
        piece, _ = m_plaid(photos, design_plaid(i))
        maquette(h, f"plaid-modele-{i+1}-{SLUGS[i]}.jpg", f"Plaid 76 × 102 cm · Modèle {i+1} {NOMS[i]}",
                 sous, piece, alts[i])
    base, box = plaid_base(photos)
    full = poser(base, box, design_plaid(1))
    x0, y0, x1, y1 = box
    crop = (x0 - 70, y0 - 90, x1 + 230, y1 + 30)
    ox, oy = crop[0], crop[1]
    px_cm = (x1 - x0) / PLAID["cm"][0]
    cotes = [("h", (x0 - ox, y0 - oy - 45), (x1 - ox, y0 - oy - 45), "76 cm", "centre"),
             ("v", (x1 - ox + 60, y0 - oy), (x1 - ox + 60, y1 - oy), "102 cm", "droite")]
    cote_img(crop_blanc(full, crop), px_cm, cotes, ["30 × 40 po (76 × 102 cm) : un petit plaid, pas une couverture de lit",
                                            "Polyester toucher soyeux, impression sur une face, verso blanc",
                                            "Lavable en machine (d'après Printful)"],
             h, "plaid-dimensions.jpg", "Plaid : 76 × 102 cm", "Dimensions d'après la fiche Printful, schéma à l'échelle",
             "Dimensions du plaid personnalisé : 76 × 102 cm, modèle Médaillon, comparé à une carte bancaire à la même échelle (maquette Petite Truffe)")


# ---------------------------------------------------------------------------- 5. affiche souvenir
def souvenir(photos):
    h = "affiche-souvenir-animal"
    note = "Exemple illustré : sur votre affiche, ce sera la photo de votre compagnon."
    cas = [(1, "30x40", True,
            "Affiche souvenir 30 × 40 cm, modèle Étoiles : chien illustré, prénom Biscuit, dates 2011 – 2025 et « Pour toujours dans nos cœurs » (maquette Petite Truffe)"),
           (2, "21x30", False,
            "Affiche souvenir 21 × 30 cm, modèle Arc discret : chat roux illustré en médaillon sous un arc pâle, prénom Caramel, sans dates (maquette Petite Truffe)"),
           (1, "21x30", False,
            "Affiche souvenir 21 × 30 cm, modèle Étoiles sans dates : chien illustré, prénom Biscuit et « Pour toujours dans nos cœurs » (maquette Petite Truffe)"),
           (2, "30x40", True,
            "Affiche souvenir 30 × 40 cm, modèle Arc discret : chat roux illustré, prénom Caramel et dates 2011 – 2025 sur fond rose très pâle (maquette Petite Truffe)")]
    for modele, taille, dates, alt in cas:
        slug, nom, _ = sv.MODELES[modele]
        des = design_souvenir(modele, taille, dates)
        piece = m_affiche40(photos, des) if taille == "30x40" else m_affiche21(photos, des)
        t = "30 × 40 cm" if taille == "30x40" else "21 × 30 cm"
        maquette(h, f"souvenir-modele-{modele}-{slug}-{taille}.jpg", f"Affiche souvenir {t} · Modèle {modele} {nom}",
                 "Dates facultatives (ex. « 2011 – 2025 »)" if dates else "Version sans dates",
                 piece, alt, note=note, couleur_note=vf.NUIT)   # ton sobre : bleu nuit, pas de couleur vive
    comparaison_tailles(h, "souvenir-comparaison-tailles.jpg", "Affiche souvenir : deux formats",
                        design_souvenir(1, "21x30", True), design_souvenir(1, "30x40", True),
                        ["21 × 30 cm (proche de l'A4) ou 30 × 40 cm, papier mat épais 189 g/m²",
                         "Livrée sans cadre"],
                        "Schéma à l'échelle de l'affiche souvenir modèle Étoiles en 21 × 30 cm et en 30 × 40 cm, à côté d'une carte bancaire (maquette Petite Truffe)")


# ---------------------------------------------------------------------------- INDEX.md
TITRES = {"affiche-portrait-animal-30x40": "Affiche portrait 30 × 40 cm (nouvelle taille, Printful 268 / 8948)",
          "housse-coussin-portrait-animal": "Housse de coussin 45 × 45 cm, sans garnissage (Printful 89 / 4568)",
          "tote-bag-brode-maman-de": "Tote bag brodé « Maman de » coton naturel (Printful 1553 / 49323)",
          "plaid-portrait-animal": "Plaid 76 × 102 cm (Printful 395 / 22609)",
          "affiche-souvenir-animal": "Affiche souvenir « Pour toujours dans nos cœurs » 21 × 30 / 30 × 40 cm (Printful 268 / 8947, 8948)"}


def ecrire_index():
    l = ["# Visuels des fiches produits, v3 (21/12/2026)", "",
         "Généré par `designs/outils/maquettes_v3.py` (photos Printful : `--telecharger`, puis `--photos`). "
         "JPG 1600 × 1600 px, tous sous 300 Ko. **Rien n'est envoyé dans Shopify.**", "",
         "- Produits : **photos officielles Printful des produits vierges** (champ `image` de la variante, API publique), "
         "avec notre design posé dessus ; aucune image générée par IA.",
         "- Animal : **dessin fait en code** (`illustrations_animaux.py`, chien « Biscuit », chat « Caramel »), jamais une photo.",
         "- Mention en bas de chaque image : « Maquette : photo du produit Printful + notre design (animal illustré, prénom d'exemple) » ; "
         "infographies : « Maquette : infographie Petite Truffe, ce n'est pas une photo du produit ».",
         "- Tote : broderie **simulée** (points et relief dessinés en code), signalé sur l'image.",
         "- Plaid : Printful publie la même photo pour le 76 × 102 et le 127 × 152 cm ; elle est ramenée en largeur "
         "aux proportions du 76 × 102 cm (3:4) pour ne pas déformer le design.",
         "- Aucune mention de Noël, de date de livraison ni de promesse santé ou sécurité.", "",
         "Ordre = ordre conseillé sur la fiche (image principale en premier). Chemins relatifs à ce dossier.", ""]
    for handle, fichiers in INDEX.items():
        l += ["---", "", f"## {handle}", "", f"{TITRES[handle]} : {len(fichiers)} images", "",
              "| # | Fichier | Texte alternatif proposé |", "|---|---|---|"]
        for k, (f, alt) in enumerate(fichiers, 1):
            l.append(f"| {k} | `{handle}/{f}` | {alt} |")
        l.append("")
    open(os.path.join(OUT, "INDEX.md"), "w", encoding="utf-8").write("\n".join(l) + "\n")
    print("écrit", os.path.relpath(os.path.join(OUT, "INDEX.md"), d.ROOT))


def main(photos):
    affiche_30x40(photos)
    housse(photos)
    tote(photos)
    plaid(photos)
    souvenir(photos)
    ecrire_index()


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Maquettes v3 (affiche 30x40, housse, tote brodé, plaid, affiche souvenir)")
    ap.add_argument("--photos", default=PHOTOS_DEF, help="dossier des photos Printful des produits vierges")
    ap.add_argument("--telecharger", action="store_true", help="télécharger d'abord les photos depuis l'API publique Printful")
    a = ap.parse_args()
    if a.telecharger:
        telecharger(a.photos)
    main(a.photos)
