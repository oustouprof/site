"""Contrôle sans écoute : équilibre des pistes, notes étrangères à l'accord, drop, limiteur, rendu sur téléphone."""
import sys, os, numpy as np, pyloudnorm as pl, warnings; warnings.filterwarnings("ignore")
from concurrent.futures import ProcessPoolExecutor
from morceaux import *
from sonoriser import ECLAT
NOM = "C C# D Eb E F F# G Ab A Bb B".split(); nn = lambda h: NOM[n(h) % 12]+str(n(h)//12-1)
def un(nom):
    J = []; orig = Prod.joue
    def espion(s, bus, son, mes, texte, v=1, k=.9, **o):
        for x in texte.split(): p, h, d = x.split(":"); J.append((bus, mes, float(p), n(s.acc[mes][int(h)] if h.isdigit() else h), float(d)))
        return orig(s, bus, son, mes, texte, v, k, **o)
    Prod.joue = espion; m, s = TOUT[nom](); Prod.joue = orig; M = pl.Meter(SR); LU = lambda x: M.integrated_loudness(np.tile(x, (2, 1)))
    mu = m.rendre(); mu = mu+ECLAT.get(nom, 0)*haut(np.tile(mu, (2, 1)), 2500, 1)[len(mu):]; g = .085/np.sqrt((mu**2).mean()); ref = LU(mu*g); O = [f"== {nom} : {60/m.temps:.0f} à la minute, {m.mes} mesures"]
    O.append("  pistes (dB / musique) : "+", ".join(f"{k} {LU(x*g)-ref:+.0f}" for k, x in m.pistes.items()))
    fx = []                                            # notes tenues à un demi-ton d'une note de l'accord, sans y appartenir
    for bus, mes, p, h, d in J:
        pcs = {n(c) % 12 for c in m.acc[mes]}
        if h % 12 not in pcs and any((h-c) % 12 in (1, 11) for c in pcs): fx.append(f"mes{mes} pas{p:g} {nn(h)} {d:g}")
    O.append("  notes hors accord à un demi-ton : "+(", ".join(fx) or "aucune"))
    _, x = wavfile.read(os.environ.get("SON_TMP", "/tmp/son")+f"/{nom}.wav"); x = x/32768
    k = int(m.temps*SR); e = [20*np.log10(np.sqrt((x[int(b*m.temps*SR):int((b+1)*m.temps*SR)]**2).mean())+1e-9) for b in range(len(m.accs)*4)]
    O.append("  niveau par temps : "+" | ".join(" ".join(f"{v:.0f}" for v in e[i:i+4]) for i in range(0, len(e), 4)))
    X = np.abs(np.fft.rfft(x.mean(1)))**2; f = np.fft.rfftfreq(len(x), 1/SR); O.append("  <120 Hz %.0f%%, 120-300 %.0f%%, 300-2k %.0f%%, 2k-6k %.0f%%, >6k %.0f%% ; mono/stéréo %.2f" % (*[100*X[(f >= a)&(f < z)].sum()/X.sum() for a, z in ((0, 120), (120, 300), (300, 2000), (2000, 6000), (6000, 24000))], (x.mean(1)**2).mean()/(x**2).mean()))
    tel = haut(x, 300, 4); O.append(f"  téléphone (>300 Hz) : {LU(tel)-LU(x):+.1f} LU")
    B = s.x*.55; D = []                                # les bruitages percent-ils ? énergie 1-8 kHz du bruitage contre la musique au même instant
    b1, m1 = bande(B.sum(1)/2, 800, 8000), bande((mu*g).sum(1)/2, 800, 8000); w = int(.05*SR); eb = np.sqrt(np.convolve(b1**2, np.ones(w)/w, "same")); em = np.sqrt(np.convolve(m1**2, np.ones(w)/w, "same")); on = eb > .3*eb.max()
    O.append(f"  bruitages contre musique (0,8-8 kHz, aux moments forts) : {20*np.log10(np.median(eb[on]/em[on])):+.1f} dB")
    return "\n".join(O)
if __name__ == "__main__":
    with ProcessPoolExecutor(4) as ex: print(*ex.map(un, sys.argv[1:] or TOUT), sep="\n")
