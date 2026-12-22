#!/usr/bin/env python3
"""Planche de comparaison : 3 variantes de truffe (nez de chien/chat vu de face),
chacune en 256 px et en 32 px, en rose poudré sur bleu nuit et en bleu nuit sur blanc.
Sortie : truffes-variantes.png (dans ce dossier)."""
import os
import cairosvg
from io import BytesIO
from PIL import Image, ImageDraw, ImageFont

ICI = os.path.dirname(os.path.abspath(__file__))
L = os.path.dirname(os.path.dirname(ICI))
FONTS = os.path.join(L, "boutique/maquette/fonts")
NUIT, ROSE, ROSE_PALE, BLANC, GRIS = "#1B2A4A", "#E8A0B4", "#FCEFF3", "#FFFFFF", "#5B6475"


def _P(ox, oy, k):
    return lambda x, y: f"{ox + x*k:.2f},{oy + y*k:.2f}"


def _coussin(P, k, notch_top=None, w=2.8):
    """Contour « coussin » : haut légèrement bombé, épaules larges, bas arrondi.
    Si notch_top est donné, le sillon entaille le bas du contour (deux lobes)."""
    bas = f"C{P(30,79)} {P(14,64)} {P(7,52)} "
    if notch_top is None:
        mid = (f"C{P(86,64)} {P(70,79)} {P(58,84.5)} "
               f"C{P(53,86.5)} {P(47,86.5)} {P(42,84.5)} ")
    else:
        mid = (f"C{P(86,64)} {P(70,79)} {P(60,84)} "
               f"C{P(56,85.8)} {P(52.6,85)} {P(50+w,82)} "
               f"L{P(50+w,notch_top)} A{w*k:.2f},{w*k:.2f} 0 0 0 {P(50-w,notch_top)} "
               f"L{P(50-w,82)} C{P(47.4,85)} {P(44,85.8)} {P(40,84)} ")
    return (f"M{P(50,8.5)} C{P(70,8.5)} {P(88,10)} {P(95,19)} "
            f"C{P(101,27)} {P(100,40)} {P(93,52)} " + mid + bas +
            f"C{P(0,40)} {P(-1,27)} {P(5,19)} "
            f"C{P(12,10)} {P(30,8.5)} {P(50,8.5)} Z")


def _virgule(P, s=1):
    """Narine en virgule : tête ronde côté centre, queue qui file vers l'extérieur
    et un peu vers le bas. s=1 narine gauche, s=-1 narine droite (miroir)."""
    def Q(x, y):
        x, y = 37 + (x - 37) * 1.12, 56 + (y - 56) * 1.12   # narines un peu plus grandes
        return P(x if s == 1 else 100 - x, y)
    return (f"M{Q(23,64)} C{Q(25.5,56)} {Q(32,49.5)} {Q(39.5,49)} "
            f"C{Q(45,48.7)} {Q(47.5,53)} {Q(46.8,56.5)} "
            f"C{Q(46,60.5)} {Q(42.5,62.5)} {Q(38.5,61.8)} "
            f"C{Q(33,61)} {Q(27.5,61.2)} {Q(23,64)} Z")


def _goutte(P, s=1):
    """Narine en goutte inclinée (pointe vers l'extérieur et le bas)."""
    def Q(x, y):
        return P(x if s == 1 else 100 - x, y)
    return (f"M{Q(28,60)} C{Q(30,52)} {Q(36,47)} {Q(41,48)} "
            f"C{Q(46,49)} {Q(47,55)} {Q(44,59)} "
            f"C{Q(40,63)} {Q(33,63)} {Q(28,60)} Z")


def truffe_a(ox, oy, k):
    """A. Coussin à deux lobes : contour large et arrondi, deux narines en virgule
    basses (tête vers le centre, queue vers l'extérieur), sillon central qui entaille
    le bas du contour (deux lobes, comme une vraie truffe)."""
    P = _P(ox, oy, k)
    return " ".join([_coussin(P, k, notch_top=66), _virgule(P, 1), _virgule(P, -1)])


def truffe_b(ox, oy, k):
    """B. Coussin, narines en goutte et sillon court isolé (pas d'encoche)."""
    P = _P(ox, oy, k)
    w = 2.4
    groove = (f"M{P(50-w,66)} A{w*k},{w*k} 0 0 1 {P(50+w,66)} L{P(50+w,78)} "
              f"A{w*k},{w*k} 0 0 1 {P(50-w,78)} Z")
    return " ".join([_coussin(P, k), _goutte(P, 1), _goutte(P, -1), groove])


