"""Visuels publicitaires BIENVENUE10 (brouillons, rien n'est publié).

Formats : 1080 x 1350 (fil Instagram/Facebook) et 1080 x 1920 (stories, Reels, TikTok).
Source : maquettes Petite Truffe (photo officielle du produit Printful + notre design,
animal illustré, prénom d'exemple). Chaque visuel porte la mention « maquette ».
Usage : python3 pubs/outils/visuels_bienvenue10.py  (depuis lancement/)
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

RACINE = Path(__file__).resolve().parents[2]
SORTIE = RACINE / "pubs" / "visuels-bienvenue10"
POLICES = RACINE / "boutique" / "maquette" / "fonts"
M = RACINE / "designs" / "maquettes-printful"
# Palette A (22/12/2026) : fond blanc, bleu nuit (texte, bandeau), gris (texte secondaire).
# Jamais de texte rose sur blanc. L'ancienne crème/terracotta/sauge est abandonnée.
BLANC, NUIT, ROSE, ROSE_PALE, GRIS = "#FFFFFF", "#1B2A4A", "#E8A0B4", "#FCEFF3", "#5B6475"

CREAS = [
    ("01-affiche-30x40", M / "v3/affiche-portrait-animal-30x40/affiche-30x40-modele-1-arche.jpg",
     "Son portrait, en grand", "Affiche 30 × 40 cm avec sa photo et son prénom"),
    ("02-housse-coussin", M / "v3/housse-coussin-portrait-animal/housse-modele-2-medaillon.jpg",
     "Sa place sur le canapé", "Housse de coussin 45 × 45 cm à son portrait"),
    ("03-plaid", M / "v3/plaid-portrait-animal/plaid-modele-1-arche.jpg",
     "Le plaid des soirées câlins", "Plaid 76 × 102 cm à son portrait"),
    ("04-tote-brode", M / "v3/tote-bag-brode-maman-de/tote-broderie-gros-plan.jpg",
     "Maman de… et fière de l’être", "Tote bag brodé à son prénom"),
    ("05-mug-maman-de", M / "mug-maman-de/mug-maman-de-modele-1.jpg",
     "Le mug de sa maman préférée", "Mug « Maman de » à son prénom, sans photo à envoyer"),
]

def police(nom, taille):
    return ImageFont.truetype(str(POLICES / nom), taille)

def recadre(chemin):
    im = Image.open(chemin).convert("RGB")
    w, h = im.size
    if "v3" in str(chemin):  # retire le titre du haut et le bandeau du bas des fiches
        im = im.crop((int(w * .035), int(h * .14), int(w * .965), int(h * .905)))
    else:  # maquettes v1 : retire la légende du haut et le bandeau noir du bas
        im = im.crop((0, int(h * .05), w, int(h * .93)))
    return im

def centre(d, y, texte, f, couleur, largeur):
    l = d.textlength(texte, font=f)
    d.text(((largeur - l) / 2, y), texte, font=f, fill=couleur)

def coupe(d, texte, f, max_l):
    mots, lignes, cur = texte.split(), [], ""
    for m in mots:
        t = (cur + " " + m).strip()
        if d.textlength(t, font=f) <= max_l:
            cur = t
        else:
            lignes.append(cur); cur = m
    lignes.append(cur)
    return lignes

def visuel(nom, src, titre, sous_titre, L, H):
    fond = Image.new("RGB", (L, H), BLANC)
    d = ImageDraw.Draw(fond)
    logo = Image.open(RACINE / "marque/logo.png").convert("RGBA")
    lw = 360
    logo = logo.resize((lw, int(logo.height * lw / logo.width)))
    y = 48 if H < 1600 else 110
    fond.paste(logo, ((L - lw) // 2, y), logo)
    y += logo.height + (30 if H < 1600 else 60)
    ft = police("Fraunces-600.ttf", 64 if H < 1600 else 78)
    for ligne in coupe(d, titre, ft, L - 120):
        centre(d, y, ligne, ft, NUIT, L); y += int(ft.size * 1.15)
    fs = police("Inter-Regular.otf", 32 if H < 1600 else 38)
    for ligne in coupe(d, sous_titre, fs, L - 140):
        centre(d, y + 6, ligne, fs, GRIS, L); y += int(fs.size * 1.3)
    y += (22 if H < 1600 else 48)
    bas = 300 if H < 1600 else 520
    dispo = H - y - bas
    im = recadre(src)
    ech = min((L - 120) / im.width, dispo / im.height)
    im = im.resize((int(im.width * ech), int(im.height * ech)))
    masque = Image.new("L", im.size, 0)
    ImageDraw.Draw(masque).rounded_rectangle((0, 0, im.width, im.height), 28, fill=255)
    fond.paste(im, ((L - im.width) // 2, y), masque)
    y += im.height + (26 if H < 1600 else 50)
    # bandeau du code
    bh = 150 if H < 1600 else 200
    d.rounded_rectangle((60, y, L - 60, y + bh), 26, fill=NUIT)
    f1 = police("Fraunces-600.ttf", 48 if H < 1600 else 60)
    f2 = police("Inter-SemiBold.otf", 30 if H < 1600 else 36)
    centre(d, y + (22 if H < 1600 else 30), "−10 % sur votre 1re commande", f1, BLANC, L)
    centre(d, y + (88 if H < 1600 else 120), "avec le code BIENVENUE10", f2, BLANC, L)
    y += bh + (22 if H < 1600 else 40)
    fp = police("Inter-Regular.otf", 22 if H < 1600 else 26)
    for t in ("Une fois par client, non cumulable · Livraison incluse en France",
              "Maquette : produit Printful + notre design, animal illustré et prénom d’exemple"):
        centre(d, y, t, fp, GRIS, L); y += fp.size + 10
    SORTIE.mkdir(parents=True, exist_ok=True)
    chemin = SORTIE / f"{nom}-{L}x{H}.jpg"
    fond.save(chemin, quality=88, optimize=True)
    return chemin

if __name__ == "__main__":
    for c in CREAS:
        for L, H in ((1080, 1350), (1080, 1920)):
            print(visuel(*c, L, H).name)
