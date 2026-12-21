#!/usr/bin/env python3
"""Petite Truffe : conversion SVG -> PNG avec les polices DU DÉPÔT, sur Windows, Mac et Linux.

Pourquoi ce module : cairosvg utilise les polices installées sur l'ordinateur. Si Fraunces ou Caveat
manque, il imprime le prénom dans une autre police SANS PRÉVENIR. Ici on utilise resvg, qui lit
directement les fichiers de police de `boutique/maquette/fonts/` et rien d'autre.

Installation : python3 -m pip install -r requirements.txt   (Windows : py -m pip install -r requirements.txt)
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
POLICES = os.path.normpath(os.path.join(HERE, "..", "..", "boutique", "maquette", "fonts"))
FICHIERS = ["Fraunces-400.ttf", "Fraunces-700.ttf", "Caveat-700.ttf", "Inter-Regular.otf", "Inter-Bold.otf"]
FAMILLES = {"Fraunces", "Caveat", "Inter"}

def chemin_police(nom):
    p = os.path.join(POLICES, nom)
    if not os.path.exists(p):
        sys.exit(f"Police introuvable : {p}. Récupérer le dossier lancement/ en entier.")
    return p

def svg2png(bytestring, output_width=None, output_height=None):
    """Même appel que cairosvg.svg2png(bytestring=...). Renvoie les octets du PNG."""
    svg = bytestring.decode("utf-8") if isinstance(bytestring, bytes) else bytestring
    inconnues = set(re.findall(r'font-family="([^"]+)"', svg)) - FAMILLES
    if inconnues:
        sys.exit(f"Police non prévue dans le design : {', '.join(sorted(inconnues))}. Rien n'a été produit.")
    try:
        import resvg_py
    except ImportError:
        return _secours_cairosvg(svg, output_width, output_height)
    return bytes(resvg_py.svg_to_bytes(svg_string=svg, width=output_width, height=output_height,
                                       skip_system_fonts=True, font_files=[chemin_police(f) for f in FICHIERS]))

def _secours_cairosvg(svg, w, h):
    """Sans resvg : cairosvg, mais seulement si les bonnes polices sont vraiment installées."""
    aide = "Installer les outils : python3 -m pip install -r requirements.txt (Windows : py -m pip install -r requirements.txt)"
    try:
        import cairosvg, subprocess
        installees = subprocess.run(["fc-list", ":", "family"], capture_output=True, text=True).stdout
    except (ImportError, OSError):
        sys.exit(aide)
    manquantes = [f for f in set(re.findall(r'font-family="([^"]+)"', svg)) if f not in installees]
    if manquantes:
        sys.exit(f"Polices non installées ({', '.join(manquantes)}) : le prénom serait imprimé dans une mauvaise police. {aide}")
    return cairosvg.svg2png(bytestring=svg.encode("utf-8"), output_width=w, output_height=h)