def truffe_c(ox, oy, k):
    """C. Triangle doux (plus pointu, plus « chat ») : narines en goutte inclinée,
    sillon relié à une encoche en bas."""
    P = _P(ox, oy, k)
    w = 2.4
    outer = (f"M{P(50,12)} C{P(70,11)} {P(88,12)} {P(94,20)} "
             f"C{P(100,28)} {P(96,39)} {P(88,50)} "
             f"C{P(79,62)} {P(66,76)} {P(57,83)} "
             f"C{P(55,84.5)} {P(53.4,84.5)} {P(50+w,83)} "
             f"L{P(50+w,66)} A{w*k},{w*k} 0 0 0 {P(50-w,66)} L{P(50-w,83)} "
             f"C{P(46.6,84.5)} {P(45,84.5)} {P(43,83)} "
             f"C{P(34,76)} {P(21,62)} {P(12,50)} "
             f"C{P(4,39)} {P(0,28)} {P(6,20)} "
             f"C{P(12,12)} {P(30,11)} {P(50,12)} Z")
    nl = (f"M{P(28,58)} C{P(30,50)} {P(36,46)} {P(41,47)} "
          f"C{P(46,48)} {P(47,54)} {P(44,58)} "
          f"C{P(40,62)} {P(33,62)} {P(28,58)} Z")
    nr = (f"M{P(72,58)} C{P(70,50)} {P(64,46)} {P(59,47)} "
          f"C{P(54,48)} {P(53,54)} {P(56,58)} "
          f"C{P(60,62)} {P(67,62)} {P(72,58)} Z")
    return " ".join([outer, nl, nr])


VARIANTES = [
    ("A. Coussin à deux lobes", truffe_a),
    ("B. Coussin, sillon court", truffe_b),
    ("C. Triangle doux", truffe_c),
]


def rendu(fn, px, fg, bg, marge=0.10):
    """Rend la truffe dans un carré de px pixels (pictogramme centré, marge relative)."""
    S = 1000
    k = S * (1 - 2 * marge) / 100
    o = S * marge
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}">'
           f'<rect width="{S}" height="{S}" fill="{bg}"/>'
           f'<path fill="{fg}" fill-rule="evenodd" d="{fn(o, o, k)}"/></svg>')
    png = cairosvg.svg2png(bytestring=svg.encode(), output_width=px, output_height=px)
    return Image.open(BytesIO(png)).convert("RGB")


def main():
    fb = ImageFont.truetype(os.path.join(FONTS, "Inter-Bold.otf"), 30)
    fr = ImageFont.truetype(os.path.join(FONTS, "Inter-Regular.otf"), 20)
    col_w, W = 640, 640 * 3 + 40
    H = 1000
    pl = Image.new("RGB", (W, H), BLANC)
    d = ImageDraw.Draw(pl)
    for i, (nom, fn) in enumerate(VARIANTES):
        x = 20 + i * col_w
        d.text((x + 20, 24), nom, font=fb, fill=NUIT)
        # 256 px : rose sur bleu nuit, bleu nuit sur rose pâle
        pl.paste(rendu(fn, 256, ROSE, NUIT), (x + 20, 80))
        pl.paste(rendu(fn, 256, NUIT, ROSE_PALE), (x + 300, 80))
        d.text((x + 20, 346), "256 px", font=fr, fill=GRIS)
        # 32 px réels + agrandissement ×6 au plus proche voisin (ce que voit l'œil sur un onglet)
        y = 400
        for j, (fg, bg) in enumerate([(ROSE, NUIT), (NUIT, ROSE_PALE), (NUIT, BLANC)]):
            p32 = rendu(fn, 32, fg, bg, marge=0.04)
            pl.paste(p32, (x + 20 + j * 60, y))
            pl.paste(p32.resize((192, 192), Image.NEAREST), (x + 20 + j * 200, y + 60))
        d.text((x + 20, y + 262), "32 px (taille réelle, puis agrandi ×6)", font=fr, fill=GRIS)
        # 16 px pour info
        for j, (fg, bg) in enumerate([(ROSE, NUIT), (NUIT, BLANC)]):
            pl.paste(rendu(fn, 16, fg, bg, marge=0.04), (x + 20 + j * 30, y + 310))
        d.text((x + 90, y + 306), "16 px", font=fr, fill=GRIS)
    d.rectangle([0, H - 150, W, H], fill=ROSE_PALE)
    d.text((40, H - 120), "Choix retenu : A. Coussin à deux lobes (le plus lisible comme nez, même en 32 px)",
           font=fb, fill=NUIT)
    d.text((40, H - 72), "Palette A : bleu nuit #1B2A4A · rose poudré #E8A0B4 · rose pâle #FCEFF3 · blanc #FFFFFF",
           font=fr, fill=NUIT)
    pl.save(os.path.join(ICI, "truffes-variantes.png"))
    print("ok")


if __name__ == "__main__":
    main()
