#!/usr/bin/env python3
"""Petite Truffe : bandana au prénom (Printful 630, « All-Over Print Bandana », fabriqué en Lettonie).

LA COMPOSITION RÉELLE DE CHAQUE COMMANDE SE FAIT AVEC CE SCRIPT : les PNG de ../bandana/ ne sont que
des exemples (« Biscuit », taille M). Pour une commande :

  python3 bandana_designs.py --prenom "Biscuit" --modele pattes --taille M --sortie bandana-1001.png

  --modele : pattes | rayures | etoiles        --taille : S | M | L (variantes 16031 / 16032 / 16033)
  --px N   : force le côté du fichier (carré) quand le gabarit exact aura été lu dans l'éditeur Printful

Autres usages :
  python3 bandana_designs.py --exemples        # 3 fichiers « Biscuit » en M dans ../bandana/
  python3 bandana_designs.py --maquettes       # 5 images 1500 x 1500 dans ../maquettes-printful/v3/bandana-personnalise/

Tailles (API publique /products/630/sizes?unit=cm, 21/12/2026) : S 44 x 44, M 54 x 54, L 64 x 64 cm (± 2,5 cm).
Fichier d'impression : côté fini à 150 dpi (S 2598, M 3189, L 3780 px), RVB, sans transparence.
À VÉRIFIER : le gabarit Printful en pixels (et son éventuel fond perdu) demande une connexion ; ici c'est un
CALCUL. Le motif couvre tout le carré et le texte reste loin des bords, donc un léger agrandissement dans
l'éditeur est sans risque.

Sens : le prénom est écrit une fois, dans le coin BAS-DROIT du fichier, en biais. On plie le carré en
triangle (le coin haut-gauche passe derrière), pointe vers le bas : le prénom se lit à l'horizontale.
Motifs originaux dessinés en code. Couleur de couture conseillée dans l'éditeur Printful : « Black ».
"""
import argparse, math, os, random, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
DESIGNS = os.path.dirname(HERE)
FONTS = os.path.join(os.path.dirname(DESIGNS), "boutique", "maquette", "fonts")
EXEMPLES = os.path.join(DESIGNS, "bandana")
MAQUETTES = os.path.join(DESIGNS, "maquettes-printful", "v3", "bandana-personnalise")

NUIT, ROSE, ROSE_PALE, BLANC = "#1B2A4A", "#E8A0B4", "#FCEFF3", "#FFFFFF"
TAILLES = {"S": (44, 16031), "M": (54, 16032), "L": (64, 16033)}
MESURE_CM = {"S": 43.99, "M": 54.00, "L": 64.01}     # valeurs exactes de l'API
DPI = 150
NOEUD_CM = 25                                       # longueur réservée au nœud et aux deux bouts (hypothèse)
MODELES = {"pattes": "Pattes", "rayures": "Rayures", "etoiles": "Étoiles"}
MAX_CAR = 14                                        # limite du champ « Prénom de l'animal » de la boutique
SS = 2                                              # suréchantillonnage

# Toutes les cotes ci-dessous sont en fraction du côté du carré, mesurées depuis la POINTE du triangle.
CENTRE_NOM, LARGEUR_NOM, CORPS_MAX, MARGE = 0.33, 0.44, 0.17, 0.055
RACINE2 = math.sqrt(2)


def police(nom, taille):
    return ImageFont.truetype(os.path.join(FONTS, nom), int(taille))


def police_prenom(prenom):
    """Fraunces si elle a toutes les lettres (elle n'a pas « œ »), sinon Inter, sinon refus."""
    for nom in ("Fraunces-700.ttf", "Inter-Bold.otf"):
        cmap = TTFont(os.path.join(FONTS, nom)).getBestCmap()
        if all(ord(c) in cmap for c in prenom):
            return nom
    sys.exit(f"À REFAIRE : « {prenom} » contient un caractère que nos polices ne savent pas imprimer.")


# ------------------------------------------------------------------ motifs (masques en niveaux de gris)
def masque_patte(t):
    m = Image.new("L", (400, 400), 0)
    dr = ImageDraw.Draw(m)
    dr.ellipse([90, 185, 310, 370], fill=255)
    for cx, cy, a in ((68, 160, 22), (150, 90, 7), (250, 90, -7), (332, 160, -22)):
        o = Image.new("L", (400, 400), 0)
        ImageDraw.Draw(o).ellipse([cx - 42, cy - 60, cx + 42, cy + 60], fill=255)
        m.paste(255, (0, 0), o.rotate(a, Image.BICUBIC, center=(cx, cy)))
    return m.resize((t, t), Image.LANCZOS)


