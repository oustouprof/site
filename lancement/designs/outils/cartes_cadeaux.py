#!/usr/bin/env python3
"""Petite Truffe : cartes à imprimer (format A5 portrait, 300 DPI).

PRÉPARATION : ces cartes ne sont pas encore en vente ni proposées aux clients.

Écrit dans ../cartes/ :
  - carte-cadeau-a5.pdf   + carte-cadeau-a5-apercu.png    « Un bon pour un portrait »
  - cadeau-annonce-a5.pdf + cadeau-annonce-a5-apercu.png  « Votre cadeau est en préparation »

Tout est dessiné en code : texte avec Pillow (polices libres OFL de la marque),
logo officiel (marque/logo.svg) et illustrations en formes vectorielles (SVG rendu
par cairosvg). Aucune image générée par IA, aucune image d'internet.

Usage :
  python3 cartes_cadeaux.py
  python3 cartes_cadeaux.py --arrivee "fin janvier"   # change la phrase d'arrivée de la carte d'annonce

Impression : PDF en taille réelle (100 %, « Taille réelle », pas « Ajuster »),
sur papier A5, ou sur A4 puis coupe à 148 x 210 mm. Le contenu garde une marge
d'au moins 9 mm, compatible avec les imprimantes de bureau qui n'impriment pas bord à bord.
"""
import argparse
import io
import os

import cairosvg
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
DESIGNS = os.path.dirname(HERE)                      # .../lancement/designs
LANCEMENT = os.path.dirname(DESIGNS)                 # .../lancement
OUT = os.path.join(DESIGNS, "cartes")
FONTS = os.path.join(LANCEMENT, "boutique", "maquette", "fonts")
LOGO_SVG = os.path.join(LANCEMENT, "marque", "logo.svg")

# A5 portrait à 300 DPI : 148 x 210 mm
DPI = 300
W, H = round(148 / 25.4 * DPI), round(210 / 25.4 * DPI)   # 1748 x 2480
MM = DPI / 25.4

TERRA, SAUGE, CREME, ENCRE = "#C8623E", "#7C9A82", "#F7F1E8", "#2B2622"
TERRA_FONCE = "#A84E2E"   # variante lisible pour petits textes (4,93:1 sur crème)
NBSP = "\u00a0"           # espace insécable (avant « ! » et « : », typographie française)


def police(nom, taille):
    return ImageFont.truetype(os.path.join(FONTS, nom), taille)


F_TITRE = lambda s: police("Fraunces-600.ttf", s)
F_TEXTE = lambda s: police("Inter-Regular.otf", s)
F_TEXTE_G = lambda s: police("Inter-SemiBold.otf", s)
F_MAIN = lambda s: police("Caveat-700.ttf", s)


def svg_vers_image(svg, largeur):
    png = cairosvg.svg2png(bytestring=svg.encode("utf-8"), output_width=largeur)
    return Image.open(io.BytesIO(png)).convert("RGBA")


def logo(largeur):
    with open(LOGO_SVG, "rb") as f:
        png = cairosvg.svg2png(file_obj=f, output_width=largeur)
    return Image.open(io.BytesIO(png)).convert("RGBA")


# ------------------------------------------------------------------ illustrations
TRUFFE_FORME = ("M200 112 C232 92 300 92 316 128 C330 162 300 206 256 230 C236 241 216 246 200 238 "
                "C184 246 164 241 144 230 C100 206 70 162 84 128 C100 92 168 92 200 112 Z")
# narines : gouttes près du centre, avec la fente qui part vers l'extérieur
NARINE_G = ("M184 186 C186 168 166 160 150 168 C136 176 132 194 140 206 C130 206 118 202 110 196 "
            "C116 212 138 220 156 214 C176 208 183 198 184 186 Z")
NARINE_D = ("M216 186 C214 168 234 160 250 168 C264 176 268 194 260 206 C270 206 282 202 290 196 "
            "C284 212 262 220 244 214 C224 208 217 198 216 186 Z")


