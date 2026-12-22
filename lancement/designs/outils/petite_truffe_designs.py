#!/usr/bin/env python3
"""Petite Truffe : génération des modèles de design (SVG modifiable, PNG d'impression, aperçu).

Usage :
  # régénérer tous les modèles (SVG + PNG + aperçus + tests nom long)
  python3 petite_truffe_designs.py --tout

  # préparer un fichier d'impression final pour une commande
  python3 petite_truffe_designs.py --produit affiche-portrait-animal --modele 1 \
      --prenom "Princesse Caramel" --photo /chemin/photo.jpg --sortie commande-1001.png

  # nouveaux produits (catalogue v2)
  python3 petite_truffe_designs.py --produit toile-portrait-animal --modele 2 --prenom "Biscuit" \
      --photo photo.jpg --sortie toile-1002.png [--bord-toile miroir]
  python3 petite_truffe_designs.py --produit mug-portrait-animal --modele 3 --prenom "Biscuit" \
      --photo photo.jpg --sortie mug-portrait-1003.png
  python3 petite_truffe_designs.py --produit coffret-toile-mug --modele 1 --prenom "Biscuit" \
      --photo photo.jpg --sortie coffret-1004.png   # écrit coffret-1004-toile.png et coffret-1004-mug.png

  # catalogue v3 (tailles calculées, À VÉRIFIER dans l'éditeur Printful)
  python3 petite_truffe_designs.py --produit affiche-portrait-animal-30x40 --modele 1 --prenom "Biscuit" --photo photo.jpg --sortie a40-1005.png
  python3 petite_truffe_designs.py --produit housse-coussin-portrait-animal --modele 2 --prenom "Biscuit" --photo photo.jpg --sortie housse-1006.png
      # écrit aussi housse-1006-verso.png (verso uni)
  python3 petite_truffe_designs.py --produit tote-bag-brode-maman-de --modele 1 --prenom "Biscuit" --sortie tote-1007.png
      # modèles 1 Chien, 2 Chat, 3 Pattes ; pas de photo ; prénom 14 caractères maximum
  python3 petite_truffe_designs.py --produit plaid-portrait-animal --modele 2 --prenom "Biscuit" --photo photo.jpg --sortie plaid-1008.png
  python3 petite_truffe_designs.py --produit affiche-souvenir-animal --modele 1 --taille 30x40 --prenom "Biscuit" \
      --naissance 2011 --depart 2025 --photo photo.jpg --sortie souvenir-1009.png

  # contrôler seulement la photo du client (résolution, netteté, exposition)
  python3 petite_truffe_designs.py --controle-seul --produit toile-portrait-animal --modele 2 --photo photo.jpg

Dimensions et identifiants Printful : voir gabarits.json (à côté de ce script).

Polices : Fraunces (Bold/Regular), Caveat (Bold/Regular), Inter (Bold/Regular), licences OFL.
Le texte est mesuré avec Pillow pour réduire la taille du prénom si besoin, puis
passer sur 2 lignes (coupure à l'espace) si le prénom contient un espace.
"""
import argparse, base64, io, math, os, sys
from xml.sax.saxutils import escape
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from rendu_svg import POLICES, svg2png

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)  # .../designs
FONTDIRS = [POLICES, os.path.expanduser("~/.fonts")]  # les polices du dépôt d'abord

# Anciennes couleurs (abandonnées le 22/12/2026, trop proches de l'identité de Claude). Gardées
# seulement pour les scripts qui les importent encore ; les designs utilisent la palette A ci-dessous.
TERRA, SAUGE, CREME, ENCRE = "#C8623E", "#7C9A82", "#F7F1E8", "#2B2622"
# Palette A des designs imprimés (22/12/2026) : ROSE_S = rose soutenu pour les petits textes
# (4,94:1 sur blanc), ROSE = rose poudré réservé au décor (jamais de texte rose poudré sur blanc).
NUIT, ROSE, ROSE_S, ROSE_PALE, BLANC = "#1B2A4A", "#E8A0B4", "#B84A70", "#FCEFF3", "#FFFFFF"
MENTION = "Visuel de design, ce n'est pas une photo du produit"

def _f(name):
    for d in FONTDIRS:
        p = os.path.join(d, name)
        if os.path.exists(p):
            return p
    raise FileNotFoundError(name)

FONT_FILES = {
    ("Fraunces", "bold"): lambda: _f("Fraunces-700.ttf"),
    ("Fraunces", "normal"): lambda: _f("Fraunces-400.ttf"),
    ("Caveat", "bold"): lambda: _f("Caveat-700.ttf"),
    ("Caveat", "normal"): lambda: _f("Caveat-400.ttf"),
    ("Inter", "bold"): lambda: _f("Inter-Bold.otf"),
    ("Inter", "normal"): lambda: _f("Inter-Regular.otf"),
}
_cache = {}
def font(family, weight, size=1000):
    k = (family, weight, size)
    if k not in _cache:
        _cache[k] = ImageFont.truetype(FONT_FILES[(family, weight)](), size)
    return _cache[k]

def text_width(text, family, weight, size, ls_em=0.0):
    w = font(family, weight).getlength(text) * size / 1000.0
    return w + ls_em * size * max(len(text) - 1, 0)

def fit_name(name, family, weight, max_size, min_size, max_w, ls_em=0.0, allow_two_lines=True):
    """Renvoie (lignes, taille, ok). Réduit la taille, puis 2 lignes si un espace existe."""
    size = max_size
    while size > min_size and text_width(name, family, weight, size, ls_em) > max_w:
        size *= 0.98
    if text_width(name, family, weight, size, ls_em) <= max_w:
        return [name], round(size, 1), True
    if allow_two_lines and " " in name.strip():
        words = name.split()
        best = None
        for i in range(1, len(words)):
            a, b = " ".join(words[:i]), " ".join(words[i:])
            m = max(text_width(a, family, weight, 1, ls_em), text_width(b, family, weight, 1, ls_em))
            if best is None or m < best[0]:
                best = (m, [a, b])
        lines = best[1]
        size = max_size * 0.82
        while size > min_size and max(text_width(l, family, weight, size, ls_em) for l in lines) > max_w:
            size *= 0.98
        ok = max(text_width(l, family, weight, size, ls_em) for l in lines) <= max_w
        return lines, round(size, 1), ok
    return [name], round(size, 1), False

# ---------- petites illustrations en code ----------
def paw(cx, cy, s, color, rot=0):
    return (f'<g transform="translate({cx:.1f},{cy:.1f}) rotate({rot}) scale({s/100:.4f})" fill="{color}">'
            '<ellipse cx="0" cy="18" rx="30" ry="25"/>'
            '<ellipse cx="-34" cy="-14" rx="12" ry="16" transform="rotate(-20 -34 -14)"/>'
            '<ellipse cx="-12" cy="-34" rx="12" ry="17" transform="rotate(-6 -12 -34)"/>'
            '<ellipse cx="12" cy="-34" rx="12" ry="17" transform="rotate(6 12 -34)"/>'
            '<ellipse cx="34" cy="-14" rx="12" ry="16" transform="rotate(20 34 -14)"/></g>')

def bone(cx, cy, s, color, rot=0):
    return (f'<g transform="translate({cx:.1f},{cy:.1f}) rotate({rot}) scale({s/100:.4f})" fill="{color}">'
            '<rect x="-34" y="-9" width="68" height="18" rx="4"/>'
            '<circle cx="-36" cy="-11" r="13"/><circle cx="-36" cy="11" r="13"/>'
            '<circle cx="36" cy="-11" r="13"/><circle cx="36" cy="11" r="13"/></g>')

def fish(cx, cy, s, color, eye, rot=0):
    return (f'<g transform="translate({cx:.1f},{cy:.1f}) rotate({rot}) scale({s/100:.4f})">'
            f'<ellipse cx="-8" cy="0" rx="34" ry="20" fill="{color}"/>'
            f'<path d="M20,0 L46,-20 L46,20 Z" fill="{color}"/>'
            f'<circle cx="-26" cy="-5" r="4.5" fill="{eye}"/></g>')

def heart(cx, cy, s, color, rot=0):
    return (f'<g transform="translate({cx:.1f},{cy:.1f}) rotate({rot}) scale({s/100:.4f})">'
            f'<path fill="{color}" d="M0,-18 C-10,-42 -48,-38 -48,-8 C-48,16 -18,30 0,46 C18,30 48,16 48,-8 C48,-38 10,-42 0,-18 Z"/></g>')

def star(cx, cy, s, color, rot=0):
    pts = []
    for i in range(10):
        r = 48 if i % 2 == 0 else 20
        a = math.radians(-90 + i * 36)
        pts.append(f"{r*math.cos(a):.2f},{r*math.sin(a):.2f}")
    return (f'<g transform="translate({cx:.1f},{cy:.1f}) rotate({rot}) scale({s/100:.4f})">'
            f'<polygon fill="{color}" points="{" ".join(pts)}"/></g>')

