#!/usr/bin/env python3
"""Petite Truffe : prépare UNE commande en une seule fois.

En sortie, dans un dossier au nom de la commande :
  - le ou les fichiers d'impression à déposer dans Printful ;
  - ...-APERCU-CLIENT.jpg : l'image légère marquée « APERÇU » à envoyer au client ;
  - ...-fiche.txt : le récapitulatif à relire (prénom, variante Printful, contrôles).

Exemples :
  python3 preparer_commande.py --commande 1001 --produit affiche-portrait-animal --modele 1 --prenom "Câline" --photo photo.heic
  python3 preparer_commande.py --commande 1002 --produit coffret-affiche-mug --modele 2 --prenom "Moka" --photo photo.jpg --centre 50,30 --zoom 1.4
  python3 preparer_commande.py --commande 1003 --produit duo-mugs-maman-papa --modele 1 --prenom "Olive"
  python3 preparer_commande.py --commande 1004 --produit bandana-personnalise --modele 3 --taille L --prenom "Nougat"

--centre x,y : où se trouve la tête de l'animal dans la photo, en % (0,0 = en haut à gauche ; 50,50 = au milieu).
--zoom       : 1 = le plus large possible ; 1.5 = plus serré sur l'animal.

Les photos des clients ne doivent pas aller dans le dépôt : par défaut tout est écrit dans le dossier
« PetiteTruffe-commandes » de l'utilisateur, en dehors du projet.
"""
import argparse, os, re, sys
from datetime import datetime
from PIL import Image, ImageDraw, ImageFont
import petite_truffe_designs as d
from rendu_svg import chemin_police

NUIT, ROSE_PALE, BLANC, GRIS = "#1B2A4A", "#FCEFF3", "#FFFFFF", "#5B6475"
AFF, TOILE, MUG = "affiche-portrait-animal", "toile-portrait-animal", "mug-maman-de"
VARIANTES = {AFF: "268 / 8947", MUG: "19 / 1320", TOILE: "3 / 19293",
             "mug-portrait-animal": "300 / 9323 (noir) OU 403 / 12578 (blanc intérieur rose) : voir la commande",
             "affiche-portrait-animal-30x40": "268 / 8948", "housse-coussin-portrait-animal": "89 / 4568",
             "tote-bag-brode-maman-de": "1553 / 49323 (broderie)", "plaid-portrait-animal": "395 / 22609"}
# Chaque produit de la boutique = une liste d'articles à imprimer (code du script, suffixe, texte avant le prénom)
ARTICLES = {p: [(p, "", None)] for p in list(d.PRODUCTS) + list(d.V3) + [TOILE, "mug-portrait-animal"]}
ARTICLES["coffret-affiche-mug"] = [(AFF, "-affiche", None), (MUG, "-mug", None)]
ARTICLES["coffret-toile-mug"] = [(TOILE, "-toile", None), (MUG, "-mug", None)]
ARTICLES["duo-mugs-maman-papa"] = [(MUG, "-mug-maman", "Maman de"), (MUG, "-mug-papa", "Papa de")]
ARTICLES["bandana-personnalise"] = [("bandana", "", None)]
SOUVENIR = "affiche-souvenir-animal"
PRENOM_MAX = 14


def police(nom, taille):
    return ImageFont.truetype(chemin_police(nom), int(taille))


def verifier_prenom(prenom):
    """Refuse les caractères que nos polices ne savent pas imprimer (emoji, lettres rares)."""
    if not prenom.strip():
        sys.exit("Prénom vide.")
    from fontTools.ttLib import TTFont
    connus = None
    for f in ("Fraunces-400.ttf", "Fraunces-700.ttf", "Inter-Bold.otf"):
        jeu = set(TTFont(chemin_police(f), lazy=True).getBestCmap())
        connus = jeu if connus is None else connus & jeu
    mauvais = [c for c in prenom + prenom.upper() if ord(c) not in connus]
    if mauvais:
        sys.exit(f"Caractère impossible à imprimer dans « {prenom} » : {' '.join(dict.fromkeys(mauvais))}. Écrire au client.")