def svg_truffe():
    """Museau de chien vu de face (truffe, bouche, coussinets des moustaches) sur un disque sauge.
    Formes vectorielles simples, dessinées à la main dans ce script."""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <circle cx="200" cy="200" r="190" fill="{SAUGE}"/>
  <circle cx="200" cy="200" r="174" fill="none" stroke="{CREME}" stroke-width="6" stroke-dasharray="2 16" stroke-linecap="round" opacity="0.9"/>
  <!-- museau clair et coussinets des moustaches -->
  <ellipse cx="200" cy="262" rx="120" ry="78" fill="{CREME}" opacity="0.35"/>
  <g fill="{ENCRE}" opacity="0.5">
    <circle cx="124" cy="270" r="7"/><circle cx="108" cy="250" r="6"/><circle cx="112" cy="292" r="6"/>
    <circle cx="276" cy="270" r="7"/><circle cx="292" cy="250" r="6"/><circle cx="288" cy="292" r="6"/>
  </g>
  <!-- bouche -->
  <path d="M200 236 C200 292 178 312 150 300 M200 236 C200 292 222 312 250 300" fill="none"
        stroke="{ENCRE}" stroke-width="8" stroke-linecap="round"/>
  <!-- truffe -->
  <path d="{TRUFFE_FORME}" fill="{TERRA}"/>
  <path d="{NARINE_G}" fill="{ENCRE}"/>
  <path d="{NARINE_D}" fill="{ENCRE}"/>
  <path d="M200 200 L200 236" stroke="{ENCRE}" stroke-width="6" stroke-linecap="round"/>
  <!-- reflet -->
  <ellipse cx="146" cy="122" rx="28" ry="10" transform="rotate(-12 146 122)" fill="{CREME}" opacity="0.6"/>
  <circle cx="182" cy="114" r="5" fill="{CREME}" opacity="0.6"/>
</svg>"""


def svg_paquet():
    """Paquet cadeau avec une petite truffe sur le devant (aucun aperçu de produit)."""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <circle cx="200" cy="215" r="180" fill="{SAUGE}" opacity="0.35"/>
  <!-- noeud -->
  <path d="M200 120 C170 70 112 72 118 104 C122 128 170 128 200 120 Z" fill="{SAUGE}"/>
  <path d="M200 120 C230 70 288 72 282 104 C278 128 230 128 200 120 Z" fill="{SAUGE}"/>
  <path d="M200 120 C176 92 140 92 140 106" fill="none" stroke="{ENCRE}" stroke-width="5" stroke-linecap="round" opacity="0.35"/>
  <path d="M200 120 C224 92 260 92 260 106" fill="none" stroke="{ENCRE}" stroke-width="5" stroke-linecap="round" opacity="0.35"/>
  <!-- couvercle et boîte -->
  <rect x="86" y="128" width="228" height="58" rx="10" fill="{TERRA_FONCE}"/>
  <rect x="100" y="182" width="200" height="166" rx="10" fill="{TERRA}"/>
  <!-- ruban -->
  <rect x="182" y="128" width="36" height="220" fill="{SAUGE}"/>
  <circle cx="200" cy="122" r="16" fill="{SAUGE}"/>
  <!-- petite truffe sur le devant -->
  <g transform="translate(108 232) scale(0.24)">
    <path d="{TRUFFE_FORME}" fill="{CREME}"/>
    <path d="{NARINE_G}" fill="{TERRA_FONCE}"/>
    <path d="{NARINE_D}" fill="{TERRA_FONCE}"/>
  </g>
  <!-- petites étoiles -->
  <g fill="{TERRA}">
    <path d="M66 96 l6 16 16 6 -16 6 -6 16 -6 -16 -16 -6 16 -6 Z"/>
    <path d="M336 70 l4 11 11 4 -11 4 -4 11 -4 -11 -11 -4 11 -4 Z"/>
    <path d="M344 300 l5 13 13 5 -13 5 -5 13 -5 -13 -13 -5 13 -5 Z" fill="{SAUGE}"/>
  </g>
</svg>"""


