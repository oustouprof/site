"""Production moderne : batterie, basses et synthés calculés ici, claviers joués par fluidsynth.
Une mesure = 16 pas. Tout ce qui dépasse la fin revient au début : la boucle est sans coupure."""
import numpy as np
from functools import lru_cache
from outils_son import *
R_ = np.random.default_rng(3)
F = lambda h: 440*2**((n(h)-69)/12)
def bas(x, f, o=2): return sosfilt(butter(o, f, fs=SR, output="sos"), x, axis=0)
def haut(x, f, o=2): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x, axis=0)
def norme(x): return x/np.abs(x).max()

# ---------- batterie ----------
def _kick(d=.32, f0=170, f1=50, tau=.030, dec=.13, clic=.35):
    t = T(d); x = np.sin(2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-t/tau))/SR)*np.minimum(1, t/.0012)*np.exp(-(t/dec)**1.5)
    return norme(np.tanh(1.9*x)+clic*bande(R_.normal(size=len(t)), 1500, 7000)*np.exp(-t/.003))
def _clap():
    d = .26; t = T(d); e = sum(np.where(t >= a, np.exp(-np.maximum(0, t-a)/.006), 0) for a in (0, .011, .021))+np.where(t >= .03, 1.1*np.exp(-np.maximum(0, t-.03)/.055), 0)
    return norme(bande(R_.normal(size=len(t)), 900, 5500)*e)
def _snare():
    t = T(.2); return norme(.8*bande(R_.normal(size=len(t)), 1200, 9000)*np.exp(-t/.05)+.7*np.sin(2*np.pi*np.cumsum(195+90*np.exp(-t/.012))/SR)*np.exp(-t/.05))
def _hat(dec, d): t = T(d); return norme(haut(R_.normal(size=len(t)), 7500, 4)*np.exp(-t/dec)*np.minimum(1, t/.0005))
def _shaker(): t = T(.09); return norme(bande(R_.normal(size=len(t)), 4500, 11000)*np.minimum(1, t/.018)*np.exp(-np.maximum(0, t-.018)/.022))
def _rim(): t = T(.06); return norme((np.sin(2*np.pi*1720*t)+.7*np.sin(2*np.pi*820*t))*np.exp(-t/.008)+.3*bande(R_.normal(size=len(t)), 2000, 8000)*np.exp(-t/.004))
def _crash(): t = T(1.5); return norme(haut(R_.normal(size=len(t)), 4500, 2)*np.exp(-t/.38)*np.minimum(1, t/.002))
def _conga(f): t = T(.2); return norme(np.sin(2*np.pi*np.cumsum(f*(1+.35*np.exp(-t/.012)))/SR)*np.exp(-t/.055)+.15*bande(R_.normal(size=len(t)), 1500, 5000)*np.exp(-t/.004))
SONS = dict(kick=_kick(), kickdoux=_kick(.26, 130, 52, .02, .10, .15), clap=_clap(), snare=_snare(), hat=_hat(.018, .06), ouvert=_hat(.075, .22), shaker=_shaker(), rim=_rim(), snap=norme(claque()), crash=_crash(), conga1=_conga(330), conga2=_conga(220))
BUS = dict(kick="kick", kickdoux="kick", clap="clap", snare="clap", snap="clap", rim="perc", conga1="perc", conga2="perc", hat="hat", ouvert="hat", shaker="hat", crash="crash")
PAN = dict(hat=.15, ouvert=-.15, shaker=.35, rim=-.3, conga1=.3, conga2=-.25)

# ---------- basses et synthés ----------
def mord(x):
    """Ajoute des harmoniques : la basse reste audible sur un téléphone."""
    return x+1.2*haut(bas(np.tanh(4*x), 2200), 250, 4)
@lru_cache(None)
def basse_fm(h, d, indice=3.2, dec=.10, rap=1):
    """Basse électrique ronde : riche au départ (audible sur un téléphone), puis grave."""
    t = T(d+.03); f = F(h); x = np.sin(2*np.pi*f*t+(indice*np.exp(-t/dec)+.5)*np.sin(2*np.pi*f*rap*t)); return mord(np.tanh(1.5*x))*np.minimum(1, t/.003)*np.minimum(1, (d+.03-t)/.03)
@lru_cache(None)
def tambour_log(h, d):
    """Basse percutée façon amapiano."""
    t = T(d+.05); f = F(h); ph = 2*np.pi*np.cumsum(f*(1+1.1*np.exp(-t/.014)))/SR; x = np.sin(ph+(1.2+1.6*np.exp(-t/.05))*np.sin(2*ph)); return mord(np.tanh(2.2*x*np.exp(-t/(.55*d+.08))))*np.minimum(1, t/.002)*np.minimum(1, (d+.05-t)/.05)
