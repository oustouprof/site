"""Musique et bruitages des vidéos n1 à n5 : la voix (voix/<nom>.mp3, instants dans voix/n.json) court du début à la fin.
python3 morceaux_n.py images_muettes/ [nom…] : pose le son sur les images et écrit ../../<nom>.mp4"""
import sys, pathlib, json
from concurrent.futures import ProcessPoolExecutor
from morceaux import *
import sonoriser as so
J = json.loads((DV/"n.json").read_text())
def W(nom, l, mot, k=0): return [x[1] for x in J[nom]["l"][l]["m"] if x[0].lower().startswith(mot.lower())][k]
def T(nom, l): return J[nom]["l"][l]["t"]
def base(nom, A, **o):
    """Morceau de la longueur exacte de la vidéo ; les accords tournent."""
    d = J[nom]["duree"]; N = round(d/(240/J[nom]["bpm"])); m = Prod(d, N, [A[i % len(A)] for i in range(N)], **o); s = Bruits(m.d); s.voix = (0, DV/f"{nom}.mp3"); return m, s, N
def choc(m, s, t, f=.8):
    s.pose(t-.3, souffle(.34, 500, 3000, .85), .4); s.pose(t, claque(), f); s.pose(t, pop(150, .2), f*1.1)
    for j in range(4): m.sync(t+.05*j, 1+j, 100, .8)
def saut(s, t, h=480): s.pose(t-.1, souffle(.26, 700, 2600), .28); s.pose(t+.08, pop(h), .7)
def colis(m, s, nom, l):
    t = T(nom, l)-.1; s.pose(t, souffle(.4, 400, 2000), .35); s.pose(t+.54, papier(.3), .8); s.pose(t+.72, pop(170, .18), .9); choc(m, s, W(nom, l, "incluse"), .8)
COUPES = {}                                            # instant de la page de fin quand elle n'arrive pas au début de l'avant-dernière phrase
def fin(m, s, nom):
    n_ = len(J[nom]["l"]); c = COUPES.get(nom, T(nom, n_-2)-.2); S = W(nom, n_-2, "atelier")-.2; O = T(nom, n_-1)-.15
    s.pose(c-.3, souffle(.55, 450, 3200, .55), .42); m.mets("crash", c, SONS["crash"], .8, seul=True)
    for j in range(4): m.sync(c+.02+.07*j, 1+j, 100, .9)
    s.pose(c+.24, papier(.4), .6); s.pose(c+.64, pop(520), .8); s.pose(S+.02, pop(380), .6); s.pose(O-.02, papier(.4), .6)
    for j in range(11): s.pose(O+.4+.05*(j+1), touche(j), .3)
    s.pose(min(J[nom]["l"][-1]["fin"]+.02, m.d-.9), caisse(), .8)