def text_el(lines, x, y, family, weight, size, color, anchor="middle", ls_em=0.0, el_id=None, line_gap=1.0):
    """y = ligne de base de la DERNIÈRE ligne si plusieurs lignes (le bloc monte)."""
    idattr = f' id="{el_id}"' if el_id else ""
    ls = f' letter-spacing="{ls_em*size:.1f}"' if ls_em else ""
    n = len(lines)
    out = [f'<text{idattr} x="{x}" font-family="{family}" font-weight="{weight}" font-size="{size}" '
           f'fill="{color}" text-anchor="{anchor}"{ls}>']
    for i, l in enumerate(lines):
        yy = y - (n - 1 - i) * size * line_gap
        out.append(f'<tspan x="{x}" y="{yy:.1f}">{escape(l)}</tspan>')
    out.append('</text>')
    return "".join(out)

# ---------- zone photo ----------
def photo_zone(clip_id, shape_svg, bbox, mode, photo_b64=None):
    """shape_svg : élément de forme (path/circle/rect) sans fill. bbox=(x,y,w,h)."""
    x, y, w, h = bbox
    defs = f'<clipPath id="{clip_id}">{shape_svg}</clipPath>'
    if mode == "final" and photo_b64:
        body = (f'<image x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice" '
                f'xlink:href="data:image/jpeg;base64,{photo_b64}"/>')
    elif mode == "apercu":
        # photo factice : formes abstraites (pas une photo d'animal)
        body = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#{clip_id}-g)"/>'
                f'<circle cx="{x+w*0.30}" cy="{y+h*0.35}" r="{w*0.32}" fill="{ROSE}" opacity="0.55"/>'
                f'<circle cx="{x+w*0.72}" cy="{y+h*0.62}" r="{w*0.36}" fill="{NUIT}" opacity="0.35"/>'
                f'<ellipse cx="{x+w*0.5}" cy="{y+h*0.95}" rx="{w*0.6}" ry="{h*0.22}" fill="{NUIT}" opacity="0.18"/>')
        defs += (f'<linearGradient id="{clip_id}-g" x1="0" y1="0" x2="1" y2="1">'
                 f'<stop offset="0" stop-color="#FCEFF3"/><stop offset="1" stop-color="#DDE3EE"/></linearGradient>')
    else:  # template : cadre clairement marqué
        fs = max(min(w, h) * 0.075, 40)
        body = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{ROSE_PALE}"/>'
                f'<g stroke="#F3D5DF" stroke-width="{fs*0.18:.1f}">'
                + "".join(f'<line x1="{x+i*w/14:.1f}" y1="{y}" x2="{x+i*w/14 - h:.1f}" y2="{y+h}"/>' for i in range(0, 29))
                + '</g>'
                f'<text x="{x+w/2}" y="{y+h/2}" font-family="Inter" font-weight="bold" font-size="{fs:.0f}" '
                f'fill="{NUIT}" text-anchor="middle">VOTRE PHOTO ICI</text>'
                f'<text x="{x+w/2}" y="{y+h/2+fs*1.1:.0f}" font-family="Inter" font-weight="normal" font-size="{fs*0.36:.0f}" '
                f'fill="{NUIT}" text-anchor="middle">(photo de l’animal, recadrée dans ce cadre)</text>')
    content = f'<g id="zone-photo" clip-path="url(#{clip_id})">{body}</g>'
    return defs, content

def svg_doc(w, h, defs, body, dpi_note):
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<!-- Petite Truffe - modèle de design. {dpi_note}\n'
            f'     Prénom : élément id="prenom" (texte réel, police nommée). Photo : groupe id="zone-photo".\n'
            f'     Pour un fichier final, préférer outils/petite_truffe_designs.py (ajuste la taille du prénom). -->\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{w}" height="{h}" viewBox="0 0 {w} {h}">\n<defs>{defs}</defs>\n{body}\n</svg>\n')

# =====================================================================
# AFFICHE 21 x 30 cm : 2480 x 3543 px à 300 dpi, fond plein (pas de transparence)
# =====================================================================
AW, AH = 2480, 3543
AFF_NOTE = "Affiche 21 x 30 cm, 2480 x 3543 px à 300 dpi (calculé, à confirmer avec le gabarit Printful). Fond perdu : garder textes et photo à plus de 120 px des bords."

def aff_arche(name, mode, photo_b64=None, sub="notre petite truffe adorée"):
    x0, x1, top, bot = 390, 2090, 330, 2330
    r = (x1 - x0) / 2
    arch = f'M{x0},{bot} L{x0},{top+r} A{r},{r} 0 0 1 {x1},{top+r} L{x1},{bot} Z'
    d, pz = photo_zone("clip-arche", f'<path d="{arch}"/>', (x0, top, x1 - x0, bot - top), mode, photo_b64)
    o = 46
    arch2 = f'M{x0-o},{bot+o} L{x0-o},{top+r} A{r+o},{r+o} 0 0 1 {x1+o},{top+r} L{x1+o},{bot+o} Z'
    lines, size, ok = fit_name(name, "Fraunces", "bold", 400, 200, 2000, allow_two_lines=False)
    body = [f'<rect width="{AW}" height="{AH}" fill="{BLANC}"/>',
            pz, f'<path d="{arch2}" fill="none" stroke="{ROSE_S}" stroke-width="16"/>',
            text_el(lines, AW/2, 2800, "Fraunces", "bold", size, NUIT, el_id="prenom", line_gap=0.95),
            text_el([sub], AW/2, 3040, "Caveat", "bold", 150, ROSE_S, el_id="sous-titre")]
    for i in range(5):
        body.append(paw(AW/2 + (i - 2) * 170, 3260, 70, ROSE, rot=(-12 if i % 2 else 12)))
    return svg_doc(AW, AH, d, "\n".join(body), AFF_NOTE), ok, size, lines

def aff_medaillon(name, mode, photo_b64=None, sub="PETIT CŒUR À QUATRE PATTES"):
    cx, cy, r = AW/2, 1330, 800
    d, pz = photo_zone("clip-medaillon", f'<circle cx="{cx}" cy="{cy}" r="{r}"/>', (cx-r, cy-r, 2*r, 2*r), mode, photo_b64)
    body = [f'<rect width="{AW}" height="{AH}" fill="{NUIT}"/>',
            f'<circle cx="{cx}" cy="{cy}" r="{r+40}" fill="{BLANC}"/>', pz,
            f'<circle cx="{cx}" cy="{cy}" r="{r+95}" fill="none" stroke="{BLANC}" stroke-width="8" stroke-dasharray="4 30" stroke-linecap="round"/>']
    for i in range(12):
        a = math.radians(-90 + i * 30 + 15)
        px, py = cx + (r + 190) * math.cos(a), cy + (r + 190) * math.sin(a)
        if py > cy + r * 0.55:  # pas de décor sous le médaillon (place de la bannière)
            continue
        body.append(star(px, py, 70, BLANC, rot=i*7) if i % 2 == 0 else heart(px, py, 55, ROSE))
    # bannière
    by, bh, bx0, bx1 = 2420, 560, 280, 2200
    body.append(f'<path d="M{bx0-120},{by+70} L{bx0},{by+70} L{bx0},{by+bh-70} L{bx0-120},{by+bh-70} L{bx0-50},{by+bh/2} Z" fill="{ROSE}"/>')
    body.append(f'<path d="M{bx1+120},{by+70} L{bx1},{by+70} L{bx1},{by+bh-70} L{bx1+120},{by+bh-70} L{bx1+50},{by+bh/2} Z" fill="{ROSE}"/>')
    body.append(f'<rect x="{bx0}" y="{by}" width="{bx1-bx0}" height="{bh}" rx="40" fill="{BLANC}"/>')
    lines, size, ok = fit_name(name, "Fraunces", "bold", 330, 170, 1700, allow_two_lines=False)
    base = by + bh/2 + size*0.35 + (size*0.45 if len(lines) == 2 else 0)
    body.append(text_el(lines, AW/2, base, "Fraunces", "bold", size, NUIT, el_id="prenom", line_gap=0.95))
    body.append(text_el([sub], AW/2, 3260, "Inter", "bold", 84, BLANC, ls_em=0.18, el_id="sous-titre"))
    return svg_doc(AW, AH, d, "\n".join(body), AFF_NOTE), ok, size, lines

