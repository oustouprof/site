"""Contrôle sans écoute : équilibre des instruments, notes étrangères à l'accord, saturation, calage des bruitages."""
import sys, numpy as np, pyloudnorm as pl, os, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ProcessPoolExecutor
from morceaux import *
NOM = "C C# D Eb E F F# G Ab A Bb B".split()
def un(nom):
    m, s = TOUT[nom](); M = pl.Meter(SR); O = [f"== {nom} ({60/m.temps:.0f} à la minute)"]
    tout = m.rendre(); g = .085/np.sqrt((tout**2).mean()); L = lambda x: M.integrated_loudness(np.tile(x, (2, 1)))
    ref = L(tout*g); O.append(f"  brut max {np.abs(tout).max():.2f}")
    r = []
    ev = m.ev
    for k, x in m.pistes.items(): r.append(f"{k} {L(x*g)-ref:+.0f}")
    O.append("  instruments (dB / total) : "+", ".join(r))
    b = s.x*.55; O.append(f"  bruitages : max {np.abs(b).max():.2f} ; musique max {np.abs(tout*g).max():.2f}")
    # chocs : demi-tons simultanés (hors batterie) tenus plus de 0,12 s
    N = [e for e in ev if e[2] != 9]; ch = set()
    for i, a in enumerate(N):
        for d in N[i+1:]:
            o = min(a[0]+a[1], d[0]+d[1])-max(a[0], d[0])
            if o > .12 and abs(a[3]-d[3]) % 12 in (1, 11) and abs(a[3]-d[3]) < 26: ch.add((round(max(a[0], d[0]), 2), NOM[a[3] % 12]+str(a[3]//12-1), NOM[d[3] % 12]+str(d[3]//12-1), round(o, 2)))
    O.append(f"  demi-tons superposés : {sorted(ch)[:14]}")
    from scipy.io import wavfile; _, x = wavfile.read(os.environ["SON_TMP"]+f"/{nom}.wav"); x = x/32768
    F = np.abs(np.fft.rfft(x.mean(1)))**2; f = np.fft.rfftfreq(len(x), 1/SR); T_ = F.sum()
    O.append("  grave<150 %.0f%%, 150-500 %.0f%%, 500-2k %.0f%%, 2k-6k %.0f%%, >6k %.1f%% ; échantillons compressés %.2f%%" % (*[100*F[(f >= a)&(f < z)].sum()/T_ for a, z in ((0, 150), (150, 500), (500, 2000), (2000, 6000), (6000, 24000))], 100*(np.abs(x) > .48).mean()))
    return "\n".join(O)
with ProcessPoolExecutor(4) as ex: print(*ex.map(un, sys.argv[1:] or TOUT), sep="\n")
