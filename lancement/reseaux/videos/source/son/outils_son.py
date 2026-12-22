"""Musique et bruitages originaux des vidéos Petite Truffe.
Musique : notes écrites dans morceaux.py, jouées par fluidsynth avec FluidR3 GM (licence MIT).
Bruitages : calculés ici. Aucun extrait de musique existante.
Besoin : apt install fluidsynth fluid-soundfont-gm ; pip install mido numpy scipy pyloudnorm"""
import re, subprocess, tempfile, os, numpy as np, mido
from scipy.signal import butter, sosfilt, sosfiltfilt
from scipy.io import wavfile
SR = 48000; SF = "/usr/share/sounds/sf2/FluidR3_GM.sf2"
DEMI = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)
def n(x):
    if isinstance(x, int): return x
    m = re.fullmatch(r"([A-G])([#b]?)(\d)", x)
    return 12*(int(m[3])+1)+DEMI[m[1]]+{"#": 1, "b": -1, "": 0}[m[2]]

class Morceau:
    """Une boucle de `duree` secondes et `temps` temps. swing : retard des contretemps (0 = droit, .16 = souple)."""
    def __init__(s, duree, temps, swing=0, graine=1):
        s.d, s.b, s.sw, s.ev, s.pi = duree, temps, swing, [], {}
        s.r = np.random.default_rng(graine); s.temps = duree/temps
    def sec(s, b):
        e, f = divmod(b, 1)
        if s.sw and abs(f-.5) < .01: f += s.sw
        return (e+f)*s.temps
    def piste(s, nom, prog, vol=100, pan=64, rev=40):
        s.pi[nom] = (9 if nom.startswith("bat") else len([k for k in s.pi if not k.startswith("bat")]), prog, vol, pan, rev)
        ch = s.pi[nom][0]
        if ch >= 9 and not nom.startswith("bat"): raise ValueError("trop de pistes")
    def note(s, nom, b, dur, h, v=90, t=None):
        """b en temps, ou t en secondes pour coller à l'image."""
        for i, x in enumerate(h if isinstance(h, (list, tuple)) else [h]):
            a = (s.sec(b)+s.r.normal(0, .003)) if t is None else t
            s.ev.append((max(0, a), dur*s.temps, s.pi[nom][0], n(x), int(np.clip(v+s.r.normal(0, 4 if t is None else 0), 1, 127))))
    def melodie(s, nom, texte, v=90, k=.92):
        """texte : 'temps:note:durée' séparés par des espaces."""
        for m in texte.split():
            b, h, d = m.split(":"); s.note(nom, float(b), float(d)*k, h, v)
    ROLES = dict(xylo=-2, sifflet=-3, vibra=-1, clarinette=-2, piano=0, flute=-3, marimba=0, pizz=-6, uke=-5, uke2=-14, rhodes=-4, guitare=-5,
                 basse=-7, basson=-10, cordes=-14, glock=-6, clochette=-5, bat=-9)
    def rendre(s, **reglages):
        """Joue chaque instrument à part, le règle à son niveau (dB, écoute pondérée), puis additionne."""
        import pyloudnorm as pl
        M = pl.Meter(SR); tot = 0; ev, pi = s.ev, s.pi; R = {**s.ROLES, **getattr(s, "regl", {}), **reglages}; s.pistes = {}
        for k, v in pi.items():
            s.pi = {k: v}; s.ev = [e for e in ev if e[2] == v[0]]
            if not s.ev: continue
            x = s._jouer(); f = {"basse": 60, "basson": 60, "bat": 60}.get(k, 140)
            x = sosfilt(butter(2, f, "high", fs=SR, output="sos"), np.tile(x, (2, 1)), axis=0)[len(x):]
            L = M.integrated_loudness(np.tile(x, (2, 1))); s.pistes[k] = x*10**((R[k]-20-L)/20); tot = tot+s.pistes[k]
        s.ev, s.pi = ev, pi; return tot
    def _jouer(s):
        """Joue 3 fois la boucle et garde la 2e : la résonance de la fin déborde sur le début, sans coupure."""
        TPB = 960; tempo = mido.bpm2tempo(60/s.temps); L = []
        for nom, (c, p, v, pan, rev) in s.pi.items():
            for cc, x in ((7, v), (10, pan), (91, rev), (93, 0)): L.append((0, 0, mido.Message("control_change", channel=c, control=cc, value=x)))
            L.append((0, 1, mido.Message("program_change", channel=c, program=p)))
        for k in range(3):
            for a, d, c, h, v in s.ev:
                a = a % s.d
                t0 = a+k*s.d+.05
                L.append((t0, 3, mido.Message("note_on", channel=c, note=h, velocity=v)))
                L.append((t0+max(.04, d), 2, mido.Message("note_off", channel=c, note=h, velocity=0)))
        L.sort(key=lambda x: (x[0], x[1])); m = mido.MidiFile(ticks_per_beat=TPB); tr = mido.MidiTrack(); m.tracks.append(tr)
        tr.append(mido.MetaMessage("set_tempo", tempo=tempo)); der = 0
        for t, _, msg in L:
            k = round(mido.second2tick(t, TPB, tempo)); tr.append(msg.copy(time=k-der)); der = k
        with tempfile.TemporaryDirectory() as D:
            m.save(D+"/a.mid")
            subprocess.run(["fluidsynth", "-niq", "-g", ".6", "-r", str(SR), "-o", "synth.reverb.room-size=.45", "-o", "synth.reverb.level=.55", "-F", D+"/a.wav", SF, D+"/a.mid"], check=True, capture_output=True)
            _, x = wavfile.read(D+"/a.wav")
        x = x.astype(float)/32768; i = round((s.d+.05)*SR); N = round(s.d*SR)
        x = np.pad(x, ((0, max(0, i+N-len(x))), (0, 0)))
        return x[i:i+N]