def aff_geometrique(name, mode, photo_b64=None, sub="petit nom, grand cœur"):
    x, y, w, h = 340, 400, 1800, 1800
    d, pz = photo_zone("clip-geo", f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="90"/>', (x, y, w, h), mode, photo_b64)
    body = [f'<rect width="{AW}" height="{AH}" fill="{BLANC}"/>',
            f'<circle cx="0" cy="0" r="1050" fill="{NUIT}"/>',
            f'<circle cx="{AW}" cy="{AH}" r="680" fill="{ROSE}"/>',
            f'<rect x="{AW-620}" y="240" width="380" height="380" fill="none" stroke="{ROSE}" stroke-width="14" transform="rotate(12 {AW-430} 430)"/>']
    for i in range(6):
        for j in range(4):
            body.append(f'<circle cx="{200+i*70}" cy="{2700+j*70}" r="11" fill="{NUIT}" opacity="0.55"/>')
    body.append(f'<rect x="{x+28}" y="{y+28}" width="{w}" height="{h}" rx="90" fill="{ROSE}"/>')
    body.append(pz)
    lines, size, ok = fit_name(name.upper(), "Inter", "bold", 300, 150, 1900, ls_em=0.06, allow_two_lines=False)
    body.append(text_el(lines, AW/2, 2640, "Inter", "bold", size, NUIT, ls_em=0.06, el_id="prenom", line_gap=1.0))
    xs = [AW/2 + (i - 2) * 230 for i in range(5)]
    yy = 2930
    body += [bone(xs[0], yy, 110, ROSE, -20), fish(xs[1], yy, 100, ROSE, BLANC), heart(xs[2], yy, 85, ROSE),
             star(xs[3], yy, 95, ROSE, 10), paw(xs[4], yy, 95, ROSE, 15)]
    body.append(text_el([sub], AW/2, 3200, "Caveat", "bold", 140, NUIT, el_id="sous-titre"))
    return svg_doc(AW, AH, d, "\n".join(body), AFF_NOTE), ok, size, lines

# =====================================================================
# MUG 11 oz : 2700 x 1050 px (9 x 3,5 po à 300 dpi), fond transparent
# Dimensions par HYPOTHÈSE, à vérifier dans le gabarit « File guidelines » Printful.
# =====================================================================
MW, MH = 2700, 1050
MUG_NOTE = "Mug 11 oz, tour complet 2700 x 1050 px (9 x 3,5 po à 300 dpi) PAR HYPOTHÈSE, à vérifier avec le gabarit Printful. Fond transparent. Anse sur les bords gauche/droit : rien d'important à moins de 150 px des bords."

def mug_face_classique(cx, name, prefix):
    lines, size, ok = fit_name(name, "Fraunces", "bold", 300, 130, 1020)
    out = [text_el([prefix], cx, 330, "Caveat", "bold", 190, ROSE_S, el_id=None)]
    nb = 640 if len(lines) == 1 else 700
    out.append(text_el(lines, cx, nb, "Fraunces", "bold", size, NUIT, line_gap=0.92))
    out.append(heart(cx, 815, 46, ROSE_S))
    for k in (-1, 1):
        out.append(paw(cx + k * 150, 820, 50, ROSE, rot=k * 15))
        out.append(paw(cx + k * 290, 800, 42, ROSE, rot=k * 25))
    return out, ok, size, lines

def mug_classique(name, mode, photo_b64=None, prefix="Maman de"):
    body = [f'<!-- deux faces identiques, centrées à x=675 et x=2025 -->']
    res = None
    for i, cx in enumerate((675, 2025)):
        part, ok, size, lines = mug_face_classique(cx, name, prefix)
        if i == 0:
            part[1] = part[1].replace("<text ", '<text id="prenom" ', 1)
            part[0] = part[0].replace("<text ", '<text id="prefixe" ', 1)
        else:
            part[1] = part[1].replace("<text ", '<text id="prenom-2" ', 1)
        body += part
        res = (ok, size, lines)
    if mode == "apercu_fond":
        pass
    return svg_doc(MW, MH, "", "\n".join(body), MUG_NOTE), *res

def mug_badge(name, mode, photo_b64=None, prefix="MAMAN DE"):
    cx, cy, r = MW/2, MH/2, 420
    body = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{NUIT}"/>',
            f'<circle cx="{cx}" cy="{cy}" r="{r-30}" fill="none" stroke="{BLANC}" stroke-width="6" stroke-dasharray="2 22" stroke-linecap="round"/>',
            text_el([prefix], cx, cy - 120, "Inter", "bold", 64, BLANC, ls_em=0.2, el_id="prefixe")]
    lines, size, ok = fit_name(name, "Fraunces", "bold", 210, 95, 640)
    base = cy + size*0.35 + 20 + (size*0.45 if len(lines) == 2 else 0)
    body.append(text_el(lines, cx, base, "Fraunces", "bold", size, BLANC, el_id="prenom", line_gap=0.92))
    body.append(star(cx, cy + 250, 50, ROSE))
    # chemin de pattes de part et d'autre du badge
    for side in (-1, 1):
        for k in range(5):
            px = cx + side * (560 + k * 150)
            py = cy + (110 if k % 2 == 0 else -110) + side * 30
            body.append(paw(px, py, 78, ROSE, rot=90 * side + (15 if k % 2 else -15)))
    return svg_doc(MW, MH, "", "\n".join(body), MUG_NOTE), ok, size, lines

def mug_etoiles(name, mode, photo_b64=None, prefix="MAMAN DE"):
    body = []
    res = None
    for i, cx in enumerate((675, 2025)):
        pid = ' id="prefixe"' if i == 0 else ""
        body.append(text_el([prefix], cx, 300, "Inter", "bold", 78, NUIT, ls_em=0.3, el_id=("prefixe" if i == 0 else None)))
        body.append(f'<rect x="{cx-60}" y="340" width="120" height="8" rx="4" fill="{ROSE}"/>')
        lines, size, ok = fit_name(name, "Fraunces", "normal", 280, 120, 1000)
        nb = 620 if len(lines) == 1 else 690
        body.append(text_el(lines, cx, nb, "Fraunces", "normal", size, NUIT, el_id=("prenom" if i == 0 else f"prenom-{i+1}"), line_gap=0.92))
        res = (ok, size, lines)
        # frise : os, poisson, coeur, étoile
        items = [star, bone, heart, fish, star, bone, heart]
        for k, fn in enumerate(items):
            x = cx + (k - 3) * 135
            y = 830 + (14 if k % 2 else -14)
            if fn is fish:
                body.append(fish(x, y, 62, ROSE, "#FFFFFF"))
            elif fn is bone:
                body.append(bone(x, y, 62, ROSE_S, rot=-25))
            elif fn is heart:
                body.append(heart(x, y, 46, ROSE))
            else:
                body.append(star(x, y, 50, NUIT, rot=k * 9))
    return svg_doc(MW, MH, "", "\n".join(body), MUG_NOTE), *res

# =====================================================================
PRODUCTS = {
    "affiche-portrait-animal": {
        "size": (AW, AH), "transparent": False, "photo": True,
        "models": [("modele-1-arche", aff_arche), ("modele-2-medaillon", aff_medaillon), ("modele-3-geometrique", aff_geometrique)],
    },
    "mug-maman-de": {
        "size": (MW, MH), "transparent": True, "photo": False,
        "models": [("modele-1-classique", mug_classique), ("modele-2-badge-pattes", mug_badge), ("modele-3-etoiles", mug_etoiles)],
    },
}

def render_png(svg, w, h, out_w=None):
    kw = dict(bytestring=svg.encode("utf-8"), output_width=out_w or w, output_height=(int(h * out_w / w) if out_w else h))
    return Image.open(io.BytesIO(svg2png(**kw))).convert("RGBA")

def label_font(size, bold=False):
    return ImageFont.truetype(FONT_FILES[("Inter", "bold" if bold else "normal")](), size)

NOMS = {"modele-1-arche": "arche", "modele-2-medaillon": "médaillon", "modele-3-geometrique": "géométrique",
        "modele-1-classique": "classique", "modele-2-badge-pattes": "badge et pattes", "modele-3-etoiles": "étoiles"}
FACE_CX = {"modele-2-badge-pattes": 1350}

# Couleurs de PRÉSENTATION des aperçus (palette A, 22/12/2026) : fond, traits, titre, bandeau.
# Le design lui-même est rendu tel qu'il sera imprimé (palette A des designs, ci-dessus).
PRES_NUIT, PRES_BLANC, PRES_FOND, PRES_TRAIT = "#1B2A4A", "#FFFFFF", "#FCEFF3", "#C9CED8"