def n1():
    """Afro house joyeuse, 116. Le grave arrive quand le bandana tombe (« boum »)."""
    k = "n1-bandana"; A = [("F1", "C5", "E5", "A5"), ("D2", "C5", "F5", "A5"), ("Bb1", "D5", "F5", "A5"), ("C2", "C5", "E5", "G5")]
    m, s, N = base(k, A, graine=71, pompe=.55); m.piste("marimba", 12, 100, 54); m.piste("glock", 9, 90, 84, 70); m.piste("guitare", 27, 90, 40, 30); b = m.temps; B = W(k, 2, "boum"); d = round(B/b)
    c = [(6.3, d)]; c0 = [(0, d)]
    m.frappe("kick", [0, 4, 8, 12], sauf=c0); m.frappe("clap", [4, 12], sauf=c0); m.frappe("snap", [4, 12], sauf=c+[(d, 99)]); m.frappe("shaker", range(16), acc=[1, .5, .8, .5], sauf=c); m.frappe("conga1", [3, 10], v=.9, sauf=c); m.frappe("conga2", [6, 13, 15], v=.8, sauf=c); m.frappe("ouvert", [2, 6, 10, 14], sauf=c0)
    H = ["0:C6:2 3:A5:2 6:F5:2 8:G5:2 11:A5:2", "0:A5:2 3:C6:2 6:D6:3 10:C6:1 11:A5:2 14:F5:2", "0:F5:2 3:A5:2 6:D6:2 8:C6:2 11:A5:2 14:G5:2", "0:G5:2 3:E5:2 6:G5:2 8:C6:3 12:D6:2 14:E6:2"]
    for i in range(N):
        if i != 1: m.air("marimba", i, H[i % 4], 98); m.clavier("guitare", i, "3:1 7:1 11:1 15:1", 80, -1)
        if i > 2 or i == 0: m.joue("basse", basse_fm, i, "0:0:2 3:0:1.5 7:0:2 10:0:2 14:0:1.5" if i else "0:0:3")
        if i == 2: m.joue("basse", basse_fm, i, "8:0:2 11:0:2 14:0:1.5")
        if i > 2: m.plaque(i, "2:1 6:1 10:1 14:1", .8)
    m.drop(d, 2); s.pose(.0, pop(200, .2), 1); s.pose(.45, sifflet(.3, 1500, 600), .3); saut(s, W(k, 1, "parfait"), 620)
    s.pose(W(k, 1, "Enfin")-.02, bogue(.24), .6); s.pose(W(k, 1, "presque"), pop(260, .16), .6); s.pose(B-.45, sifflet(.42, 1900, 500), .4); choc(m, s, B, 1); s.pose(W(k, 2, "prénom")-.15, souffle(.35, 600, 2400), .3)
    for i in (3, 4, 5): choc(m, s, T(k, i), .55)
    for i in range(4): s.pose(T(k, 6)+.47+.38*i, pop(430+60*i), .8)
    s.pose(T(k, 7)-.15, souffle(.35), .3)
    for i in range(12): s.pose(T(k, 7)+.05+.1*i, crayon(.09, 2), .45)
    saut(s, W(k, 7, "lui"), 640); colis(m, s, k, 8); fin(m, s, k); return m, s
def n2():
    """Lo-fi feutré, 84, avec un ronronnement : il dort."""
    k = "n2-chat"; A = [("D2", "F4", "A4", "C5", "E5"), ("G1", "F4", "B4", "D5"), ("C2", "E4", "G4", "B4", "D5"), ("A1", "E4", "G4", "C5")]
    m, s, N = base(k, A, swing=.18, graine=72, pompe=.35, kick=-7, hat=-16); m.piste("rhodes", 4, 100, 60, 50); m.piste("vibra", 11, 90, 80, 70); m.piste("glock", 9, 80, 84, 70); b = m.temps; c = [(0, 2.4)]
    m.frappe("kickdoux", [0, 7, 10], sauf=c); m.frappe("snap", [4, 12], v=.9, sauf=c); m.frappe("rim", [4, 12], v=.4, sauf=c); m.frappe("hat", range(0, 16, 2), acc=[.8, .5], sauf=c); m.frappe("shaker", [3, 7, 11, 15], v=.5, sauf=c)
    H = ["0:A5:3 4:C6:2 7:E6:4 12:D6:2 14:C6:2", "0:B5:4 6:A5:2 8:F5:4 14:G5:2", "0:G5:3 4:B5:2 7:D6:5 13:B5:3", "0:C6:3 4:A5:2 7:G5:4 12:E5:2 14:G5:2"]
    for i in range(N): m.air("vibra", i, H[i % 4], 82); m.clavier("rhodes", i, "0:6 7:3 10:5", 84); m.joue("basse", basse_onde, i, "0:0:5 7:0:2.5 10:0:4")
    D = round(T(k, 5)-.2, 2); y = ronron(D); y *= np.minimum(1, np.minimum(np.arange(len(y)), len(y)-np.arange(len(y)))/(.3*SR)); s.pose(0, y, .55)
    saut(s, T(k, 1)-.05, 420); t = W(k, 1, "Ce", 1)
    for i in range(12): s.pose(t-.5+.06*i, tique(1700), .4)
    choc(m, s, W(k, 2, "mur"), .8); s.pose(T(k, 3)-.2, souffle(.4, 400, 1500), .3); s.pose(T(k, 4)-.15, souffle(.35), .3); choc(m, s, W(k, 4, "mug"), .8)
    saut(s, W(k, 5, "photo"), 440); saut(s, W(k, 5, "son"), 520)
    for i in range(7): s.pose(W(k, 5, "son")+.17+.105*i, touche(i), .6)
    saut(s, W(k, 5, "et"), 330); choc(m, s, W(k, 5, "craque"), .8); s.pose(T(k, 6)-.15, souffle(.35), .3); t = W(k, 6, "avant"); s.pose(t, declic(), .8); saut(s, t, 660); colis(m, s, k, 7); fin(m, s, k); return m, s
