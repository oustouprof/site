#!/usr/bin/env python3
"""Fichiers d'impression d'exemple (vraies tailles) envoyés au générateur de photos de Printful.
Usage : python3 sources_v4.py [2 3]   (modèles à refaire ; tous par défaut)"""
import os, subprocess, sys, tempfile, concurrent.futures as cf
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
ICI = os.path.dirname(os.path.abspath(__file__)); PH = ICI+"/../photos-exemple/"; O = ICI+"/../maquettes-printful/v4/sources/"
M = sys.argv[1:] or ["1", "2", "3"]; T = tempfile.mkdtemp()
NOM = {"1": ("Biscuit", "biscuit"), "2": ("Caramel", "caramel"), "3": ("Biscuit", "biscuit")}
J = []
for m in M:
    n, p = NOM[m]
    for prod, sortie, ext in (("affiche-portrait-animal","affiche","jpg"),("affiche-portrait-animal-30x40","affiche40","jpg"),("housse-coussin-portrait-animal","housse","jpg"),
                              ("plaid-portrait-animal","plaid","jpg"),("toile-portrait-animal","toile","jpg"),("mug-portrait-animal","mug-portrait","png")):
        J.append((["--produit",prod,"--modele",m,"--prenom",n,"--photo",PH+p+".jpg"], f"{sortie}-{m}.{ext}"))
    for pre, k in (("Maman de","mug-maman"),("Papa de","mug-papa")): J.append((["--produit","mug-maman-de","--modele",m,"--prenom",n,"--prefixe",pre], f"{k}-{m}.png"))
def f(j):
    t = f"{T}/{j[1]}.png"; r = subprocess.run([sys.executable, ICI+"/petite_truffe_designs.py", *j[0], "--sortie", t], capture_output=True, text=True, cwd=ICI)
    if not os.path.exists(t): return j[1], "ERREUR", r.stderr[-300:]
    im = Image.open(t)
    if j[1].endswith("jpg"): im.convert("RGB").save(O+j[1], quality=90, subsampling=0)
    else: im.save(O+j[1])
    return j[1], im.size
with cf.ThreadPoolExecutor(4) as e:
    for x in e.map(f, J): print(*x, flush=True)