@lru_cache(None)
def basse_onde(h, d, vib=5):
    """Basse garage qui ondule."""
    t = T(d+.03); f = F(h); x = np.sin(2*np.pi*f*t)+.45*np.sin(2*np.pi*2*f*t+.4)*(.5+.5*np.sin(2*np.pi*vib*t))+.25*np.sin(2*np.pi*3*f*t); return mord(np.tanh(1.6*x))*np.minimum(1, t/.006)*np.minimum(1, (d+.03-t)/.03)
def _scie(f, N, ph):
    p = (ph+f*np.arange(N)/SR) % 1; dt = f/SR; y = 2*p-1; a = p < dt; b = p > 1-dt; y[a] -= (2*(p[a]/dt)-(p[a]/dt)**2-1); q = (p[b]-1)/dt; y[b] -= q*q+2*q+1; return y
@lru_cache(None)
def accord_large(notes, d, bril=5200, sombre=900, dec=.12, rel=.06):
    """Accord de scies désaccordées, brillant à l'attaque. Stéréo."""
    N = int((d+rel)*SR); t = np.arange(N)/SR; out = []; g = np.random.default_rng(len(notes)*100+N)
    for c in range(2):
        x = sum(_scie(F(h)*2**(k/1200), N, g.random()) for h in notes for k in (-13, -5, 4, 12)); e = np.exp(-t/dec); out.append(bas(x, bril, 2)*e+bas(x, sombre, 2)*(1-e))
    y = haut(np.stack(out, 1), 180); return y/np.abs(y).max()*(np.minimum(1, t/.004)*np.minimum(1, (d+rel-t)/rel))[:, None]
@lru_cache(None)
def pluck(h, d=.22, bril=6500):
    N = int((d+.12)*SR); t = np.arange(N)/SR; f = F(h); g = np.random.default_rng(n(h)); out = []
    for k in (-7, 7):
        x = _scie(f*2**(k/1200), N, g.random())+.5*np.sin(2*np.pi*f*t); e = np.exp(-t/.045); out.append(bas(x, bril)*e+bas(x, 1500)*(1-e))
    return norme(np.stack(out, 1))*(np.minimum(1, t/.002)*np.exp(-t/(.6*d+.04))*np.minimum(1, (N/SR-t)/.03))[:, None]
@lru_cache(None)
def pluie(d):
    """Montée avant le drop : souffle qui s'éclaircit et note qui grimpe."""
    t = T(d); return norme(souffle(d, 500, 6000, .97)+.12*np.sin(2*np.pi*np.cumsum(300*4**(t/d))/SR)*(t/d)**2)