def recadrer(im, produit, modele, taille, centre, zoom):
    """Découpe la photo aux proportions exactes du cadre, autour du point choisi."""
    fw, fh = d.cadre_photo_px(produit, modele, taille)
    l, h = im.size
    if l / h > fw / fh:
        ch, cl = h, h * fw / fh
    else:
        cl, ch = l, l * fh / fw
    cl, ch = cl / zoom, ch / zoom
    x = min(max(l * centre[0] / 100 - cl / 2, 0), l - cl)
    y = min(max(h * centre[1] / 100 - ch / 2, 0), h - ch)
    return im.crop((round(x), round(y), round(x + cl), round(y + ch)))


def vignette(code, chemin, couleur_mug="blanc"):
    """Image légère d'un fichier d'impression, telle que le client la verra."""
    im = Image.open(chemin).convert("RGBA")
    if code in (MUG, "mug-portrait-animal"):       # une face du mug suffit
        badge = code == MUG and im.getpixel((d.MW // 2, d.MH // 2 + 150))[3] > 0
        cx = d.MW // 2 if badge else 675
        im = im.crop((cx - 525, 0, cx + 525, d.MH))
    fond = "#111111" if couleur_mug == "noir" and code == "mug-portrait-animal" else ("#F3EBDD" if code.startswith("tote") else "white")
    return Image.alpha_composite(Image.new("RGBA", im.size, fond), im).convert("RGB")


def filigrane(im):
    """« APERÇU » en diagonale, lisible sans cacher le prénom ni la photo."""
    t = max(im.width // 9, 24)
    f = police("Inter-Bold.otf", t)
    c = Image.new("L", (im.width * 2, im.height * 2), 0)
    dr = ImageDraw.Draw(c)
    for i, y in enumerate(range(0, c.height, int(t * 3.4))):
        for x in range(-(i % 2) * t * 3, c.width, int(t * 6.2)):
            dr.text((x, y), "APERÇU", font=f, fill=255)
    c = c.rotate(28).crop((im.width // 2, im.height // 2, im.width // 2 + im.width, im.height // 2 + im.height))
    clair = Image.composite(Image.new("RGB", im.size, "white"), im, c.point(lambda v: int(v * 0.30)))
    decal = Image.new("L", im.size, 0)
    decal.paste(c, (2, 2))
    return Image.composite(Image.new("RGB", im.size, NUIT), clair, decal.point(lambda v: int(v * 0.10)))


def faire_apercu(vues, prenom, commande, sortie, avec_photo):
    """1200 px de large : articles côte à côte, filigrane, prénom réécrit dessous."""
    L, marge, haut_max = 1200, 50, 1080 if len(vues) == 1 else 760
    case = (L - marge * (len(vues) + 1)) // len(vues)
    pieces = []
    for v in vues:
        k = min(case / v.width, haut_max / v.height)
        pieces.append(filigrane(v.resize((round(v.width * k), round(v.height * k)), Image.LANCZOS)))
    h = max(p.height for p in pieces)
    im = Image.new("RGB", (L, h + 330), ROSE_PALE)
    dr = ImageDraw.Draw(im)
    for i, p in enumerate(pieces):
        x = marge + i * (case + marge) + (case - p.width) // 2
        y = 110 + (h - p.height) // 2
        dr.rectangle([x - 2, y - 2, x + p.width + 1, y + p.height + 1], outline="#E3D3DA", width=2)
        im.paste(p, (x, y))
    dr.text((L / 2, 55), f"Votre aperçu · commande {commande}", font=police("Fraunces-700.ttf", 44), fill=NUIT, anchor="mm")
    dr.text((L / 2, h + 165), f"Prénom imprimé : {prenom}", font=police("Inter-Bold.otf", 36), fill=NUIT, anchor="mm")
    dr.text((L / 2, h + 220), "Vérifiez le prénom lettre par lettre" + (" et le cadrage de la photo." if avec_photo else "."),
            font=police("Inter-Regular.otf", 27), fill=NUIT, anchor="mm")
    dr.text((L / 2, h + 268), "« APERÇU » ne sera pas imprimé. Les couleurs peuvent varier légèrement par rapport à votre écran.",
            font=police("Inter-Regular.otf", 23), fill=GRIS, anchor="mm")
    im.save(sortie, "JPEG", quality=86, optimize=True, progressive=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--commande", required=True, help="numéro de commande Shopify, ex. 1001")
    ap.add_argument("--produit", required=True, choices=sorted(ARTICLES))
    ap.add_argument("--modele", required=True, type=int, choices=[1, 2, 3])
    ap.add_argument("--prenom", required=True)
    ap.add_argument("--photo")
    ap.add_argument("--centre", default="50,50", help="position de la tête dans la photo en %%, ex. 50,30")
    ap.add_argument("--zoom", type=float, default=1.0)
    ap.add_argument("--taille", help="affiche souvenir : 21x30 ou 30x40 ; bandana : S, M ou L")
    ap.add_argument("--couleur", choices=["blanc", "noir"], default="blanc", help="mug portrait : couleur du mug, pour l'aperçu")
    ap.add_argument("--naissance"); ap.add_argument("--depart")
    ap.add_argument("--bord-toile", choices=["aucun", "miroir"], default="aucun")
    ap.add_argument("--forcer", action="store_true", help="continuer malgré une photo refusée par le contrôle")
    ap.add_argument("--dossier", default=os.path.join(os.path.expanduser("~"), "PetiteTruffe-commandes"))
    a = ap.parse_args()

    if not re.fullmatch(r"[\w-]+", a.commande):
        ap.error("--commande : seulement des chiffres, des lettres et des tirets")
    prenom = " ".join(a.prenom.split())
    verifier_prenom(prenom)
    articles = ARTICLES[a.produit]
    bandana, souvenir = a.produit == "bandana-personnalise", a.produit == SOUVENIR
    tailles = {"S", "M", "L"} if bandana else ({"21x30", "30x40"} if souvenir else set())
    if tailles and a.taille not in tailles:
        ap.error(f"--taille est obligatoire pour {a.produit} : {', '.join(sorted(tailles))}")
    if a.taille and not tailles:
        ap.error(f"--taille ne sert pas pour {a.produit}")
    if souvenir and a.modele == 3:
        ap.error("affiche souvenir : modèles 1 et 2 seulement")
    if bool(a.naissance) != bool(a.depart) or (a.naissance and not souvenir):
        ap.error("--naissance et --depart vont ensemble, et seulement pour l'affiche souvenir")
    code_photo = next((c for c, _, _ in articles if (d.PRODUCTS.get(c) or d.NOUVEAUX.get(c, {})).get("photo")), None)
    if code_photo and not a.photo:
        ap.error(f"{a.produit} demande --photo")
    if a.photo and not code_photo:
        ap.error(f"{a.produit} n'utilise pas de photo")
    try:
        centre = tuple(float(v) for v in a.centre.split(","))
        assert len(centre) == 2 and all(0 <= v <= 100 for v in centre) and 1 <= a.zoom <= 6
    except (ValueError, AssertionError):
        ap.error("--centre s'écrit 50,30 (deux nombres de 0 à 100) et --zoom va de 1 à 6")

    dossier = os.path.join(a.dossier, a.commande)
    base = os.path.join(dossier, f"{a.commande}-{a.produit}")
    if os.path.exists(f"{base}-fiche.txt"):
        print(f"Remarque : {a.produit} existe déjà pour la commande {a.commande}, les fichiers sont remplacés.")
    os.makedirs(dossier, exist_ok=True)
    taille_aff = a.taille if souvenir else "21x30"
    photo, verdict = None, "sans photo"
    if code_photo:
        im = recadrer(d.charger_photo(a.photo)[0], code_photo, a.modele, taille_aff, centre, a.zoom)
        v = d.controle_photo(im, code_photo, a.modele, label="photo recadrée", avant_generation=False, taille=taille_aff)
        verdict = d.VERDICTS[v]
        if v == 2 and not a.forcer:
            sys.exit("Arrêt : photo refusée, aucun fichier produit. Demander une autre photo (ou --forcer après avoir regardé soi-même).")
        photo = f"{base}-photo-recadree.jpg"
        im.save(photo, "JPEG", quality=95, subsampling=0)

    fichiers, vues, variantes = [], [], []
    for code, suffixe, prefixe in articles:
        out = f"{base}{suffixe}-IMPRESSION.png"
        if code == "bandana":
            import bandana_designs as b
            b.produire(prenom, list(b.MODELES)[a.modele - 1], a.taille, out)
            variantes.append(f"630 / {b.TAILLES[a.taille][1]} (taille {a.taille})")
        else:
            if prefixe and a.modele != 1:
                prefixe = prefixe.upper()          # modèles 2 et 3 : texte en capitales, comme sur les fiches
            d.build_final(code, a.modele, prenom, photo if code == code_photo else None, out, prefix=prefixe,
                          bord=a.bord_toile, taille=taille_aff, naissance=a.naissance, depart=a.depart)
            variantes.append(("268 / 8948" if a.taille == "30x40" else "268 / 8947") if souvenir else VARIANTES[code])
        fichiers.append(out)
        vues.append(vignette(code, out, a.couleur))
    verso = f"{base}-IMPRESSION-verso.png"
    apercu = f"{base}-APERCU-CLIENT.jpg"
    faire_apercu(vues, prenom, a.commande, apercu, bool(code_photo))

    lignes = [f"COMMANDE {a.commande} · {a.produit} · modèle {a.modele}" + (f" · {a.taille}" if a.taille else ""),
              f"Préparée le {datetime.now():%d/%m/%Y à %H:%M}", "",
              f"Prénom tel qu'imprimé : {prenom}", "Lettre par lettre      : " + " ".join(prenom.replace(" ", "␣"))]
    if a.naissance:
        lignes.append(f"Dates : {a.naissance} – {a.depart}")
    lignes += [f"Contrôle de la photo  : {verdict}", "", "À déposer dans Printful (produit / variante) :"]
    lignes += [f"  - {os.path.basename(f)}  ->  {v}" for f, v in zip(fichiers, variantes)]
    if os.path.exists(verso) and a.produit.startswith("housse"):
        lignes.append(f"  - {os.path.basename(verso)}  ->  même article, verso")
    lignes += ["", f"À envoyer au client : {os.path.basename(apercu)}", "", "Avant de confirmer dans Printful :",
               "  [ ] prénom identique à la commande Shopify, accents compris",
               "  [ ] taille du fichier acceptée par l'éditeur Printful, rien de coupé"]
    if souvenir:
        lignes.append("  [ ] ACCORD ÉCRIT du client reçu (obligatoire pour le souvenir, jamais d'impression sans réponse)")
    elif code_photo:
        lignes.append("  [ ] aperçu validé par le client")
    if len(prenom) > PRENOM_MAX:
        lignes.append(f"  [ ] prénom de {len(prenom)} caractères (maximum {PRENOM_MAX} sur la boutique) : vérifier la commande")
    with open(f"{base}-fiche.txt", "w", encoding="utf-8") as fh:
        fh.write("\n".join(lignes) + "\n")
    print("\n" + "\n".join(lignes) + f"\n\nDossier : {dossier}")


if __name__ == "__main__":
    main()