def masque_etoile(t):
    m = Image.new("L", (400, 400), 0)
    pts = []
    for i in range(10):
        r = 190 if i % 2 == 0 else 86
        a = math.radians(-90 + 36 * i)
        pts.append((200 + r * math.cos(a), 206 + r * math.sin(a)))
    ImageDraw.Draw(m).polygon(pts, fill=255)
    return m.resize((t, t), Image.LANCZOS)


def poser(img, masque, cx, cy, couleur, angle=0):
    m = masque.rotate(angle, Image.BICUBIC, expand=True)
    img.paste(couleur, (int(cx - m.width / 2), int(cy - m.height / 2)), m)


# ------------------------------------------------------------------ prénom
def composer_nom(prenom, c):
    """Choisit 1 ou 2 lignes et le plus grand corps qui tient dans la pointe. c = côté du carré en px."""
    nom_police = police_prenom(prenom)
    mots = prenom.split()
    essais = [[prenom]] + [[" ".join(mots[:i]), " ".join(mots[i:])] for i in range(1, len(mots))]
    meilleur = None
    for lignes in essais:
        corps = CORPS_MAX * c
        while corps > 0.03 * c:
            f = police(nom_police, corps)
            asc, desc, inter = corps * 0.74, corps * 0.20, corps * 1.02
            haut_bloc = asc + desc + inter * (len(lignes) - 1)
            y0 = -CENTRE_NOM * c - haut_bloc / 2 + asc          # 1re ligne de base, 0 = pointe
            ok = True
            for i, l in enumerate(lignes):
                w, base = f.getlength(l), y0 + i * inter
                ok &= w <= LARGEUR_NOM * c and w / 2 <= -(base + desc) - MARGE * c
            if ok:
                break
            corps *= 0.98
        else:
            continue
        if meilleur is None or corps > meilleur[1] * 1.15:       # 2 lignes seulement si nettement plus grand
            meilleur = (lignes, corps, f, [y0 + i * inter for i in range(len(lignes))], haut_bloc)
    if meilleur is None:
        sys.exit(f"À REFAIRE : « {prenom} » est trop long pour le bandana.")
    return meilleur


# ------------------------------------------------------------------ dessin « porté » (pointe en bas)
def porte(prenom, modele, cote_px):
    """Dessin vu pointe en bas : le carré du bandana y est un losange. Renvoie une image D x D (D = diagonale)."""
    c, D = cote_px, int(math.ceil(cote_px * RACINE2)) + 4
    img = Image.new("RGB", (D, D), NUIT)
    dr = ImageDraw.Draw(img)
    cx, pointe = D / 2, D / 2 + c / RACINE2
    lignes, corps, f, bases, haut = composer_nom(prenom, c)
    demi = max(f.getlength(l) for l in lignes) / 2
    zone = (cx - demi - 0.035 * c, pointe - CENTRE_NOM * c - haut / 2 - 0.02 * c,
            cx + demi + 0.035 * c, pointe - CENTRE_NOM * c + haut / 2 + 0.02 * c)

    def libre(x, y, r):
        dx = max(zone[0] - x, 0, x - zone[2])
        dy = max(zone[1] - y, 0, y - zone[3])
        bout = math.hypot(x - cx, y - (pointe - 0.135 * c)) > r + 0.10 * c      # petit motif de la pointe
        return math.hypot(dx, dy) > r and bout

    rnd = random.Random(2026)
    if modele == "rayures":
        L = 0.10 * c                                            # rayures de 5,4 cm en taille M
        for a in [0.10 * c] + [0.46 * c + 2 * L * k for k in range(6)]:
            dr.rectangle([0, pointe - a - L, D, pointe - a], fill=ROSE)
    else:
        pas = (0.118 if modele == "pattes" else 0.092) * c
        ny = int(D / pas) + 3
        for j in range(ny):
            for i in range(ny):
                x = cx + (i - ny / 2 + (0.5 if j % 2 else 0)) * pas + rnd.uniform(-.13, .13) * pas
                y = D / 2 + (j - ny / 2) * pas * 0.92 + rnd.uniform(-.13, .13) * pas
                if modele == "pattes":
                    t, coul, ang = 0.064 * c, (ROSE if rnd.random() < .8 else BLANC), rnd.uniform(-32, 32)
                else:
                    t = rnd.choice([0.026, 0.026, 0.040, 0.062]) * c
                    coul, ang = (ROSE if rnd.random() < .62 else BLANC), rnd.uniform(-20, 20)
                if libre(x, y, t * 0.55):
                    m = (masque_patte if modele == "pattes" else masque_etoile)(int(t))
                    poser(img, m, x, y, coul, ang)
    m = (masque_etoile if modele == "etoiles" else masque_patte)(int(0.062 * c))
    poser(img, m, cx, pointe - 0.135 * c, NUIT if modele == "rayures" else BLANC)
    for l, b in zip(lignes, bases):
        dr.text((cx, pointe + b), l, font=f, fill=BLANC, anchor="ms")
    return img


