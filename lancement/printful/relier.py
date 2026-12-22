#!/usr/bin/env python3
"""Relie les variantes Shopify à leur article Printful.

  python3 relier.py etat                       regarder, sans rien changer
  python3 relier.py relier                     montrer ce qui serait fait
  python3 relier.py relier --sku X --executer  relier une seule variante (toujours commencer par là)
  python3 relier.py relier --executer          relier les 25 variantes

La clé n'est jamais dans ce fichier : elle est enregistrée dans l'environnement Claude Code (secret réseau
pour api.printful.com) et ajoutée en route. Ce script ne touche JAMAIS aux commandes : il ne peut rien acheter.
"""
import argparse, json, os, sys, time, urllib.error, urllib.request
from correspondance import ARTICLES, A_LA_MAIN, BRODERIE
ICI = os.path.dirname(os.path.abspath(__file__))
API = os.environ.get("PRINTFUL_API", "https://api.printful.com")
FICHIERS = "https://raw.githubusercontent.com/oustouprof/site/claude/practical-ritchie-3l620e/lancement/printful/fichiers/"
BOUTIQUE = None

def appel(methode, chemin, corps=None):
    assert methode == "GET" or (methode == "PUT" and chemin.startswith("/sync/variant/")), "appel interdit"
    h = {"Authorization": "Bearer placeholder", "Content-Type": "application/json", "User-Agent": "relier/1.0"}
    if BOUTIQUE: h["X-PF-Store-Id"] = str(BOUTIQUE)
    r = urllib.request.Request(API + chemin, json.dumps(corps).encode() if corps else None, h, method=methode)
    for essai in range(3):
        try:
            with urllib.request.urlopen(r, timeout=40) as rep: return json.load(rep)
        except urllib.error.HTTPError as e:
            detail = e.read().decode(errors="replace")[:400]
            if e.code == 429 and essai < 2: time.sleep(30); continue
            sys.exit(f"Printful refuse ({e.code}) {methode} {chemin} : {detail}")

def boutique():
    global BOUTIQUE
    s = [b for b in appel("GET", "/stores")["result"] if b.get("type") == "shopify"]
    if len(s) != 1: sys.exit(f"Il faut exactement une boutique Shopify reliée à Printful, trouvé : {len(s)}")
    BOUTIQUE = s[0]["id"]; print("Boutique :", s[0]["name"])

def variantes():
    """Toutes les variantes que Printful a copiées depuis Shopify."""
    prod, tout = [], []
    while True:
        r = appel("GET", f"/sync/products?limit=100&offset={len(prod)}"); prod += r["result"]
        if not r["result"] or len(prod) >= r["paging"]["total"]: break
    for p in prod: tout += appel("GET", f"/sync/products/{p['id']}")["result"]["sync_variants"]
    return tout

def corps(sku):
    a = ARTICLES[sku]; b = BRODERIE.get(a["variante"]); f = {"url": f"{FICHIERS}{sku}.png", "filename": f"A-PERSONNALISER-{sku}.png"}
    f["type"] = b["type"] if b else "default"
    c = {"variant_id": a["variante"], "files": [f]}
    if b: c["options"] = [{"id": "thread_colors_apparel", "value": b["fils"]}]
    return c   # ni prix ni nom : la fiche Shopify reste la référence

def main():
    p = argparse.ArgumentParser(); p.add_argument("action", choices=["etat", "relier"]); p.add_argument("--sku"); p.add_argument("--executer", action="store_true")
    o = p.parse_args(); boutique(); vs = variantes(); par_sku = {}
    for v in vs: par_sku.setdefault(v.get("sku"), []).append(v)
    absents = [s for s in ARTICLES if s not in par_sku]; doubles = [s for s in ARTICLES if len(par_sku.get(s, [])) > 1]
    main_ = [s for s in par_sku if s and s.startswith(A_LA_MAIN)]
    ok = [s for s in ARTICLES if s in par_sku and par_sku[s][0]["synced"] and par_sku[s][0]["variant_id"] == ARTICLES[s]["variante"]]
    print(f"{len(vs)} variantes vues par Printful | reliées {len(ok)}/{len(ARTICLES)} | à la main {len(main_)} | absentes {absents} | en double {doubles}")
    if o.action == "etat": return
    if o.sku and o.sku not in ARTICLES: sys.exit(f"{o.sku} : pas reliable (coffret, duo ou SKU inconnu)")
    cible = [o.sku] if o.sku else list(ARTICLES)
    if any(s in absents or s in doubles for s in cible): sys.exit("Arrêt : variantes absentes ou en double. Dans Printful, actualiser les données de la boutique.")
    if o.executer:
        with open(os.path.join(ICI, f"avant-{time.strftime('%Y%m%d-%H%M%S')}.json"), "w") as f: json.dump(vs, f, ensure_ascii=False, indent=1)
    for s in cible:
        if s in ok: print("déjà relié", s); continue
        v = par_sku[s][0]
        if v["synced"]: sys.exit(f"Arrêt : {s} est déjà relié à un autre article ({v['variant_id']}).")
        if not o.executer: print("à relier", s, "->", ARTICLES[s]["variante"]); continue
        appel("PUT", f"/sync/variant/{v['id']}", corps(s))
        n = appel("GET", f"/sync/variant/{v['id']}")["result"]; n = n.get("sync_variant", n)
        if not n["synced"] or n["variant_id"] != ARTICLES[s]["variante"]: sys.exit(f"Arrêt : {s} n'est pas relié après l'envoi.")
        print("relié", s, "->", n["variant_id"]); time.sleep(1)

if __name__ == "__main__": main()
