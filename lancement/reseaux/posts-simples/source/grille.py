#!/usr/bin/env python3
"""Aperçu de la grille Instagram (toutes les publications Instagram de kit.json, vignettes 3:4).
   À relancer quand kit.json change :
   python3 grille.py && node ../../outils/rendu.cjs images grille.html .."""
import os
ICI = os.path.dirname(os.path.abspath(__file__))
# De la plus récente (en haut à gauche) à la première publiée (en bas à droite), dans l'ordre de reseaux/kit.json
# (Instagram seulement, version « boutique fermée » au jour 7 ; v5-ouverture a le même fond bleu nuit).
import json
KIT = json.load(open(os.path.join(ICI, "../../kit.json"), encoding="utf-8"))
ORDRE = [p["couverture"] for p in KIT["publications"]
         if "Instagram" in p["reseau"] and "v5-ouverture" not in p["couverture"]][::-1]
ORDRE = [None] * (-len(ORDRE) % 3) + ORDRE
cases = "".join(f'<div><img src="../../{c}"></div>' if c else '<div class="vide"><p>prochaine publication</p></div>' for c in ORDRE)
print(*ORDRE, sep="\n")
open(os.path.join(ICI, "grille.html"), "w").write(f'''<!doctype html><html lang="fr"><meta charset="utf-8"><link rel="stylesheet" href="../../outils/base.css">
<style>.grille{{width:1080px;display:grid;grid-template-columns:repeat(3,356px);gap:6px;background:#fff}}
.grille div{{height:475px;overflow:hidden}}.grille img{{width:100%;height:100%;object-fit:cover;display:block}}
.vide{{background:#EEF0F4;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;font-size:20px;color:var(--gris)}}.vide .titre{{font-size:44px;color:var(--nuit)}}</style>
<section class="visuel grille" data-nom="grille-apercu" data-png>{cases}</section></html>''')
