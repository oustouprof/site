#!/usr/bin/env python3
"""Essais n°2 : éviter l'effet « verre à pied » en petit."""
import cairosvg, io, os
from PIL import Image
ICI=os.path.dirname(os.path.abspath(__file__))
N,R,B="#1B2A4A","#E8A0B4","#FFFFFF"
def st(c,w): return f'fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'
def nez(cx,cy,s,c): return f'<path transform="translate({cx} {cy}) scale({s})" d="M0,-22 C20,-22 34,-17 34,-4 C34,8 14,22 0,22 C-14,22 -34,8 -34,-4 C-34,-17 -20,-22 0,-22 Z" fill="{c}"/>'
def v1(bg): # tige courte, sourire large, truffe bleue + sourire
    c=B if bg==N else N
    return nez(50,34,.92,R if bg==N else N)+f'<path d="M50,54 V60 C48,74 24,78 12,62 M50,60 C52,74 76,78 88,62" {st(c,7)}/>'
def v2(bg): # museau : disque rose, truffe bleue
    return f'<circle cx="50" cy="50" r="46" fill="{R}"/>'+nez(50,38,.62,N)+f'<ellipse cx="42" cy="31" rx="6" ry="2.8" fill="{B}" transform="rotate(-14 42 31)"/>'+f'<path d="M50,51 V59 C48,71 32,73 25,62 M50,59 C52,71 68,73 75,62" {st(N,6)}/>'
def v3(bg): # tête de chien, oreilles tombantes
    o=B if bg==N else N
    return (f'<path d="M24,16 C8,12 0,30 3,52 C5,64 17,66 21,56 L27,24 Z" fill="{o}"/><path d="M76,16 C92,12 100,30 97,52 C95,64 83,66 79,56 L73,24 Z" fill="{o}"/>'
     f'<path d="M50,8 C76,8 84,26 84,50 C84,76 68,92 50,92 C32,92 16,76 16,50 C16,26 24,8 50,8 Z" fill="{R}"/>'
     +nez(50,52,.48,N)+f'<path d="M50,62 V67 C48,77 36,78 31,70 M50,67 C52,77 64,78 69,70" {st(N,5)}/><circle cx="35" cy="37" r="4.6" fill="{N}"/><circle cx="65" cy="37" r="4.6" fill="{N}"/>')
def png(f,bg,px):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-6 -6 112 112"><rect x="-6" y="-6" width="112" height="112" fill="{bg}"/>{f(bg)}</svg>'
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(),output_width=px))).convert("RGB")
W=Image.new("RGB",(1500,520),"white")
for i,f in enumerate((v1,v2,v3)):
    x=20+i*495
    W.paste(png(f,B,220),(x,10)); W.paste(png(f,N,220),(x+235,10))
    for j,p in enumerate((40,30,22,16)):
        W.paste(png(f,B,p),(x+j*50,250)); W.paste(png(f,N,p),(x+235+j*50,250))
    W.paste(png(f,B,22).resize((176,176),0),(x,310)); W.paste(png(f,N,22).resize((176,176),0),(x+235,310))
W.save(os.path.join(ICI,"museau-essais-2.png"))
