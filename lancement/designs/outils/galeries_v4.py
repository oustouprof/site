#!/usr/bin/env python3
"""Assemble les galeries v4 : photos en situation (générateur officiel Printful, dossier --final)
recadrées sur le produit, + schémas sans bandeau (visuels_v4.py). Écrit ../maquettes-printful/v4/galerie/
et galerie.json (fichier -> source)."""
import argparse, os
from PIL import Image, ImageChops
ICI = os.path.dirname(os.path.abspath(__file__)); V4 = os.path.abspath(os.path.join(ICI, "../maquettes-printful/v4"))
OUT = os.path.join(V4, "galerie"); S = 1400
ap = argparse.ArgumentParser(); ap.add_argument("--final", required=True); F = ap.parse_args().final
os.makedirs(OUT, exist_ok=True)
def ph(d, s): return Image.open(f"{F}/{d}/{s}.jpg").convert("RGB")
def coupe(im, x=0, y=0, t=1.0):
    w = im.width; return im.crop((int(x*w), int(y*w), int((x+t)*w), int((y+t)*w))).resize((S, S), Image.LANCZOS)
def moitie(im, cx, cy=.5, h=1.0):
    """Bande verticale 1:2 centrée sur (cx, cy), hauteur h (fractions)."""
    w = im.width; H = h*w; L = H*.4957
    x0 = min(max(cx*w-L/2, 0), w-L); y0 = min(max(cy*w-H/2, 0), w-H)
    return im.crop((int(x0), int(y0), int(x0+L), int(y0+H))).resize((694, S), Image.LANCZOS)
def duo(a, b):
    im = Image.new("RGB", (S, S), "white"); im.paste(a, (0, 0)); im.paste(b, (706, 0)); return im
def ok(im, nom):
    im.save(f"{OUT}/{nom}.jpg", "JPEG", quality=91, optimize=True, progressive=True, subsampling=0); print(nom)
ROSE = (255, 255, 255)   # fond blanc : le rose teintait les mugs
def sur_rose(im):
    return ImageChops.multiply(im.resize((S,S),Image.LANCZOS), Image.new("RGB",(S,S),ROSE))
def diagonale(a, b):
    """Deux mugs sur fond blanc réunis en diagonale, sur fond blanc."""
    im = Image.new("RGB",(S,S),ROSE)
    for k,(x,y) in ((a,(-60,-10)),(b,(500,560))):
        w=k.width; p=k.crop((0,int(.13*w),w,int(.93*w))).resize((950,760),Image.LANCZOS)
        t=Image.new("RGB",(S,S),"white"); t.paste(p,(x,y)); im=ImageChops.multiply(im,t)
    return im
