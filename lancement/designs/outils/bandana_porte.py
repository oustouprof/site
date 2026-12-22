#!/usr/bin/env python3
"""Bandana porté par le chien d'exemple : notre motif exact, drapé sur la photo ../photos-exemple/biscuit.jpg.
Usage : python3 bandana_porte.py pattes|rayures|etoiles sortie.jpg"""
import os, sys
import numpy as np
from PIL import Image, ImageFilter
import bandana_designs as b
ICI = os.path.dirname(os.path.abspath(__file__)); N = 1932
def flou(a, r): return np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32)/255
def bilin(t, x, y):
    h, w = t.shape[:2]; x = np.clip(x,0,w-1.01); y = np.clip(y,0,h-1.01); i, j = y.astype(int), x.astype(int); fy, fx = (y-i)[...,None], (x-j)[...,None]
    return t[i,j]*(1-fy)*(1-fx)+t[i,j+1]*(1-fy)*fx+t[i+1,j]*fy*(1-fx)+t[i+1,j+1]*fy*fx
def main(modele, sortie):
    fond = np.asarray(Image.open(ICI+"/../photos-exemple/biscuit.jpg").convert("RGB").resize((N,N), Image.LANCZOS)).astype(np.float32)/255
    tex, _ = b.triangle(modele, 1800); T = np.asarray(tex.convert("RGB")).astype(np.float32)/255; th, tw = T.shape[:2]
    Y, X = np.mgrid[0:N,0:N].astype(np.float32)
    g, d, cx = 548., 1424., 985.
    s = np.where(X<cx, (X-cx)/(cx-g), (X-cx)/(d-cx)); a = np.clip(np.abs(s),0,1.2)
    haut = 1192+138*(1-a**1.9)                       # le tissu suit le cou, sous le menton
    prof = 520*np.clip(1-a**1.10,0,1)                # hauteur du triangle à cette abscisse
    v = (Y-haut)
    ond = 7*np.sin(s*5.5+v/120)*np.clip(v/250,0,1)   # léger mouvement du bord
    dedans = ((v>=0)&(v<=prof+ond+46*np.clip(1-a,0,1)**.5)&(a<=1)).astype(np.float32); 
    chien = flou((np.abs(fond-fond[20,20]).sum(2)>.16).astype(np.float32),7)>.35   # le tissu s'arrête au bord du cou
    chien = np.maximum.accumulate(chien,1)&np.maximum.accumulate(chien[:,::-1],1)[:,::-1]   # plein entre les deux bords
    dedans = dedans*chien; masque = flou(dedans,1.6)
    bord = 1-flou(chien.astype(np.float32),16)                                     # il tourne vers l'arrière du cou
    # texture : u suit l'arrondi du poitrail
    u = .5+.5*np.sign(s)*np.arcsin(np.clip(a,0,1)*.93)/np.arcsin(.93)*.92
    couleur = bilin(T, u*tw, np.clip(v/566,0,1)*th*.985)
    # ombres : rouleau du haut, plis qui partent des côtés, arrondi
    rouleau = np.exp(-((v-20)/17)**2)*.20-np.exp(-((v-62)/15)**2)*.42*np.clip(1.15-a*.3,0,1)
    plis = 0
    for k,(p,l,f) in enumerate([(.28,.055,.17),(.50,.07,.14),(.74,.06,.12)]):
        c = p*300*(a**.8)*0+ (1-a)*430*p+30; plis = plis-np.exp(-((v-c)/(l*420))**2)*f*np.clip(a*1.5-.12,0,1)+np.exp(-((v-c-34)/(l*420))**2)*f*.65*np.clip(a*1.5-.12,0,1)
    arrondi = -.20*a**3.0-.95*bord
    lum = np.clip(1.02+rouleau+plis+arrondi+.05*np.sin(s*2.1+.6),.35,1.4)
    grain = (np.random.default_rng(3).normal(0,.012,(N,N))).astype(np.float32)
    tissu = np.clip(couleur*(lum+grain)[...,None]+.035*np.clip(lum-1,0,1)[...,None],0,1)
    tissu = tissu*.94+np.array([.022,.019,.021])
    om = flou(np.roll(np.roll(dedans,16,0),5,1),17)*.52*(1-masque); om = om*flou(chien.astype(np.float32),3)
    r = fond*(1-om[...,None]); r = r*(1-masque[...,None])+tissu*masque[...,None]
    im = Image.fromarray((np.clip(r,0,1)*255).astype(np.uint8)).crop((160,270,1822,1932)).resize((1400,1400), Image.LANCZOS)
    im.save(sortie, quality=92, subsampling=0)
if __name__ == "__main__": main(*sys.argv[1:3])
