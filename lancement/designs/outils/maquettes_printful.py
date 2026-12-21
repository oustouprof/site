#!/usr/bin/env python3
"""Petite Truffe : maquettes (mockups) sur les VRAIES photos produit Printful.

Principe (le même que le générateur de maquettes de Printful) : on part de la photo officielle
du produit vierge publiée par Printful dans son catalogue (mug blanc, mug noir, mug à intérieur
coloré, toile 8x10 po, affiche 21x30 cm) et on y pose le fichier d'impression de nos designs,
avec la courbure du mug et l'ombrage de la photo. Le produit montré est donc le vrai produit
livré ; seul le motif imprimé est ajouté. Prénom d'exemple « Biscuit », photo d'animal remplacée
par la composition abstraite de cercles (comme sur les fichiers de design).

Photos sources : https://api.printful.com/products/{19,300,403,3,268} (champ « image » des variantes),
téléchargées dans --photos (par défaut le dossier scratchpad pfimg/).

Usage : python3 maquettes_printful.py --photos /chemin/pfimg
Sortie : ../maquettes-printful/<produit>/*.jpg
"""
import argparse, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import petite_truffe_designs as d

OUT = os.path.join(d.ROOT, "maquettes-printful")
SS = 3  # sur-échantillonnage pour la déformation du mug
MENTION = "Maquette : photo du produit Printful + notre design (prénom d'exemple)"

# --------------------------------------------------------------------------------------------
# Géométrie relevée sur les photos 700 x 1000 px de Printful (relevé à la grille, 21/12/2026)
# body : bords gauche/droit du corps du mug ; y0/y1 : zone imprimée (3,5 po sur ~3,8 po de haut)
# curve : flèche (px) des lignes horizontales au centre du mug (vue légèrement plongeante)
MUGS = {
    "blanc":  dict(photo="raw_19_1320.jpg",  x0=216, x1=597, y0=318, y1=716, curve=13, handle="gauche"),
    "noir":   dict(photo="raw_300_9323.jpg", x0=228, x1=601, y0=300, y1=694, curve=14, handle="gauche"),
    "rose":   dict(photo="raw_403_12578.jpg", x0=84,  x1=467, y0=318, y1=726, curve=14, handle="droite"),
}
CANVAS = dict(photo="raw_3_19293.jpg", x0=129, x1=571, y0=223, y1=777, side=(110, 129))
POSTER = dict(photo="raw_268_8947.jpg", x0=219, x1=472, y0=437, y1=797, crop=(60, 380, 640, 900))


def load(photos, name):
    return Image.open(os.path.join(photos, name)).convert("RGB")


def lum(img):
    return np.asarray(img.convert("L")).astype(np.float32)