# ---------- bruitages (mono, départ à 0) ----------
G = np.random.default_rng(7)
def T(d): return np.arange(int(d*SR))/SR
def env(d, a, r): t = T(d); return np.minimum(1, t/a)*np.exp(-t/r)
def bande(x, lo, hi): return sosfilt(butter(2, [lo, hi], "band", fs=SR, output="sos"), x)
def bosse(d, pic=.5): t = T(d)/d; return np.where(t < pic, np.sin(np.pi/2*t/pic)**2, np.cos(np.pi/2*(t-pic)/(1-pic))**2)
def touche(k=0):
    """Touche de clavier douce."""
    d = .07; f = 1500*(1+.12*np.sin(k*2.4)); x = bande(G.normal(size=int(d*SR)), 1200, 6000)*env(d, .0006, .006)
    return .55*x+.35*np.sin(2*np.pi*f*T(d))*env(d, .0008, .009)+.45*np.sin(2*np.pi*260*T(d))*env(d, .001, .014)
def pop(f=520, d=.13):
    """Petite bulle : la hauteur monte vite."""
    t = T(d); ph = 2*np.pi*np.cumsum(f*(1+1.1*(1-np.exp(-t/.03))))/SR
    return .8*np.sin(ph)*env(d, .002, .032)
def souffle(d=.5, f0=500, f1=2600, pic=.55):
    """Passage d'air : bruit dont la couleur glisse de f0 à f1."""
    N = int(d*SR); x = G.normal(size=N); y = np.zeros(N); w = 2048; h = np.hanning(w); X = np.pad(x, (w, w)); Y = np.zeros(len(X)); fr = np.fft.rfftfreq(w, 1/SR)
    for i in range(0, len(X)-w, w//4):
        c = f0*(f1/f0)**np.clip((i-w/2)/N, 0, 1); Y[i:i+w] += h*np.fft.irfft(np.fft.rfft(X[i:i+w]*h)*np.exp(-(np.log2(np.maximum(fr, 20)/c)/.75)**2))
    y = Y[w:w+N]; return .8*y/np.abs(y).max()*bosse(d, pic)
def papier(d=.34):
    """Feuille qui glisse et se pose."""
    x = bande(G.normal(size=int(d*SR)), 1400, 7500); g = np.interp(T(d), np.linspace(0, d, 26), G.uniform(.25, 1, 26))
    x = x*g*bosse(d, .4); y = .36*x/np.abs(x).max(); k = int(.05*SR); c = env(.05, .001, .012)*np.sin(2*np.pi*170*T(.05)); y[-k:] += .4*c[:k]; return y
def crayon(d=.4, coups=5):
    x = bande(G.normal(size=int(d*SR)), 2200, 7000); t = T(d); m = .35+.65*np.abs(np.sin(np.pi*coups*t/d))
    x = x*m*np.minimum(1, t/.02)*np.minimum(1, (d-t)/.04); return .27*x/np.abs(x).max()
def caisse():
    """Tiroir-caisse : deux clochettes métalliques et un petit choc."""
    d = .9; t = T(d); y = np.zeros(len(t))
    for a, g in ((0, .7), (.13, 1)):
        u = np.maximum(0, t-a); y += g*(t >= a)*sum(w*np.sin(2*np.pi*f*u)*np.exp(-u/r) for f, w, r in ((2093, 1, .20), (3140, .6, .15), (4699, .4, .09), (6271, .25, .05)))
    y += .8*(t >= .1)*bande(G.normal(size=len(t)), 1500, 6000)*np.exp(-np.maximum(0, t-.1)/.02); return .6*y/np.abs(y).max()*np.minimum(1, (d-t)/.05)
def declic():
    """Appareil photo."""
    d = .16; y = np.zeros(int(d*SR))
    for a, g in ((0, 1), (.062, .8)):
        c = bande(G.normal(size=int(.05*SR)), 900, 7000)*env(.05, .0006, .008)+.4*np.sin(2*np.pi*420*T(.05))*env(.05, .001, .01); i = int(a*SR); y[i:i+len(c)] += g*c
    return .6*y/np.abs(y).max()
def claque(d=.12):
    """Claquement de doigts."""
    x = bande(G.normal(size=int(d*SR)), 1500, 4200)*env(d, .0008, .013)+.5*np.sin(2*np.pi*2100*T(d))*env(d, .0008, .010); return .7*x/np.abs(x).max()
def tique(f=2400): return .5*np.sin(2*np.pi*f*T(.03))*env(.03, .0006, .004)
def sifflet(d=.42, f0=700, f1=1900):
    """Flûte à coulisse."""
    t = T(d); f = f0*(f1/f0)**((t/d)**1.4)*(1+.006*np.sin(2*np.pi*7*t)); ph = 2*np.pi*np.cumsum(f)/SR
    return .5*(np.sin(ph)+.12*np.sin(2*ph)+.03*G.normal(size=len(t)))*np.minimum(1, t/.04)*np.minimum(1, (d-t)/.03)
def atchoum():
    d = .42; t = T(d); x = bande(G.normal(size=len(t)), 1300, 5200)*np.minimum(1, t/.006)*np.exp(-t/.075)
    v = np.sin(2*np.pi*np.cumsum(np.interp(t, [0, .1, d], [430, 300, 170]))/SR); v = np.tanh(2.2*v)*np.minimum(1, t/.012)*np.exp(-t/.085)
    return .6*x/np.abs(x).max()+.36*v
def renifle(d=.13):
    x = bande(G.normal(size=int(d*SR)), 900, 3600)*bosse(d, .65); return .5*x/np.abs(x).max()
def bogue(d=.22):
    y = np.zeros(int(d*SR)); p = int(.022*SR)
    for i in range(0, len(y)-p, p): y[i:i+p] = np.sign(np.sin(2*np.pi*G.choice([330, 495, 660, 990, 1320])*T(1)[:p]))*(G.random() > .25)*np.hanning(p)**.2
    return .22*sosfilt(butter(2, 5000, fs=SR, output="sos"), y)
def ronron(d):
    """Ronronnement en boucle : 2 respirations, bruit doux haché 25 fois par seconde."""
    N = int(d*SR); t = np.arange(N)/SR; F = np.fft.rfftfreq(N, 1/SR); s = np.zeros(len(F), complex); k = (F > 90)&(F < 900); s[k] = np.exp(2j*np.pi*G.random(k.sum()))/np.sqrt(F[k]/90)
    x = np.fft.irfft(s, N); c = round(25*d); x = x/np.abs(x).max()*(.25+.75*np.maximum(0, np.sin(2*np.pi*c*t/d))**2); return x*(.55+.45*np.sin(2*np.pi*4*t/d))
def craquement(d):
    """Vieux disque, très discret."""
    y = np.zeros(int(d*SR))
    for a in G.uniform(0, d-.01, int(9*d)): c = G.normal(size=60)*np.exp(-np.arange(60)/9)*G.uniform(.1, .6); i = int(a*SR); y[i:i+60] += c
    return y

class Bruits:
    def __init__(s, d): s.N = round(d*SR); s.x = np.zeros((s.N, 2))
    def pose(s, t, y, g=1, pan=0):
        """pan de -1 à 1. Ce qui dépasse la fin revient au début (boucle)."""
        i = (round(t*SR)+np.arange(len(y))) % s.N; a = (pan+1)*np.pi/4
        np.add.at(s.x[:, 0], i, y*g*np.cos(a)*1.414); np.add.at(s.x[:, 1], i, y*g*np.sin(a)*1.414)

def parole(fichier, t, n):
    """Piste de voix : grave inutile coupé, volume égalisé, posée à l'instant t. Rend aussi le creux de musique (0 à 1)."""
    import subprocess
    y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(fichier), "-af", "highpass=f=95,equalizer=f=3200:t=q:w=1:g=2,acompressor=threshold=-26dB:ratio=3:attack=8:release=120", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).astype(float)
    i = round(t*SR); k = min(len(y), n-i); y = y[:k]*np.minimum(1, (k-np.arange(k))/(.03*SR)); v = np.zeros(n); v[i:i+k] = y
    a = np.abs(y) > .02*np.abs(y).max(); v *= .122/np.sqrt((y[a]**2).mean()); b, f = np.flatnonzero(a)[[0, -1]]; x = np.arange(n)/SR
    return np.stack([v, v], 1), np.clip((x-(i+b)/SR+.15)/.2, 0, 1)*np.clip(((i+f)/SR+.35-x)/.35, 0, 1)