def n3():
    """Disco pop, 110."""
    k = "n3-maman"; A = [("G1", "D5", "G5", "B5"), ("E2", "D5", "G5", "B5"), ("C2", "E5", "G5", "B5"), ("D2", "D5", "F#5", "A5")]
    m, s, N = base(k, A, graine=73, pompe=.45); m.piste("piano", 1, 100, 60, 45); m.piste("guitare", 27, 95, 36, 30); m.piste("glock", 9, 90, 84, 70); m.piste("cordes", 48, 80, 80, 60); m.ROLES = {**m.ROLES, "cordes": -9}; c = [(0, 4)]
    m.frappe("kick", [0, 4, 8, 12], sauf=c); m.frappe("clap", [4, 12], sauf=c); m.frappe("snap", [4, 12], [0]); m.frappe("ouvert", [2, 6, 10, 14], sauf=c); m.frappe("hat", range(16), acc=[.8, .4, .5, .4])
    H = ["0:D6:3 4:B5:3 8:D6:2 10:E6:2 12:D6:4", "0:B5:3 4:G5:3 8:B5:2 10:D6:2 12:B5:4", "0:C6:3 4:E6:3 8:G6:4 12:E6:4", "0:F#6:3 4:D6:3 8:A5:2 10:B5:2 12:D6:4"]
    for i in range(N):
        m.clavier("guitare", i, "0:1 2:1 3:1 6:1 7:1 10:1 11:1 14:1", 84, -1); m.clavier("piano", i, "0:3 6:2 10:3", 90, -1); m.air("cordes", i, H[i % 4], 80); m.joue("pluck", pluck, i, H[i % 4], .55)
        m.joue("basse", basse_fm, i, "0:0:1.5 2:0:1.5 4:0:1.5 6:0:1.5 8:0:1.5 10:0:1.5 12:0:1.5 14:0:1.5" if i else "0:0:3 8:0:3")
    m.drop(4, 1.5); s.pose(.05, renifle(), .5); s.pose(.3, renifle(), .5); t = W(k, 0, "maman"); s.pose(t-.15, sifflet(.3, 600, 1600), .35); choc(m, s, t, .7); s.pose(T(k, 1)-.1, souffle(.4), .3); s.pose(T(k, 1)+.28, pop(180, .2), 1.1); s.pose(T(k, 1)+.3, claque(), .4)
    for l, n_ in ((2, "Moka"), (3, "Caramel"), (4, "Pixel")):
        t = W(k, l, n_)-.06; s.pose(T(k, l)-.12, souffle(.35, 500, 2400), .3)
        for i in range(len(n_)): s.pose(t+.055*i, touche(i), .7)
        for j in range(3): m.sync(t+.055*len(n_)+.05*j, 1+j, 104, .8)
    s.pose(T(k, 5)-.15, souffle(.35), .3); a, b = W(k, 5, "écris"), W(k, 5, "prénom")+.25
    for i in range(7): s.pose(a+(b-a)*(i+1)/7, touche(i), .7)
    saut(s, W(k, 5, "c'est"), 640); s.pose(T(k, 6)-.1, souffle(.4), .3); saut(s, W(k, 6, "sourire"), 600); saut(s, T(k, 7), 420); saut(s, W(k, 7, "duo")-.1, 520); choc(m, s, W(k, 7, "papa"), .5); colis(m, s, k, 8); fin(m, s, k); return m, s