class Prod(Morceau):
    # niveau de chaque groupe (dB, écoute pondérée)
    NIV = dict(kick=-6, clap=-9, perc=-14.5, hat=-13.5, crash=-14, basse=-6.5, large=-9, pluck=-6, montee=-13)
    ROLES = {**Morceau.ROLES, "clavier": -6.5, "piano": -6, "rhodes": -7, "marimba": -4, "xylo": -7, "guitare": -9, "vibra": -7, "cuivre": -10, "glock": -8, "clochette": -7, "pizz": -8, "flute": -8, "steel": -6}
    def __init__(s, duree, mesures, accords, swing=0, graine=1, pompe=.5, decale=0, suite=(), **niv):
        super().__init__(duree, mesures*4, 0, graine); s.mes, s.acc, s.sw16, s.pompe, s.niv = mesures, accords, swing, pompe, {**s.NIV, **niv}
        s.dec = decale; # suite : mesures rejouées après la dernière, pendant la page de vente
        s.suite, s.base = tuple(suite), duree; s.d = duree+len(s.suite)*4*s.temps; s.accs = accords+[accords[k] for k in s.suite]
        s.N = round(s.d*SR); s.bus = {}; s.kicks = []; assert len(accords) == mesures
    def sec(s, b):
        q = b*4; k = round(q); return (b+s.dec+(s.sw16/4 if abs(q-k) < .01 and k % 2 else 0))*s.temps
    def copies(s, t):
        """L'instant t, puis ses reprises dans la suite."""
        L = 4*s.temps; b, r = divmod(t-s.dec*s.temps+.02, L); return [t]+[t+(s.mes+j-k)*L for j, k in enumerate(s.suite) if k == b]
    def note(s, nom, b, dur, h, v=90, t=None):
        k = len(s.ev); super().note(nom, b, dur, h, v, t)
        if t is None: s.ev += [(x, *e[1:]) for e in s.ev[k:] for x in s.copies(e[0])[1:]]
    def mets(s, bus, t, y, g=1, pan=0, seul=False):
        if not seul:
            for x in s.copies(t)[1:]: s.mets(bus, x, y, g, pan, True)
        z = s.bus.setdefault(bus, np.zeros((s.N, 2))); i = (round(t*SR)+np.arange(len(y))) % s.N
        if y.ndim == 1: a = (pan+1)*np.pi/4; y = np.stack([y*np.cos(a), y*np.sin(a)], 1)*1.414
        np.add.at(z, i, y*g)
    def frappe(s, nom, pas, mes=None, sauf=(), v=1, acc=None):
        """pas : numéros de pas (0 à 15) ; sauf : intervalles de temps (en temps) à laisser vides."""
        for m in (range(s.mes) if mes is None else mes):
            for p in pas:
                b = 4*m+p/4
                if any(a <= b < z for a, z in sauf): continue
                t = s.sec(b); g = v*(acc[p % len(acc)] if acc else 1)*s.r.uniform(.92, 1)
                s.mets(BUS[nom], t, SONS[nom], g, PAN.get(nom, 0))
                if BUS[nom] == "kick": s.kicks += s.copies(t)
    def joue(s, bus, son, mes, texte, v=1, k=.9, **o):
        """texte : 'pas:note:durée en pas' ; note en chiffre = degré de l'accord (0 = basse)."""
        for x in texte.split():
            p, h, d = x.split(":"); b = 4*mes+float(p)/4; h = s.acc[mes][int(h)] if h.lstrip("-").isdigit() else h
            s.mets(bus, s.sec(b), son(h, float(d)/4*s.temps*k, **o), v*s.r.uniform(.94, 1))
    def plaque(s, mes, texte, v=1, haut_=0, **o):
        """Accord large sur les pas donnés : 'pas:durée'."""
        for x in texte.split():
            p, d = x.split(":"); s.mets("large", s.sec(4*mes+float(p)/4), accord_large(tuple(n(h)+haut_ for h in s.acc[mes][1:]), round(float(d)/4*s.temps*.85, 3), **o), v*s.r.uniform(.93, 1))
    def clavier(s, nom, mes, texte, v=88, oct_=0):
        for x in texte.split():
            p, d = x.split(":"); s.note(nom, 4*mes+float(p)/4, float(d)/4*.9, [n(h)+12*oct_ for h in s.acc[mes][1:]], v)
    def air(s, nom, mes, texte, v=92, k=.9):
        for x in texte.split():
            p, h, d = x.split(":"); s.note(nom, 4*mes+float(p)/4, float(d)/4*k, h, v)
    def sync(s, t, i, v=92, dur=.8, nom="glock", base=84, grille=None):
        """Note calée sur l'image (t en secondes), prise dans l'accord en cours : i = 0, 1, 2… monte."""
        if grille: t = s.sec(round((t/s.temps-s.dec)*grille)/grille)
        c = s.accs[int(((t+.1-s.dec*s.temps) % s.d)/s.temps//4) % len(s.accs)]; pc = sorted({n(h) % 12 for h in c[1:4]}); L = [h for h in range(base, base+40) if h % 12 in pc]; s.note(nom, 0, dur, L[i], v, t=t)
    def drop(s, b, montee=3, roule=1):
        """Montée, roulement, puis cymbale et grave au temps b."""
        t = s.sec(b); d = round(montee*s.temps, 3); s.mets("montee", t-d, pluie(d), seul=True)
        for i in range(8): s.mets("clap", t-(8-i)*s.temps/4, SONS["snare"], (.18+.05*i)*roule, seul=True)
        s.mets("crash", t, SONS["crash"], seul=True)
    def rendre(s, **r):
        import pyloudnorm as pl
        M = pl.Meter(SR); G_ = s.ev and Morceau.rendre(s, **r); P = dict(s.pistes) if s.ev else {}
        t = np.arange(s.N)/SR; g = np.ones(s.N)
        for k in s.kicks: u = (t-k) % s.d; g = np.minimum(g, 1-s.pompe*np.exp(-(u/(.42*s.temps))**2)*np.minimum(1, u/.004+.3))
        for k, x in s.bus.items(): L = M.integrated_loudness(np.tile(x, (2, 1))); P[k] = x*10**((s.niv[k]-20-L)/20)
        env = sum(x*w for k, x in P.items() for w in [dict(clap=.5, perc=.4, large=.5, pluck=.5, crash=.4).get(k, 0 if k in ("kick", "basse", "hat", "montee") else .35)] if w)
        q = np.random.default_rng(9); L = int(.9*SR); ir = haut(q.normal(size=(L, 2)), 350)*np.exp(-np.arange(L)/SR/.17)[:, None]; ir = np.pad(ir/np.sqrt((ir**2).sum(0)), ((0, max(0, s.N-L)), (0, 0)))[:s.N]
        P["salle"] = np.fft.irfft(np.fft.rfft(env, axis=0)*np.fft.rfft(ir, axis=0), s.N, axis=0)*.55
        for k in P:
            if k not in ("kick", "clap", "crash", "montee"): w = dict(basse=1, large=1, salle=1, hat=.5, glock=.15, clochette=.15, xylo=.15).get(k, .45); P[k] = P[k]*(1-w*(1-g))[:, None]
        s.pistes = P; return sum(P.values())