def fichier_impression(prenom, modele, cote_px):
    """Carré à plat : le dessin porté, tourné de 45° (la pointe devient le coin bas-droit)."""
    g = porte(prenom, modele, cote_px * SS).rotate(45, Image.BICUBIC)
    m = (g.width - cote_px * SS) // 2
    return g.crop((m, m, m + cote_px * SS, m + cote_px * SS)).resize((cote_px, cote_px), Image.LANCZOS)


def cote_impression(taille):
    return round(MESURE_CM[taille] / 2.54 * DPI)


def valider(prenom):
    prenom = " ".join(prenom.split())
    if not prenom:
        sys.exit("À REFAIRE : prénom vide.")
    if len(prenom) > MAX_CAR:
        sys.exit(f"À REFAIRE : « {prenom} » fait {len(prenom)} caractères ({MAX_CAR} maximum).")
    return prenom


def produire(prenom, modele, taille, sortie, px=None):
    prenom, cote = valider(prenom), px or cote_impression(taille)
    lignes, corps, *_ = composer_nom(prenom, cote * SS)
    im = fichier_impression(prenom, modele, cote)
    im.save(sortie, optimize=True, dpi=(cote / TAILLES[taille][0] * 2.54,) * 2)
    cm = corps / (cote * SS) * TAILLES[taille][0]
    print(f"écrit {sortie} : {cote} x {cote} px, taille {taille} (variante Printful {TAILLES[taille][1]}), "
          f"{len(lignes)} ligne(s), lettres d'environ {cm * 0.7:.1f} cm de haut, {os.path.getsize(sortie) // 1024} Ko")
    print("Relire le prénom lettre par lettre ; taille en pixels à confirmer dans l'éditeur Printful.")


# ------------------------------------------------------------------ maquettes
S, BANDE = 1500, 78
M_MAQ = "Maquette : notre design sur une forme dessinée, ce n'est pas une photo du produit (prénom d'exemple)"
M_SCH = "Maquette : schéma à l'échelle, ce n'est pas une photo du produit"
VUS = []


def base(titre, sous=None):
    img = Image.new("RGB", (S, S), BLANC)
    dr = ImageDraw.Draw(img)
    dr.rounded_rectangle([50, 210, S - 50, S - BANDE - 40], 36, fill=ROSE_PALE)
    dr.text((S / 2, 85), titre, font=police("Fraunces-700.ttf", 62), fill=NUIT, anchor="mm")
    if sous:
        dr.text((S / 2, 158), sous, font=police("Inter-Regular.otf", 33), fill=NUIT, anchor="mm")
    return img


def finir(img, mention, nom, alt):
    dr = ImageDraw.Draw(img)
    dr.rectangle([0, S - BANDE, S, S], fill=NUIT)
    dr.text((S / 2, S - BANDE / 2), mention, font=police("Inter-Regular.otf", 28), fill=BLANC, anchor="mm")
    os.makedirs(MAQUETTES, exist_ok=True)
    p = os.path.join(MAQUETTES, nom)
    img.save(p, "JPEG", quality=88, optimize=True, progressive=True)
    VUS.append((nom, alt))
    print(f"écrit {os.path.relpath(p, DESIGNS)} ({os.path.getsize(p) // 1024} Ko)")


