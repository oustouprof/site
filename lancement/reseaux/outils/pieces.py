#!/usr/bin/env python3
"""Petite Truffe : pièces détourées (fond transparent) pour les visuels et vidéos des réseaux.

Reprend les maquettes du dépôt (vraies photos Printful du produit vierge + notre design, animal DESSINÉ),
sans titre ni bandeau, pour pouvoir les poser sur nos fonds. Toute image publiée avec ces pièces doit
porter la mention « Maquette » (et « exemple illustré » si l'animal dessiné est visible).

  pip install -r ../../designs/outils/requirements.txt cairosvg scipy
  python3 pieces.py --photos DOSSIER_TEMPORAIRE      # télécharge les photos Printful puis écrit ../pieces/*.png
"""
import argparse, json, os, subprocess, sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, "..", "..", "designs", "outils"))
import petite_truffe_designs as d
import maquettes_printful as mp
import visuels_fiches_v2 as vf
import maquettes_v3 as v3
import illustrations_animaux as ia
import bandana_designs as bd

FEUILLE = tuple(2 * (v - o) for v, o in zip(v3.AFF40["box"], v3.AFF40["crop"][:2] * 2))   # affiche 30 x 40 dans m_affiche40
SORTIE = os.path.join(ICI, "..", "pieces")
SOURCES = dict(v3.SOURCES, **{"raw_19_1320.jpg": (19, 1320), "raw_300_9323.jpg": (300, 9323),
                              "raw_403_12578.jpg": (403, 12578), "raw_3_19293.jpg": (3, 19293)})
CHIEN, CHAT = "Biscuit", "Caramel"


def telecharger(dossier):
    os.makedirs(dossier, exist_ok=True)
    for nom, (pid, vid) in SOURCES.items():
        cible = os.path.join(dossier, nom)
        if os.path.exists(cible):
            continue
        js = subprocess.run(["curl", "-sf", f"https://api.printful.com/products/{pid}"], capture_output=True, check=True).stdout
        url = next(v["image"] for v in json.loads(js)["result"]["variants"] if v["id"] == vid)
        subprocess.run(["curl", "-sf", "-o", cible, url], check=True)


