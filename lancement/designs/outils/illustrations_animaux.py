#!/usr/bin/env python3
"""Petite Truffe : animaux d'exemple ILLUSTRÉS (dessins vectoriels faits main, en code).

Ce ne sont PAS des photos et PAS des images générées par IA : formes SVG simples (ellipses,
courbes de Bézier) écrites à la main dans ce fichier, rendues avec cairosvg. Elles servent
uniquement d'exemple dans les maquettes (« Exemple illustré ») à la place de la photo d'un
client, tant que le fondateur n'a pas de vraies photos d'animaux avec accord écrit.

  - chien « Biscuit » : chien couleur biscuit aux oreilles tombantes, collier bleu nuit et médaille rose ;
  - chat « Caramel » : chat roux tigré aux yeux verts.

Usage : python3 illustrations_animaux.py   (écrit les deux PNG d'exemple dans le dossier courant,
pour contrôle visuel). En module : chien_svg(), chat_svg(), png(), b64().
"""
import base64, io, math
import cairosvg
from PIL import Image

ENCRE = "#2B2622"   # traits du visage (inchangés)
# Palette A (22/12/2026) pour le collier, la médaille et le fond (ancien : collier terracotta #C8623E,
# médaille sauge #7C9A82, fonds crème/sauge). Le poil, les yeux et la truffe ne changent pas.
NUIT, ROSE, BLANC = "#1B2A4A", "#E8A0B4", "#FFFFFF"
FOND_ROSE = ("#FCEFF3", "#F6DDE5")

# truffe de la marque (même forme que cartes_cadeaux.py), repère 400 x 400 centré sur (200, 175)
TRUFFE_FORME = ("M200 112 C232 92 300 92 316 128 C330 162 300 206 256 230 C236 241 216 246 200 238 "
                "C184 246 164 241 144 230 C100 206 70 162 84 128 C100 92 168 92 200 112 Z")
NARINE_G = ("M184 186 C186 168 166 160 150 168 C136 176 132 194 140 206 C130 206 118 202 110 196 "
            "C116 212 138 220 156 214 C176 208 183 198 184 186 Z")
NARINE_D = ("M216 186 C214 168 234 160 250 168 C264 176 268 194 260 206 C270 206 282 202 290 196 "
            "C284 212 262 220 244 214 C224 208 217 198 216 186 Z")


def _fond(fond, motif=True):
    if fond is None:
        return ""
    if isinstance(fond, tuple):
        out = (f'<defs><linearGradient id="fd" x1="0" y1="0" x2="0" y2="1">'
               f'<stop offset="0" stop-color="{fond[0]}"/><stop offset="1" stop-color="{fond[1]}"/></linearGradient></defs>'
               f'<rect width="1000" height="1000" fill="url(#fd)"/>')
    else:
        out = f'<rect width="1000" height="1000" fill="{fond}"/>'
    if motif:  # quelques ronds très doux, pour que le fond ne soit pas vide
        out += ('<circle cx="160" cy="190" r="120" fill="#FFFFFF" opacity="0.18"/>'
                '<circle cx="860" cy="300" r="80" fill="#FFFFFF" opacity="0.15"/>')
    return out


