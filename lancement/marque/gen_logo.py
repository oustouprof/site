#!/usr/bin/env python3
"""Génère le logo Petite Truffe : SVG autonomes (texte en tracés) + PNG."""
import math, os
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
import cairosvg
from PIL import Image

OUT = os.path.dirname(os.path.abspath(__file__))
import tempfile
TMP = tempfile.gettempdir()
FONT = "/root/.fonts/Fraunces-600.ttf"
TERRA, SAUGE, CREME, ENCRE = "#C8623E", "#7C9A82", "#F7F1E8", "#2B2622"
os.makedirs(OUT, exist_ok=True)


def text_path(text, size, x0, y0, fontfile=FONT):
    """Retourne (d, largeur, bbox) : le texte converti en tracés SVG, ligne de base à y0."""
    blob = hb.Blob.from_file_path(fontfile)
    face = hb.Face(blob)
    font = hb.Font(face)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf, {"kern": True, "liga": True})
    tt = TTFont(fontfile)
    gs = tt.getGlyphSet()
    order = tt.getGlyphOrder()
    upm = tt["head"].unitsPerEm
    s = size / upm
    pen = SVGPathPen(gs)
    bpen = BoundsPen(gs)
    x = 0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        name = order[info.codepoint]
        t = (s, 0, 0, -s, x0 + (x + pos.x_offset) * s, y0 - pos.y_offset * s)
        gs[name].draw(TransformPen(pen, t))
        gs[name].draw(TransformPen(bpen, t))
        x += pos.x_advance
    return pen.getCommands(), x * s, bpen.bounds


def ellipse(cx, cy, rx, ry, rot_deg):
    r = math.radians(rot_deg)
    dx, dy = rx * math.cos(r), rx * math.sin(r)
    return (f"M{cx+dx:.2f},{cy+dy:.2f} A{rx},{ry} {rot_deg} 1 0 {cx-dx:.2f},{cy-dy:.2f} "
            f"A{rx},{ry} {rot_deg} 1 0 {cx+dx:.2f},{cy+dy:.2f} Z")


def truffe(ox, oy, k):
    """Pictogramme « truffe » dans une boîte 100x100 mise à l'échelle k, origine (ox, oy).
    Contour large et arrondi (léger creux en haut, encoche en bas) + 2 narines en
    virgule + sillon central, le tout en evenodd (les trous laissent voir le fond)."""
    def P(x, y):
        return f"{ox + x*k:.2f},{oy + (y + 13)*k:.2f}"
    outer = (f"M{P(50,9)} C{P(58,4)} {P(74,2)} {P(86,6)} "
             f"C{P(96,10)} {P(100,21)} {P(99,32)} "
             f"C{P(98,47)} {P(88,61)} {P(73,69)} "
             f"C{P(65,73)} {P(58,74)} {P(54.5,73)} "
             f"C{P(52.5,72.5)} {P(51.2,70)} {P(50,68)} "
             f"C{P(48.8,70)} {P(47.5,72.5)} {P(45.5,73)} "
             f"C{P(42,74)} {P(35,73)} {P(27,69)} "
             f"C{P(12,61)} {P(2,47)} {P(1,32)} "
             f"C{P(0,21)} {P(4,10)} {P(14,6)} "
             f"C{P(26,2)} {P(42,4)} {P(50,9)} Z")
    # narine gauche : tête ronde vers le centre, queue qui file vers l'extérieur
    nl = (f"M{P(42,46)} C{P(42,39)} {P(34,36.5)} {P(27,39.5)} C{P(21,42.5)} {P(17,47.5)} {P(15.5,52.5)} C{P(21,50.5)} {P(25,50.5)} {P(30,52)} C{P(37,54)} {P(42,52)} {P(42,46)} Z")
    nr = (f"M{P(58,46)} C{P(58,39)} {P(66,36.5)} {P(73,39.5)} C{P(79,42.5)} {P(83,47.5)} {P(84.5,52.5)} C{P(79,50.5)} {P(75,50.5)} {P(70,52)} C{P(63,54)} {P(58,52)} {P(58,46)} Z")
    w = 1.8
    groove = (f"M{P(50-w,52)} A{w*k},{w*k} 0 0 1 {P(50+w,52)} L{P(50+w,62)} "
              f"A{w*k},{w*k} 0 0 1 {P(50-w,62)} Z")
    return " ".join([outer, nl, nr, groove])