def apercu(product, title, design_img, path, face_cx=675):
    W, H = 1200, 1200
    bg = Image.new("RGB", (W, H), PRES_FOND)
    dr = ImageDraw.Draw(bg)
    if product.startswith("affiche"):
        dh = 920
        dw = int(design_img.width * dh / design_img.height)
        dimg = design_img.resize((dw, dh), Image.LANCZOS).convert("RGB")
        x, y = (W - dw) // 2, 80
        sh = Image.new("RGBA", (dw + 60, dh + 60), (0, 0, 0, 0))
        ImageDraw.Draw(sh).rectangle([30, 30, dw + 30, dh + 30], fill=(27, 42, 74, 80))
        sh = sh.filter(ImageFilter.GaussianBlur(14))
        bg.paste(sh, (x - 18, y - 12), sh)
        bg.paste(dimg, (x, y))
    else:
        # silhouette simple de mug + fichier à plat
        body_w, body_h = 520, 560
        bx, by = 300, 70
        dr.rounded_rectangle([bx, by, bx + body_w, by + body_h], 40, fill="#FFFFFF", outline=PRES_TRAIT, width=4)
        dr.ellipse([bx + body_w - 40, by + 120, bx + body_w + 170, by + 420], outline="#FFFFFF", width=48)
        dr.ellipse([bx + body_w - 40, by + 120, bx + body_w + 170, by + 420], outline=PRES_TRAIT, width=3)
        dr.rounded_rectangle([bx, by, bx + body_w, by + body_h], 40, fill="#FFFFFF", outline=PRES_TRAIT, width=4)
        # face visible = moitié gauche du fichier (x 0..1350) centrée sur le corps
        face = design_img.crop((face_cx - 525, 0, face_cx + 525, 1050))
        fw = body_w - 40
        fh = int(face.height * fw / face.width)
        face = face.resize((fw, fh), Image.LANCZOS)
        bg.paste(face, (bx + 20, by + (body_h - fh) // 2), face)
        # fichier à plat
        fw2 = 900
        fh2 = int(design_img.height * fw2 / design_img.width)
        flat = design_img.resize((fw2, fh2), Image.LANCZOS)
        fx, fy = 150, 665
        dr.rectangle([fx - 2, fy - 2, fx + fw2 + 2, fy + fh2 + 2], fill="#FFFFFF", outline=PRES_TRAIT, width=2)
        bg.paste(flat, (fx, fy), flat)
        dr.text((fx, fy + fh2 + 8), "Fichier à plat : tour complet du mug (anse sur les bords)", font=label_font(22), fill=PRES_NUIT)
    dr.text((W // 2, H - 100), title, font=label_font(34, True), fill=PRES_NUIT, anchor="mm")
    dr.rectangle([0, H - 64, W, H], fill=PRES_NUIT)
    dr.text((W // 2, H - 32), MENTION, font=label_font(30), fill=PRES_BLANC, anchor="mm")
    bg.save(path, optimize=True)

def save_print_png(img, path, transparent):
    if not transparent:
        img = img.convert("RGB")
    img.save(path, dpi=(300, 300))

def build_all():
    report = []
    for product, spec in PRODUCTS.items():
        w, h = spec["size"]
        for idx, (mname, fn) in enumerate(spec["models"], 1):
            d = os.path.join(ROOT, product, mname)
            os.makedirs(d, exist_ok=True)
            svg, ok, size, lines = fn("Biscuit", "template")
            open(os.path.join(d, f"{mname}.svg"), "w", encoding="utf-8").write(svg)
            img = render_png(svg, w, h)
            save_print_png(img, os.path.join(d, f"impression-{w}x{h}px.png"), spec["transparent"])
            svg_a, *_ = fn("Biscuit", "apercu")
            img_a = render_png(svg_a, w, h)
            apercu(product, f"Modèle {idx} : {NOMS.get(mname, mname)}", img_a, os.path.join(d, "apercu.png"), FACE_CX.get(mname, 675))
            svg_t, ok_t, size_t, lines_t = fn("Princesse Caramel", "apercu")
            apercu(product, f"Test nom long : Princesse Caramel ({'tient' if ok_t else 'DÉBORDE'})", render_png(svg_t, w, h), os.path.join(d, "test-nom-long.png"), FACE_CX.get(mname, 675))
            # longueur max : mot unique sans espace (1 ligne) et prénom composé (2 lignes)
            mono = "Mirabellechocolatcaramelvanille"
            comp = "Princesse Caramel Vanille Chocolat"
            mx1 = max(n for n in range(3, 31) if fn(mono[:n], "template")[1]) if fn(mono[:3], "template")[1] else 0
            mx2 = 0
            for n in range(3, 34):
                s = comp[:n].strip()
                if fn(s, "template")[1]:
                    mx2 = n
            report.append((product, mname, size, size_t, lines_t, ok_t, mx1, mx2))
            print(product, mname, "Biscuit", size, "| long:", lines_t, size_t, ok_t, "| max 1 mot:", mx1, "| max composé:", mx2)
    return report

# =====================================================================
# CONTRÔLE DE LA PHOTO DU CLIENT (résolution, netteté, exposition), numpy seulement
# =====================================================================
# Cadre photo de chaque modèle d'affiche, en px dans le fichier 2480 x 3543 (voir aff_*).
CADRES_AFFICHE = {1: (1700, 2000), 2: (1600, 1600), 3: (1800, 1800)}
# Résolution effective de la photo dans son cadre (dpi) : refus sous 150 (minimum Printful), OK dès 200.
DPI_REFUS, DPI_OK = 150, 200
# Netteté : variance du laplacien (image ramenée à 1000 px de grand côté, niveaux 0-255),
# prise sur les 10 % de carreaux les plus nets (le sujet peut être net sur un fond flou).
NET_REFUS, NET_OK = 50, 150
# Exposition : luminosité moyenne (0 = noir, 255 = blanc).
EXPO_REFUS, EXPO_OK = (40, 225), (70, 195)
VERDICTS = ["OK", "Limite (prévenir le client)", "Refus (demander une autre photo)"]

def charger_photo(photo):
    """Ouvre la photo (HEIC d'iPhone compris, orientation EXIF corrigée, couleurs converties en sRGB)
    et renvoie (image RGB, base64 JPEG)."""
    from PIL import ImageCms, ImageOps
    try:
        import pillow_heif
        pillow_heif.register_heif_opener()
    except ImportError:
        if str(photo).lower().endswith((".heic", ".heif")):
            sys.exit("Photo HEIC (iPhone) : installer les outils avec « python3 -m pip install -r requirements.txt ».")
    im = ImageOps.exif_transpose(Image.open(photo))
    icc = im.info.get("icc_profile")
    if icc and im.mode == "RGB":   # iPhone : Display P3 ; sans conversion les couleurs seraient ternes
        try:
            im = ImageCms.profileToProfile(im, ImageCms.ImageCmsProfile(io.BytesIO(icc)),
                                           ImageCms.createProfile("sRGB"), outputMode="RGB")
        except ImageCms.PyCMSError:
            print("Remarque : profil de couleurs illisible, couleurs gardées telles quelles.", file=sys.stderr)
    if im.mode in ("RGBA", "LA", "P"):   # image détourée : fond blanc, pas noir
        im = im.convert("RGBA")
        im = Image.alpha_composite(Image.new("RGBA", im.size, "white"), im)
    im = im.convert("RGB")
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=95)
    return im, base64.b64encode(buf.getvalue()).decode()

def nettete(im, taille=1000):
    """Variance du laplacien. L'image est ramenée à `taille` px de grand côté (au plus 1000, la
    taille du cadre à l'impression pour un petit produit) et son contraste est étiré (1er-99e
    centile) : une photo sombre mais nette n'est pas comptée comme floue."""
    import numpy as np
    g = im.convert("L")
    if max(g.size) > taille:
        r = taille / max(g.size)
        g = g.resize((max(1, round(g.width * r)), max(1, round(g.height * r))), Image.LANCZOS)
    a = np.asarray(g, dtype=np.float32)
    lo, hi = np.percentile(a, (1, 99))
    a = (a - lo) * (255.0 / max(hi - lo, 1.0))
    lap = a[:-2, 1:-1] + a[2:, 1:-1] + a[1:-1, :-2] + a[1:-1, 2:] - 4 * a[1:-1, 1:-1]
    n = 8
    hs, ws = lap.shape[0] // n, lap.shape[1] // n
    if hs < 4 or ws < 4:
        return float(lap.var())
    tiles = [lap[i*hs:(i+1)*hs, j*ws:(j+1)*ws].var() for i in range(n) for j in range(n)]
    return float(np.percentile(tiles, 90))

def cadre_photo_px(product, model, taille="21x30"):
    """Taille (l, h) du cadre photo dans le fichier d'impression du produit."""
    if product == "housse-coussin-portrait-animal":
        return HOUSSE_CADRES[model]
    if product == "plaid-portrait-animal":
        bw, bh = PLAID_CADRES[model]
        return round(bw * PLW / 2500), round(bh * PLW / 2500)
    fw, fh = CADRES_AFFICHE[model]   # souvenir : cadres identiques aux modèles 1 et 2 de l'affiche
    if product == "affiche-portrait-animal-30x40" or (product == "affiche-souvenir-animal" and taille == "30x40"):
        return round(fw * A4H / AH), round(fh * A4H / AH)
    if product == "affiche-souvenir-animal":
        return fw, fh
    k = {"affiche-portrait-animal": 1.0, "toile-portrait-animal": TH / AH,
         "coffret-toile-mug": TH / AH, "mug-portrait-animal": MUG_PORTRAIT_H / AH}[product]
    return round(fw * k), round(fh * k)

def controle_photo(im, product, model, label="photo", avant_generation=True, taille="21x30"):
    """Affiche le contrôle et renvoie l'indice du verdict (0 OK, 1 Limite, 2 Refus)."""
    import numpy as np
    pw, ph = im.size
    fw, fh = cadre_photo_px(product, model, taille)
    # textiles imprimés à 150 dpi (housse, plaid) : refus sous 100 dpi, OK dès 150 dpi
    dpi_f = NOUVEAUX.get(product, {}).get("dpi", 300)
    refus, okd = (100, 150) if dpi_f == 150 else (DPI_REFUS, DPI_OK)
    dpi = dpi_f / max(fw / pw, fh / ph)  # la photo couvre le cadre (recadrage centré)
    r_res = 2 if dpi < refus else (1 if dpi < okd else 0)
    mini = (math.ceil(fw * refus / dpi_f), math.ceil(fh * refus / dpi_f))
    conseil = (math.ceil(fw * okd / dpi_f), math.ceil(fh * okd / dpi_f))
    v = nettete(im, min(1000, max(fw, fh)))
    r_net = 2 if v < NET_REFUS else (1 if v < NET_OK else 0)
    m = float(np.asarray(im.convert("L"), dtype=np.float32).mean())
    r_exp = 2 if (m < EXPO_REFUS[0] or m > EXPO_REFUS[1]) else (1 if (m < EXPO_OK[0] or m > EXPO_OK[1]) else 0)
    sens = " (trop sombre)" if m < EXPO_OK[0] else (" (trop claire)" if m > EXPO_OK[1] else "")
    court = ["OK", "Limite", "Refus"]
    print(f"Contrôle de la {label} ({pw} x {ph} px) pour {product}, modèle {model} :")
    print(f"  - Résolution : {court[r_res]} : environ {dpi:.0f} dpi dans le cadre photo de {fw} x {fh} px "
          f"(la partie gardée après recadrage doit faire au moins {mini[0]} x {mini[1]} px, conseillé {conseil[0]} x {conseil[1]} px)")
    print(f"  - Netteté : {court[r_net]} : variance du laplacien {v:.0f} (refus sous {NET_REFUS}, OK dès {NET_OK})")
    print(f"  - Exposition : {court[r_exp]} : luminosité moyenne {m:.0f}/255{sens} (OK entre {EXPO_OK[0]} et {EXPO_OK[1]})")
    verdict = max(r_res, r_net, r_exp)
    print(f"  => {VERDICTS[verdict]}")
    if verdict == 2 and avant_generation:
        print("  Les fichiers sont quand même produits pour contrôle : ne pas les envoyer à Printful.")
    return verdict

# =====================================================================
# TOILE 8 x 10 po (Printful 3 / 19293) : face 2400 x 3000 px à 300 dpi, mêmes modèles que l'affiche.
# Le design de l'affiche (rapport 0,70) est mis à la hauteur de la toile (rapport 0,80) ; le fond
# et les formes décoratives sont prolongés à gauche et à droite (viewBox élargi), rien n'est étiré.
# Bords du châssis : NON DOCUMENTÉS publiquement. Dimensions à confirmer dans l'éditeur de commande Printful.
# =====================================================================
TW, TH = 2400, 3000
MARGE_MIROIR_PX = 450  # 1,5 po à 300 dpi : zone officielle 3300 x 3900 px (API Printful, 22/12/2026)
TOILE_NOTE = ("Toile 8 x 10 po (Printful 3 / 19293), face 2400 x 3000 px à 300 dpi (calcul, À CONFIRMER dans "
              "l'éditeur de commande Printful). Bords du châssis non documentés : voir l'option « bord-toile » du script.")
AVERT_TOILE = ("ATTENTION toile : dimensions et bords (miroir, couleur unie ou image prolongée) À CONFIRMER dans "
               "l'éditeur de commande Printful avant d'envoyer le fichier.")

def toile_svg(fn, name, mode, photo_b64=None):
    svg, ok, size, lines = fn(name, mode, photo_b64)
    vw = AH * TW / TH            # largeur du viewBox en unités de l'affiche
    x0 = -(vw - AW) / 2          # bande ajoutée de chaque côté
    head_old = f'width="{AW}" height="{AH}" viewBox="0 0 {AW} {AH}"'
    head_new = f'width="{TW}" height="{TH}" viewBox="{x0:.1f} 0 {vw:.1f} {AH}"'
    bg_old = f'<rect width="{AW}" height="{AH}" fill='
    bg_new = f'<rect x="{x0:.1f}" width="{vw:.1f}" height="{AH}" fill='
    assert svg.count(head_old) == 1 and svg.count(bg_old) == 1, "gabarit d'affiche inattendu"
    svg = svg.replace(head_old, head_new).replace(bg_old, bg_new).replace(AFF_NOTE, TOILE_NOTE)
    return svg, ok, size, lines

def bord_etendu(img, m):
    """Ajoute m px sur les 4 côtés en prolongeant la couleur du bord (pas de texte répété sur la tranche)."""
    import numpy as np
    a = np.asarray(img.convert("RGB"))
    return Image.fromarray(np.pad(a, ((m, m), (m, m), (0, 0)), mode="edge"))


def bord_miroir(img, m):
    """Ajoute une marge de m px sur les 4 côtés, remplie par le bord de l'image en miroir."""
    T = Image.Transpose
    w, h = img.size
    m = min(m, w, h)
    out = Image.new(img.mode, (w + 2 * m, h + 2 * m))
    out.paste(img, (m, m))
    out.paste(img.crop((0, 0, m, h)).transpose(T.FLIP_LEFT_RIGHT), (0, m))
    out.paste(img.crop((w - m, 0, w, h)).transpose(T.FLIP_LEFT_RIGHT), (w + m, m))
    out.paste(img.crop((0, 0, w, m)).transpose(T.FLIP_TOP_BOTTOM), (m, 0))
    out.paste(img.crop((0, h - m, w, h)).transpose(T.FLIP_TOP_BOTTOM), (m, h + m))
    for (cx, cy), (px, py) in [((0, 0), (0, 0)), ((w - m, 0), (w + m, 0)),
                               ((0, h - m), (0, h + m)), ((w - m, h - m), (w + m, h + m))]:
        out.paste(img.crop((cx, cy, cx + m, cy + m)).transpose(T.ROTATE_180), (px, py))
    return out

# =====================================================================
# MUG PORTRAIT 11 oz : noir brillant (Printful 300 / 9323) ou blanc intérieur rose (403 / 12578).
# Même fichier pour les deux : 2700 x 1050 px transparent, design de l'affiche répété sur les deux
# faces (comme portrait_mug_design() dans maquettes_printful.py). Format NON confirmé officiellement.
# =====================================================================
MUG_PORTRAIT_H = MH - 60
MUG_PORTRAIT_FACES = (675, 2025)
AVERT_MUG = ("Mug : 2700 x 1050 px, zone officielle Printful pour les mugs blancs ; sur le mug noir (2250 x 925 px), "
             "Printful réduit le même fichier pour le faire tenir. Zone imprimée blanche : le blanc ressort bien.")

def mug_portrait_img(fn, name, mode, photo_b64=None):
    svg, ok, size, lines = fn(name, mode, photo_b64)
    aff = render_png(svg, AW, AH).convert("RGB")
    f = Image.new("RGBA", (MW, MH), (0, 0, 0, 0))
    h = MUG_PORTRAIT_H
    w = int(AW * h / AH)
    a = aff.resize((w, h), Image.LANCZOS).convert("RGBA")
    for c in MUG_PORTRAIT_FACES:
        f.paste(a, (c - w // 2, (MH - h) // 2), a)
    return f, ok, size, lines

# Produits du catalogue v2 (préparation de commande seulement, pas dans --tout).
AFF_MODELES = PRODUCTS["affiche-portrait-animal"]["models"]
NOUVEAUX = {
    "toile-portrait-animal": {"size": (TW, TH), "photo": True},
    "mug-portrait-animal": {"size": (MW, MH), "photo": True},
    "coffret-toile-mug": {"photo": True},  # toile modèle N + mug « Maman de » modèle N
}

# =====================================================================
# CATALOGUE v3 (21/12/2026) : affiche 30 x 40, housse de coussin 45 x 45, tote brodé « Maman de »,
# plaid 76 x 102, affiche souvenir 21 x 30 / 30 x 40. Toutes les tailles en px sont des CALCULS
# (dimension x résolution) : À VÉRIFIER dans l'éditeur Printful (les gabarits officiels demandent
# une connexion). Détail : gabarits.json.
# =====================================================================

def etendre_svg(svg, W, H, note_old, note_new, w0=AW, h0=AH):
    """Met un design d'affiche (w0 x h0 unités) au format W x H px sans rien étirer : le viewBox est
    élargi (ou rehaussé) de façon symétrique et le rectangle de fond prolongé (comme toile_svg)."""
    head_old = f'width="{w0}" height="{h0}" viewBox="0 0 {w0} {h0}"'
    bg_old = f'<rect width="{w0}" height="{h0}" fill='
    assert svg.count(head_old) == 1 and svg.count(bg_old) == 1, "gabarit inattendu"
    if W / H >= w0 / h0:      # plus large : on prolonge à gauche et à droite
        vw, vh = h0 * W / H, h0
        x0, y0 = -(vw - w0) / 2, 0
    else:                     # plus haut : on prolonge en haut et en bas
        vw, vh = w0, w0 * H / W
        x0, y0 = 0, -(vh - h0) / 2
    svg = svg.replace(head_old, f'width="{W}" height="{H}" viewBox="{x0:.2f} {y0:.2f} {vw:.2f} {vh:.2f}"')
    svg = svg.replace(bg_old, f'<rect x="{x0:.2f}" y="{y0:.2f}" width="{vw:.2f}" height="{vh:.2f}" fill=')
    if note_old:
        svg = svg.replace(note_old, note_new)
    return svg

# ---------- 1. Affiche 30 x 40 cm (Printful 268 / 8948) : 3543 x 4724 px à 300 dpi ----------
A4W, A4H = 3543, 4724
AFF40_NOTE = ("Affiche 30 x 40 cm (Printful 268 / 8948), 3543 x 4724 px à 300 dpi (calcul, À VÉRIFIER dans "
              "l'éditeur Printful). Même design que l'affiche 21 x 30, fond prolongé à gauche et à droite.")

def affiche40_svg(fn, name, mode, photo_b64=None):
    svg, ok, size, lines = fn(name, mode, photo_b64)
    return etendre_svg(svg, A4W, A4H, AFF_NOTE, AFF40_NOTE), ok, size, lines

# ---------- 2. Housse de coussin 45 x 45 cm (Printful 89 / 4568) ----------
# L'API donne « dimensions : 19x19 » pour ce produit : housse 18 x 18 po + couture. Fichier recto
# 2850 x 2850 px (19 x 19 po à 150 dpi, calcul), dont 75 px (0,5 po) de couture sur chaque bord.
# Visage et prénom à plus de 2,5 cm du bord fini : HSAFE = 75 + 148 ≈ 230 px du bord du fichier.
HS, HDPI, HCOUTURE, HSAFE = 2850, 150, 75, 230
HOUSSE_NOTE = ("Housse de coussin 45 x 45 cm (Printful 89 / 4568), recto 2850 x 2850 px à 150 dpi (19 x 19 po : "
               "18 po + couture, calcul À VÉRIFIER dans l'éditeur Printful). Photo et prénom à plus de 230 px des "
               "bords (2,5 cm du bord fini). Verso : fichier -verso, couleur unie.")

def _hdoc(defs, body):
    return svg_doc(HS, HS, defs, "\n".join(body), HOUSSE_NOTE)

def housse_arche(name, mode, photo_b64=None, sub="notre petite truffe adorée"):
    x0, x1, top, bot = 775, 2075, 300, 1830
    r = (x1 - x0) / 2
    arch = f'M{x0},{bot} L{x0},{top+r} A{r},{r} 0 0 1 {x1},{top+r} L{x1},{bot} Z'
    defs, pz = photo_zone("clip-h-arche", f'<path d="{arch}"/>', (x0, top, x1 - x0, bot - top), mode, photo_b64)
    o = 40
    arch2 = f'M{x0-o},{bot+o} L{x0-o},{top+r} A{r+o},{r+o} 0 0 1 {x1+o},{top+r} L{x1+o},{bot+o} Z'
    lines, size, ok = fit_name(name, "Fraunces", "bold", 360, 180, 2200, allow_two_lines=False)
    body = [f'<rect width="{HS}" height="{HS}" fill="{BLANC}"/>', pz,
            f'<path d="{arch2}" fill="none" stroke="{ROSE_S}" stroke-width="14"/>',
            text_el(lines, HS/2, 2240, "Fraunces", "bold", size, NUIT, el_id="prenom"),
            text_el([sub], HS/2, 2440, "Caveat", "bold", 140, ROSE_S, el_id="sous-titre")]
    for i in range(5):
        body.append(paw(HS/2 + (i - 2) * 160, 2575, 60, ROSE, rot=(-12 if i % 2 else 12)))
    return _hdoc(defs, body), ok, size, lines

def housse_medaillon(name, mode, photo_b64=None, sub="PETIT CŒUR À QUATRE PATTES"):
    cx, cy, r = HS/2, 1110, 700
    defs, pz = photo_zone("clip-h-med", f'<circle cx="{cx}" cy="{cy}" r="{r}"/>', (cx-r, cy-r, 2*r, 2*r), mode, photo_b64)
    body = [f'<rect width="{HS}" height="{HS}" fill="{NUIT}"/>',
            f'<circle cx="{cx}" cy="{cy}" r="{r+40}" fill="{BLANC}"/>', pz,
            f'<circle cx="{cx}" cy="{cy}" r="{r+95}" fill="none" stroke="{BLANC}" stroke-width="8" stroke-dasharray="4 30" stroke-linecap="round"/>']
    for i in range(12):
        a = math.radians(-90 + i * 30 + 15)
        px, py = cx + (r + 185) * math.cos(a), cy + (r + 185) * math.sin(a)
        if py > cy + r * 0.55:
            continue
        body.append(star(px, py, 64, BLANC, rot=i*7) if i % 2 == 0 else heart(px, py, 50, ROSE))
    by, bh, bx0, bx1 = 1990, 430, 560, 2290
    body.append(f'<path d="M{bx0-110},{by+60} L{bx0},{by+60} L{bx0},{by+bh-60} L{bx0-110},{by+bh-60} L{bx0-45},{by+bh/2} Z" fill="{ROSE}"/>')
    body.append(f'<path d="M{bx1+110},{by+60} L{bx1},{by+60} L{bx1},{by+bh-60} L{bx1+110},{by+bh-60} L{bx1+45},{by+bh/2} Z" fill="{ROSE}"/>')
    body.append(f'<rect x="{bx0}" y="{by}" width="{bx1-bx0}" height="{bh}" rx="40" fill="{BLANC}"/>')
    lines, size, ok = fit_name(name, "Fraunces", "bold", 310, 160, 1550, allow_two_lines=False)
    body.append(text_el(lines, HS/2, by + bh/2 + size*0.35, "Fraunces", "bold", size, NUIT, el_id="prenom"))
    body.append(text_el([sub], HS/2, 2565, "Inter", "bold", 74, BLANC, ls_em=0.18, el_id="sous-titre"))
    return _hdoc(defs, body), ok, size, lines

def housse_geometrique(name, mode, photo_b64=None, sub="petit nom, grand cœur"):
    x, y, w, h = 675, 300, 1500, 1500
    defs, pz = photo_zone("clip-h-geo", f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="90"/>', (x, y, w, h), mode, photo_b64)
    body = [f'<rect width="{HS}" height="{HS}" fill="{BLANC}"/>',
            f'<circle cx="0" cy="0" r="1050" fill="{NUIT}"/>',
            f'<circle cx="{HS}" cy="{HS}" r="680" fill="{ROSE}"/>',
            f'<rect x="{HS-600}" y="260" width="340" height="340" fill="none" stroke="{ROSE}" stroke-width="13" transform="rotate(12 {HS-430} 430)"/>']
    for i in range(5):
        for j in range(4):
            body.append(f'<circle cx="{300+i*66}" cy="{2240+j*66}" r="10" fill="{NUIT}" opacity="0.55"/>')
    body.append(f'<rect x="{x+26}" y="{y+26}" width="{w}" height="{h}" rx="90" fill="{ROSE}"/>')
    body.append(pz)
    lines, size, ok = fit_name(name.upper(), "Inter", "bold", 290, 140, 1950, ls_em=0.06, allow_two_lines=False)
    body.append(text_el(lines, HS/2, 2120, "Inter", "bold", size, NUIT, ls_em=0.06, el_id="prenom"))
    xs = [HS/2 + (i - 2) * 220 for i in range(5)]
    yy = 2350
    body += [bone(xs[0], yy, 100, ROSE, -20), fish(xs[1], yy, 92, ROSE, BLANC), heart(xs[2], yy, 78, ROSE),
             star(xs[3], yy, 88, ROSE, 10), paw(xs[4], yy, 88, ROSE, 15)]
    body.append(text_el([sub], HS/2, 2570, "Caveat", "bold", 125, NUIT, el_id="sous-titre"))
    return _hdoc(defs, body), ok, size, lines

HOUSSE_MODELES = [("modele-1-arche", housse_arche), ("modele-2-medaillon", housse_medaillon),
                  ("modele-3-geometrique", housse_geometrique)]
HOUSSE_FOND = {1: BLANC, 2: NUIT, 3: BLANC}  # couleur du verso uni (palette A)
HOUSSE_CADRES = {1: (1300, 1530), 2: (1400, 1400), 3: (1500, 1500)}

# ---------- 3. Tote bag brodé « Maman de » (Printful 1553 / 49323, coton naturel) ----------
# Placement API : « embroidery_apparel_front » (2,95 $ de plus d'après l'API). Zone de broderie
# maximale non publiée : fichier carré 1200 x 1200 px à 300 dpi (≈ 10 x 10 cm), À VÉRIFIER.
# Pas de photo : texte + petite silhouette, 2 couleurs de fil du nuancier Printful.
BS, BDPI = 1200, 300
TOTE_MAX = 14
# Fils de la liste officielle Printful (api.printful.com/products/1553, option « thread_colors_apparel »,
# relevé du 21/12/2026). Palette A (22/12/2026) : bleu marine 1966 Navy + rose 1910 Flamingo pour les
# 3 modèles (remplacent 1800 Black, 1672 Old Gold et 1987 Orange).
FILS = {"1966 Navy": "#333366", "1910 Flamingo": "#CC3366"}
TOTE_NOTE = ("Tote bag brodé (Printful 1553 / 49323), broderie avant « embroidery_apparel_front », fichier "
             "1200 x 1200 px à 300 dpi (≈ 10 x 10 cm, zone maximale À VÉRIFIER dans l'éditeur Printful). "
             "Fond transparent, aplats de 2 couleurs de fil du nuancier Printful, pas de dégradé.")

def silhouette_chien(c, c2):
    """Chien assis de profil (boîte 400 x 420), oreille, œil et truffe dans le 2e fil."""
    return (f'<g fill="{c}"><path d="M58 118 C58 106 70 100 84 100 L112 98 C116 76 136 50 172 48 C206 46 226 70 228 100 '
            'C232 130 236 150 250 170 C300 210 336 260 340 320 C344 360 330 388 300 392 L120 392 '
            'C106 392 102 380 112 372 L128 362 L128 250 C124 220 116 194 114 172 C102 166 92 160 80 158 '
            'C64 156 56 140 58 118 Z"/>'
            f'<path d="M332 318 C378 306 390 262 372 222" fill="none" stroke="{c}" stroke-width="22" stroke-linecap="round"/></g>'
            f'<g fill="{c2}"><path d="M170 62 C200 56 216 80 212 118 C210 146 196 160 184 152 C170 142 164 100 170 62 Z"/>'
            '<circle cx="140" cy="92" r="12"/><ellipse cx="62" cy="112" rx="14" ry="12"/></g>')

def silhouette_chat(c, c2=None):
    """Chat assis vu de dos (boîte 400 x 420), un seul fil."""
    return (f'<g fill="{c}"><path d="M200 170 C120 170 96 250 104 320 C110 370 140 392 200 392 C260 392 290 370 296 320 '
            'C304 250 280 170 200 170 Z"/><circle cx="200" cy="128" r="66"/>'
            '<path d="M140 104 L146 30 L194 74 Z"/><path d="M260 104 L254 30 L206 74 Z"/>'
            f'<path d="M282 378 C352 392 384 340 352 292" fill="none" stroke="{c}" stroke-width="24" stroke-linecap="round"/></g>')

def pattes_motif(c, c2=None):
    """Trois empreintes en diagonale (boîte 400 x 420)."""
    return paw(82, 330, 135, c, -20) + paw(200, 210, 135, c, -8) + paw(318, 92, 135, c, 8)

TOTE_MODELES = {1: ("modele-1-chien", "Chien", silhouette_chien, "1910 Flamingo"),
                2: ("modele-2-chat", "Chat", silhouette_chat, "1966 Navy"),
                3: ("modele-3-pattes", "Pattes", pattes_motif, "1910 Flamingo")}

def tote_svg(model, name, prefix="Maman de"):
    """Renvoie (svg, ok, taille, lignes, fils). ok = False si le prénom dépasse 14 caractères ou ne
    tient pas à 130 px (hauteur des capitales ≈ 8 mm, minimum conseillé pour la broderie : 6 mm)."""
    slug, nom, fn, fil1 = TOTE_MODELES[model]
    c1, c2 = FILS[fil1], FILS["1966 Navy"]
    sil_h, sil_y = 470, 70
    k = sil_h / 420
    body = [f'<g id="motif" transform="translate({BS/2 - 200*k:.1f},{sil_y}) scale({k:.4f})">{fn(c1, c2)}</g>']
    # « Maman de » : même fil que le motif (chat : 2e fil rose Flamingo, la silhouette étant marine)
    c_pref = c1 if model != 2 else FILS["1910 Flamingo"]
    body.append(text_el([prefix], BS/2, 770, "Caveat", "bold", 200, c_pref, el_id="prefixe"))
    lines, size, ok = fit_name(name, "Fraunces", "bold", 280, 130, 1140, allow_two_lines=False)
    if len(name.strip()) > TOTE_MAX:
        ok = False
    body.append(text_el(lines, BS/2, 1050, "Fraunces", "bold", size, c2, el_id="prenom"))
    fils = sorted({fil1, "1966 Navy"} | ({"1910 Flamingo"} if model == 2 else set()))
    svg = (f'<?xml version="1.0" encoding="UTF-8"?>\n<!-- Petite Truffe - broderie tote « Maman de », modèle {model} '
           f'{nom}. {TOTE_NOTE} Fils : {", ".join(fils)}. -->\n'
           f'<svg xmlns="http://www.w3.org/2000/svg" width="{BS}" height="{BS}" viewBox="0 0 {BS} {BS}">\n'
           + "\n".join(body) + "\n</svg>\n")
    return svg, ok, size, lines, fils

# ---------- 4. Plaid 76 x 102 cm (Printful 395 / 22609, « Throw blanket 30″×40″ ») ----------
# 4500 x 6000 px à 150 dpi (30 x 40 po, calcul À VÉRIFIER). Les 3 modèles de plaid_designs.py
# (viewBox 2500 x 3000, rapport 0,83) sont mis au rapport 0,75 en prolongeant le fond en haut et en bas.
PLW, PLH, PLDPI = 4500, 6000, 150
PLAID_NOTE = ("Plaid 76 x 102 cm (Printful 395 / 22609, 30 x 40 po), 4500 x 6000 px à 150 dpi, portrait (calcul "
              "À VÉRIFIER dans l'éditeur Printful). viewBox 2500 x 3333 (1 unité = 1,8 px). Textes et photo à plus "
              "de 150 unités (270 px, 4,6 cm) des bords.")
PLAID_CADRES = {1: (1600, 1660), 2: (1520, 1520), 3: (1700, 1650)}  # unités du viewBox (plaid_designs)

def plaid_svg(model, name, mode, photo_b64=None):
    import plaid_designs as pl   # import ici : plaid_designs importe ce module
    _, fn, _ = pl.MODELS[model - 1]
    svg, ok, size, lines, bbox = fn(name, mode, photo_b64)
    # l'en-tête de plaid_designs donne la taille du grand plaid (7500 x 9000 px) : on le ramène aux
    # unités du viewBox avant de passer au format 30 x 40 po
    head = f'width="{pl.PW}" height="{pl.PH}" viewBox="0 0 {pl.VW} {pl.VH}"'
    assert svg.count(head) == 1, "gabarit de plaid inattendu"
    svg = svg.replace(head, f'width="{pl.VW}" height="{pl.VH}" viewBox="0 0 {pl.VW} {pl.VH}"')
    svg = etendre_svg(svg, PLW, PLH, pl.NOTE, PLAID_NOTE, w0=pl.VW, h0=pl.VH)
    vh = pl.VW * PLH / PLW
    y0 = -(vh - pl.VH) / 2
    # cadre fin du modèle Arche : suit le nouveau format
    svg = svg.replace(f'<rect x="80" y="80" width="{pl.VW-160}" height="{pl.VH-160}"',
                      f'<rect x="80" y="{y0+80:.2f}" width="{pl.VW-160}" height="{vh-160:.2f}"')
    return svg, ok, size, lines

# ---------- 5. Affiche souvenir 21 x 30 / 30 x 40 (Printful 268 / 8947, 8948) ----------
def souvenir_svg(model, name, mode, photo_b64=None, naissance=None, depart=None, taille="21x30"):
    import souvenir as sv        # import ici : souvenir importe ce module
    svg, ok, size, lines = sv._fn(model, naissance, depart)(name, mode, photo_b64)
    if taille == "30x40":
        svg = etendre_svg(svg, A4W, A4H, sv.NOTE, sv.NOTE.replace("21 x 30 cm, 2480 x 3543", "30 x 40 cm, 3543 x 4724"))
    return svg, ok, size, lines

V3 = {
    "affiche-portrait-animal-30x40": {"size": (A4W, A4H), "photo": True, "dpi": 300, "modeles": 3},
    "housse-coussin-portrait-animal": {"size": (HS, HS), "photo": True, "dpi": HDPI, "modeles": 3},
    "tote-bag-brode-maman-de": {"size": (BS, BS), "photo": False, "dpi": BDPI, "modeles": 3},
    "plaid-portrait-animal": {"size": (PLW, PLH), "photo": True, "dpi": PLDPI, "modeles": 3},
    "affiche-souvenir-animal": {"photo": True, "dpi": 300, "modeles": 2},  # taille selon --taille
}
NOUVEAUX.update(V3)

def _final_v3(product, model, name, b64, out, prefix=None, taille="21x30", naissance=None, depart=None):
    mode = "final" if b64 else "template"
    base = os.path.splitext(out)[0]
    if product == "affiche-portrait-animal-30x40":
        svg, ok, size, lines = affiche40_svg(AFF_MODELES[model - 1][1], name, mode, b64)
        w, h, dpi, transp = A4W, A4H, 300, False
    elif product == "housse-coussin-portrait-animal":
        svg, ok, size, lines = HOUSSE_MODELES[model - 1][1](name, mode, b64)
        w, h, dpi, transp = HS, HS, HDPI, False
        verso = Image.new("RGB", (HS, HS), HOUSSE_FOND[model])
        verso.save(f"{base}-verso.png", dpi=(HDPI, HDPI))
        print(f"écrit {base}-verso.png ({HS}x{HS}px, verso uni {HOUSSE_FOND[model]})")
    elif product == "tote-bag-brode-maman-de":
        if len(name.strip()) > TOTE_MAX:
            print(f"ATTENTION : « {name} » fait {len(name.strip())} caractères, maximum {TOTE_MAX} en broderie.", file=sys.stderr)
        svg, ok, size, lines, fils = tote_svg(model, name, prefix or "Maman de")
        w, h, dpi, transp = BS, BS, BDPI, True
        print(f"Fils à choisir dans l'éditeur Printful : {', '.join(fils)}")
    elif product == "plaid-portrait-animal":
        svg, ok, size, lines = plaid_svg(model, name, mode, b64)
        w, h, dpi, transp = PLW, PLH, PLDPI, False
    else:  # affiche-souvenir-animal
        svg, ok, size, lines = souvenir_svg(model, name, mode, b64, naissance, depart, taille)
        w, h = (A4W, A4H) if taille == "30x40" else (AW, AH)
        dpi, transp = 300, False
    img = render_png(svg, w, h)
    if not transp:
        img = img.convert("RGB")
    if product == "plaid-portrait-animal":   # zone officielle Printful : 33 x 43 po = 4950 x 6450 px
        img = bord_etendu(img, 225)
        w, h = img.size
    img.save(out, dpi=(dpi, dpi))
    open(base + ".svg", "w", encoding="utf-8").write(svg)
    print(f"{product} : taille {w}x{h}px à {dpi} dpi (zone officielle Printful, API du 22/12/2026).", file=sys.stderr)
    return _resultat(ok, out, w, h, size, lines, f", {dpi} dpi")

def _resultat(ok, out, w, h, size, lines, extra=""):
    print(f"{'OK' if ok else 'À REFAIRE (prénom trop long)'} {out} ({w}x{h}px{extra}) taille prénom {size}px, lignes {lines}")
    if not ok:
        print("ATTENTION : le prénom ne tient pas à la taille minimale. Raccourcir le prénom.", file=sys.stderr)
    return ok

def _final_standard(product, model, name, b64, out, prefix=None):
    spec = PRODUCTS[product]
    mname, fn = spec["models"][model - 1]
    if prefix and model in (2, 3):   # Badge et Étoiles : tout en capitales, comme « MAMAN DE »
        prefix = prefix.upper()
    kwargs = {"prefix": prefix} if prefix and not spec["photo"] else {}
    svg, ok, size, lines = fn(name, "final" if b64 else "template", b64, **kwargs)
    w, h = spec["size"]
    save_print_png(render_png(svg, w, h), out, spec["transparent"])
    open(os.path.splitext(out)[0] + ".svg", "w", encoding="utf-8").write(svg)
    return _resultat(ok, out, w, h, size, lines)

def _final_toile(model, name, b64, out, bord="etendu", marge=MARGE_MIROIR_PX):
    fn = AFF_MODELES[model - 1][1]
    svg, ok, size, lines = toile_svg(fn, name, "final" if b64 else "template", b64)
    img = render_png(svg, TW, TH)
    open(os.path.splitext(out)[0] + ".svg", "w", encoding="utf-8").write(svg)  # face seule
    extra = ", face seule"
    if bord == "etendu":
        img = bord_etendu(img, marge)
        extra = f", face {TW}x{TH} + bord prolongé de {marge} px"
    if bord == "miroir":
        img = bord_miroir(img.convert("RGB"), marge)
        extra = f", face {TW}x{TH} + bord miroir de {marge} px"
    save_print_png(img, out, False)
    print(AVERT_TOILE, file=sys.stderr)
    return _resultat(ok, out, img.width, img.height, round(size * TH / AH, 1), lines, extra)

def _final_mug_portrait(model, name, b64, out):
    fn = AFF_MODELES[model - 1][1]
    img, ok, size, lines = mug_portrait_img(fn, name, "final" if b64 else "template", b64)
    save_print_png(img, out, True)
    print(AVERT_MUG, file=sys.stderr)
    print("Même fichier pour le mug noir (Printful 300 / 9323) et le mug blanc à intérieur rose (Printful 403 / 12578).")
    return _resultat(ok, out, MW, MH, round(size * MUG_PORTRAIT_H / AH, 1), lines, ", fond transparent")

def build_final(product, model, name, photo, out, prefix=None, bord="etendu", marge=MARGE_MIROIR_PX,
                taille="21x30", naissance=None, depart=None):
    a_photo = PRODUCTS[product]["photo"] if product in PRODUCTS else NOUVEAUX[product]["photo"]
    if product in V3 and model > V3[product]["modeles"]:
        sys.exit(f"{product} : modèle {model} inexistant (modèles 1 à {V3[product]['modeles']})")
    b64 = None
    if photo and a_photo:
        im, b64 = charger_photo(photo)
        controle_photo(im, product, model, taille=taille)
    elif photo:
        print(f"Remarque : {product} n'utilise pas de photo, elle est ignorée.", file=sys.stderr)
    elif a_photo:
        print("Remarque : pas de --photo, le cadre « VOTRE PHOTO ICI » est laissé vide (fichier de contrôle).", file=sys.stderr)
    if prefix and product in ("affiche-portrait-animal", "toile-portrait-animal", "mug-portrait-animal"):
        print(f"Remarque : --prefixe ne sert pas pour {product}, il est ignoré.", file=sys.stderr)
    if product in PRODUCTS:
        ok = _final_standard(product, model, name, b64, out, prefix)
    elif product in V3:
        ok = _final_v3(product, model, name, b64, out, prefix, taille, naissance, depart)
    elif product == "toile-portrait-animal":
        ok = _final_toile(model, name, b64, out, bord, marge)
    elif product == "mug-portrait-animal":
        ok = _final_mug_portrait(model, name, b64, out)
    else:  # coffret-toile-mug : deux fichiers, modèles assortis (1 Arche + Classique, etc.)
        base, ext = os.path.splitext(out)
        ext = ext or ".png"
        ok1 = _final_toile(model, name, b64, f"{base}-toile{ext}", bord, marge)
        ok2 = _final_standard("mug-maman-de", model, name, None, f"{base}-mug{ext}", prefix)
        ok = ok1 and ok2
    if not ok:
        sys.exit(2)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(
        description="Fichiers d'impression Petite Truffe. Produits v3 (tailles À VÉRIFIER dans l'éditeur Printful) : "
                    "affiche-portrait-animal-30x40 (3543x4724 px), housse-coussin-portrait-animal (2850x2850 px + verso), "
                    "tote-bag-brode-maman-de (broderie 1200x1200 px, modèles 1 Chien, 2 Chat, 3 Pattes, prénom 14 caractères max), "
                    "plaid-portrait-animal (4500x6000 px), affiche-souvenir-animal (modèles 1 Étoiles, 2 Arc discret ; --taille 21x30 ou 30x40).")
    ap.add_argument("--tout", action="store_true")
    ap.add_argument("--produit", choices=list(PRODUCTS) + list(NOUVEAUX))
    ap.add_argument("--modele", type=int, choices=[1, 2, 3])
    ap.add_argument("--prenom")
    ap.add_argument("--prefixe", help="mug « Maman de », coffrets et tote brodé : texte avant le prénom (ex. « Papa de »)")
    ap.add_argument("--taille", choices=["21x30", "30x40"], default="21x30", help="affiche-souvenir-animal : format de l'affiche")
    ap.add_argument("--naissance", help="affiche-souvenir-animal : date de naissance (texte libre, avec --depart)")
    ap.add_argument("--depart", help="affiche-souvenir-animal : date de départ (texte libre, avec --naissance)")
    ap.add_argument("--photo")
    ap.add_argument("--sortie")
    ap.add_argument("--bord-toile", choices=["etendu", "miroir", "aucun"], default="etendu",
                    help="toile : etendu (défaut) = 3300x3900, couleur du bord prolongée sur la tranche ; miroir ; aucun = face seule 2400x3000")
    ap.add_argument("--marge-toile", type=int, default=MARGE_MIROIR_PX,
                    help=f"toile, avec --bord-toile miroir : largeur de la marge en px (défaut {MARGE_MIROIR_PX} = 1,25 po, zone officielle Printful)")
    ap.add_argument("--controle-seul", action="store_true", help="contrôler la photo sans produire de fichier")
    a = ap.parse_args()
    if a.tout:
        build_all()
    elif a.controle_seul:
        prods = ["affiche-portrait-animal"] + [p for p in NOUVEAUX if NOUVEAUX[p]["photo"]]
        if a.produit not in prods or not a.modele or not a.photo:
            ap.error("--controle-seul demande --produit (avec photo), --modele et --photo")
        sys.exit(3 if controle_photo(charger_photo(a.photo)[0], a.produit, a.modele, avant_generation=False,
                                     taille=a.taille) == 2 else 0)
    elif a.produit and a.modele and a.prenom and a.sortie:
        if bool(a.naissance) != bool(a.depart):
            ap.error("donner les deux dates (--naissance et --depart) ou aucune")
        build_final(a.produit, a.modele, a.prenom, a.photo, a.sortie, a.prefixe, a.bord_toile, a.marge_toile,
                    a.taille, a.naissance, a.depart)
    else:
        ap.print_help()