def n4():
    """House légère, 112. Tout s'arrête sur « zéro au mur », le grave revient quand l'affiche se pose."""
    k = "n4-photo"; A = [("A1", "E5", "A5", "C6"), ("F1", "E5", "A5", "C6"), ("C2", "E5", "G5", "C6"), ("G1", "D5", "G5", "B5")]
    m, s, N = base(k, A, graine=74, pompe=.6); m.piste("piano", 0, 100, 58, 45); m.piste("glock", 9, 90, 84, 70); m.piste("xylo", 13, 90, 78); b = m.temps; F = round(W(k, 2, "affiche")/b); c = [(4.5, 6.9), (F-1.1, F)]; q = lambda i, p: not any(x <= 4*i+p/4 < y for x, y in c)
    g = lambda i, t: " ".join(x for x in t.split() if q(i, float(x.split(":")[0])))
    m.frappe("kick", [0, 4, 8, 12], sauf=c); m.frappe("clap", [4, 12], sauf=c+[(0, F)]); m.frappe("snap", [4, 12], range(4), sauf=c); m.frappe("hat", range(16), acc=[.7, .4, .9, .4], sauf=c); m.frappe("ouvert", [2, 6, 10, 14], sauf=[(0, F)]); m.frappe("rim", [3, 6, 11, 14], v=.7, sauf=c)
    H = ["0:E6:2 3:C6:2 6:A5:3 10:C6:2 12:E6:3", "0:F6:2 3:E6:2 6:C6:3 10:A5:2 12:C6:3", "0:G6:2 3:E6:2 6:C6:3 10:E6:2 12:G6:3", "0:D6:2 3:B5:2 6:G5:3 10:B5:2 12:D6:3"]
    for i in range(N):
        for nom_, txt in (("p", "0:2 3:2 6:3 10:2 12:3"), ("b", "0:0:2 3:0:2 6:0:2 10:0:2 13:0:1.5"), ("h", H[i % 4])):
            txt = g(i, txt)
            if not txt: continue
            if nom_ == "p": m.clavier("piano", i, txt, 94, -1)
            elif nom_ == "b": m.joue("basse", basse_fm, i, txt)
            else: m.air("xylo", i, txt, 84); m.joue("pluck", pluck, i, txt, .7)
        if i > 3: m.plaque(i, "2:1.5 6:1.5 10:1.5 14:1.5", .8)
    m.drop(F, 1.5)
    for i in range(20): s.pose(.05+.11*i*(1+.006*i), tique(1900), .35)
    z = W(k, 0, "zéro"); s.pose(z-.1, bogue(.3), .8); s.pose(z, pop(150, .25), 1.1); saut(s, T(k, 1)-.05, 440); choc(m, s, W(k, 1, "belle"), .5); s.pose(W(k, 1, "belle"), declic(), .9); saut(s, T(k, 2), 400)
    for i in range(7): s.pose(W(k, 2, "ajoute")+.1+.13*(i+1), touche(i), .65)
    choc(m, s, W(k, 2, "affiche"), 1); s.pose(T(k, 3)-.12, souffle(.35, 600, 2600), .4); choc(m, s, W(k, 3, "toile"), .9); s.pose(T(k, 4)-.15, souffle(.35), .3); choc(m, s, W(k, 4, "mug"), .8); s.pose(T(k, 5)-.1, souffle(.4), .3)
    for i in range(6): s.pose(T(k, 5)+.2+.1*i, crayon(.09, 2), .4)
    t = W(k, 5, "oui"); s.pose(t, declic(), .9); saut(s, t, 680); colis(m, s, k, 6); fin(m, s, k); return m, s
