"""Mug « Bonne et heureuse année 2027 », décor sapin (demande sur mesure).
python3 mug_bonne_annee.py [--annee 2027] : fichier d'impression 2700 x 1050 px transparent + aperçu sur la photo du mug vierge."""
import argparse, math, numpy as np
from pathlib import Path
from PIL import Image
from petite_truffe_designs import (MW, MH, MUG_NOTE, svg_doc, text_el, render_png, save_print_png, paw, heart, star, NUIT, ROSE, ROSE_S)
ICI = Path(__file__).resolve().parents[1]; SORTIE = ICI/"mug-bonne-annee"; PHOTO = ICI.parent/"reseaux/videos/source/n-photos/mug-maman-1-vide.jpg"
V1, V2, OR = "#2F6B4F", "#25583F", "#E2B13C"

def sapin(cx, y, h):
    """Sapin à trois étages : y = pointe, h = hauteur sans le tronc."""
    o, k = [], h/440
    X = lambda v: cx+v*k; Y = lambda v: y+v*k
    o.append(f'<rect x="{X(-26):.0f}" y="{Y(425):.0f}" width="{52*k:.0f}" height="{66*k:.0f}" rx="8" fill="#7A5A48"/>')
    for (a, b, w), c in zip([(250, 440, 215), (120, 305, 165), (0, 170, 115)], (V2, V1, V2)):
        o.append(f'<path fill="{c}" d="M{X(0):.1f},{Y(a):.1f} C{X(w*.25):.1f},{Y(a+(b-a)*.45):.1f} {X(w*.6):.1f},{Y(a+(b-a)*.8):.1f} {X(w):.1f},{Y(b-8):.1f} '
                 f'Q{X(w*.5):.1f},{Y(b+26):.1f} {X(0):.1f},{Y(b+12):.1f} Q{X(-w*.5):.1f},{Y(b+26):.1f} {X(-w):.1f},{Y(b-8):.1f} C{X(-w*.6):.1f},{Y(a+(b-a)*.8):.1f} {X(-w*.25):.1f},{Y(a+(b-a)*.45):.1f} {X(0):.1f},{Y(a):.1f}Z"/>')
    for x0, y0, x1, y1, s in [(-60, 118, 52, 104, 30), (-104, 250, 96, 228, 40), (-148, 386, 138, 362, 48)]:
        o.append(f'<path d="M{X(x0):.0f},{Y(y0):.0f} Q{X((x0+x1)/2):.0f},{Y((y0+y1)/2+s):.0f} {X(x1):.0f},{Y(y1):.0f}" fill="none" stroke="{OR}" stroke-width="{9*k:.1f}" stroke-linecap="round" stroke-dasharray="1 {21*k:.0f}"/>')
    for x, yy, r, c in [(-14, 82, 14, ROSE), (-52, 205, 18, ROSE_S), (46, 200, 16, ROSE), (-108, 345, 19, ROSE), (8, 338, 20, ROSE_S), (76, 262, 14, "#fff"), (-18, 232, 0, ""), (62, 402, 18, ROSE), (-60, 412, 17, "#fff")]:
        if r: o.append(f'<circle cx="{X(x):.0f}" cy="{Y(yy):.0f}" r="{r*k:.1f}" fill="{c}"/><circle cx="{X(x-r*.3):.0f}" cy="{Y(yy-r*.35):.0f}" r="{r*k*.25:.1f}" fill="#fff" opacity=".7"/>')
    o.append(star(X(0), Y(-8), 88*k, OR)); return o

def face(cx, annee):
    o = sapin(cx, 105, 400)
    for x, y, s, r in [(-330, 200, 62, -18), (330, 190, 62, 18), (-395, 420, 50, -26), (395, 410, 50, 26)]: o.append(paw(cx+x, y, s, ROSE, r))
    for x, y, s in [(-235, 300, 34), (240, 300, 34), (-280, 90, 28), (275, 85, 28), (-300, 520, 28), (300, 515, 28)]: o.append(star(cx+x, y, s, OR))
    o.append(text_el(["Bonne et heureuse"], cx, 735, "Caveat", "bold", 150, ROSE_S)); o.append(text_el([f"année {annee}"], cx, 910, "Fraunces", "bold", 162, NUIT)); return o

def apercu(design, chemin):
    """Pose le design sur la photo du mug vierge ; courbure relevée sur la maquette Printful du mug « Maman de »."""
    v = np.asarray(Image.open(PHOTO).convert("RGB")).astype(float)/255; H, W = v.shape[:2]; S = 3
    yy, xx = np.mgrid[0:H*S, 0:W*S].astype(float)/S; q = np.clip((xx-830)/290, -.995, .995); th = np.arcsin(q)
    dx = 588+th/.00212; dy = (yy-384.6-35*np.cos(th))/.643; ok = (np.abs(xx-830) < 288) & (dx > 0) & (dx < MW-1) & (dy > 0) & (dy < MH-1)
    d = np.asarray(design).astype(float)/255; d[..., :3] *= d[..., 3:]
    x0, y0 = np.clip(dx, 0, MW-2).astype(int), np.clip(dy, 0, MH-2).astype(int); fx, fy = (np.clip(dx, 0, MW-2)-x0)[..., None], (np.clip(dy, 0, MH-2)-y0)[..., None]
    p = (d[y0, x0]*(1-fx)+d[y0, x0+1]*fx)*(1-fy)+(d[y0+1, x0]*(1-fx)+d[y0+1, x0+1]*fx)*fy; p *= ok[..., None]
    p = p.reshape(H, S, W, S, 4).mean((1, 3)); o = np.clip(v/.93, 0, 1.03)
    Image.fromarray((np.clip(v*(1-p[..., 3:])+p[..., :3]*o, 0, 1)*255).round().astype("uint8")).save(chemin, quality=93)

if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("--annee", default="2027"); a = a.parse_args()
    svg = svg_doc(MW, MH, "", "\n".join(face(675, a.annee)+face(2025, a.annee)), MUG_NOTE); SORTIE.mkdir(exist_ok=True)
    (SORTIE/"bonne-annee-sapin.svg").write_text(svg); im = render_png(svg, MW, MH); save_print_png(im, SORTIE/"impression-2700x1050px.png", True); apercu(im, SORTIE/"apercu-mug.jpg")
