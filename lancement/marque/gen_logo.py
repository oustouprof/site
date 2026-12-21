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
# Palette A (22/12/2026) — remplace terracotta/crème/sauge, jugées trop proches de l'identité de Claude
NUIT, ROSE, ROSE_PALE, BLANC = "#1B2A4A", "#E8A0B4", "#FCEFF3", "#FFFFFF"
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


def museau(ox, oy, k, couleur):
    """Pictogramme « museau » (choisi le 22/12/2026, planche palettes/museau-essais.png) :
    truffe pleine avec son reflet (trou transparent) et petit sourire. Boîte 100x100 à
    l'échelle k, origine (ox, oy) ; le dessin occupe x 16-84 et y 12-80."""
    nez = ("M50,12 C70,12 84,17 84,30 C84,42 64,56 50,56 C36,56 16,42 16,30 "
           "C16,17 30,12 50,12 Z " + ellipse(39, 24, 9, 4, -14))
    return (f'<g transform="translate({ox:.2f},{oy:.2f}) scale({k:.4f})">'
            f'<path fill="{couleur}" fill-rule="evenodd" d="{nez}"/>'
            f'<path d="M50,54 V64 M50,64 C50,76 34,80 25,70 M50,64 C50,76 66,80 75,70" '
            f'fill="none" stroke="{couleur}" stroke-width="7" stroke-linecap="round" '
            f'stroke-linejoin="round"/></g>')


def svg_doc(w, h, body, bg=None):
    bgr = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
            f'width="{w}" height="{h}">'
            f'<title>Petite Truffe</title>{bgr}{body}</svg>\n')


# ---------- Logo horizontal ----------
SIZE = 200                      # corps du texte (unités SVG)
icon_k = 2.35                   # pictogramme ~190 px
pad = 24
icon_w = 100 * icon_k
gap = 12
baseline = pad + 150            # aligne la truffe sur la hauteur de capitale
d_txt, adv, bb = text_path("Petite Truffe", SIZE, pad + icon_w + gap, baseline)
cap = 1400 / 2000 * SIZE
icon_top = baseline - cap / 2 - 46 * icon_k  # centre du museau à y=46
W = int(math.ceil(bb[2] + pad))
H = int(math.ceil(max(bb[3], icon_top + icon_w) + pad))
top_shift = -(min(bb[1], icon_top) - pad)  # recadrage vertical
H = int(math.ceil(H + top_shift))


def lockup(text_col, icon_col, bg=None):
    body = (f'<g transform="translate(0,{top_shift:.2f})">'
            f'{museau(pad, icon_top, icon_k, icon_col)}'
            f'<path fill="{text_col}" d="{d_txt}"/></g>')
    return svg_doc(W, H, body, bg)


variants = {
    "logo": lockup(NUIT, ROSE),                    # fond transparent, pour fonds clairs
    "logo-fond-blanc": lockup(NUIT, ROSE, BLANC),  # remplace logo-creme (palette A)
    "logo-blanc": lockup(BLANC, BLANC),            # pour fond bleu nuit ou photo sombre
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
k = 8.0                          # truffe d'environ 730 px (reste dans le cercle de recadrage)
ix = (S - 100 * k) / 2
iy = S / 2 - 46 * k               # centre la truffe (boîte utile y 8→86)
icon_svg = svg_doc(S, S,
                   museau(ix, iy, k, ROSE),
                   bg=NUIT)
open(f"{OUT}/icone.svg", "w").write(icon_svg)
cairosvg.svg2png(bytestring=icon_svg.encode(), write_to=f"{OUT}/icone-1080.png",
                 output_width=1080)

# ---------- Favicons (truffe plus grande pour la lisibilité) ----------
kf = 12.4                         # truffe quasi bord à bord : lisible en 32 px
fx = (S - 100 * kf) / 2
fy = S / 2 - 46 * kf
fav_svg = svg_doc(S, S,
                  museau(fx, fy, kf, ROSE),
                  bg=NUIT)
open(TMP + "/favicon.svg", "w").write(fav_svg)
for px in (32, 180):
    cairosvg.svg2png(bytestring=fav_svg.encode(), write_to=f"{OUT}/favicon-{px}.png",
                     output_width=px, output_height=px)

for f in sorted(os.listdir(OUT)):
    if f.endswith(".png"):
        im = Image.open(f"{OUT}/{f}")
        print(f, im.size, im.mode)
print("logo viewBox", W, H)