def n5():
    """Électro pop à fond, 126. Coupure avant « On a changé nos prix », puis tout lâche sur « prix » ; un tiroir-caisse à chaque prix."""
    k = "n5-tarifs"; A = [("C2", "E5", "G5", "C6"), ("G1", "D5", "G5", "B5"), ("A1", "E5", "A5", "C6"), ("F1", "F5", "A5", "C6")]
    m, s, N = base(k, A, graine=75, pompe=.6); m.piste("piano", 1, 100, 60, 45); m.piste("glock", 9, 90, 84, 70); m.piste("cuivres", 61, 92, 72, 45); m.ROLES = {**m.ROLES, "cuivres": -8}; b = m.temps; P = W(k, 1, "prix"); d = round(P/b); c = [(d-1.5, d)]
    q = lambda i, p: not any(x <= 4*i+p/4 < y for x, y in c); g = lambda i, t: " ".join(x for x in t.split() if q(i, float(x.split(":")[0])))
    m.frappe("kick", [0, 4, 8, 12], sauf=c); m.frappe("clap", [4, 12], sauf=c); m.frappe("snap", [4, 12], sauf=c); m.frappe("ouvert", [2, 6, 10, 14], sauf=[(0, d)]); m.frappe("hat", range(16), acc=[.8, .4, .6, .4], sauf=c); m.frappe("shaker", range(16), acc=[1, .5, .8, .5], sauf=[(0, d)])
    H = ["0:G5:2 3:C6:2 6:E6:2 8:G6:3 12:E6:2 14:C6:2", "0:B5:2 3:D6:2 6:G6:2 8:D6:3 12:B5:2 14:D6:2", "0:C6:2 3:E6:2 6:A6:2 8:E6:3 12:C6:2 14:E6:2", "0:A5:2 3:C6:2 6:F6:2 8:A6:3 12:G6:2 14:F6:2"]
    for i in range(N):
        for nom_, txt in (("p", "0:2 3:2 6:2 10:2 12:2"), ("b", "0:0:1.5 2:0:1.5 4:0:1.5 6:0:1.5 8:0:1.5 10:0:1.5 12:0:1.5 14:0:1.5"), ("h", H[i % 4]), ("c", "0:2 6:2 12:2")):
            txt = g(i, txt)
            if not txt: continue
            if nom_ == "p": m.clavier("piano", i, txt, 96, -1)
            elif nom_ == "b": m.joue("basse", basse_fm, i, txt)
            elif nom_ == "c": (4*i >= d) and m.clavier("cuivres", i, txt, 88)
            else: m.air("glock", i, txt, 80); m.joue("pluck", pluck, i, txt, .7)
        if 4*i >= d: m.plaque(i, "2:1.5 6:1.5 10:1.5 14:1.5", .8)
    m.drop(d, 2)
    for i in range(3): choc(m, s, W(k, 0, "stop", i), .55)
    choc(m, s, W(k, 0, "nouvelle"), .7); t0 = T(k, 1)
    for i in range(12): s.pose(t0+(P-t0)*(i/12)**.8, tique(1500+60*i), .5)
    s.pose(P-.45, souffle(.45, 400, 3600, .95), .45); choc(m, s, P, 1); s.pose(P+.05, caisse(), .7)
    for l, mot, prix in ((2, "bandana", "29"), (3, "mug", "29"), (4, "toile", "54"), (5, "affiche", "57")): s.pose(T(k, l)-.15, souffle(.35, 500, 2600), .35); choc(m, s, W(k, l, mot), .5); t = W(k, l, prix); choc(m, s, t, .85); s.pose(t+.04, caisse(), .7)
    saut(s, W(k, 5, "mug"), 560); s.pose(W(k, 2, "bandana")-.4, sifflet(.38, 1900, 500), .35)
    for i in range(4): s.pose(T(k, 7)-.1+.11*i, pop(420+80*i), .8)
    colis(m, s, k, 6); fin(m, s, k); return m, s
so.CREUX = {k: .77 for k in J}
so.TOUT = {"n1-bandana": n1, "n2-chat": n2, "n3-maman": n3, "n4-photo": n4, "n5-tarifs": n5}
if __name__ == "__main__":
    so.IMG = pathlib.Path(sys.argv[1])
    with ProcessPoolExecutor(4) as ex: print(*ex.map(so.un, sys.argv[2:] or so.TOUT), sep="\n")
    for n in sys.argv[2:] or so.TOUT: (so.V/f"{n}.mp4").write_bytes((so.TMP/f"{n}.mp4").read_bytes())
