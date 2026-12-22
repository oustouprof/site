#!/usr/bin/env python3
"""Petite Truffe : modèles du plaid photo personnalisé (kit OPTIONNEL, produit non lancé).

Plaid Printful « Throw Blanket » 50 x 60 po (127 x 153 cm), polyester (pas polaire).
Fichier d'impression : 7500 x 9000 px à 150 dpi, portrait (calcul : 50 po x 150 = 7500,
60 po x 150 = 9000). DIMENSIONS ET ORIENTATION À CONFIRMER avec le gabarit « File guidelines »
de Printful. Si le gabarit est en paysage (9000 x 7500), il suffit de tourner le PNG de 90° :
c'est le même plaid, tenu dans l'autre sens.

Les 3 modèles reprennent ceux de l'affiche (arche, médaillon, géométrique), recomposés pour
les proportions du plaid (0,83 au lieu de 0,70) et avec une marge de sécurité plus large
(ourlet et couture : textes et photo à plus de 150 unités, soit 450 px / 3 po, des bords).

Usage :
  python3 plaid_designs.py --tout
  python3 plaid_designs.py --modele 1 --prenom "Princesse Caramel" --photo photo.jpg --sortie plaid-1001.png

Le SVG utilise un viewBox de 2500 x 3000 unités, rendu à 7500 x 9000 px (1 unité = 3 px).
"""
import argparse, base64, io, math, os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageOps
from rendu_svg import svg2png

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from petite_truffe_designs import (NUIT, ROSE, ROSE_S, ROSE_PALE, BLANC, PRES_NUIT, PRES_BLANC, PRES_FOND,
                                   MENTION, fit_name, paw, bone, fish,
                                   heart, star, text_el, photo_zone, label_font)

ROOT = os.path.join(os.path.dirname(HERE), "plaid-photo-personnalise")
VW, VH = 2500, 3000          # unités du viewBox
PW, PH = 7500, 9000          # pixels d'impression (150 dpi)
DPI = 150
NOTE = ("Plaid Throw Blanket 50 x 60 po (127 x 153 cm), 7500 x 9000 px à 150 dpi, portrait : "
        "calcul À CONFIRMER avec le gabarit Printful (pixels et orientation). viewBox 2500 x 3000 (1 unité = 3 px). "
        "Marge de sécurité : textes et photo à plus de 150 unités (450 px) des bords ; seuls les décors vont jusqu'au bord.")

def svg_doc(defs, body):
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<!-- Petite Truffe - plaid photo personnalisé (OPTIONNEL). {NOTE}\n'
            f'     Prénom : élément id="prenom" (texte réel, police nommée). Photo : groupe id="zone-photo".\n'
            f'     Pour un fichier final, préférer outils/plaid_designs.py (ajuste la taille du prénom). -->\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{PW}" height="{PH}" viewBox="0 0 {VW} {VH}">\n<defs>{defs}</defs>\n{body}\n</svg>\n')

# Chaque modèle renvoie (svg, ok, taille, lignes, bbox_photo) ; bbox en unités du viewBox.
def plaid_arche(name, mode, photo_b64=None, sub="notre petite truffe adorée"):
    x0, x1, top, bot = 450, 2050, 300, 1960
    r = (x1 - x0) / 2
    arch = f'M{x0},{bot} L{x0},{top+r} A{r},{r} 0 0 1 {x1},{top+r} L{x1},{bot} Z'
    bbox = (x0, top, x1 - x0, bot - top)
    d, pz = photo_zone("clip-arche", f'<path d="{arch}"/>', bbox, mode, photo_b64)
    o = 40
    arch2 = f'M{x0-o},{bot+o} L{x0-o},{top+r} A{r+o},{r+o} 0 0 1 {x1+o},{top+r} L{x1+o},{bot+o} Z'
    lines, size, ok = fit_name(name, "Fraunces", "bold", 380, 190, 1900, allow_two_lines=False)
    body = [f'<rect width="{VW}" height="{VH}" fill="{BLANC}"/>',
            f'<rect x="80" y="80" width="{VW-160}" height="{VH-160}" rx="40" fill="none" stroke="{ROSE}" stroke-width="10"/>',
            pz, f'<path d="{arch2}" fill="none" stroke="{ROSE_S}" stroke-width="14"/>',
            text_el(lines, VW/2, 2390, "Fraunces", "bold", size, NUIT, el_id="prenom", line_gap=0.95),
            text_el([sub], VW/2, 2610, "Caveat", "bold", 140, ROSE_S, el_id="sous-titre")]
    for i in range(5):
        body.append(paw(VW/2 + (i - 2) * 160, 2780, 66, ROSE, rot=(-12 if i % 2 else 12)))
    return svg_doc(d, "\n".join(body)), ok, size, lines, bbox