# ------------------------------------------------------------------ outils de mise en page
class Page:
    def __init__(self):
        self.img = Image.new("RGB", (W, H), CREME)
        self.d = ImageDraw.Draw(self.img)
        self.marge = round(9 * MM)          # zone sûre du texte (contenu à >= 9 mm du bord)
        self.alertes = []

    def cadre(self):
        e = round(6 * MM)
        self.d.rounded_rectangle([e, e, W - e, H - e], radius=60, outline=TERRA, width=7)
        e2 = e + 22
        self.d.rounded_rectangle([e2, e2, W - e2, H - e2], radius=44, outline=SAUGE, width=3)

    def coller(self, im, cx, y):
        x = round(cx - im.width / 2)
        self.img.paste(im, (x, round(y)), im)
        self._verif((x, y, x + im.width, y + im.height), "image")
        return y + im.height

    def largeur(self, txt, f):
        return self.d.textlength(txt, font=f)

    def texte(self, txt, f, y, couleur=ENCRE, cx=W / 2, ancre="ma"):
        self.d.text((cx, y), txt, font=f, fill=couleur, anchor=ancre)
        bb = self.d.textbbox((cx, y), txt, font=f, anchor=ancre)
        self._verif(bb, txt)
        return bb

    def paragraphe(self, txt, f, y, largeur_max, interligne=1.45, couleur=ENCRE):
        mots, lignes, cur = txt.split(" "), [], ""
        for m in mots:
            essai = (cur + " " + m).strip()
            if self.largeur(essai, f) <= largeur_max:
                cur = essai
            else:
                lignes.append(cur)
                cur = m
        lignes.append(cur)
        pas = round(f.size * interligne)
        for i, l in enumerate(lignes):
            self.texte(l, f, y + i * pas, couleur)
        return y + len(lignes) * pas

    def pointilles(self, x0, x1, y, couleur=ENCRE, pas=22, r=3.2):
        x = x0
        while x <= x1:
            self.d.ellipse([x - r, y - r, x + r, y + r], fill=couleur)
            x += pas
        self._verif((x0, y - r, x1, y + r), "pointillés")

    def ligne_a_remplir(self, etiquette, f, y, x0, x1, couleur_etiq=TERRA_FONCE, suffixe=None, f_suffixe=None):
        """Étiquette à gauche, puis pointillés jusqu'à x1 (avec un suffixe éventuel, ex. « € »)."""
        self.d.text((x0, y), etiquette, font=f, fill=couleur_etiq, anchor="ls")
        bb = self.d.textbbox((x0, y), etiquette, font=f, anchor="ls")
        self._verif(bb, etiquette)
        fin = x1
        if suffixe:
            fs = f_suffixe or f
            lw = self.largeur(suffixe, fs)
            self.d.text((x1, y), suffixe, font=fs, fill=ENCRE, anchor="rs")
            self._verif(self.d.textbbox((x1, y), suffixe, font=fs, anchor="rs"), suffixe)
            fin = x1 - lw - 24
        self.pointilles(bb[2] + 24, fin, y - 6)

    def _verif(self, bb, quoi):
        x0, y0, x1, y1 = bb
        m = self.marge
        if x0 < m or y0 < m or x1 > W - m or y1 > H - m:
            self.alertes.append(f"hors zone sûre : {quoi!r} {tuple(round(v) for v in bb)}")

    def enregistrer(self, nom):
        os.makedirs(OUT, exist_ok=True)
        pdf = os.path.join(OUT, nom + ".pdf")
        png = os.path.join(OUT, nom + "-apercu.png")
        self.img.save(pdf, "PDF", resolution=DPI, title=nom, author="Petite Truffe")
        self.img.resize((W // 2, H // 2), Image.LANCZOS).save(png, optimize=True)
        for a in self.alertes:
            print("ATTENTION", nom, a)
        print("écrit", os.path.relpath(pdf, LANCEMENT), "et", os.path.relpath(png, LANCEMENT))
        return not self.alertes


# ------------------------------------------------------------------ cartes
def carte_cadeau():
    p = Page()
    p.cadre()
    x0, x1 = 230, W - 230

    y = p.coller(logo(720), W / 2, 190)
    y = p.coller(svg_vers_image(svg_truffe(), 380), W / 2, y + 60)

    y += 45
    p.texte("Un bon pour", F_TITRE(150), y)
    y += 165
    p.texte("un portrait", F_TITRE(150), y, couleur=TERRA)
    y += 300

    p.ligne_a_remplir("Pour", F_MAIN(84), y, x0, x1)
    y += 135
    p.ligne_a_remplir("De la part de", F_MAIN(84), y, x0, x1)
    y += 105

    y = p.paragraphe(
        "Bon pour un portrait de votre compagnon, sur l’objet de votre choix. "
        "Envoyez-nous sa plus belle photo et nous nous occupons du reste.",
        F_TEXTE(50), y, x1 - x0 + 40)

    y += 100
    p.ligne_a_remplir("Montant" + NBSP + ":", F_TEXTE_G(50), y, x0, 1080, couleur_etiq=ENCRE,
                      suffixe="€", f_suffixe=F_TEXTE_G(50))
    y += 115
    p.d.text((x0, y), "Code" + NBSP + ":", font=F_TEXTE_G(50), fill=ENCRE, anchor="ls")
    lw = p.largeur("Code" + NBSP + ": ", F_TEXTE_G(50))
    p.d.text((x0 + lw, y), "à recopier depuis l’e-mail", font=F_TEXTE(42), fill=ENCRE, anchor="ls")
    p._verif(p.d.textbbox((x0 + lw, y), "à recopier depuis l’e-mail", font=F_TEXTE(42), anchor="ls"), "code")
    y += 40
    case = [x0, y, x1, y + 160]
    p.d.rounded_rectangle(case, radius=22, fill="#FFFFFF", outline=ENCRE, width=4)
    p._verif(case, "case code")
    y = case[3]

    p.texte("Valable 12 mois · atelierpetitetruffe.fr", F_TEXTE_G(40), H - 215, couleur=TERRA_FONCE)
    assert y < H - 300, f"contenu trop bas ({y})"
    return p.enregistrer("carte-cadeau-a5")


def cadeau_annonce(arrivee):
    p = Page()
    p.cadre()
    x0, x1 = 230, W - 230

    y = p.coller(logo(640), W / 2, 190)
    y = p.coller(svg_vers_image(svg_paquet(), 540), W / 2, y + 60)

    y += 50
    p.texte("Votre cadeau est", F_TITRE(140), y)
    y += 160
    p.texte("en préparation" + NBSP + "!", F_TITRE(140), y, couleur=TERRA)
    y += 270

    p.texte("Un portrait unique de", F_TEXTE(56), y)
    y += 165
    p.pointilles(x0 + 120, x1 - 120, y)       # espace pour écrire le prénom à la main
    y += 55
    y = p.paragraphe("est en train d’être imprimé rien que pour vous.", F_TEXTE(56), y, x1 - x0)
    y += 60
    p.texte("Il arrive " + arrivee + ".", F_TITRE(84), y, couleur=TERRA_FONCE)
    y += 175
    p.texte("Indice" + NBSP + ": il a une truffe.", F_MAIN(80), y, couleur=ENCRE)
    y += 215

    p.ligne_a_remplir("De la part de", F_MAIN(80), y, x0, x1)
    assert y < H - 300, f"contenu trop bas ({y})"
    p.texte("atelierpetitetruffe.fr", F_TEXTE_G(40), H - 215, couleur=TERRA_FONCE)
    return p.enregistrer("cadeau-annonce-a5")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--arrivee", default="début janvier",
                    help="fin de la phrase « Il arrive … » de la carte d'annonce (défaut : début janvier)")
    a = ap.parse_args()
    ok = carte_cadeau() & cadeau_annonce(a.arrivee)
    if not ok:
        raise SystemExit("Des éléments sortent de la zone sûre : voir les lignes ATTENTION.")


if __name__ == "__main__":
    main()
