#!/usr/bin/env python3
"""Petite Truffe : collection souvenir « Pour toujours dans nos cœurs » (prompt maître, partie 6.5).

Deux modèles sobres pour l'affiche 21 x 30 cm et la toile 8 x 10 po, pour un animal disparu :
  - modèle 1 « Étoiles » : photo en arche, fines étoiles rose poudré au-dessus, fond blanc ;
  - modèle 2 « Arc discret » : photo en médaillon sous un arc-en-ciel très pâle (roses et bleus), fond rose très pâle.
Prénom, dates facultatives (naissance – départ), phrase « Pour toujours dans nos cœurs ».
Palette douce (blanc, rose très pâle, bleu nuit, gris ; palette A du 22/12/2026), pas d'humour, pas de pattes ni d'os.

Les cadres photo ont la même taille que les modèles 1 (arche) et 2 (médaillon) de l'affiche :
le contrôle de la photo de petite_truffe_designs.py s'applique donc tel quel.

Usage :
  python3 souvenir.py --exemples          # aperçus d'exemple dans ../souvenir/ (animal illustré)
  python3 souvenir.py --produit affiche --modele 1 --prenom "Biscuit" --naissance 2011 --depart 2025 \
      --photo photo.jpg --sortie souvenir-1001.png
  python3 souvenir.py --produit toile --modele 2 --prenom "Caramel" --photo photo.jpg --sortie souvenir-1002.png
Les dates sont du texte libre (« 2011 », « 12/03/2011 », « mars 2011 ») ; il faut les deux ou aucune.
"""
import argparse, math, os, sys
from PIL import Image, ImageDraw, ImageFilter
import petite_truffe_designs as d

OUT = os.path.join(d.ROOT, "souvenir")
AW, AH = d.AW, d.AH
# Palette A (22/12/2026), sobre : blanc / rose très pâle, bleu nuit, gris, touches de rose poudré.
# (ancien : SABLE #EFE4D6, SABLE_FONCE #B9A58C, SAUGE_PALE #C9D6CB, ROSE_PALE #E9C9B8, BLEU_PALE #C8D3DC)
GRIS, GRIS_DOUX = "#5B6475", "#8A93A6"
ARC_BANDES = ["#F4CAD6", "#F9E0E7", "#DCE3EE", "#C9D3E3"]   # rose, rose clair, bleu clair, bleu
PHRASE = "Pour toujours dans nos cœurs"
NOTE = "Souvenir, affiche 21 x 30 cm, 2480 x 3543 px à 300 dpi (calcul, à confirmer avec le gabarit Printful)."


def etoile_fine(cx, cy, r, color, opacity=1.0):
    """Petite étoile à 4 branches, très fine (plus sobre que l'étoile à 5 branches)."""
    p = (f"M{cx},{cy-r} Q{cx+r*0.12},{cy-r*0.12} {cx+r},{cy} Q{cx+r*0.12},{cy+r*0.12} {cx},{cy+r} "
         f"Q{cx-r*0.12},{cy+r*0.12} {cx-r},{cy} Q{cx-r*0.12},{cy-r*0.12} {cx},{cy-r} Z")
    return f'<path d="{p}" fill="{color}" opacity="{opacity}"/>'


def _dates(naissance, depart):
    if naissance and depart:
        return f"{naissance} – {depart}"
    return None


def souvenir_etoiles(name, mode, photo_b64=None, naissance=None, depart=None):
    x0, x1, top, bot = 390, 2090, 330, 2330          # même cadre que l'arche (1700 x 2000)
    r = (x1 - x0) / 2
    arch = f"M{x0},{bot} L{x0},{top+r} A{r},{r} 0 0 1 {x1},{top+r} L{x1},{bot} Z"
    defs, pz = d.photo_zone("clip-souv-1", f'<path d="{arch}"/>', (x0, top, x1 - x0, bot - top), mode, photo_b64)
    o = 40
    arch2 = f"M{x0-o},{bot+o} L{x0-o},{top+r} A{r+o},{r+o} 0 0 1 {x1+o},{top+r} L{x1+o},{bot+o} Z"
    body = [f'<rect width="{AW}" height="{AH}" fill="{d.BLANC}"/>', pz,
            f'<path d="{arch2}" fill="none" stroke="{d.NUIT}" stroke-width="6"/>']
    # étoiles fines au-dessus et autour de l'arche
    for (sx, sy, sr, op) in [(250, 260, 34, 0.9), (420, 150, 20, 0.7), (2230, 230, 40, 0.9), (2080, 120, 22, 0.7),
                             (1240, 110, 26, 0.8), (190, 760, 18, 0.6), (2300, 820, 20, 0.6), (760, 175, 14, 0.6),
                             (1720, 170, 16, 0.6)]:
        body.append(etoile_fine(sx, sy, sr, d.ROSE, op))
    dates = _dates(naissance, depart)
    lines, size, ok = d.fit_name(name, "Fraunces", "normal", 330, 170, 1900, allow_two_lines=False)
    y_nom = 2710
    body.append(d.text_el(lines, AW / 2, y_nom, "Fraunces", "normal", size, d.NUIT, el_id="prenom"))
    y = y_nom + 170
    if dates:
        body.append(d.text_el([dates], AW / 2, y, "Inter", "normal", 78, GRIS, ls_em=0.12, el_id="dates"))
        y += 150
    else:
        y += 40
    body.append(f'<rect x="{AW/2-90}" y="{y-60}" width="180" height="4" rx="2" fill="{d.ROSE}"/>')
    body.append(d.text_el([PHRASE], AW / 2, y + 90, "Fraunces", "normal", 116, d.NUIT, el_id="phrase"))
    return d.svg_doc(AW, AH, defs, "\n".join(body), NOTE), ok, size, lines


