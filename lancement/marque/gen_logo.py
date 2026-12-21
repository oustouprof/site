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


def museau(ox, oy, k, disque=ROSE, trait=NUIT, reflet=BLANC):
    """Pictogramme « museau » (22/12/2026, planche palettes/museau-essais-2.png, dessin 2) :
    disque rose, truffe bleu nuit avec reflet, petit sourire. Lisible dès 16 px, chien ou
    chat. Boîte 100x100 à l'échelle k, origine (ox, oy) ; disque de rayon 46 centré."""
    return (f'<g transform="translate({ox:.2f},{oy:.2f}) scale({k:.4f})">'
            f'<circle cx="50" cy="50" r="46" fill="{disque}"/>'
            f'<path transform="translate(50 38) scale(.62)" fill="{trait}" '
            f'd="M0,-22 C20,-22 34,-17 34,-4 C34,8 14,22 0,22 C-14,22 -34,8 -34,-4 '
            f'C-34,-17 -20,-22 0,-22 Z"/>'
            f'<ellipse cx="42" cy="31" rx="6" ry="2.8" fill="{reflet}" transform="rotate(-14 42 31)"/>'
            f'<path d="M50,51 V59 C48,71 32,73 25,62 M50,59 C52,71 68,73 75,62" fill="none" '
            f'stroke="{trait}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></g>')


def svg_doc(w, h, body, bg=None):
    bgr = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
            f'width="{w}" height="{h}">'
            f'<title>Petite Truffe</title>{bgr}{body}</svg>\n')


# ---------- Logo horizontal ----------
SIZE = 200                      # corps du texte (unités SVG)
icon_k = 2.05                   # pictogramme ~190 px
pad = 24
icon_w = 100 * icon_k
gap = 26
baseline = pad + 150            # aligne la truffe sur la hauteur de capitale
d_txt, adv, bb = text_path("Petite Truffe", SIZE, pad + icon_w + gap, baseline)
cap = 1400 / 2000 * SIZE
icon_top = baseline - cap / 2 - 50 * icon_k
W = int(math.ceil(bb[2] + pad))
H = int(math.ceil(max(bb[3], icon_top + icon_w) + pad))
top_shift = -(min(bb[1], icon_top) - pad)  # recadrage vertical
H = int(math.ceil(H + top_shift))


def lockup(text_col, icon_col, bg=None):
    body = (f'<g transform="translate(0,{top_shift:.2f})">'
            f'{museau(pad, icon_top, icon_k)}'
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
iy = S / 2 - 50 * k               # centre la truffe (boîte utile y 8→86)
icon_svg = svg_doc(S, S,
                   museau(ix, iy, k),
                   bg=NUIT)
open(f"{OUT}/icone.svg", "w").write(icon_svg)
cairosvg.svg2png(bytestring=icon_svg.encode(), write_to=f"{OUT}/icone-1080.png",
                 output_width=1080)

# ---------- Favicons (truffe plus grande pour la lisibilité) ----------
kf = 11.2                         # truffe quasi bord à bord : lisible en 32 px
fx = (S - 100 * kf) / 2
fy = S / 2 - 50 * kf
fav_svg = svg_doc(S, S,
                  museau(fx, fy, kf),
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
