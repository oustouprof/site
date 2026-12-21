#!/usr/bin/env python3
"""Petite Truffe : visuels des produits du catalogue v2 (toile, mug portrait, duo de mugs,
coffret toile + mug) et illustrations des produits bien-être.

Ce sont des VISUELS DE DESIGN dessinés en code (Pillow + cairosvg), pas des photos :
chaque image porte un bandeau qui le dit. Aucune image générée par IA, aucune photo
réelle, aucune marque. La « photo » de l'animal est la composition abstraite de cercles
du script principal (mode « apercu »).

Usage : python3 visuels_v2.py   (écrit dans ../visuels-v2/)
"""
import os
from PIL import Image, ImageDraw, ImageFilter
import petite_truffe_designs as d

OUT = os.path.join(d.ROOT, "visuels-v2")
W = H = 1200
MENTION_ILLU = "Illustration, ce n'est pas une photo du produit"
NOMS_AFF = ["Arche", "Médaillon", "Géométrique"]
NOMS_MUG = ["Classique", "Badge et pattes", "Étoiles"]
AFF_FN = [d.aff_arche, d.aff_medaillon, d.aff_geometrique]
MUG_FN = [(d.mug_classique, "Maman de", "Papa de", 675),
          (d.mug_badge, "MAMAN DE", "PAPA DE", 1350),
          (d.mug_etoiles, "MAMAN DE", "PAPA DE", 675)]


def affiche_img(i):
    svg, *_ = AFF_FN[i]("Biscuit", "apercu")
    return d.render_png(svg, d.AW, d.AH, 1240).convert("RGB")


def mug_img(i, prefix):
    fn, *_ = MUG_FN[i]
    svg, *_ = fn("Biscuit", "apercu", prefix=prefix)
    return d.render_png(svg, d.MW, d.MH)