# cadrages par scène (x, y, taille)
C = {16094:(.13,0,.76), 16198:(.12,.08,.72), 16176:(.33,.02,.62), 16231:(.15,.05,.75), 16220:(.05,.06,.52), 16187:(.24,.04,.52), 16329:(.18,.12,.62)}
C.update({16098:(.07,0,.86), 16200:(.10,.05,.78), 16178:(.22,0,.74), 16233:(.12,.03,.78), 16331:(.12,.07,.76), 16222:(.05,.05,.56), 16211:(.36,.12,.58)})
C.update({25571:(.13,0,.76), 25511:(.12,.08,.72), 25487:(.33,.02,.62), 25523:(.30,.12,.62)})
def sc(d, s): return coupe(ph(d, s), *C.get(s, (0, 0, 1)))
if __name__ == "__main__":
    ok(sc("affiche-1",16094),"affiche-situation"); ok(sc("affiche-1",16198),"affiche-1"); ok(sc("affiche-2",16176),"affiche-2"); ok(sc("affiche-3",16231),"affiche-3")
    ok(sc("affiche40-1",16331),"affiche40-1"); ok(sc("affiche40-2",16098),"affiche40-2"); ok(sc("affiche40-3",16178),"affiche40-3"); ok(sc("affiche40-1",16200),"affiche40-situation")
    ok(sc("souvenir-1-40",16222),"souvenir-1-40"); ok(sc("souvenir-2-21",16187),"souvenir-2-21"); ok(sc("souvenir-1-21",16220),"souvenir-1-21"); ok(sc("souvenir-2-40",16211),"souvenir-2-40")
    ok(sc("toile-1",25571),"toile-situation"); ok(sc("toile-1",25511),"toile-1"); ok(sc("toile-2",25487),"toile-2"); ok(sc("toile-3",25523),"toile-3")
    ok(coupe(ph("mug-maman-1",10484),.12,.08,.80),"mug-maman-situation"); ok(coupe(ph("mug-maman-1",10435),.05,.1,.8),"mug-maman-1"); ok(sur_rose(coupe(ph("face-maman-2",10423),.08,.08,.84)),"mug-maman-2"); ok(coupe(ph("mug-maman-3",10437),.08,.12,.86),"mug-maman-3")
    ok(duo(moitie(ph("mug-maman-1",10484),.5,.55,.88),moitie(ph("mug-papa-1",10479),.45,.45,.88)),"duo-situation")
    for m in (1,2,3):
        a,b = (ph(f"mug-maman-{m}",10422),ph(f"mug-papa-{m}",10421)) if m!=2 else (ph("face-maman-2",10423),ph("face-papa-2",10423))
        ok(diagonale(a,b),f"duo-{m}")
    ok(coupe(ph("rose-1",3211),.12,.18,.74),"rose-1"); ok(coupe(ph("rose-2",3211),.12,.18,.74),"rose-2"); ok(coupe(ph("rose-3",3211),.12,.18,.74),"rose-3")
    ok(coupe(ph("noir-1",16786),.08,.12,.8),"noir-1"); ok(coupe(ph("noir-2",16786),.08,.12,.8),"noir-2"); ok(coupe(ph("noir-3",16784),.2,.25,.66),"noir-3")
    ok(diagonale(ph("noir-1",16782),ph("rose-1",3208)),"noir-ou-blanc")
    mg = {1:moitie(ph("mug-maman-1",10435),.45,.5,1), 2:moitie(sur_rose(ph("face-maman-2",10423)),.5,.5,1), 3:moitie(ph("mug-maman-3",10435),.45,.5,1)}
    for m,(s,cx,cy,h) in {1:(16094,.5,.45,.9),2:(16176,.63,.33,.62),3:(16198,.4,.42,.74)}.items(): ok(duo(moitie(ph(f"affiche-{m}",s),cx,cy,h),mg[m]),f"coffret-affiche-{m}")
    for m,(s,cx,cy,h) in {1:(25571,.5,.45,.9),2:(25487,.63,.33,.62),3:(25511,.4,.42,.74)}.items(): ok(duo(moitie(ph(f"toile-{m}",s),cx,cy,h),mg[m]),f"coffret-toile-{m}")
    ok(coupe(ph("housse-1",12842),.12,.15,.8),"housse-1"); ok(coupe(ph("housse-2",12836),.12,.12,.8),"housse-2"); ok(coupe(ph("housse-3",12833),.08,.1,.8),"housse-3")
    for m in (1,2,3): ok(coupe(ph(f"plaid-{m}",27023),.05,.04,.9),f"plaid-{m}")
    ok(ph("plaid-1",27064).resize((S,S)),"plaid-detail"); ok(coupe(ph("plaid-2",27249),.1,.2,.8),"plaid-lit")
    for m in (1,2,3): ok(coupe(ph(f"tote-{m}",30153),.23,.38,.54),f"tote-{m}")
    ok(coupe(ph("tote-1",30153),.36,.47,.28),"tote-detail"); ok(ph("tote-1",30153).resize((S,S)),"tote-entier")
    for m in ("pattes","rayures","etoiles"): ok(coupe(ph(f"bandana-{m}",4353),.06,.06,.88),f"bandana-{m}")
    ok(ph("bandana-pattes",4357).resize((S,S)),"bandana-detail")
