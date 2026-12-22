#!/usr/bin/env python3
"""Vérifie l'outil de commande sur une image fabriquée (aucune photo réelle). Environ 30 secondes.
Lancer : python3 test_preparer_commande.py"""
import os, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image

ICI = os.path.dirname(os.path.abspath(__file__))
import petite_truffe_designs as d
import preparer_commande as pc

def lancer(dossier, *args):
    r = subprocess.run([sys.executable, os.path.join(ICI, "preparer_commande.py"), "--dossier", dossier, *args],
                       capture_output=True, text=True, encoding="utf-8", env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    return r.returncode, r.stdout + r.stderr

with tempfile.TemporaryDirectory() as tmp:
    rng = np.random.default_rng(1)
    bruit = Image.fromarray(rng.integers(40, 215, (150, 200, 3), dtype=np.uint8)).resize((3200, 2400), Image.NEAREST)
    grande, petite = os.path.join(tmp, "grande.jpg"), os.path.join(tmp, "petite.jpg")
    bruit.save(grande, quality=92); bruit.resize((400, 300)).save(petite)
    cas = []   # (nom, arguments, succès attendu, texte attendu)
    for i, p in enumerate(sorted(pc.ARTICLES)):
        a = ["--commande", f"T{i}", "--produit", p, "--modele", "2", "--prenom", "Zoé"]
        if any((d.PRODUCTS.get(c) or d.NOUVEAUX.get(c, {})).get("photo") for c, _, _ in pc.ARTICLES[p]):
            a += ["--photo", grande]
        a += {"bandana-personnalise": ["--taille", "M"], pc.SOUVENIR: ["--taille", "30x40"]}.get(p, [])
        cas.append((p, a, True, "Prénom tel qu'imprimé : Zoé"))
    m = ["--commande", "R", "--produit", "mug-maman-de", "--modele", "2", "--prenom"]
    f = ["--commande", "R2", "--produit", "affiche-portrait-animal", "--modele", "1", "--prenom", "Zoé"]
    cas += [("refus emoji", m + ["Moka 🐶"], False, "impossible à imprimer"),
            ("refus prénom trop long", m + ["Mirabellechocolatcaramel"], False, "trop long"),
            ("refus photo absente", f, False, "demande --photo"),
            ("refus photo trop petite", f + ["--photo", petite], False, "photo refusée"),
            ("refus souvenir sans taille", ["--commande", "R3", "--produit", pc.SOUVENIR, "--modele", "1", "--prenom", "Zoé", "--photo", grande], False, "--taille est obligatoire")]
    with ThreadPoolExecutor(3) as ex:
        res = list(ex.map(lambda c: lancer(tmp, *c[1]), cas))
    rates = 0
    for (nom, a, attendu, texte), (code, sortie) in zip(cas, res):
        ok = (code == 0) == attendu and texte in sortie
        if ok and attendu:
            dos = os.path.join(tmp, a[1])
            fichiers = os.listdir(dos)
            ok = sum(x.endswith("IMPRESSION.png") for x in fichiers) == len(pc.ARTICLES[nom]) and any(x.endswith("APERCU-CLIENT.jpg") for x in fichiers)
        rates += not ok
        print("OK   " if ok else "ÉCHEC", nom, "" if ok else "\n" + sortie[-600:])
print(f"{len(cas) - rates}/{len(cas)} vérifications réussies")
sys.exit(bool(rates))