def finish(bg, title, path, mention=d.MENTION):
    dr = ImageDraw.Draw(bg)
    dr.text((W // 2, H - 100), title, font=d.label_font(34, True), fill=d.ENCRE, anchor="mm")
    dr.rectangle([0, H - 64, W, H], fill=d.ENCRE)
    dr.text((W // 2, H - 32), mention, font=d.label_font(30), fill=d.CREME, anchor="mm")
    bg.save(path, optimize=True)
    print("écrit", os.path.relpath(path, d.ROOT))


def shadow(bg, box, radius=0, blur=16, alpha=90, off=(14, 18)):
    x0, y0, x1, y1 = box
    pad = blur * 3
    sh = Image.new("RGBA", (x1 - x0 + 2 * pad, y1 - y0 + 2 * pad), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([pad, pad, pad + x1 - x0, pad + y1 - y0], radius, fill=(43, 38, 34, alpha))
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    bg.paste(sh, (x0 - pad + off[0], y0 - pad + off[1]), sh)


# ---------------------------------------------------------------- toile
def toile_canvas(aff):
    """Affiche 21x30 posée sur une toile 8x10 po (rapport 0,8) : bandes du fond ajoutées à gauche et à droite."""
    h = aff.height
    w = int(h * 0.8)
    c = Image.new("RGB", (w, h), aff.getpixel((aff.width // 2, 3)))
    c.paste(aff, ((w - aff.width) // 2, 0))
    return c


def draw_toile(bg, canvas, x, y, h):
    w = int(canvas.width * h / canvas.height)
    face = canvas.resize((w, h), Image.LANCZOS)
    depth = max(10, h // 28)
    shadow(bg, (x, y, x + w + depth, y + h + depth), blur=18)
    dr = ImageDraw.Draw(bg)
    # tranche droite et tranche basse (impression qui se replie sur le châssis)
    edge_r = face.crop((w - depth, 0, w, h)).point(lambda v: int(v * 0.72))
    edge_b = face.crop((0, h - depth, w, h)).point(lambda v: int(v * 0.62))
    bg.paste(edge_r, (x + w, y + depth // 2))
    bg.paste(edge_b, (x + depth // 2, y + h))
    dr.polygon([(x + w, y), (x + w + depth, y + depth // 2), (x + w, y + depth // 2)], fill=tuple(int(v * 0.72) for v in face.getpixel((w - 1, 0))))
    bg.paste(face, (x, y))
    return w


# ---------------------------------------------------------------- mugs
def draw_mug(bg, x, y, bw, bh, body, outline, inside, face_img, face_kind="flat"):
    """Mug stylisé vu de face. face_kind : 'flat' (fichier transparent du mug à texte, face visible)
    ou 'portrait' (design vertical de l'affiche posé au centre)."""
    dr = ImageDraw.Draw(bg)
    shadow(bg, (x, y + 20, x + bw, y + bh), radius=40, blur=14, alpha=70)
    hx0, hy0 = x + bw - 40, y + int(bh * 0.21)
    hx1, hy1 = x + bw + int(bw * 0.33), y + int(bh * 0.75)
    ring = max(30, bw // 11)
    dr.ellipse([hx0, hy0, hx1, hy1], outline=outline, width=ring + 6)
    dr.ellipse([hx0 + 3, hy0 + 3, hx1 - 3, hy1 - 3], outline=body, width=ring)
    dr.rounded_rectangle([x, y, x + bw, y + bh], 40, fill=body, outline=outline, width=4)
    # bord supérieur : on voit la couleur intérieure
    rim = max(16, bh // 26)
    dr.rounded_rectangle([x + 6, y + 6, x + bw - 6, y + 6 + rim], rim // 2, fill=inside)
    if face_img is None:
        return
    if face_kind == "flat":
        fw = bw - 40
        fh = int(face_img.height * fw / face_img.width)
        f = face_img.resize((fw, fh), Image.LANCZOS)
        bg.paste(f, (x + 20, y + (bh - fh) // 2 + rim // 2), f)
    else:
        fh = int(bh * 0.80)
        fw = int(face_img.width * fh / face_img.height)
        f = face_img.resize((fw, fh), Image.LANCZOS)
        bg.paste(f, (x + (bw - fw) // 2, y + (bh - fh) // 2 + rim // 2))


def face_crop(img, cx):
    return img.crop((cx - 525, 0, cx + 525, 1050))


# ---------------------------------------------------------------- produits
def toile(i, aff):
    bg = Image.new("RGB", (W, H), "#E9DCCB")
    canvas = toile_canvas(aff)
    h = 900
    w = int(canvas.width * h / canvas.height)
    draw_toile(bg, canvas, (W - w) // 2 - 10, 70, h)
    finish(bg, f"Toile, modèle {i+1} : {NOMS_AFF[i]}", os.path.join(OUT, "toile-portrait-animal", f"toile-modele-{i+1}.png"))


def mug_portrait(i, aff):
    bg = Image.new("RGB", (W, H), "#DCE5DE")
    # gauche : noir brillant ; droite : blanc à intérieur coloré (rose ici)
    draw_mug(bg, 90, 230, 400, 470, "#1E1B19", "#000000", "#2B2622", aff, "portrait")
    draw_mug(bg, 640, 230, 400, 470, "#FFFFFF", "#B9C4BC", "#E9A2AD", aff, "portrait")
    dr = ImageDraw.Draw(bg)
    dr.text((290, 760), "Noir brillant", font=d.label_font(30, True), fill=d.ENCRE, anchor="mm")
    dr.text((840, 760), "Blanc, intérieur coloré", font=d.label_font(30, True), fill=d.ENCRE, anchor="mm")
    dr.text((840, 800), "(couleur de l'intérieur selon la version)", font=d.label_font(22), fill=d.ENCRE, anchor="mm")
    dr.text((W // 2, 120), "Mug portrait 11 oz : vos deux versions", font=d.label_font(36, True), fill=d.ENCRE, anchor="mm")
    finish(bg, f"Mug portrait, modèle {i+1} : {NOMS_AFF[i]}", os.path.join(OUT, "mug-portrait-animal", f"mug-portrait-modele-{i+1}.png"))


def duo(i):
    fn, pm, pp, cx = MUG_FN[i]
    bg = Image.new("RGB", (W, H), "#DCE5DE")
    draw_mug(bg, 90, 220, 420, 470, "#FFFFFF", "#B9C4BC", "#F2F2F2", face_crop(mug_img(i, pm), cx))
    draw_mug(bg, 650, 220, 420, 470, "#FFFFFF", "#B9C4BC", "#F2F2F2", face_crop(mug_img(i, pp), cx))
    dr = ImageDraw.Draw(bg)
    dr.text((W // 2, 120), "Duo de mugs : « Maman de » et « Papa de »", font=d.label_font(36, True), fill=d.ENCRE, anchor="mm")
    dr.text((W // 2, 790), "Autres combinaisons : Maman de + Maman de, Papa de + Papa de", font=d.label_font(26), fill=d.ENCRE, anchor="mm")
    finish(bg, f"Duo de mugs, modèle {i+1} : {NOMS_MUG[i]}", os.path.join(OUT, "duo-mugs-maman-papa", f"duo-modele-{i+1}.png"))


def coffret(i, aff):
    fn, pm, _, cx = MUG_FN[i]
    bg = Image.new("RGB", (W, H), "#E9DCCB")
    draw_toile(bg, toile_canvas(aff), 90, 90, 840)
    draw_mug(bg, 760, 470, 300, 360, "#FFFFFF", "#B9C4BC", "#F2F2F2", face_crop(mug_img(i, pm), cx))
    finish(bg, f"Coffret toile {NOMS_AFF[i]} + mug {NOMS_MUG[i]}", os.path.join(OUT, "coffret-toile-mug", f"coffret-toile-mug-modele-{i+1}.png"))


# ---------------------------------------------------------------- bien-être (illustrations)
def tapis_fouille(dr, x, y, w, h):
    dr.rounded_rectangle([x, y, x + w, y + h], 40, fill="#6E8A73")
    cols = ["#7C9A82", "#A9BFA9", "#C8623E", "#E6B89C", "#F7F1E8"]
    step = max(26, w // 14)
    k = 0
    for yy in range(y + step // 2 + 6, y + h - step // 3, int(step * 0.8)):
        for xx in range(x + step // 2 + 6, x + w - step // 3, int(step * 0.8)):
            r = step // 2
            dr.ellipse([xx - r, yy - r, xx + r, yy + r], fill=cols[(k * 7 + yy) % len(cols)])
            k += 1


def tapis_lecher(dr, x, y, s):
    dr.rounded_rectangle([x, y, x + s, y + s], 30, fill="#E6B89C")
    for j in range(5):
        for i in range(5):
            cx, cy = x + s * (i + 0.5) / 5, y + s * (j + 0.5) / 5
            r = s / 14
            if (i + j) % 2:
                dr.ellipse([cx - r, cy - r, cx + r, cy + r], fill="#C8623E")
            else:
                dr.rectangle([cx - r, cy - r / 3, cx + r, cy + r / 3], fill="#C8623E")


def gamelle_reliefs(dr, cx, cy, r, color="#7C9A82"):
    dr.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)
    dr.ellipse([cx - r * 0.86, cy - r * 0.86, cx + r * 0.86, cy + r * 0.86], fill="#A9BFA9")
    for k in range(3):
        rr = r * (0.7 - k * 0.2)
        dr.arc([cx - rr, cy - rr, cx + rr, cy + rr], 20 + k * 40, 300 + k * 30, fill=color, width=max(8, int(r / 10)))


def balle(dr, cx, cy, r):
    dr.ellipse([cx - r, cy - r, cx + r, cy + r], fill="#C8623E")
    for a, b in [(-0.35, -0.3), (0.3, -0.1), (-0.1, 0.35)]:
        hr = r * 0.16
        dr.ellipse([cx + a * r - hr, cy + b * r - hr, cx + a * r + hr, cy + b * r + hr], fill="#7A3520")


def lit_donut(dr, cx, cy, r):
    dr.ellipse([cx - r, cy - r * 0.62, cx + r, cy + r * 0.62], fill="#B9A894")
    dr.ellipse([cx - r * 0.95, cy - r * 0.62 - 20, cx + r * 0.95, cy + r * 0.62 - 30], fill="#D9CBB8")
    dr.ellipse([cx - r * 0.58, cy - r * 0.34 - 10, cx + r * 0.58, cy + r * 0.34 - 16], fill="#EFE5D6")


def gant(dr, x, y, s, flip=False):
    sign = -1 if flip else 1
    cx = x + s / 2
    dr.rounded_rectangle([x, y + s * 0.25, x + s, y + s * 1.15], int(s * 0.3), fill="#7C9A82")
    tx = cx - sign * s * 0.62
    dr.rounded_rectangle([min(tx, tx + sign * s * 0.4) - s * 0.1, y + s * 0.45, max(tx, tx + sign * s * 0.4), y + s * 0.65], int(s * 0.1), fill="#7C9A82")
    dr.rectangle([x + s * 0.12, y + s * 1.12, x + s * 0.88, y + s * 1.35], fill="#5E7A64")
    for j in range(5):
        for i in range(4):
            px, py = x + s * (0.18 + i * 0.21), y + s * (0.4 + j * 0.15)
            dr.ellipse([px - 7, py - 7, px + 7, py + 7], fill="#A9BFA9")


def brosse(dr, x, y, s):
    dr.rounded_rectangle([x, y, x + s, y + s * 0.55], int(s * 0.18), fill="#C8623E")
    dr.rounded_rectangle([x + s * 0.4, y + s * 0.5, x + s * 0.6, y + s * 1.25], int(s * 0.08), fill="#C8623E")
    for i in range(9):
        px = x + s * (0.1 + i * 0.1)
        dr.line([px, y + 8, px, y - s * 0.12], fill="#2B2622", width=5)


def bien_etre(handle, titre, dessin):
    bg = Image.new("RGB", (W, H), "#F2ECE2")
    dr = ImageDraw.Draw(bg)
    dessin(dr)
    finish(bg, titre, os.path.join(OUT, handle, f"{handle}-illustration.png"), MENTION_ILLU)


BIEN_ETRE = [
    ("tapis-de-fouille", "Tapis de fouille", lambda dr: tapis_fouille(dr, 200, 220, 800, 620)),
    ("kit-occupation-chien", "Kit occupation chien : 3 accessoires",
     lambda dr: (tapis_fouille(dr, 90, 180, 520, 420), tapis_lecher(dr, 680, 160, 400), gamelle_reliefs(dr, 600, 830, 190))),
    ("kit-chat-curieux", "Kit chat curieux : 3 accessoires",
     lambda dr: (balle(dr, 270, 380, 170), gamelle_reliefs(dr, 820, 380, 220, "#C8623E"), tapis_lecher(dr, 410, 640, 330))),
    ("lit-donut-60", "Lit rond à bords relevés", lambda dr: lit_donut(dr, 600, 520, 430)),
    ("gants-toilettage-silicone", "Paire de gants de brossage",
     lambda dr: (gant(dr, 230, 150, 320), gant(dr, 650, 150, 320, flip=True))),
    ("kit-brossage-saison", "Kit brossage de saison",
     lambda dr: (gant(dr, 140, 180, 280), gant(dr, 470, 180, 280, flip=True), brosse(dr, 820, 360, 260))),
]


def main():
    for sub in ["toile-portrait-animal", "mug-portrait-animal", "duo-mugs-maman-papa", "coffret-toile-mug"] + [b[0] for b in BIEN_ETRE]:
        os.makedirs(os.path.join(OUT, sub), exist_ok=True)
    for i in range(3):
        aff = affiche_img(i)
        toile(i, aff)
        mug_portrait(i, aff)
        duo(i)
        coffret(i, aff)
    for handle, titre, fn in BIEN_ETRE:
        bien_etre(handle, titre, fn)


if __name__ == "__main__":
    main()