def chien_svg(fond=FOND_ROSE, collier=True):
    """Chien « Biscuit » vu de face, tête et poitrail, dans un carré 1000 x 1000."""
    pelage, ombre, clair, oreille = "#D59A5F", "#B97C45", "#F4E6D2", "#9A5F33"
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000">', _fond(fond)]
    # poitrail et épaules
    s.append(f'<path d="M170 1000 C180 820 300 720 500 715 C700 720 820 820 830 1000 Z" fill="{pelage}"/>')
    s.append(f'<path d="M380 1000 C380 880 430 790 500 780 C570 790 620 880 620 1000 Z" fill="{clair}"/>')
    # cou
    s.append(f'<path d="M330 560 L670 560 L700 780 L300 780 Z" fill="{pelage}"/>')
    if collier:
        s.append(f'<path d="M318 712 C380 770 620 770 682 712 L690 758 C620 820 380 820 310 758 Z" fill="{NUIT}"/>')
        s.append(f'<circle cx="500" cy="828" r="34" fill="{ROSE}"/><circle cx="500" cy="828" r="34" fill="none" stroke="{BLANC}" stroke-width="5"/>')
        s.append(f'<circle cx="500" cy="790" r="9" fill="{BLANC}"/>')
    # oreilles tombantes (derrière la tête)
    s.append(f'<path d="M318 300 C230 290 170 380 178 500 C184 600 230 650 280 640 C330 630 350 540 352 460 Z" fill="{oreille}"/>')
    s.append(f'<path d="M682 300 C770 290 830 380 822 500 C816 600 770 650 720 640 C670 630 650 540 648 460 Z" fill="{oreille}"/>')
    # tête
    s.append(f'<path d="M500 230 C640 230 715 320 712 450 C710 560 650 650 500 668 C350 650 290 560 288 450 C285 320 360 230 500 230 Z" fill="{pelage}"/>')
    # liste claire sur le front et museau
    s.append(f'<path d="M500 262 C528 262 540 330 538 420 L462 420 C460 330 472 262 500 262 Z" fill="{clair}" opacity="0.9"/>')
    s.append(f'<path d="M500 410 C590 410 640 470 636 540 C632 610 575 652 500 655 C425 652 368 610 364 540 C360 470 410 410 500 410 Z" fill="{clair}"/>')
    # sourcils
    s.append(f'<ellipse cx="408" cy="352" rx="26" ry="14" fill="{ombre}" transform="rotate(-12 408 352)"/>')
    s.append(f'<ellipse cx="592" cy="352" rx="26" ry="14" fill="{ombre}" transform="rotate(12 592 352)"/>')
    # yeux
    for cx in (412, 588):
        s.append(f'<ellipse cx="{cx}" cy="405" rx="30" ry="34" fill="{ENCRE}"/>')
        s.append(f'<circle cx="{cx+10}" cy="393" r="10" fill="#FFFFFF"/>')
        s.append(f'<circle cx="{cx-9}" cy="417" r="4" fill="#FFFFFF" opacity="0.7"/>')
    # truffe de la marque, réduite et centrée
    s.append(f'<g transform="translate(500 488) scale(0.62) translate(-200 -175)">'
             f'<path d="{TRUFFE_FORME}" fill="{ENCRE}"/>'
             f'<path d="{NARINE_G}" fill="#151210"/><path d="{NARINE_D}" fill="#151210"/>'
             f'<ellipse cx="150" cy="124" rx="30" ry="11" transform="rotate(-12 150 124)" fill="#FFFFFF" opacity="0.35"/></g>')
    # bouche et langue
    s.append(f'<path d="M500 528 L500 566" stroke="{ENCRE}" stroke-width="9" stroke-linecap="round"/>')
    s.append(f'<path d="M500 566 C482 598 440 602 420 580 M500 566 C518 598 560 602 580 580" fill="none" stroke="{ENCRE}" stroke-width="9" stroke-linecap="round"/>')
    s.append(f'<path d="M472 592 C474 640 526 640 528 592 C510 602 490 602 472 592 Z" fill="#E58C8A"/>')
    s.append(f'<path d="M500 598 L500 625" stroke="#C96B6A" stroke-width="5" stroke-linecap="round"/>')
    # points de moustaches
    for x, y in [(430, 540), (410, 520), (414, 560), (570, 540), (590, 520), (586, 560)]:
        s.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{ombre}"/>')
    s.append('</svg>')
    return "".join(s)