# --------------------------------------------------------------------------------------------
def mug(photos, kind, design_rgba, center_u, ink_on_dark=False):
    """design_rgba : fichier d'impression 2700 x 1050 (tour complet). center_u : abscisse du
    fichier qui fait face à l'objectif."""
    g = MUGS[kind]
    base = load(photos, g["photo"])
    W, H = base.size
    x0, x1, y0, y1 = g["x0"], g["x1"], g["y0"], g["y1"]
    cx, R = (x0 + x1) / 2, (x1 - x0) / 2
    ph = y1 - y0
    # fichier redimensionné à la hauteur imprimée (x SS)
    fh = ph * SS
    fw = int(design_rgba.width * fh / design_rgba.height)
    des = np.asarray(design_rgba.resize((fw, fh), Image.LANCZOS)).astype(np.float32)
    half = fw / 2  # demi-tour visible
    # carte de déformation en sur-échantillonné
    ow = int((x1 - x0) * SS)
    oh = int((y1 - y0 + g["curve"] + 4) * SS)
    xs = (np.arange(ow) / SS + x0 + 0.5 - cx) / R
    xs = np.clip(xs, -0.9999, 0.9999)
    theta = np.arcsin(xs)
    u = (center_u * fw / design_rgba.width + theta / (math.pi / 2) * (half / 2)) % fw
    dy = g["curve"] * np.cos(theta) * SS
    ys = np.arange(oh)[:, None] - dy[None, :]
    vi = np.clip(ys, -1, fh).astype(int)
    ui = u.astype(int)
    valid = (vi >= 0) & (vi < fh)
    layer = np.zeros((oh, ow, 4), np.float32)
    layer[valid] = des[vi[valid], np.broadcast_to(ui, (oh, ow))[valid]]
    # léger fondu sur les bords (raccourci de perspective)
    edge = np.clip((1 - np.abs(xs)) / 0.03, 0, 1)
    layer[..., 3] *= edge[None, :]
    lay = Image.fromarray(layer.clip(0, 255).astype(np.uint8), "RGBA").resize((x1 - x0, oh // SS), Image.LANCZOS)
    lay = np.asarray(lay).astype(np.float32)
    region = np.asarray(base).astype(np.float32)[y0:y0 + lay.shape[0], x0:x1]
    L = lum(base)[y0:y0 + lay.shape[0], x0:x1]
    a = lay[..., 3:4] / 255.0
    rgb = lay[..., :3]
    if kind == "noir":
        # ombrage synthétique : la photo du mug noir n'a pas d'information de blanc
        sx = np.cos(np.arcsin(np.clip((np.arange(x1 - x0) + x0 + 0.5 - cx) / R, -1, 1)))
        shade = (0.80 + 0.20 * sx)[None, :, None]
        ink = rgb * shade
        if not ink_on_dark:
            # sans encre blanche, les couleurs claires se mélangent au noir du mug
            ink = rgb * (region / 255.0) * 0 + ink * 0.55
        spec = np.clip((L - 90) / 120, 0, 1)[..., None] * 255  # reflets de la photo
        out = region * (1 - a) + ink * a
        out = out + (255 - out) * spec * 0.6 / 255
    else:
        ref = np.percentile(L, 92)
        shade = np.clip(L / ref, 0, 1.06)[..., None]
        ink = rgb * np.minimum(shade, 1.0)
        spec = np.clip((L - ref) / (255 - ref + 1e-3), 0, 1)[..., None]
        out = region * (1 - a) + ink * a
        out = out + (255 - out) * spec * a * 0.7
    res = np.asarray(base).astype(np.float32).copy()
    res[y0:y0 + lay.shape[0], x0:x1] = out
    return Image.fromarray(res.clip(0, 255).astype(np.uint8))


def canvas(photos, design_rgb):
    g = CANVAS
    base = load(photos, g["photo"])
    x0, x1, y0, y1 = g["x0"], g["x1"], g["y0"], g["y1"]
    w, h = x1 - x0, y1 - y0
    # le design de l'affiche (21x30) est posé sur une toile 8x10 : fond prolongé à gauche et à droite
    src = design_rgb
    tw = int(src.height * w / h)
    face = Image.new("RGB", (tw, src.height), src.getpixel((src.width // 2, 3)))
    face.paste(src, ((tw - src.width) // 2, 0))
    face = face.resize((w, h), Image.LANCZOS)
    L = lum(base)
    ref = np.percentile(L[y0:y1, x0:x1], 90)
    shade = np.clip(L[y0:y1, x0:x1] / ref, 0, 1.0)[..., None]
    res = np.asarray(base).astype(np.float32).copy()
    res[y0:y1, x0:x1] = np.asarray(face).astype(np.float32) * shade
    # tranche gauche : bord du motif en miroir, assombri comme sur la photo
    s0, s1 = g["side"]
    edge = np.asarray(face.crop((0, 0, s1 - s0, h)).transpose(Image.FLIP_LEFT_RIGHT)).astype(np.float32)
    sh = np.clip(L[y0:y1, s0:s1] / ref, 0, 1.0)[..., None]
    res[y0:y1, s0:s1] = edge * sh
    return Image.fromarray(res.clip(0, 255).astype(np.uint8))


def poster(photos, design_rgb):
    g = POSTER
    base = load(photos, g["photo"])
    x0, x1, y0, y1 = g["x0"], g["x1"], g["y0"], g["y1"]
    face = design_rgb.resize((x1 - x0, y1 - y0), Image.LANCZOS)
    L = lum(base)[y0:y1, x0:x1]
    ref = np.percentile(L, 90)
    paper = L > ref - 22  # les doigts (plus sombres) restent au premier plan
    m = Image.fromarray((paper * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
    m = np.asarray(m).astype(np.float32)[..., None] / 255
    shade = np.clip(L / ref, 0, 1.0)[..., None]
    res = np.asarray(base).astype(np.float32).copy()
    reg = res[y0:y1, x0:x1]
    res[y0:y1, x0:x1] = reg * (1 - m) + np.asarray(face).astype(np.float32) * shade * m
    img = Image.fromarray(res.clip(0, 255).astype(np.uint8))
    return img.crop(g["crop"])  # cadrage sur l'affiche et les mains, sans le visage


# --------------------------------------------------------------------------------------------
def on_square(img, bg=(244, 244, 244), size=1200, mention=MENTION, title=None):
    """Pose la photo sur un carré 1200 px avec un petit bandeau de mention."""
    sq = Image.new("RGB", (size, size), bg)
    band = 56
    avail_h = size - band - (60 if title else 20)
    r = min((size - 60) / img.width, avail_h / img.height)
    im = img.resize((int(img.width * r), int(img.height * r)), Image.LANCZOS)
    top = 20 if not title else 70
    sq.paste(im, ((size - im.width) // 2, top + (avail_h - im.height) // 2))
    dr = ImageDraw.Draw(sq)
    if title:
        dr.text((size // 2, 38), title, font=d.label_font(32, True), fill=d.ENCRE, anchor="mm")
    dr.rectangle([0, size - band, size, size], fill=d.ENCRE)
    dr.text((size // 2, size - band // 2), mention, font=d.label_font(26), fill=d.CREME, anchor="mm")
    return sq


def white_to_bg(img, bg=(244, 244, 244)):
    """Les photos Printful ont un fond blanc pur : on le teinte légèrement pour l'harmonie."""
    a = np.asarray(img).astype(np.float32)
    w = np.clip((a.min(axis=2, keepdims=True) - 235) / 20, 0, 1)
    out = a * (1 - w) + np.array(bg, np.float32) * w
    return Image.fromarray(out.astype(np.uint8))


def side_by_side(imgs, gap=10):
    h = max(i.height for i in imgs)
    out = Image.new("RGB", (sum(i.width for i in imgs) + gap * (len(imgs) - 1), h), (255, 255, 255))
    x = 0
    for i in imgs:
        out.paste(i, (x, (h - i.height) // 2)); x += i.width + gap
    return out


def trim(img, pad=30):
    a = np.asarray(img.convert("L"))
    ys, xs = np.where(a < 250)
    return img.crop((max(xs.min() - pad, 0), max(ys.min() - pad, 0), min(xs.max() + pad, img.width), min(ys.max() + pad, img.height)))


NOMS_AFF = ["Arche", "Médaillon", "Géométrique"]
NOMS_MUG = ["Classique", "Badge et pattes", "Étoiles"]
MUG_FN = [(d.mug_classique, "Maman de", "Papa de", 675),
          (d.mug_badge, "MAMAN DE", "PAPA DE", 1350),
          (d.mug_etoiles, "MAMAN DE", "PAPA DE", 675)]
AFF_FN = [d.aff_arche, d.aff_medaillon, d.aff_geometrique]


def affiche_design(i):
    svg, *_ = AFF_FN[i]("Biscuit", "apercu")
    return d.render_png(svg, d.AW, d.AH, 1240).convert("RGB")


def mug_design(i, prefix):
    fn = MUG_FN[i][0]
    svg, *_ = fn("Biscuit", "apercu", prefix=prefix)
    return d.render_png(svg, d.MW, d.MH)


def portrait_mug_design(aff):
    """Mug portrait : le design de l'affiche (hauteur 3,5 po) répété sur les deux faces, fond transparent ailleurs."""
    f = Image.new("RGBA", (d.MW, d.MH), (0, 0, 0, 0))
    h = d.MH - 60
    w = int(aff.width * h / aff.height)
    a = aff.resize((w, h), Image.LANCZOS).convert("RGBA")
    for c in (675, 2025):
        f.paste(a, (c - w // 2, 30), a)
    return f


def save(img, *parts):
    p = os.path.join(OUT, *parts)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    img.save(p, quality=90, optimize=True)
    print("écrit", os.path.relpath(p, d.ROOT))


def main(photos, ink_on_dark):
    for i in range(3):
        n = i + 1
        aff = affiche_design(i)
        # affiche 21x30
        save(on_square(white_to_bg(poster(photos, aff)), title=f"Affiche 21 x 30 cm, modèle {n} : {NOMS_AFF[i]}"),
             "affiche-portrait-animal", f"affiche-modele-{n}.jpg")
        # toile 8x10
        cv = canvas(photos, aff)
        save(on_square(white_to_bg(trim(cv)), title=f"Toile 8 x 10 po (20 x 25 cm), modèle {n} : {NOMS_AFF[i]}"),
             "toile-portrait-animal", f"toile-modele-{n}.jpg")
        # mug « Maman de » blanc
        fn, pm, pp, cu = MUG_FN[i]
        dm = mug_design(i, pm)
        mm = mug(photos, "blanc", dm, cu)
        save(on_square(white_to_bg(trim(mm)), title=f"Mug « Maman de » 11 oz, modèle {n} : {NOMS_MUG[i]}"),
             "mug-maman-de", f"mug-maman-de-modele-{n}.jpg")
        # duo
        dp = mug_design(i, pp)
        mp = mug(photos, "blanc", dp, cu)
        save(on_square(white_to_bg(side_by_side([trim(mm), trim(mp)])), title=f"Duo de mugs, modèle {n} : {NOMS_MUG[i]}"),
             "duo-mugs-maman-papa", f"duo-modele-{n}.jpg")
        # mug portrait : noir et blanc intérieur rose
        pd = portrait_mug_design(aff)
        mn = mug(photos, "noir", pd, 675, ink_on_dark)
        mr = mug(photos, "rose", pd, 2025)
        save(on_square(white_to_bg(side_by_side([trim(mn), trim(mr)])), title=f"Mug portrait 11 oz, modèle {n} : {NOMS_AFF[i]} (noir brillant / blanc intérieur rose)"),
             "mug-portrait-animal", f"mug-portrait-modele-{n}.jpg")
        # coffrets
        save(on_square(white_to_bg(side_by_side([trim(poster(photos, aff)), trim(mm)])), title=f"Coffret affiche {NOMS_AFF[i]} + mug {NOMS_MUG[i]}"),
             "coffret-affiche-mug", f"coffret-affiche-mug-modele-{n}.jpg")
        save(on_square(white_to_bg(side_by_side([trim(cv), trim(mm)])), title=f"Coffret toile {NOMS_AFF[i]} + mug {NOMS_MUG[i]}"),
             "coffret-toile-mug", f"coffret-toile-mug-modele-{n}.jpg")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--photos", default="/tmp/claude-0/s/037292072717/scratchpad/pfimg")
    ap.add_argument("--encre-sur-noir", action="store_true", help="le mug noir imprime les couleurs claires (à confirmer chez Printful)")
    a = ap.parse_args()
    main(a.photos, a.encre_sur_noir)