def plaid_medaillon(name, mode, photo_b64=None, sub="PETIT CŒUR À QUATRE PATTES"):
    cx, cy, r = VW/2, 1130, 760
    bbox = (cx - r, cy - r, 2 * r, 2 * r)
    d, pz = photo_zone("clip-medaillon", f'<circle cx="{cx}" cy="{cy}" r="{r}"/>', bbox, mode, photo_b64)
    body = [f'<rect width="{VW}" height="{VH}" fill="{NUIT}"/>',
            f'<circle cx="{cx}" cy="{cy}" r="{r+38}" fill="{BLANC}"/>', pz,
            f'<circle cx="{cx}" cy="{cy}" r="{r+90}" fill="none" stroke="{BLANC}" stroke-width="8" stroke-dasharray="4 30" stroke-linecap="round"/>']
    for i in range(12):
        a = math.radians(-90 + i * 30 + 15)
        px, py = cx + (r + 185) * math.cos(a), cy + (r + 185) * math.sin(a)
        if py > cy + r * 0.55:
            continue
        body.append(star(px, py, 68, BLANC, rot=i*7) if i % 2 == 0 else heart(px, py, 54, ROSE))
    # petites étoiles blanches dispersées dans les coins (décor, peut aller près du bord)
    for (sx, sy, s) in [(170, 2250, 40), (2330, 2250, 40), (230, 2900, 30), (2270, 2900, 30)]:
        body.append(star(sx, sy, s, BLANC, rot=12))
    by, bh, bx0, bx1 = 2080, 480, 350, 2150
    body.append(f'<path d="M{bx0-110},{by+65} L{bx0},{by+65} L{bx0},{by+bh-65} L{bx0-110},{by+bh-65} L{bx0-45},{by+bh/2} Z" fill="{ROSE}"/>')
    body.append(f'<path d="M{bx1+110},{by+65} L{bx1},{by+65} L{bx1},{by+bh-65} L{bx1+110},{by+bh-65} L{bx1+45},{by+bh/2} Z" fill="{ROSE}"/>')
    body.append(f'<rect x="{bx0}" y="{by}" width="{bx1-bx0}" height="{bh}" rx="40" fill="{BLANC}"/>')
    lines, size, ok = fit_name(name, "Fraunces", "bold", 310, 160, 1600, allow_two_lines=False)
    base = by + bh/2 + size*0.35
    body.append(text_el(lines, VW/2, base, "Fraunces", "bold", size, NUIT, el_id="prenom", line_gap=0.95))
    body.append(text_el([sub], VW/2, 2780, "Inter", "bold", 80, BLANC, ls_em=0.18, el_id="sous-titre"))
    return svg_doc(d, "\n".join(body)), ok, size, lines, bbox