def detourer(im, tol=10, plume=1.2, plein=None):
    """Fond clair uni -> transparent : seulement la zone reliée aux bords de l'image."""
    im = im.convert("RGB")
    a = np.asarray(im).astype(int)
    fond = np.median(np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]]), axis=0)
    if fond.min() < 200:
        fond = np.array([255, 255, 255])
    proche = np.abs(a - fond).max(axis=2) <= tol
    lab, _ = ndimage.label(proche)
    bords = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
    masque = ~np.isin(lab, bords[bords > 0])
    masque = ndimage.binary_opening(masque, iterations=2)
    if plein:                                         # rectangle toujours opaque (feuille blanche sur fond blanc)
        x0, y0, x1, y1 = plein
        masque[y0:y1, x0:x1] = True
    alpha = Image.fromarray((masque * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(plume))
    im = im.convert("RGBA"); im.putalpha(alpha)
    return im.crop(alpha.getbbox())


def couper(im, garder):
    """Met en transparence ce que garder(x, y, rgb) refuse (tableaux numpy), puis recadre."""
    a = np.asarray(im.convert("RGBA")).copy()
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    ok = Image.fromarray((garder(xx, yy, a[..., :3].astype(int)) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8))
    a[..., 3] = np.minimum(a[..., 3], np.asarray(ok))
    im = Image.fromarray(a)
    return im.crop(im.getchannel("A").getbbox())


def sans_trou(xx, yy, c):
    """Grandes zones de blanc pur (entre les anses du tote) -> à retirer."""
    lab, n = ndimage.label(c.min(axis=2) >= 252)
    t = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
    return ~np.isin(lab, 1 + np.flatnonzero(t > 20000))


# mug : géométrie de maquettes_printful.MUGS + bas du corps et bas de l'anse relevés sur les photos 700 x 1000
MUG_BAS = {"blanc": (745, 690), "noir": (742, 652), "rose": (752, 690)}


def mug_net(photos, kind, design, cu):
    """Mug détouré sans l'ombre de la photo (elle laisserait un halo blanc) ni le blanc dans l'anse."""
    g, (bas, anse) = mp.MUGS[kind], MUG_BAS[kind]
    full = vf.mug_noir_honnete(photos, design, cu) if kind == "noir" else mp.mug(photos, kind, design, cu)
    full = full.convert("RGB"); a = np.asarray(full).astype(int)
    x0, x1 = g["x0"], g["x1"]; cx, r = (x0 + x1) / 2, (x1 - x0) / 2
    haut = g["y0"] - 34                               # au-dessus du bord du mug : fond
    clair = a.min(axis=2) >= 250
    lab, n = ndimage.label(clair)
    dehors = np.zeros_like(clair)
    for k in range(1, n + 1):                        # extérieur + trou de l'anse (grandes zones blanc pur hors du corps)
        z = lab == k
        if z.sum() > 2500 and (z[:, :x0 - 4].sum() + z[:, x1 + 4:].sum()) > 0.6 * z.sum():
            dehors |= z
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    corps = (xx >= x0 - 1) & (xx <= x1 + 1)
    fond_bas = bas - 34 + 34 * np.sqrt(np.clip(1 - ((xx - cx) / (r + 1)) ** 2, 0, 1))
    cote = (xx < x0) if g["handle"] == "gauche" else (xx > x1)
    bord = np.unique(np.concatenate([lab[0], lab[:, 0], lab[:, -1]]))
    dehors |= np.isin(lab, bord[bord > 0])
    ok = ~dehors & ((corps & (yy <= fond_bas)) | (cote & (yy <= anse)))
    alpha = Image.fromarray((ok * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.9))
    full = full.convert("RGBA"); full.putalpha(alpha)
    return full.crop(alpha.getbbox())


SEUL = ()


def ecrire(im, nom, maxi=1300):
    if SEUL and not nom.startswith(SEUL):
        return
    if max(im.size) > maxi:
        im.thumbnail((maxi, maxi), Image.LANCZOS)
    im.save(os.path.join(SORTIE, nom + ".png"), optimize=False, compress_level=9)
    print(nom, im.size)


def main(photos):
    os.makedirs(SORTIE, exist_ok=True)
    telecharger(photos)
    b64 = {CHIEN: ia.b64(ia.chien_svg()), CHAT: ia.b64(ia.chat_svg())}
    noms = [CHIEN, CHAT, CHIEN]
    ia_png = {"chien": ia.chien_svg(), "chat": ia.chat_svg()}
    for k, svg in ia_png.items():                       # la « photo » d'exemple
        ecrire(ia.png(svg, 1000).convert("RGB"), f"animal-{k}")
    slugs = ["arche", "medaillon", "geometrique"]
    for i, nom in enumerate(noms):
        svg, *_ = mp.AFF_FN[i](nom, "final", b64[nom])
        aff = d.render_png(svg, d.AW, d.AH, 1240).convert("RGB")
        ecrire(aff, f"design-affiche-{slugs[i]}")
        ecrire(mp.canvas(photos, aff).crop((112, 224, 571, 776)), f"toile-{slugs[i]}")
        svg, *_ = d.affiche40_svg(d.AFF_MODELES[i][1], nom, "final", b64[nom])
        a40 = d.render_png(svg, d.A4W, d.A4H, 1200).convert("RGB")
        ecrire(couper(detourer(v3.m_affiche40(photos, a40, serre=False), tol=6, plein=FEUILLE), lambda x, y, c: (c.min(axis=2) < 222) | ((x > .16 * c.shape[1]) & (x < .776 * c.shape[1]))), f"affiche-{slugs[i]}")
        svg, *_ = d.HOUSSE_MODELES[i][1](nom, "final", b64[nom])
        h = d.render_png(svg, d.HS, d.HS, 1425).convert("RGB"); c = int(d.HCOUTURE * 1425 / d.HS)
        ecrire(detourer(v3.m_housse(photos, h.crop((c, c, h.width - c, h.height - c)))), f"housse-{slugs[i]}")
        svg, *_ = d.plaid_svg(i + 1, nom, "final", b64[nom])
        ecrire(detourer(v3.m_plaid(photos, d.render_png(svg, d.PLW, d.PLH, 1200).convert("RGB"))[0], tol=5), f"plaid-{slugs[i]}")
        dp = mp.portrait_mug_design(aff)
        ecrire(mug_net(photos, "rose", dp, 2025), f"mug-photo-rose-{slugs[i]}")
        ecrire(mug_net(photos, "noir", dp, 675), f"mug-photo-noir-{slugs[i]}")
    for i, s in enumerate(["classique", "badge", "etoiles"]):
        fn, pm, pp, cu = mp.MUG_FN[i]
        for pref, t in ((pm, "maman"), (pp, "papa")):
            for nom in (CHIEN, CHAT) if t == "maman" else (CHIEN,):
                svg, *_ = fn(nom, "apercu", prefix=pref)
                ecrire(mug_net(photos, "blanc", d.render_png(svg, d.MW, d.MH), cu), f"mug-{t}-{s}-{nom.lower()}")
    import io
    from rendu_svg import svg2png                    # polices du dépôt (cairosvg remplacerait Fraunces par Inter)
    def broderie(modele, taille):
        svg, *_ = d.tote_svg(modele, CHAT if modele == 2 else CHIEN)
        return Image.open(io.BytesIO(svg2png(svg, taille, taille))).convert("RGBA")
    v3.broderie = broderie
    for m, s in ((1, "chien"), (2, "chat")):
        im, ss, t = v3.m_tote(photos, m)
        ecrire(couper(detourer(im, tol=6), sans_trou), f"tote-{s}", 1700)
    for mod in bd.MODELES:
        p, m = bd.triangle(mod, 1200, CHIEN)
        p = p.convert("RGBA"); p.putalpha(m); ecrire(p, f"bandana-{mod}")


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--photos", required=True)
    p.add_argument("--seul", nargs="*", default=(), help="débuts de noms à écrire")
    a = p.parse_args(); SEUL = tuple(a.seul)
    main(a.photos)
