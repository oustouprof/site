#!/usr/bin/env python3
"""Écrit v5-ouverture.html et v5-bientot.html (textes différents, même animation v5.js)."""
import os
ICI = os.path.dirname(os.path.abspath(__file__))
L = lambda *x: "".join(f'<span class="l"><span>{t}</span></span>' for t in x)
LOGO = ('<svg viewBox="4 4 92 92"><path transform="translate(50 38) scale(.62)" fill="#1B2A4A" d="M0,-22 C20,-22 34,-17 34,-4 C34,8 14,22 0,22 C-14,22 -34,8 -34,-4 C-34,-17 -20,-22 0,-22 Z"/>'
        '<ellipse cx="42" cy="31" rx="6" ry="2.8" fill="#FFFFFF" transform="rotate(-14 42 31)"/><path d="M50,51 V59 C48,71 32,73 25,62 M50,59 C52,71 68,73 75,62" fill="none" stroke="#1B2A4A" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
V = {
 "ouverture": dict(
   t="v5 · Aujourd’hui, j’ouvre ma boutique", faces=["Fermé", "Ouvert"],
   accroche=L("Aujourd’hui,", "j’ouvre", "ma boutique."),
   zero=L("commande", "pour l’instant."), un=L("personne\u00a0:", "moi."), url="atelierpetitetruffe.fr",
   bas=L("Commandes de fin d’année", "livrées en janvier"), js='{T:[0,1.8,3.15,4.3,5.5,6.75],fin:10,tours:[[.75,1],[1.75,2],[3.05,3]],couv:1.6}'),
 "bientot": dict(
   t="v5 · La boutique ouvre bientôt", faces=["Fermé", "Bientôt"],
   accroche=L("La boutique", "ouvre", "bientôt."),
   zero="", un=L("personne\u00a0:", "moi."), url="Suis l’ouverture ici",
   bas="", js='{T:[0,1.8,1.8,3,4.3,5.7],fin:8.4,tours:[[.75,1],[1.75,3]],couv:1.6}'),
}
for k, v in V.items():
    html = f'''<!doctype html><html lang="fr"><meta charset="utf-8"><title>{v["t"]}</title>
<!-- écrit par gen_v5.py. Vidéo : node ../../outils/rendu.cjs video v5-{k}.html ../v5-{k}.mp4 ; seek(-1) = couverture -->
<link rel="stylesheet" href="../../outils/base.css"><link rel="stylesheet" href="v5.css">
<body>
<svg id="corde"><path/><circle r="13"/></svg>
<div id="d"><i><b class="face">{v["faces"][0]}</b><b class="face">{v["faces"][1]}</b><b class="face c">0</b><b class="face c">1</b><b class="face c"></b><b class="face c"></b><b class="face">{LOGO}</b></i></div>
<div id="pale"></div>
<div class="aff" id="a0"><img src="../../pieces/design-affiche-arche.png"></div>
<div class="aff" id="a1"><img src="../../pieces/design-affiche-medaillon.png"></div>
<div class="aff" id="a2"><img src="v5-v6-calques/vide-geometrique.png"></div>
<h1 class="titre" id="t0" style="color:#fff">{v["accroche"]}</h1>
<h1 class="titre" id="t1" style="color:#fff;top:1070px;font-size:118px">{v["zero"]}</h1>
<h1 class="titre" id="t2" style="color:#fff;top:1070px;font-size:118px">{v["un"]}</h1>
<h1 class="titre" id="t3" style="font-size:122px;top:284px">{L("2 portraits", "d’exemple.")}</h1>
<h1 class="titre" id="t4" style="font-size:122px;top:284px">{L("Il manque", "le tien.")}</h1>
<h1 class="titre" id="t5" style="color:#fff;top:300px">{L("Petite Truffe")}</h1>
<p class="petit" id="url" style="color:#fff;top:1202px;font-weight:600;font-size:62px;letter-spacing:-.01em">{L(v["url"])}</p>
<p class="petit" id="bas" style="color:#fff;top:1330px">{v["bas"]}</p>
<p class="mention">Maquettes · exemples illustrés</p>
<script src="v5-v6-commun.js"></script><script>const V={v["js"]};</script><script src="v5.js"></script><script src="voix.js"></script><script src="fin.js"></script></body></html>'''
    open(os.path.join(ICI, f"v5-{k}.html"), "w").write(html)
