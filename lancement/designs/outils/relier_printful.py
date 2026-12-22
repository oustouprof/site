#!/usr/bin/env python3
"""Petite Truffe : rattache les articles Shopify aux produits Printful (API « Ecommerce Platform Sync »).

  python3 relier_printful.py images                  crée les images « À REMPLACER » (sans clé)
  python3 relier_printful.py etat                    liste ce que Printful voit de la boutique
  python3 relier_printful.py relier --sku PT-MUG-11-M1 [--appliquer]
  python3 relier_printful.py relier --tout [--appliquer]
  python3 relier_printful.py ignorer --sku ... | --tout [--appliquer]     annule : Printful ignore l'article

Sans --appliquer, rien n'est envoyé : le script montre seulement ce qu'il ferait.

AVANT --appliquer : dans Printful, la validation des commandes doit être sur « Manual ». Sinon une commande
partirait à l'impression avec l'image « À REMPLACER », aux frais du fondateur.

La clé n'est jamais dans ce fichier ni en argument : elle est ajoutée par l'environnement (secret réseau de
api.printful.com). Droit suffisant : sync_products. Aucun droit sur les commandes.

Un article Shopify = UN produit Printful. Les coffrets et le duo de mugs contiennent deux objets : ils ne peuvent
pas être rattachés ainsi, leurs commandes se créent à la main.
"""
import argparse, json, os, sys, time, urllib.error, urllib.request

API = os.environ.get("PRINTFUL_API", "https://api.printful.com")
ICI = os.path.dirname(os.path.abspath(__file__))
IMAGES = os.path.normpath(os.path.join(ICI, "..", "printful-a-remplacer"))
# préfixe de référence -> (variante Printful, image, taille px, type de fichier)
PRODUITS = {
    "PT-AFF-2130": (8947, "affiche-21x30", (2480, 3543), None),
    "PT-AFF-3040": (8948, "affiche-30x40", (3543, 4724), None),
    "PT-SOUV-2130": (8947, "affiche-21x30", (2480, 3543), None),
    "PT-SOUV-3040": (8948, "affiche-30x40", (3543, 4724), None),
    "PT-MUG-11": (1320, "mug", (2700, 1050), None),
    "PT-MUGP-NOIR": (9323, "mug", (2700, 1050), None),
    "PT-MUGP-COUL": (12578, "mug", (2700, 1050), None),
    "PT-TOI": (19293, "toile-20x25", (2400, 3000), None),
    "PT-TOTE": (49323, "tote", (1200, 1200), "embroidery_apparel_front"),
}
# référence de la boutique -> identifiant de la variante Shopify (relevé le 22/12/2026)
VARIANTES = {
    "PT-AFF-2130-M1": 69227994317139, "PT-AFF-2130-M2": 69227994349907, "PT-AFF-2130-M3": 69227994382675,
    "PT-MUG-11-M1": 69227995464019, "PT-MUG-11-M2": 69227995496787, "PT-MUG-11-M3": 69227995529555,
    "PT-TOI-M1": 69230250590547, "PT-TOI-M2": 69230250623315, "PT-TOI-M3": 69230250656083,
    "PT-MUGP-COUL-M1": 69230281130323, "PT-MUGP-COUL-M2": 69230281163091, "PT-MUGP-COUL-M3": 69230281195859,
    "PT-MUGP-NOIR-M1": 69230281032019, "PT-MUGP-NOIR-M2": 69230281064787, "PT-MUGP-NOIR-M3": 69230281097555,
    "PT-AFF-3040-M1": 69232449388883, "PT-AFF-3040-M2": 69232449421651, "PT-AFF-3040-M3": 69232449454419,
    "PT-TOTE-M1": 69232449585491, "PT-TOTE-M2": 69232449618259, "PT-TOTE-M3": 69232449651027,
    "PT-SOUV-2130-M1": 69232449782099, "PT-SOUV-3040-M1": 69232449814867,
    "PT-SOUV-2130-M2": 69232449847635, "PT-SOUV-3040-M2": 69232449880403,
}


def produit(sku):
    return PRODUITS[sku.rsplit("-", 1)[0]]