def souvenir_arc(name, mode, photo_b64=None, naissance=None, depart=None):
    cx, cy, r = AW / 2, 1450, 800                      # même cadre que le médaillon (1600 x 1600)
    defs, pz = d.photo_zone("clip-souv-2", f'<circle cx="{cx}" cy="{cy}" r="{r}"/>', (cx - r, cy - r, 2 * r, 2 * r), mode, photo_b64)
    body = [f'<rect width="{AW}" height="{AH}" fill="{d.ROSE_PALE}"/>']
    # arc-en-ciel discret : 4 bandes pâles, derrière le médaillon
    for k, col in enumerate(ARC_BANDES):
        rr = r + 300 - k * 70
        body.append(f'<path d="M{cx-rr},{cy} A{rr},{rr} 0 0 1 {cx+rr},{cy}" fill="none" stroke="{col}" stroke-width="64"/>')
    body.append(f'<circle cx="{cx}" cy="{cy}" r="{r+34}" fill="{d.BLANC}"/>')
    body.append(pz)
    body.append(f'<circle cx="{cx}" cy="{cy}" r="{r+34}" fill="none" stroke="{GRIS_DOUX}" stroke-width="5"/>')
    for (sx, sy, sr) in [(300, 400, 26), (2180, 360, 30), (2300, 1180, 18), (190, 1250, 18)]:
        body.append(etoile_fine(sx, sy, sr, GRIS_DOUX, 0.8))
    dates = _dates(naissance, depart)
    lines, size, ok = d.fit_name(name, "Fraunces", "normal", 320, 170, 1900, allow_two_lines=False)
    y_nom = 2690 if dates else 2740
    body.append(d.text_el(lines, AW / 2, y_nom, "Fraunces", "normal", size, d.NUIT, el_id="prenom"))
    y = y_nom + 170
    if dates:
        body.append(d.text_el([dates], AW / 2, y, "Inter", "normal", 78, GRIS, ls_em=0.12, el_id="dates"))
        y += 160
    else:
        y += 60
    body.append(d.text_el([PHRASE], AW / 2, y + 40, "Caveat", "bold", 150, d.NUIT, el_id="phrase"))
    return d.svg_doc(AW, AH, defs, "\n".join(body), NOTE), ok, size, lines


MODELES = {1: ("etoiles", "Étoiles", souvenir_etoiles), 2: ("arc-discret", "Arc discret", souvenir_arc)}


def _fn(modele, naissance, depart):
    f = MODELES[modele][2]
    return lambda name, mode, photo_b64=None: f(name, mode, photo_b64, naissance, depart)


def fichier(produit, modele, prenom, mode, b64=None, naissance=None, depart=None):
    """Renvoie (svg, image RGBA à la taille d'impression, ok, taille, lignes)."""
    fn = _fn(modele, naissance, depart)
    if produit == "affiche":
        svg, ok, size, lines = fn(prenom, mode, b64)
        return svg, d.render_png(svg, AW, AH), ok, size, lines
    svg, ok, size, lines = d.toile_svg(fn, prenom, mode, b64)   # toile 8 x 10 : fond prolongé
    return svg, d.render_png(svg, d.TW, d.TH), ok, size, lines


# ------------------------------------------------------------------------------ exemples
MENTION = "Maquette : design souvenir Petite Truffe, animal illustré et prénom d'exemple"


