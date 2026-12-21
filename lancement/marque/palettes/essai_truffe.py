#!/usr/bin/env python3
"""Essais du museau : truffe pleine + sourire, lisible en petit."""
import cairosvg, io, os
from PIL import Image
ICI=os.path.dirname(os.path.abspath(__file__))
N,R="#1B2A4A","#E8A0B4"
def nez(cx,cy,s):
    # triangle très arrondi, plus large en haut
    P=lambda x,y:f"{cx+x*s:.2f},{cy+y*s:.2f}"
    return (f"M{P(0,-22)} C{P(20,-22)} {P(34,-17)} {P(34,-4)} C{P(34,8)} {P(14,22)} {P(0,22)} "
            f"C{P(-14,22)} {P(-34,8)} {P(-34,-4)} C{P(-34,-17)} {P(-20,-22)} {P(0,-22)} Z")
def museau(c,trou,v):
    o=f'<path d="{nez(50,34,1)}" fill="{c}"/>'
    if v==1: # reflet
        o+=f'<ellipse cx="39" cy="24" rx="9" ry="4" fill="{trou}" transform="rotate(-14 39 24)"/>'
    if v==2: # narines en virgule sur les côtés
        for m in (1,-1):
            f=lambda x:50+m*x
            o+=f'<path d="M{f(9)},37 C{f(9)},30 {f(20)},29 {f(27)},35 C{f(21)},36 {f(17)},43 {f(12)},42 C{f(10)},41.5 {f(9)},39 {f(9)},37 Z" fill="{trou}"/>'
    if v==3: # visage simple : truffe et oreilles rappelées par le sourire seul
        pass
    o+=(f'<path d="M50,54 V64 M50,64 C50,76 34,80 25,70 M50,64 C50,76 66,80 75,70" fill="none" '
        f'stroke="{c}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>')
    return o
W=Image.new("RGB",(1500,560),"white")
def png(c,t,bg,v,px):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" fill="{bg}"/><g transform="translate(50 50) scale(.92) translate(-50 -46)">{museau(c,t,v)}</g></svg>'
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(),output_width=px))).convert("RGB")
for i,v in enumerate((1,2,3)):
    x=20+i*495
    W.paste(png(R,N,N,v,230),(x,20)); W.paste(png(N,"#FFFFFF","#FFFFFF",v,230),(x+240,20))
    for j,(px) in enumerate((64,32,16)):
        W.paste(png(R,N,N,v,px),(x+j*80,280)); W.paste(png(N,"#FFFFFF","#FFFFFF",v,px),(x+240+j*80,280))
    W.paste(png(R,N,N,v,32).resize((160,160),0),(x,380))
W.save(os.path.join(ICI,"museau-essais.png"))