def images():
    from PIL import Image, ImageDraw, ImageFont
    from rendu_svg import chemin_police
    os.makedirs(IMAGES, exist_ok=True)
    for nom, (l, h) in sorted({(n, t) for _, n, t, _ in PRODUITS.values()}):
        im = Image.new("RGB", (l, h), "#FFFFFF"); dr = ImageDraw.Draw(im); lignes = ["IMAGE", "À REMPLACER", "NE PAS IMPRIMER"]
        taille = int(min(l / 9.5, h / 5)); f = ImageFont.truetype(chemin_police("Inter-Bold.otf"), taille)
        dr.rectangle((taille // 3,) * 2 + (l - taille // 3, h - taille // 3), outline="#1B2A4A", width=max(6, taille // 14))
        for i, t in enumerate(lignes):
            dr.text((l / 2, h / 2 + (i - 1) * taille * 1.3), t, font=f, fill="#1B2A4A", anchor="mm")
        im.quantize(4).save(os.path.join(IMAGES, nom + ".png"), optimize=True, dpi=(300, 300)); print(nom, l, h)


def boutique():
    """Numéro de la boutique Shopify dans Printful. Refuse une boutique « native » : elle n'est pas reliée à Shopify."""
    if "id" not in _BOUTIQUE:
        r = appel("GET", "/stores", tete=False); liste = r.get("result", [])
        shop = [b for b in liste if b.get("type") == "shopify"] if isinstance(liste, list) else []
        if len(shop) != 1:
            sys.exit(f"{len(shop)} boutique Shopify dans ce compte Printful (il en faut une). Vu : {[(b['name'], b['type']) for b in liste]}")
        _BOUTIQUE["id"] = str(shop[0]["id"]); print("Boutique :", shop[0]["name"])
    return _BOUTIQUE["id"]


_BOUTIQUE = {}


def appel(methode, chemin, corps=None, tete=True):
    entetes = {"Content-Type": "application/json", "User-Agent": "boutique-outil/1.0"}
    if tete:
        entetes["X-PF-Store-Id"] = boutique()
    req = urllib.request.Request(API + chemin, method=methode, data=json.dumps(corps).encode() if corps is not None else None,
                                 headers=entetes)
    try:
        with urllib.request.urlopen(req, timeout=40) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        texte = e.read().decode("utf-8", "replace")[:300]
        if e.code in (401, 403):
            sys.exit(f"Printful refuse l'accès ({e.code}) : clé absente, expirée ou sans le droit « produits ».")
        return {"code": e.code, "erreur": texte}


def corps_lien(sku, base):
    variante, image, _, genre = produit(sku)
    fichier = {"url": f"{base}/{image}.png", "filename": f"A-REMPLACER-{image}.png"}
    if genre:
        fichier["type"] = genre
    return {"variant_id": variante, "is_ignored": False, "files": [fichier]}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("action", choices=["images", "etat", "relier", "ignorer"])
    ap.add_argument("--sku", choices=sorted(VARIANTES)); ap.add_argument("--tout", action="store_true")
    ap.add_argument("--appliquer", action="store_true")
    ap.add_argument("--base", help="adresse publique du dossier printful-a-remplacer (https://...)")
    a = ap.parse_args()
    if a.action == "images":
        return images()
    if a.action == "etat":
        lus, total = 0, 1
        while lus < total:
            r = appel("GET", f"/sync/products?limit=100&offset={lus}")
            if "result" not in r: sys.exit(r)
            for p in r["result"]:
                print(f"{p['synced']}/{p['variants']} rattachés | ignoré={p.get('is_ignored')} | {p['external_id']} | {p['name']}")
            total = r.get("paging", {}).get("total", 0); lus += max(1, len(r["result"]))
        return print("Total :", total)
    skus = sorted(VARIANTES) if a.tout else [a.sku] if a.sku else sys.exit("Préciser --sku ou --tout.")
    if a.action == "relier" and not (a.base or "").startswith("https://"):
        sys.exit("Préciser --base https://... (dossier public des images).")
    echecs = 0
    for i, sku in enumerate(skus):
        corps = {"is_ignored": True} if a.action == "ignorer" else corps_lien(sku, a.base.rstrip("/"))
        if not a.appliquer:
            print("ESSAI", sku, json.dumps(corps, ensure_ascii=False)); continue
        if i: time.sleep(7)  # Printful : 10 modifications par minute au plus
        r = appel("PUT", f"/sync/variant/@{VARIANTES[sku]}", corps)
        v = r.get("result", {}); v = v.get("sync_variant", v) if isinstance(v, dict) else {}
        bon = r.get("code") == 200 and (a.action == "ignorer" or (v.get("synced") and v.get("variant_id") == corps["variant_id"]))
        echecs += not bon
        print("OK   " if bon else "ÉCHEC", sku, "" if bon else json.dumps(r, ensure_ascii=False)[:300], flush=True)
    if echecs: sys.exit(f"{echecs} échec(s).")


if __name__ == "__main__":
    main()