def chat_svg(fond=FOND_ROSE):
    """Chat roux « Caramel » vu de face, tête et poitrail, dans un carré 1000 x 1000."""
    roux, raye, clair, rose, oeil = "#E08A47", "#B9612C", "#F6E7D3", "#EFA3A0", "#8DB35A"
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000">', _fond(fond)]
    # corps
    s.append(f'<path d="M200 1000 C210 830 320 730 500 725 C680 730 790 830 800 1000 Z" fill="{roux}"/>')
    s.append(f'<path d="M400 1000 C400 880 440 790 500 785 C560 790 600 880 600 1000 Z" fill="{clair}"/>')
    s.append(f'<path d="M350 600 L650 600 L680 780 L320 780 Z" fill="{roux}"/>')  # cou
    for k in range(3):  # rayures des épaules
        y = 860 + k * 45
        s.append(f'<path d="M{238+k*12} {y} L{318+k*10} {y-12}" stroke="{raye}" stroke-width="16" stroke-linecap="round"/>')
        s.append(f'<path d="M{762-k*12} {y} L{682-k*10} {y-12}" stroke="{raye}" stroke-width="16" stroke-linecap="round"/>')
    # oreilles
    s.append(f'<path d="M300 420 L318 190 C322 170 340 166 352 178 L470 300 Z" fill="{roux}"/>')
    s.append(f'<path d="M700 420 L682 190 C678 170 660 166 648 178 L530 300 Z" fill="{roux}"/>')
    s.append(f'<path d="M330 360 L340 225 L430 310 Z" fill="{rose}"/>')
    s.append(f'<path d="M670 360 L660 225 L570 310 Z" fill="{rose}"/>')
    # tête (plus large que haute)
    s.append(f'<path d="M500 270 C660 270 745 360 742 480 C740 610 640 700 500 708 C360 700 260 610 258 480 C255 360 340 270 500 270 Z" fill="{roux}"/>')
    # rayures du front
    for dx, h in [(-60, 70), (0, 95), (60, 70)]:
        s.append(f'<path d="M{500+dx} 286 L{500+dx} {286+h}" stroke="{raye}" stroke-width="18" stroke-linecap="round"/>')
    for side in (-1, 1):  # rayures des joues
        for k in range(2):
            y = 520 + k * 45
            s.append(f'<path d="M{500+side*235} {y} L{500+side*175} {y+10}" stroke="{raye}" stroke-width="14" stroke-linecap="round"/>')
    # museau clair
    s.append(f'<ellipse cx="455" cy="590" rx="75" ry="62" fill="{clair}"/><ellipse cx="545" cy="590" rx="75" ry="62" fill="{clair}"/>')
    s.append(f'<ellipse cx="500" cy="650" rx="55" ry="40" fill="{clair}"/>')
    # yeux en amande, pupilles fendues
    for cx, sgn in ((410, -1), (590, 1)):
        s.append(f'<path d="M{cx-62} 470 C{cx-30} 420 {cx+30} 420 {cx+62} 470 C{cx+30} 515 {cx-30} 515 {cx-62} 470 Z" fill="{oeil}" stroke="{ENCRE}" stroke-width="7"/>')
        s.append(f'<ellipse cx="{cx}" cy="470" rx="11" ry="36" fill="{ENCRE}"/>')
        s.append(f'<circle cx="{cx+18}" cy="455" r="8" fill="#FFFFFF"/>')
    # nez et bouche
    s.append(f'<path d="M476 548 L524 548 C524 560 510 574 500 578 C490 574 476 560 476 548 Z" fill="{rose}" stroke="#C97A78" stroke-width="4"/>')
    s.append(f'<path d="M500 578 L500 600 M500 600 C488 622 462 622 452 608 M500 600 C512 622 538 622 548 608" fill="none" stroke="{ENCRE}" stroke-width="7" stroke-linecap="round"/>')
    # moustaches
    for side in (-1, 1):
        for k, dy in enumerate((-18, 4, 26)):
            x0 = 500 + side * 95
            s.append(f'<path d="M{x0} {600+dy} C{x0+side*80} {590+dy*1.6} {x0+side*150} {596+dy*2.2} {x0+side*200} {604+dy*3}" stroke="#FFFFFF" stroke-width="4" fill="none" stroke-linecap="round" opacity="0.9"/>')
    s.append('</svg>')
    return "".join(s)


def png(svg, taille=1000):
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode("utf-8"), output_width=taille,
                                                 output_height=taille))).convert("RGBA")


def b64(svg, taille=1600):
    """Illustration rendue en JPEG base64, au format attendu par petite_truffe_designs (mode « final »)."""
    buf = io.BytesIO()
    png(svg, taille).convert("RGB").save(buf, "JPEG", quality=92)
    return base64.b64encode(buf.getvalue()).decode()


if __name__ == "__main__":
    png(chien_svg(), 800).save("exemple-chien-biscuit.png")
    png(chat_svg(), 800).save("exemple-chat-caramel.png")
    print("écrit exemple-chien-biscuit.png et exemple-chat-caramel.png (contrôle visuel)")