def plaid_geometrique(name, mode, photo_b64=None, sub="petit nom, grand cœur"):
    x, y, w, h = 400, 300, 1700, 1650
    bbox = (x, y, w, h)
    d, pz = photo_zone("clip-geo", f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="90"/>', bbox, mode, photo_b64)
    body = [f'<rect width="{VW}" height="{VH}" fill="{BLANC}"/>',
            f'<circle cx="0" cy="0" r="1000" fill="{NUIT}"/>',
            f'<circle cx="{VW}" cy="{VH}" r="700" fill="{ROSE}"/>',
            f'<rect x="{VW-560}" y="170" width="360" height="360" fill="none" stroke="{ROSE}" stroke-width="13" transform="rotate(12 {VW-380} 350)"/>']
    for i in range(6):
        for j in range(4):
            body.append(f'<circle cx="{170+i*66}" cy="{2580+j*66}" r="10" fill="{NUIT}" opacity="0.55"/>')
    body.append(f'<rect x="{x+26}" y="{y+26}" width="{w}" height="{h}" rx="90" fill="{ROSE}"/>')
    body.append(pz)
    lines, size, ok = fit_name(name.upper(), "Inter", "bold", 280, 140, 1800, ls_em=0.06, allow_two_lines=False)
    body.append(text_el(lines, VW/2, 2330, "Inter", "bold", size, NUIT, ls_em=0.06, el_id="prenom", line_gap=1.0))
    xs = [VW/2 + (i - 2) * 220 for i in range(5)]
    yy = 2560
    body += [bone(xs[0], yy, 105, ROSE, -20), fish(xs[1], yy, 95, ROSE, BLANC), heart(xs[2], yy, 80, ROSE),
             star(xs[3], yy, 90, ROSE, 10), paw(xs[4], yy, 90, ROSE, 15)]
    body.append(text_el([sub], VW/2, 2780, "Caveat", "bold", 130, NUIT, el_id="sous-titre"))
    return svg_doc(d, "\n".join(body)), ok, size, lines, bbox

MODELS = [("modele-1-arche", plaid_arche, "arche"),
          ("modele-2-medaillon", plaid_medaillon, "médaillon"),
          ("modele-3-geometrique", plaid_geometrique, "géométrique")]

def render(svg, out_w=PW):
    out_h = int(PH * out_w / PW)
    return Image.open(io.BytesIO(svg2png(bytestring=svg.encode("utf-8"),
                                                  output_width=out_w, output_height=out_h))).convert("RGB")

def apercu(title, design_img, path):
    W, H = 1200, 1200
    bg = Image.new("RGB", (W, H), PRES_FOND)
    dh = 900
    dw = int(design_img.width * dh / design_img.height)
    dimg = design_img.resize((dw, dh), Image.LANCZOS)
    # coins légèrement arrondis (textile)
    mask = Image.new("L", (dw, dh), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, dw - 1, dh - 1], 18, fill=255)
    x, y = (W - dw) // 2, 90
    sh = Image.new("RGBA", (dw + 80, dh + 80), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([40, 40, dw + 40, dh + 40], 18, fill=(27, 42, 74, 80))
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    bg.paste(sh, (x - 26, y - 16), sh)
    bg.paste(dimg, (x, y), mask)
    dr = ImageDraw.Draw(bg)
    dr.text((W // 2, H - 100), title, font=label_font(34, True), fill=PRES_NUIT, anchor="mm")
    dr.rectangle([0, H - 64, W, H], fill=PRES_NUIT)
    dr.text((W // 2, H - 32), MENTION, font=label_font(30), fill=PRES_BLANC, anchor="mm")
    bg.save(path, optimize=True)

def build_all(full=True):
    os.makedirs(ROOT, exist_ok=True)
    for idx, (mname, fn, nom) in enumerate(MODELS, 1):
        d = os.path.join(ROOT, mname)
        os.makedirs(d, exist_ok=True)
        svg, ok, size, lines, _ = fn("Biscuit", "template")
        open(os.path.join(d, f"{mname}.svg"), "w", encoding="utf-8").write(svg)
        if full:
            render(svg).save(os.path.join(d, f"impression-{PW}x{PH}px.png"), dpi=(DPI, DPI), optimize=True)
        svg_a, *_ = fn("Biscuit", "apercu")
        apercu(f"Plaid, modèle {idx} : {nom}", render(svg_a, 1500), os.path.join(d, "apercu.png"))
        svg_t, ok_t, size_t, lines_t, _ = fn("Princesse Caramel", "apercu")
        apercu(f"Test nom long : Princesse Caramel ({'tient' if ok_t else 'DÉBORDE'})", render(svg_t, 1500),
               os.path.join(d, "test-nom-long.png"))
        mono = "Mirabellechocolatcaramelvanille"
        comp = "Princesse Caramel Vanille Chocolat"
        mx1 = max([n for n in range(3, 31) if fn(mono[:n], "template")[1]] or [0])
        mx2 = max([n for n in range(3, 34) if fn(comp[:n].strip(), "template")[1]] or [0])
        print(mname, "Biscuit", size, "| long:", lines_t, size_t, ok_t, "| max 1 mot:", mx1, "| max avec espace:", mx2)

def build_final(model, name, photo, out):
    mname, fn, _ = MODELS[model - 1]
    b64 = None
    if photo:
        im = ImageOps.exif_transpose(Image.open(photo)).convert("RGB")
        _, _, _, _, (bx, by, bw, bh) = fn(name, "template")
        # pixels d'impression couverts par le cadre photo (remplissage centré, « slice »)
        need_w, need_h = bw * PW / VW, bh * PH / VH
        scale = max(need_w / im.width, need_h / im.height)
        eff_dpi = DPI / scale
        print(f"Photo {im.width}x{im.height} px ; cadre {need_w:.0f}x{need_h:.0f} px ; résolution effective ~{eff_dpi:.0f} dpi")
        if eff_dpi < 100:
            print("ATTENTION : moins de 100 dpi dans le cadre (Printful recommande 150 dpi). "
                  "Demander l'original de la photo, ou valider le rendu sur échantillon.", file=sys.stderr)
        buf = io.BytesIO(); im.save(buf, "JPEG", quality=95)
        b64 = base64.b64encode(buf.getvalue()).decode()
    svg, ok, size, lines, _ = fn(name, "final" if b64 else "template", b64)
    if not ok:
        print(f"ATTENTION : « {name} » ne tient pas à la taille minimale. Raccourcir le prénom.", file=sys.stderr)
    render(svg).save(out, dpi=(DPI, DPI), optimize=True)
    open(os.path.splitext(out)[0] + ".svg", "w", encoding="utf-8").write(svg)
    print(f"{'OK' if ok else 'À REFAIRE (prénom trop long)'} {out} ({PW}x{PH}px, {DPI} dpi) prénom {size} unités, lignes {lines}")
    if not ok:
        sys.exit(2)

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--tout", action="store_true")
    ap.add_argument("--sans-impression", action="store_true", help="avec --tout : ne pas refaire les PNG 7500 x 9000")
    ap.add_argument("--modele", type=int, choices=[1, 2, 3])
    ap.add_argument("--prenom")
    ap.add_argument("--photo")
    ap.add_argument("--sortie")
    a = ap.parse_args()
    if a.tout:
        build_all(full=not a.sans_impression)
    elif a.modele and a.prenom and a.sortie:
        build_final(a.modele, a.prenom, a.photo, a.sortie)
    else:
        ap.print_help()