def apercu(img, titre, chemin, mention=MENTION):
    W = H = 1200
    bg = Image.new("RGB", (W, H), d.PRES_FOND)   # présentation : palette A (rose très pâle)
    dh = 930
    dimg = img.convert("RGB")
    dw = int(dimg.width * dh / dimg.height)
    dimg = dimg.resize((dw, dh), Image.LANCZOS)
    x, y = (W - dw) // 2, 60
    sh = Image.new("RGBA", (dw + 60, dh + 60), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle([30, 30, dw + 30, dh + 30], fill=(27, 42, 74, 80))
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    bg.paste(sh, (x - 18, y - 12), sh)
    bg.paste(dimg, (x, y))
    dr = ImageDraw.Draw(bg)
    dr.text((W // 2, H - 110), titre, font=d.label_font(32, True), fill=d.PRES_NUIT, anchor="mm")
    dr.rectangle([0, H - 60, W, H], fill=d.PRES_NUIT)
    dr.text((W // 2, H - 30), mention, font=d.label_font(24), fill=d.PRES_BLANC, anchor="mm")
    bg.save(chemin, optimize=True)
    print("écrit", os.path.relpath(chemin, d.ROOT))


def exemples(photos=None):
    import illustrations_animaux as ia
    os.makedirs(OUT, exist_ok=True)
    chien, chat = ia.b64(ia.chien_svg()), ia.b64(ia.chat_svg())
    cas = [(1, "Biscuit", chien, "2011", "2025"), (2, "Caramel", chat, None, None)]
    for modele, prenom, b64, n, dep in cas:
        slug, nom, _ = MODELES[modele]
        # modèle vierge modifiable (cadre « VOTRE PHOTO ICI »)
        svg_t, *_ = fichier("affiche", modele, "Prénom", "template", None, "2010", "2025")
        open(os.path.join(OUT, f"souvenir-modele-{modele}-{slug}.svg"), "w", encoding="utf-8").write(svg_t)
        for produit in ("affiche", "toile"):
            svg, img, ok, size, lines = fichier(produit, modele, prenom, "final", b64, n, dep)
            dates = f", dates {n} – {dep}" if n else ", sans dates"
            titre = f"Souvenir modèle {modele} « {nom} », {'affiche 21 × 30 cm' if produit == 'affiche' else 'toile 20 × 25 cm'}{dates}"
            apercu(img, titre, os.path.join(OUT, f"souvenir-modele-{modele}-{slug}-{produit}.png"))
        # même modèle avec l'autre option de dates, pour montrer les deux mises en page
        n2, d2 = (None, None) if n else ("2009", "2024")
        _, img, *_ = fichier("affiche", modele, prenom, "final", b64, n2, d2)
        titre = f"Souvenir modèle {modele} « {nom} », affiche, {'sans dates' if not n2 else f'dates {n2} – {d2}'}"
        apercu(img, titre, os.path.join(OUT, f"souvenir-modele-{modele}-{slug}-affiche-{'sans' if not n2 else 'avec'}-dates.png"))
        # maquette sur la vraie photo Printful de la toile, si les photos sont disponibles
        if photos and os.path.isdir(photos):
            import maquettes_printful as mp
            _, aff, *_ = fichier("affiche", modele, prenom, "final", b64, n, dep)
            cv = mp.canvas(photos, aff.convert("RGB").resize((1240, int(1240 * AH / AW)), Image.LANCZOS))
            sq = mp.on_square(mp.white_to_bg(mp.trim(cv)), title=f"Toile souvenir 20 x 25 cm, modèle {modele} « {nom} »",
                              mention="Maquette : photo du produit Printful + notre design (animal illustré, prénom d'exemple)")
            p = os.path.join(OUT, f"souvenir-modele-{modele}-{slug}-toile-maquette-printful.jpg")
            sq.save(p, quality=88, optimize=True)
            print("écrit", os.path.relpath(p, d.ROOT))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--exemples", action="store_true")
    ap.add_argument("--photos-printful", default="/tmp/claude-0/s/037292072717/scratchpad/pfimg")
    ap.add_argument("--produit", choices=["affiche", "toile"])
    ap.add_argument("--modele", type=int, choices=[1, 2])
    ap.add_argument("--prenom")
    ap.add_argument("--naissance")
    ap.add_argument("--depart")
    ap.add_argument("--photo")
    ap.add_argument("--sortie")
    ap.add_argument("--bord-toile", choices=["aucun", "miroir"], default="aucun")
    a = ap.parse_args()
    if a.exemples:
        return exemples(a.photos_printful)
    if not (a.produit and a.modele and a.prenom and a.sortie):
        ap.error("--produit, --modele, --prenom et --sortie sont obligatoires (ou --exemples)")
    if bool(a.naissance) != bool(a.depart):
        ap.error("donner les deux dates (--naissance et --depart) ou aucune")
    b64 = None
    if a.photo:
        im, b64 = d.charger_photo(a.photo)
        prod = "affiche-portrait-animal" if a.produit == "affiche" else "toile-portrait-animal"
        d.controle_photo(im, prod, a.modele)   # cadres identiques aux modèles 1 et 2 de l'affiche
    else:
        print("Remarque : pas de --photo, le cadre « VOTRE PHOTO ICI » est laissé vide.", file=sys.stderr)
    svg, img, ok, size, lines = fichier(a.produit, a.modele, a.prenom, "final" if b64 else "template", b64,
                                        a.naissance, a.depart)
    if a.produit == "toile":
        print(d.AVERT_TOILE, file=sys.stderr)
        if a.bord_toile == "miroir":
            img = d.bord_miroir(img.convert("RGB"), d.MARGE_MIROIR_PX)
    d.save_print_png(img, a.sortie, False)
    open(os.path.splitext(a.sortie)[0] + ".svg", "w", encoding="utf-8").write(svg)
    print(f"{'OK' if ok else 'À REFAIRE (prénom trop long)'} {a.sortie} ({img.width}x{img.height}px), prénom {size}px")
    if not ok:
        sys.exit(2)


if __name__ == "__main__":
    main()