def svg_doc(w, h, body, bg=None):
    bgr = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
            f'width="{w}" height="{h}">'
            f'<title>Petite Truffe</title>{bgr}{body}</svg>\n')


# ---------- Logo horizontal ----------
SIZE = 200                      # corps du texte (unités SVG)
icon_k = 1.9                    # pictogramme ~190 px
pad = 40
icon_w = 100 * icon_k
gap = 46
baseline = pad + 150            # aligne la truffe sur la hauteur de capitale
d_txt, adv, bb = text_path("Petite Truffe", SIZE, pad + icon_w + gap, baseline)
cap = 1400 / 2000 * SIZE
icon_top = baseline - cap / 2 - icon_w * 0.52
W = int(math.ceil(bb[2] + pad))
H = int(math.ceil(max(bb[3], icon_top + icon_w) + pad))
top_shift = -(min(bb[1], icon_top) - pad)  # recadrage vertical
H = int(math.ceil(H + top_shift))


def lockup(text_col, icon_col, bg=None):
    body = (f'<g transform="translate(0,{top_shift:.2f})">'
            f'<path fill="{icon_col}" fill-rule="evenodd" d="{truffe(pad, icon_top, icon_k)}"/>'
            f'<path fill="{text_col}" d="{d_txt}"/></g>')
    return svg_doc(W, H, body, bg)


variants = {
    "logo": lockup(ENCRE, TERRA),
    "logo-creme": lockup(ENCRE, TERRA, CREME),
    "logo-blanc": lockup("#FFFFFF", "#FFFFFF"),
}
for name, svg in variants.items():
    if name == "logo":
        open(f"{OUT}/logo.svg", "w").write(svg)
    else:
        open(f"{TMP}/{name}.svg", "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=f"{OUT}/{name}.png",
                     output_width=2000)
open(f"{OUT}/logo-blanc.svg", "w").write(variants["logo-blanc"])

# ---------- Icône carrée ----------
S = 1080
k = 6.2                          # truffe de 620 px
ix = (S - 100 * k) / 2
iy = (S - 100 * k) / 2 + 10      # légère compensation optique
icon_svg = svg_doc(S, S,
                   f'<path fill="{CREME}" fill-rule="evenodd" d="{truffe(ix, iy, k)}"/>',
                   bg=TERRA)
open(f"{OUT}/icone.svg", "w").write(icon_svg)
cairosvg.svg2png(bytestring=icon_svg.encode(), write_to=f"{OUT}/icone-1080.png",
                 output_width=1080)

# ---------- Favicons (truffe plus grande pour la lisibilité) ----------
kf = 7.6
fx = (S - 100 * kf) / 2
fy = (S - 100 * kf) / 2 + 12
fav_svg = svg_doc(S, S,
                  f'<path fill="{CREME}" fill-rule="evenodd" d="{truffe(fx, fy, kf)}"/>',
                  bg=TERRA)
open(TMP + "/favicon.svg", "w").write(fav_svg)
for px in (32, 180):
    cairosvg.svg2png(bytestring=fav_svg.encode(), write_to=f"{OUT}/favicon-{px}.png",
                     output_width=px, output_height=px)

for f in sorted(os.listdir(OUT)):
    if f.endswith(".png"):
        im = Image.open(f"{OUT}/{f}")
        print(f, im.size, im.mode)
print("logo viewBox", W, H)