def mixer(musique, bruits, creux=.35, voix=0):
    """La musique baisse un peu sous les bruitages, puis niveau -14 LUFS et crêtes à -4 dB (l'encodage AAC en rajoute un peu)."""
    import pyloudnorm as pl
    e = np.abs(bruits).max(1); sos = butter(1, 6, fs=SR, output="sos"); E3 = np.tile(e, 3); L = len(e); e = np.clip(sosfiltfilt(sos, E3)[L:2*L], 0, None)
    x = musique*(1-creux*np.clip(e/.12, 0, 1))[:, None]+bruits+voix
    hp = butter(2, 55, "high", fs=SR, output="sos"); x = sosfilt(hp, np.tile(x, (3, 1)), axis=0)[L:2*L]
    m = pl.Meter(SR); X = lambda y: m.integrated_loudness(np.tile(y, (3, 1)))
    from scipy.ndimage import minimum_filter1d, uniform_filter1d
    pic = 10**(-4/20)
    for _ in range(5):          # limiteur doux : il anticipe la crête de 4 ms, donc pas de saturation
        x = x*10**((-14-X(x))/20); g = np.minimum(1, pic/np.maximum(np.abs(x).max(1), 1e-9)); w = int(.004*SR)
        g = uniform_filter1d(minimum_filter1d(g, 2*w+1, mode="wrap"), 2*w+1, mode="wrap"); x = x*g[:, None]
    return x, X(x)