def coller_ombre(img, piece, masque, x, y, r=14, dy=12):
    pad = r * 4
    o = Image.new("L", (piece.width + 2 * pad, piece.height + 2 * pad), 0)
    o.paste(masque.point(lambda v: v * 95 // 255), (pad, pad))
    o = o.filter(ImageFilter.GaussianBlur(r))
    img.paste(NUIT, (int(x - pad), int(y - pad + dy)), o)
    img.paste(piece, (int(x), int(y)), masque)


def ourlet(piece, traits):
    """Fine piqûre le long des bords (l'ourlet est « double-folded » chez Printful)."""
    c = Image.new("L", piece.size, 0)
    dr = ImageDraw.Draw(c)
    for a, b in traits:
        dr.line([a, b], fill=70, width=3)
    piece.paste(BLANC, (0, 0), c)


def triangle(modele, largeur, prenom="Biscuit"):
    """Bandana plié en triangle, pointe en bas. largeur = grand côté (diagonale du carré) en px."""
    k = 2
    cote = int(largeur * k / RACINE2)
    g = porte(prenom, modele, cote)
    D = g.width
    piece = g.crop((0, D // 2, D, D))
    h = piece.height
    e = 0.02 * D
    ourlet(piece, [((e * 2.4, e * .001), (D / 2, h - e * 1.4)), ((D - e * 2.4, 0), (D / 2, h - e * 1.4))])
    # légère lumière sur le pli, pour lire la forme
    lum = Image.linear_gradient("L").resize((D, int(h * .10))).transpose(Image.FLIP_TOP_BOTTOM).point(lambda v: v * 45 // 255)
    piece.paste(BLANC, (0, 0), lum)
    m = Image.new("L", (D, h), 0)
    ImageDraw.Draw(m).polygon([(3, 0), (D - 3, 0), (D / 2, h - 3)], fill=255)
    t = (largeur, int(h * largeur / D))
    return piece.resize(t, Image.LANCZOS), m.resize(t, Image.LANCZOS)


def carre(modele, cote, prenom="Biscuit"):
    p = fichier_impression(prenom, modele, cote)
    e = cote * .025
    ourlet(p, [((e, e), (cote - e, e)), ((cote - e, e), (cote - e, cote - e)),
               ((cote - e, cote - e), (e, cote - e)), ((e, cote - e), (e, e))])
    return p, Image.new("L", p.size, 255)


def m_modele(modele, n, sous, alt):
    img = base(f"Modèle {MODELES[modele]}", sous)
    p, m = triangle(modele, 1300)
    coller_ombre(img, p, m, 100, 285)
    dr = ImageDraw.Draw(img)
    c, cm = carre(modele, 330)
    coller_ombre(img, c, cm, 105, 965, 10, 8)
    dr.text((270, 1335), "À plat", font=police("Inter-SemiBold.otf", 32), fill=NUIT, anchor="mm")
    dr.text((960, 1010), "Plié en triangle, pointe en bas", font=police("Inter-SemiBold.otf", 34), fill=NUIT, anchor="mm")
    dr.line([(860, 1055), (1060, 1055)], fill=ROSE, width=4)
    for i, l in enumerate(["3 tailles : 44, 54 ou 64 cm de côté", "Imprimé d'un côté, envers blanc",
                           "Fabriqué à la demande en Lettonie", "Prénom de 14 caractères au plus"]):
        dr.text((960, 1115 + 56 * i), l, font=police("Inter-Regular.otf", 32), fill=NUIT, anchor="mm")
    finir(img, M_MAQ, f"bandana-{n}-modele-{modele}.jpg", alt)


def m_pliage():
    img = base("Comment le nouer", "Un carré de tissu, un pli, un nœud : pas de boucle ni d'attache")
    dr = ImageDraw.Draw(img)
    gras, txt = police("Inter-SemiBold.otf", 34), police("Inter-Regular.otf", 29)

    def etape(n, x, y, titre, lignes):
        dr.ellipse([x - 32, y - 32, x + 32, y + 32], fill=NUIT)
        dr.text((x, y), str(n), font=police("Inter-Bold.otf", 34), fill=BLANC, anchor="mm")
        dr.text((x + 52, y), titre, font=gras, fill=NUIT, anchor="lm")
        for i, l in enumerate(lignes):
            dr.text((x + 52, y + 48 + 40 * i), l, font=txt, fill=NUIT, anchor="lm")

    c, cm = carre("pattes", 400)
    coller_ombre(img, c, cm, 190, 275)
    for i in range(0, 24, 2):                                  # ligne de pli (diagonale bas-gauche / haut-droite)
        a, b = i / 24, (i + 1) / 24
        dr.line([(190 + 400 * a, 675 - 400 * a), (190 + 400 * b, 675 - 400 * b)], fill=BLANC, width=6)
    etape(1, 140, 745, "Posez-le à plat", ["Le prénom est dans un coin."])
    p, m = triangle("pattes", 620)
    coller_ombre(img, p, m, 790, 310)
    etape(2, 850, 745, "Pliez en triangle", ["Prénom devant, pointe en bas."])
    # 3 : forme portée, schématique (triangle à bord roulé, deux bouts et un nœud à l'arrière)
    W = 640
    p, m = triangle("pattes", W)
    r = int(p.height * .26)                                    # bord roulé : on cache le haut
    p2, m2 = p.crop((0, r, W, p.height)), m.crop((0, r, W, p.height))
    x0, y0 = 90, 1010
    g = r * (W / 2) / p.height                                 # retrait latéral à cette hauteur
    xg, xd, cx = x0 + g, x0 + W - g, x0 + W / 2
    dr.arc([xg, y0 - 82, xd, y0 + 82], 180, 360, fill="#12203B", width=26)     # tissu derrière le cou
    for s in (-1, 1):                                          # nœud et bouts, à l'arrière
        dr.polygon([(cx, y0 - 78), (cx + s * 78, y0 - 122), (cx + s * 88, y0 - 84)], fill=NUIT)
    dr.ellipse([cx - 24, y0 - 94, cx + 24, y0 - 52], fill=NUIT, outline=ROSE, width=4)
    coller_ombre(img, p2, m2, x0, y0)
    dr.rounded_rectangle([xg - 6, y0 - 20, xd + 6, y0 + 24], 22, fill=NUIT)
    dr.line([(xg + 22, y0 + 2), (xd - 22, y0 + 2)], fill=ROSE, width=4)
    etape(3, 850, 915, "Roulez le bord, puis nouez", ["Roulez le grand côté jusqu'à la", "bonne hauteur, puis nouez les",
                                                      "deux bouts à l'arrière du cou,", "sans serrer."])
    dr.text((902, 1175), "Ne remplace pas un collier.", font=gras, fill=NUIT, anchor="lm")
    dr.text((902, 1222), "Ne laissez pas votre animal sans", font=txt, fill=NUIT, anchor="lm")
    dr.text((902, 1262), "surveillance avec un accessoire", font=txt, fill=NUIT, anchor="lm")
    dr.text((902, 1302), "autour du cou.", font=txt, fill=NUIT, anchor="lm")
    finir(img, "Maquette : schéma de pliage, ce n'est pas une photo du produit (prénom d'exemple)", "bandana-4-pliage.jpg",
          "Schéma en 3 étapes pour plier en triangle et nouer le bandana au prénom Biscuit, modèle Pattes (maquette Petite Truffe)")


def mesures(t):
    """(côté, grand côté du triangle, hauteur du triangle, tour de cou maximal conseillé) en cm."""
    c = TAILLES[t][0]
    diag = c * RACINE2
    return c, round(diag), round(diag / 2), int((diag - NOEUD_CM) // 5 * 5)


def m_tailles():
    img = base("Quelle taille choisir ?", "Carrés à plat, dessinés à la même échelle (dimensions en cm)")
    dr = ImageDraw.Draw(img)
    ech = 7.0
    gras, txt = police("Inter-SemiBold.otf", 32), police("Inter-Regular.otf", 27)
    total = sum(TAILLES[t][0] for t in "SML") * ech
    esp = (S - 100 - total) / 4
    x, bas = 50 + esp, 790
    centres = []
    for t, mod in zip("SML", ("pattes", "rayures", "etoiles")):
        w = int(TAILLES[t][0] * ech)
        c, cm = carre(mod, w)
        coller_ombre(img, c, cm, x, bas - w, 8, 6)
        dr.text((x + w / 2, bas - w - 40), f"Taille {t}", font=police("Fraunces-700.ttf", 42), fill=NUIT, anchor="mm")
        y = bas + 34
        dr.line([(x, y), (x + w, y)], fill=NUIT, width=3)
        for xx in (x, x + w):
            dr.line([(xx, y - 11), (xx, y + 11)], fill=NUIT, width=3)
        dr.text((x + w / 2, y + 34), f"{TAILLES[t][0]} x {TAILLES[t][0]} cm", font=gras, fill=NUIT, anchor="mm")
        centres.append(x + w / 2)
        x += w + esp
    cols = [130, 760, 1010, 1260]
    y = 925
    dr.rounded_rectangle([90, y - 30, S - 90, y + 330], 22, fill=BLANC)
    for x, t in zip(cols[1:], "SML"):
        dr.text((x, y + 8), t, font=gras, fill=NUIT, anchor="mm")
    rang = [("Grand côté, plié en triangle", 1, "{} cm"), ("Hauteur du triangle", 2, "{} cm"),
            ("Tour de cou, repère maximal", 3, "{} cm")]
    for i, (lib, k, fmt) in enumerate(rang):
        yy = y + 92 + 88 * i
        dr.line([(120, yy - 44), (S - 120, yy - 44)], fill=ROSE, width=2)
        dr.text((cols[0], yy), lib, font=gras if k == 3 else txt, fill=NUIT, anchor="lm")
        for x, t in zip(cols[1:], "SML"):
            dr.text((x, yy), ("≈ " if k < 3 else "") + fmt.format(mesures(t)[k]), font=gras, fill=NUIT, anchor="mm")
    dr.text((S / 2, 1290), f"Repère calculé : grand côté du triangle moins {NOEUD_CM} cm pour le nœud, arrondi vers le bas.",
            font=txt, fill=NUIT, anchor="mm")
    dr.text((S / 2, 1332), "Mesurez le cou avec un mètre souple. Dimensions réelles : ± 2,5 cm environ.",
            font=txt, fill=NUIT, anchor="mm")
    finir(img, M_SCH, "bandana-5-tailles.jpg",
          "Guide des tailles du bandana au prénom : S 44 x 44 cm, M 54 x 54 cm, L 64 x 64 cm, à la même échelle (maquette Petite Truffe)")


def maquettes():
    m_modele("pattes", 1, "Bandana en tissu à nouer autour du cou, avec le prénom de votre animal",
             "Bandana personnalisé bleu nuit à petites pattes roses plié en triangle, avec le prénom Biscuit (maquette Petite Truffe)")
    m_modele("rayures", 2, "Bandana en tissu à nouer autour du cou, avec le prénom de votre animal",
             "Bandana personnalisé à larges rayures bleu nuit et rose poudré plié en triangle, prénom Biscuit (maquette Petite Truffe)")
    m_modele("etoiles", 3, "Bandana en tissu à nouer autour du cou, avec le prénom de votre animal",
             "Bandana personnalisé bleu nuit à étoiles roses et blanches plié en triangle, prénom Biscuit (maquette Petite Truffe)")
    m_pliage()
    m_tailles()
    with open(os.path.join(MAQUETTES, "INDEX.md"), "w", encoding="utf-8") as fh:
        fh.write("# Visuels du bandana au prénom\n\nGénéré par `designs/outils/bandana_designs.py --maquettes`. Images 1500 x 1500 px "
                 "entièrement dessinées en code : ni photo du produit, ni animal. Ordre = ordre conseillé sur la fiche.\n\n"
                 "| # | Fichier | Texte alternatif proposé |\n|---|---|---|\n")
        for i, (n, a) in enumerate(VUS, 1):
            fh.write(f"| {i} | `{n}` | {a} |\n")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Bandana au prénom Petite Truffe (Printful 630)")
    ap.add_argument("--prenom")
    ap.add_argument("--modele", choices=list(MODELES), default="pattes")
    ap.add_argument("--taille", choices=list(TAILLES), default="M")
    ap.add_argument("--px", type=int, help="côté du fichier en pixels (gabarit lu dans l'éditeur Printful)")
    ap.add_argument("--sortie")
    ap.add_argument("--exemples", action="store_true")
    ap.add_argument("--maquettes", action="store_true")
    a = ap.parse_args()
    if a.exemples:
        os.makedirs(EXEMPLES, exist_ok=True)
        for m in MODELES:
            produire("Biscuit", m, "M", os.path.join(EXEMPLES, f"exemple-bandana-{m}-M-biscuit.png"))
    if a.maquettes:
        maquettes()
    if a.prenom:
        if not a.sortie:
            ap.error("--sortie est obligatoire avec --prenom")
        produire(a.prenom, a.modele, a.taille, a.sortie, a.px)
    elif not (a.exemples or a.maquettes):
        ap.print_help()
