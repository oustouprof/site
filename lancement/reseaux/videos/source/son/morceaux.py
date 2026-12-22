"""Une musique rythmée et une piste de bruitages par vidéo. Les instants viennent des fichiers source/v*.html et .js.
Accords : la première note est la basse. Le drop tombe sur le moment fort de l'image."""
from prod import *
from voix import reperes, PHRASE, AVANCE, D as DV

def _vente(m, s, c, nom, *cloche):
    """Page de vente (source/fin.js) : c = instant où elle démarre. Le beat continue sous la voix."""
    r = reperes(nom); S, O = r["site"]-.2, r["offre"]-.15; s.voix = (c-AVANCE, DV/f"{PHRASE[nom]}.mp3")
    s.pose(c-.3, souffle(.55, 450, 3200, .55), .42); m.mets("crash", c, SONS["crash"], .8, seul=True)
    for j in range(4): m.sync(c+.02+.07*j, 1+j, 100, .9, *cloche)
    s.pose(c+.24, papier(.4), .6); s.pose(c+.64, pop(520), .8)             # produit, puis pastille du prix
    s.pose(c+S+.02, pop(380), .6); s.pose(c+O-.02, papier(.4), .6)           # adresse du site, puis bon
    for j in range(11): s.pose(c+O+.4+.05*(j+1), touche(j), .3)            # le code se tape
    s.pose(min(c+r["fin"]-.05, m.d-.88), caisse(), .7)               # la caisse sonne quand la voix se tait

def v1_prenom():
    """Jersey club joueur, 131 à la minute. Reprise du beat quand la question finale s'affiche."""
    A = [("Bb1", "F4", "A4", "C5", "D5"), ("C2", "E4", "G4", "Bb4", "D5"), ("A1", "E4", "G4", "C5"), ("D2", "F4", "A4", "C5"), ("Bb1", "F4", "A4", "C5", "D5"), ("C2", "E4", "G4", "Bb4", "C5")]
    m = Prod(11, 6, A, suite=(0, 5, 0, 5), swing=.06, graine=11, pompe=.55, montee=-9); s = Bruits(m.d)
    m.piste("xylo", 13, 100, 78); m.piste("marimba", 12, 100, 52); m.piste("glock", 9, 90, 84, 70)
    creux = [(18, 19.75)]
    m.frappe("kick", [0, 4, 8, 11, 14], sauf=creux); m.frappe("clap", [4, 12], sauf=creux); m.frappe("snap", [4, 12], v=.6)
    m.frappe("hat", range(16), acc=[1, .35, .6, .45], sauf=creux); m.frappe("ouvert", [2, 6, 10, 14], v=.6, sauf=creux); m.frappe("rim", [3, 7, 10], v=.7)
    for i in range(6):
        if i != 4: m.joue("basse", basse_fm, i, "0:0:2 3:0:2 6:0:2 8:0:2 11:0:2 14:0:2")
        else: m.joue("basse", basse_fm, i, "0:0:2 3:0:2 6:0:2")
        m.plaque(i, "3:1.5 6:1.5 11:1.5 14:1.5" if i != 4 else "3:1.5 6:1.5")
    H = ["0:F5:2 3:A5:2 6:C6:2 8:D6:2 10:C6:1 12:A5:2 14:C6:2", "0:G5:2 3:E5:2 6:G5:2 8:Bb5:2 10:G5:1 12:E5:2", "0:E5:2 3:G5:2 6:C6:2 8:E6:2 10:C6:1 12:G5:2 14:E5:2", "0:F5:2 3:A5:2 6:F5:2 8:D6:2 10:C6:1 12:A5:2", "0:F5:2 3:A5:2 6:C6:2 8:D6:2", "0:G5:2 3:E5:2 6:G5:2 8:C6:2 10:Bb5:1 12:G5:1 13:E5:1 14:C5:2"]
    for i, h in enumerate(H): m.air("marimba", i, h); m.joue("pluck", pluck, i, h, .8)
    m.drop(20, 1.75, 1.6)
    for i, (a, p, k, e) in enumerate([(.85, .14, 4, 2.35), (2.75, .085, 7, 4.15), (4.55, .11, 5, 6.0), (6.4, .075, 10, 8.35)]):
        for j in range(k): s.pose(a+j*p, touche(j), .75, -.2+.4*j/k); m.sync((np.ceil(a/m.temps*4-.01)/4+j/(6 if k > 5 else 4))*m.temps, j % 5, 70+3*j, .2, "xylo", 76, 12)     # chaque lettre joue une note
        f = a+p*(k-1)+.06; s.pose(f, pop(430), .75)
        for j in range(3): m.sync(f+.05*j, 1+j, 100, 1)
        for j in range(k): s.pose(e+.022*j, tique(1500+90*j), .25)
        s.pose(e+.1, souffle(.45, 400, 2400), .36)
    s.pose(5.05+.3, bogue(.26), 1, -.3); s.pose(5.05+.72, bogue(.2), 1, .3)
    for j in range(3): s.pose(8.62+.14*j, pop(380+110*j), .6)
    _vente(m, s, 10.083, "v1-prenom")
    return m, s

def _photo(m, s, prenom):
    """Bruitages communs aux deux vidéos « photo devient affiche »."""
    B = lambda a, b, t: np.clip((t-a)/(b-a), 0, 1); o = lambda p: 1-(1-p)**3
    t = np.arange(0, 2.4, 1/600); y = 3*o(B(.12, .85, t))+4*o(B(.85, 1.6, t))+3*o(B(1.6, 2.35, t))
    for i in np.where(np.diff(np.floor(y*2)) > 0)[0]: s.pose(t[i], tique(1900), .36)
    for a in (.12, .85, 1.6): s.pose(a, souffle(.4, 900, 2200, .3), .2)
    s.pose(2.4, pop(560), .95); s.pose(2.62, souffle(.55, 500, 2600), .38)
    s.pose(3.95, papier(.6), .95); s.pose(4.72, crayon(.78, 4), .6)
    for j in range(len(prenom)): s.pose(5.15+.12*j, touche(j), .75); m.sync(5.15+.12*j, j % 6, 66+4*j, .25, grille=4)
    s.pose(5.97, crayon(.5, 6), .45)
    for j in range(5): s.pose(6.2+.08*j, pop(420+70*j, .1), .45, -.4+.2*j)
    _vente(m, s, 10.267, "v2-photo-affiche-chien")
    for j in range(4): m.sync(7.467+.07*j, 1+j, 100, 1)

def v2_chien():
    """House au piano, joyeuse, 129 à la minute. Drop quand l'affiche finie apparaît."""
    A = [("A1", "E4", "G4", "A4", "C5"), ("F1", "F4", "A4", "C5"), ("C2", "E4", "G4", "C5"), ("G1", "D4", "G4", "B4"), ("F1", "A4", "C5", "E5", "F4"), ("G1", "G4", "B4", "D5")]
    m = Prod(11.2, 6, A, suite=(4, 5, 4, 5), graine=21, pompe=.6); s = Bruits(m.d)
    m.piste("piano", 1, 110, 60, 40); m.piste("glock", 9, 90, 80, 70); m.piste("cuivre", 61, 90, 70, 40)
    creux = [(12, 16)]
    m.frappe("kick", [0, 4, 8, 12], sauf=creux); m.frappe("clap", [4, 12], sauf=[(14, 16)]); m.frappe("ouvert", [2, 6, 10, 14], sauf=creux)
    m.frappe("hat", range(16), acc=[.7, .35, .3, .5], sauf=[(14, 16)]); m.frappe("shaker", range(16), [4, 5], acc=[1, .5, .7, .5]); m.frappe("conga1", [3, 11], v=.8); m.frappe("conga2", [6, 14], v=.8)
    for i in range(6):
        if i != 3: m.joue("basse", basse_fm, i, "2:0:2 6:0:1.5 7:0:1 10:0:2 14:0:1.5 15:0:1")
        else: m.joue("basse", basse_fm, i, "0:0:6", .8)
        m.clavier("piano", i, "0:2 3:2 6:2 9:1 10:2 13:2" if i % 2 == 0 else "0:2 3:2 6:3 11:2 14:2", 96 if i >= 4 else 86)
        if i >= 4: m.plaque(i, "0:2 3:2 6:2 10:2 13:2", .9)
    for i, h in enumerate(["0:E5:2 3:G5:2 6:A5:3 10:G5:2 12:E5:3", "0:C5:2 3:E5:2 6:A5:3 10:G5:2 12:E5:3", "0:E5:2 3:G5:2 6:C6:3 10:B5:2 12:G5:3", "", "0:A5:2 3:C6:2 6:E6:3 10:D6:2 12:C6:3", "0:B5:2 3:D6:2 6:B5:3 10:A5:2 12:G5:2 14:D5:2"]): m.joue("pluck", pluck, i, h, 1)
    m.air("cuivre", 4, "0:A4:1.5 3:C5:1.5 6:E5:3"); m.air("cuivre", 5, "0:B4:1.5 3:D5:1.5 6:G5:3")
    m.drop(16, 3); _photo(m, s, "Biscuit"); return m, s

def v2_chat():
    """Garage à deux temps, chaloupé, 129 à la minute. Même drop que la version chien."""
    A = [("F1", "E4", "G4", "A4", "C5"), ("E1", "D4", "G4", "B4"), ("D2", "F4", "A4", "C5"), ("E1", "D4", "G4", "B4"), ("F1", "E4", "G4", "A4", "C5"), ("G1", "F4", "A4", "B4", "D5")]
    m = Prod(11.2, 6, A, suite=(4, 5, 4, 5), swing=.30, graine=22, pompe=.4); s = Bruits(m.d)
    m.piste("rhodes", 4, 110, 56, 45); m.piste("vibra", 11, 96, 78, 70); m.piste("glock", 9, 80, 80, 80)
    creux = [(12.5, 16)]
    m.frappe("kick", [0, 10], sauf=creux); m.frappe("kick", [7], [1, 4, 5]); m.frappe("snare", [4, 12], sauf=[(14, 16)]); m.frappe("snap", [4, 12], v=.7)
    m.frappe("hat", [0, 2, 3, 6, 7, 8, 10, 11, 14, 15], acc=[.7, .5, 1, .5], sauf=[(14, 16)]); m.frappe("ouvert", [2, 14], v=.6, sauf=creux); m.frappe("shaker", range(16), [4, 5, 0], acc=[.6, .5, 1, .5]); m.frappe("rim", [5, 9, 15], v=.8)
    for i in range(6):
        m.joue("basse", basse_onde, i, "0:0:3 3:0:2 7:0:2 10:0:3 14:0:2" if i != 3 else "0:0:3")
        m.clavier("rhodes", i, "0:2 3:3 10:2 13:2" if i % 2 == 0 else "0:2 3:3 7:2 11:3", 92)
        if i in (4, 5, 0): m.plaque(i, "3:2 10:1.5 13:1.5", .8, bril=3800)
    for i, h in enumerate(["0:A5:3 4:G5:2 7:E5:3 11:C5:2 14:E5:2", "0:G5:3 4:B4:2 7:D5:4", "0:F5:3 4:A5:2 7:C6:3 11:A5:2 14:F5:2", "0:G5:4", "0:E5:2 3:G5:2 6:A5:2 8:C6:4 13:A5:2", "0:B5:3 4:A5:2 7:F5:3 11:D5:2 14:G5:2"]): m.air("vibra", i, h); m.joue("pluck", pluck, i, h, .6, bril=3500)
    m.drop(16, 3); r = ronron(11.2)[:int(1.6*SR)]; s.pose(5.85, r*np.minimum(1, T(1.6)/.15)*np.minimum(1, (1.6-T(1.6))/.15), .40); _photo(m, s, "Caramel"); return m, s

def v3_vote():
    """Amapiano, 116 à la minute. Drop quand les trois affiches se rejoignent."""
    A = [("D2", "F4", "A4", "C5"), ("Bb1", "F4", "A4", "D5"), ("G1", "F4", "Bb4", "D5"), ("A1", "E4", "G4", "C5")]
    m = Prod(8.3, 4, A, suite=(2, 3, 2, 3), swing=.08, graine=31, pompe=.35, perc=-13, decale=.5); s = Bruits(m.d)
    m.piste("rhodes", 4, 100, 50, 45); m.piste("marimba", 12, 108, 74); m.piste("glock", 9, 96, 80, 70)
    creux = [(6.5, 8)]
    m.frappe("kickdoux", [0, 4, 8, 12], sauf=creux); m.frappe("clap", [4, 12], [2, 3]); m.frappe("snap", [4, 12]); m.frappe("shaker", range(16), acc=[.8, .45, 1, .5], sauf=creux)
    m.frappe("rim", [0, 3, 6, 10, 12], sauf=creux); m.frappe("conga1", [5, 11, 15], v=.8); m.frappe("conga2", [2, 9, 14], v=.8); m.frappe("ouvert", [2, 6, 10, 14], [2, 3], v=.5)
    for i, b in enumerate(["0:0:2 3:0:2 6:0:3 11:0:2 14:0:2", "0:0:2 3:0:2 6:0:3", "0:0:2 3:0:1 4:0:2 7:0:2 10:0:2 12:0:1 13:0:1 14:0:2", "0:0:2 3:0:1 4:0:2 7:0:2 10:0:3 14:0:2"]):
        m.joue("basse", tambour_log, i, b); m.clavier("rhodes", i, "0:3 6:2 10:4", 84)
    for i, h in enumerate(["0:A5:2 3:D6:2 6:C6:2 8:A5:2 11:F5:2 14:A5:2", "0:F5:2 3:D5:2 6:F5:4", "0:D6:2 3:Bb5:2 6:D6:2 8:F6:2 11:D6:2 14:Bb5:2", "0:C6:2 3:A5:2 6:G5:2 8:E5:2 11:G5:2 14:E5:2"]): m.air("marimba", i, h); m.joue("pluck", pluck, i, h, .5)
    for i in (2, 3): m.plaque(i, "3:1.5 6:1.5 10:1.5 14:1.5", .8)
    m.drop(8, 1.5)
    for i, t0 in enumerate((.12, 1.62, 3.02)):                       # 1, 2, 3 petites notes pour les affiches 1, 2, 3
        for j in range(i+1): m.sync(t0+.12*j, 1+j, 108, grille=4)
        if i: s.pose(t0-.27, souffle(.45, 500, 2600), .38); s.pose(t0+.05, crayon(.35, 2), .45)
    for j in range(2): s.pose(4.5+.13*j, papier(.3), .6, -.4+.3*j)
    for j in range(3): s.pose(4.78+.12*j, pop(420+90*j), .65, -.4+.4*j)
    for j, t0 in enumerate((5.75, 6.35, 6.95)): s.pose(t0, crayon(.36, 3), .8, -.4+.4*j); m.sync(t0+.3, 1+j, 98, .6)
    _vente(m, s, 7.522, "v3-vote")
    return m, s

def v4_pov():
    """Tech house malicieuse, 121 à la minute. Tout s'arrête avant « Enfin », puis drop sur la photo nette."""
    A = [("A1", "E4", "A4", "C5"), ("A1", "E4", "A4", "C5"), ("E1", "E4", "G#4", "D5"), ("C2", "E4", "G4", "C5", "D5"), ("G1", "D4", "G4", "B4", "E5")]
    m = Prod(9.9, 5, A, suite=(3, 4, 3, 4), swing=.10, graine=41, pompe=.55); s = Bruits(m.d)
    m.piste("pizz", 45, 110, 56); m.piste("marimba", 12, 100, 76); m.piste("glock", 9, 92, 82, 70)
    creux = [(5, 6), (9, 12)]
    m.frappe("kick", [0, 4, 8, 12], sauf=creux); m.frappe("clap", [4, 12], sauf=creux); m.frappe("hat", range(16), acc=[.4, .3, 1, .45], sauf=creux); m.frappe("ouvert", [2, 6, 10, 14], [3, 4])
    m.frappe("rim", [3, 6, 11, 14], sauf=creux); m.frappe("conga1", [7, 10], v=.8, sauf=creux); m.frappe("conga2", [15], sauf=creux); m.frappe("snap", [4, 12], [3, 4])
    m.joue("basse", basse_fm, 0, "0:A1:1.5 3:A1:1 6:E2:1.5 8:A1:1 11:C2:1.5 14:B1:1.5", dec=.07); m.joue("basse", basse_fm, 1, "0:A1:1.5 3:A1:1 8:A1:1 10:C2:1 11:D2:1.5 14:D#2:1.5", dec=.07)
    m.joue("basse", basse_fm, 2, "0:E2:1.5 3:E1:2", dec=.07)
    for i in (3, 4): m.joue("basse", basse_fm, i, "2:0:2 6:0:1.5 7:0:1 10:0:2 14:0:2"); m.plaque(i, "0:2 3:2 6:2 10:2 13:2")
    for i, h in enumerate(["0:A4:1 2:C5:1 3:E5:1 6:D#5:1 7:E5:1 10:C5:1 12:A4:1", "0:A4:1 2:C5:1 3:E5:1 8:F5:1 10:E5:1 12:C5:1 14:B4:1", "0:G#4:1 2:B4:1 3:D5:1", "0:G5:2 3:E5:2 6:G5:2 8:C6:3 12:G5:2 14:E5:2", "0:B5:2 3:G5:2 6:B5:2 8:D6:3 12:B5:2 14:G5:2"]):
        m.air("pizz", i, h, 100); m.air("marimba", i, h, 84)
        if i > 2: m.joue("pluck", pluck, i, h)
    m.drop(12, 1.1)
    for t0 in (1.35, 2.35, 3.35, 4.35): s.pose(t0-.12, souffle(.3, 700, 2200), .24); s.pose(t0+.06, declic(), .7)
    s.pose(2.36, sifflet(.38), .42); s.pose(2.76, atchoum(), 1.05)
    for t0 in (4.62, 4.80, 5.12, 5.30): s.pose(t0, renifle(), .75)
    s.pose(5.93, declic(), .8)
    for j in range(4): m.sync(5.98+.06*j, 1+j, 104, 1)
    s.pose(6.82, papier(.5), .85); s.pose(7.32, papier(.4), .7, .4)
    for j, t0 in enumerate((8.42, 8.82)): s.pose(t0-.3, crayon(.32, 2), .6, -.4+.8*j); m.sync(t0, 2+2*j, 104, .9)
    _vente(m, s, 9.405, "v4-pov")
    return m, s

def _enseigne(m, s, nom, Ts, Fin, tours):
    """Bruitages communs à « bientôt » et « ouverture » : l'enseigne se retourne, une clochette de boutique sonne."""
    for k, h in enumerate(tours):
        s.pose(h, souffle(.4, 600, 2400), .38); s.pose(h+.36, pop(300, .1), .55)
        for j in range(4 if k == 0 else 2): m.sync(h+.24+.075*j, 1+2*(j % 2), 104-10*j, .7, "clochette")
    s.pose(Ts[3]-.12, souffle(.6, 450, 2600), .34)
    s.pose(Ts[3]+.12, papier(.4), .75, -.4); s.pose(Ts[3]+.32, papier(.4), .75, .4); s.pose(Ts[4]+.08, papier(.45), .8)
    s.pose(Ts[5]-.12, souffle(.6, 2400, 500), .34); s.pose(Ts[5]+.3, pop(440), .7); _vente(m, s, Fin, nom, "clochette")

def v5_bientot():
    """Disco funk, 114 à la minute. Reprise du beat quand « Suis l'ouverture ici » s'affiche."""
    A = [("F1", "E4", "A4", "C5"), ("G1", "D4", "G4", "B4"), ("E1", "D4", "G4", "B4"), ("A1", "E4", "G4", "C5")]
    m = Prod(8.4, 4, A, suite=(1, 3, 1, 3), swing=.06, graine=51, pompe=.5); s = Bruits(m.d)
    m.piste("guitare", 27, 100, 44, 30); m.piste("clavier", 4, 90, 78, 40); m.piste("clochette", 9, 96, 80, 80)
    creux = [(10.5, 12)]
    m.frappe("kick", [0, 4, 8, 12], sauf=creux); m.frappe("clap", [4, 12], sauf=creux); m.frappe("snap", [4, 12], v=.6); m.frappe("ouvert", [2, 6, 10, 14], sauf=creux); m.frappe("hat", range(16), acc=[.8, .4, .3, .5], sauf=creux); m.frappe("conga1", [3, 10, 11], v=.8); m.frappe("conga2", [7, 14], v=.8)
    oc = lambda h: h[:-1]+str(int(h[-1])+1)
    for i, c in enumerate(A):
        L, H = c[0], oc(c[0]); m.joue("basse", basse_fm, i, f"0:{L}:1.5 2:{H}:1.5 5:{L}:1 6:{H}:1.5 8:{L}:1.5 10:{H}:1.5 13:{L}:1 14:{H}:1.5" if i != 2 else f"0:{L}:1.5 2:{H}:1.5 5:{L}:1 6:{H}:1.5 8:{L}:2", dec=.08)
        m.clavier("guitare", i, "2:1 3:1 6:1.5 9:1 10:1 14:1.5", 92, 0); m.clavier("clavier", i, "0:3 6:2 11:3", 84)
        m.plaque(i, "0:1.5 3:1.5 6:3" if i % 2 == 0 else "0:1.5 3:1.5 6:1.5 10:1.5 13:1.5", .9)
    for i, h in enumerate(["0:C6:2 3:A5:2 6:E5:2 8:A5:3 12:C6:2 14:D6:2", "0:B5:2 3:G5:2 6:D5:2 8:G5:4", "0:B5:2 3:G5:2 6:E5:2 8:G5:2", "0:C6:2 3:E6:2 6:C6:2 8:A5:2 10:G5:2 12:E5:2 14:G5:2"]): m.joue("pluck", pluck, i, h)
    m.drop(12, 1.5); _enseigne(m, s, "v5-bientot", [0, 1.8, 1.8, 3, 4.3, 5.7], 7.35, [.75, 1.75]); return m, s

def v5_ouverture():
    """House filtrée et festive, 120 à la minute. Drop quand la boutique s'éclaire et montre les affiches."""
    A = [("C2", "E4", "G4", "B4", "D5"), ("A1", "E4", "G4", "C5"), ("F1", "E4", "A4", "C5"), ("C2", "E4", "G4", "C5"), ("G1", "D4", "G4", "B4")]
    m = Prod(10, 5, A, suite=(2, 4, 2, 4), graine=52, pompe=.65, large=-7.5, decale=1); s = Bruits(m.d)
    m.piste("piano", 1, 100, 60, 45); m.piste("guitare", 27, 90, 40, 30); m.piste("clochette", 9, 100, 80, 80)
    creux = [(6, 8)]
    m.frappe("kick", [0, 4, 8, 12], sauf=creux); m.frappe("clap", [4, 12], sauf=creux); m.frappe("ouvert", [2, 6, 10, 14], [2, 3, 4]); m.frappe("hat", range(16), acc=[.8, .4, .4, .5], sauf=creux); m.frappe("shaker", range(16), [2, 3, 4], acc=[1, .5, .7, .5]); m.frappe("conga1", [3, 11], v=.8); m.frappe("conga2", [6, 14], v=.8)
    for i in range(5):
        b = [1700, 2200, 6000, 6000, 5000][i]                                    # le filtre s'ouvre au drop
        m.plaque(i, "0:2 3:2 6:2 8:1.5 10:2 13:2", .8 if i < 2 else 1, bril=b, sombre=min(900, b/2))
        m.joue("basse", basse_fm, i, "0:0:1.5 3:0:1.5 6:0:2 10:0:1.5 12:0:1 14:0:1.5" if i != 1 else "0:0:1.5 3:0:1.5 6:0:2")
        m.clavier("guitare", i, "2:1 6:1 7:1 10:1 14:1", 88)
        if i > 1: m.clavier("piano", i, "0:2 3:2 6:3 10:2 13:2", 94)
    for i, h in enumerate(["0:G5:2 3:B5:2 6:D6:4 12:B5:2 14:G5:2", "0:E5:2 3:G5:2 6:C6:2", "0:A5:2 3:C6:2 6:E6:2 8:C6:2 11:A5:2 14:C6:2", "0:G5:2 3:C6:2 6:E6:2 8:D6:2 11:C6:2 14:G5:2", "0:B5:2 3:D6:2 6:B5:2 8:G5:2 11:A5:2 14:B5:2"]): m.joue("pluck", pluck, i, h, .7 if i < 2 else 1)
    m.drop(8, 2); _enseigne(m, s, "v5-ouverture", [0, 1.8, 3.15, 4.3, 5.5, 6.75], 9, [.75, 1.75, 3.05]); return m, s

def v6_etapes():
    """Moombahton, 111 à la minute. Drop quand l'affiche finie arrive dans les mains."""
    A = [("A1", "E4", "A4", "C5"), ("F1", "F4", "A4", "C5"), ("C2", "E4", "G4", "C5"), ("G1", "D4", "G4", "B4"), ("F1", "F4", "A4", "C5"), ("G1", "D4", "G4", "B4")]
    m = Prod(13, 6, A, suite=(1, 5, 1, 5), graine=61, pompe=.5, montee=-9); s = Bruits(m.d)
    m.piste("steel", 114, 96, 72, 45); m.piste("marimba", 12, 100, 54); m.piste("glock", 9, 92, 82, 70)
    creux = [(18, 20)]
    m.frappe("kick", [0, 4, 8, 12], sauf=creux); m.frappe("snare", [3, 6, 11, 14], sauf=creux); m.frappe("snap", [4, 12], v=.7); m.frappe("hat", range(16), acc=[.9, .35, .7, .45], sauf=creux); m.frappe("ouvert", [2, 10], v=.6, sauf=creux); m.frappe("conga1", [5, 7, 13], v=.8); m.frappe("conga2", [9, 15], v=.8); m.frappe("shaker", range(16), [5, 0, 1], acc=[1, .5, .7, .5])
    for i in range(6):
        m.joue("basse", basse_fm, i, "0:0:3 3:0:2 6:0:2 8:0:3 11:0:2 14:0:2" if i != 4 else "0:0:3 3:0:2 6:0:2")
        m.clavier("marimba", i, "2:1 6:1 10:1 14:1" if i != 4 else "2:1 6:1", 80); m.plaque(i, "3:2 6:2 11:2 14:2" if i != 4 else "3:2 6:2", 1 if i in (5, 0, 1) else .8)
    for i, h in enumerate(["0:E5:2 3:A5:2 6:C6:2 8:D6:2 11:C6:2 14:A5:2", "0:F5:2 3:A5:2 6:C6:4 12:A5:2", "0:E5:2 3:G5:2 6:C6:2 8:D6:2 11:C6:2 14:G5:2", "0:D5:2 3:G5:2 6:B5:4 12:G5:2", "0:F5:2 3:A5:2 6:C6:2", "0:D6:2 3:B5:2 6:D6:2 8:B5:2 11:G5:2 14:B5:2"]): m.air("steel", i, h); m.joue("pluck", pluck, i, h, .8)
    m.drop(20, 2, 1.6)
    for i, g in enumerate([1.5, 3.65, 5.75, 8.05]):                  # un numéro par étape
        s.pose(g-.2, souffle(.4, 500, 2400), .3); s.pose(g+.14, pop(360+80*i), .7); m.sync(g+.16, 1+i, 100)
    s.pose(2.4, souffle(.4, 700, 1800), .22); s.pose(3.2, pop(600), .85)
    for j in range(7): s.pose(4.15+.15*j, touche(j), .8); m.sync(4.15+.15*j, j % 6, 66+4*j, .3, grille=4)
    for j in range(2): s.pose(5.95+.14*j, papier(.35), .7, -.4+.8*j)
    s.pose(6.95, pop(600), .85); s.pose(7.1, souffle(.6, 600, 2800, .6), .36); s.pose(7.72, pop(460), .75); s.pose(8.02, souffle(.5, 500, 1800), .26)
    s.pose(9.35, pop(600), .9); s.pose(10.1, souffle(.6, 500, 2600), .38); s.pose(10.48, papier(.4), .7)
    for j in range(4): m.sync(9.45+.08*j, j, 108, 1)                 # c'est validé
    _vente(m, s, 12.458, "v6-etapes")
    return m, s

def reel_ouverture():
    """Reel du matin de l'ouverture : house au piano, 118 à la minute, 11 mesures. Drop sur « Et le voilà en affiche », cymbale sur « aujourd'hui » et sur le code.
    La voix (voix/reel.mp3) court du début à la fin ; les instants viennent de source/reel-ouverture.html."""
    A = [("A1", "E4", "G4", "C5"), ("F1", "E4", "A4", "C5"), ("G1", "D4", "G4", "B4"), ("C2", "E4", "G4", "B4", "D5"), ("A1", "E4", "G4", "C5"), ("F1", "E4", "A4", "C5"), ("G1", "D4", "G4", "B4"), ("C2", "E4", "G4", "C5"), ("A1", "E4", "G4", "C5"), ("F1", "E4", "A4", "C5"), ("G1", "D4", "G4", "B4")]
    m = Prod(22.4, 11, A, graine=81, pompe=.6, large=-8); s = Bruits(m.d); s.voix = (.1, DV/"reel.mp3")
    m.piste("piano", 1, 100, 60, 45); m.piste("guitare", 27, 90, 40, 30); m.piste("clochette", 9, 100, 80, 80)
    creux = [(4.35, 7.2), (10.5, 12), (22.5, 24)]                    # silence sur « zéro au mur », puis avant les deux reprises
    m.frappe("kick", [0, 4, 8, 12], sauf=creux); m.frappe("clap", [4, 12], sauf=creux); m.frappe("hat", range(16), acc=[.8, .4, .4, .5], sauf=creux)
    m.frappe("ouvert", [2, 6, 10, 14], range(3, 11), sauf=creux); m.frappe("shaker", range(16), range(3, 11), acc=[1, .5, .7, .5], sauf=creux); m.frappe("conga1", [3, 11], v=.8, sauf=creux); m.frappe("conga2", [6, 14], v=.8, sauf=creux)
    for i in range(11):
        b = [1700, 2000, 2600][i] if i < 3 else 6000
        if i != 1: m.plaque(i, "0:2 3:2 6:2 8:1.5 10:2 13:2" if i not in (2, 5) else "0:2 3:2 6:2 8:1.5", .8 if i < 3 else 1, bril=b, sombre=min(900, b/2)); m.joue("basse", basse_fm, i, "0:0:1.5 3:0:1.5 6:0:2 10:0:1.5 12:0:1 14:0:1.5" if i not in (2, 5) else "0:0:1.5 3:0:1.5 6:0:2")
        if i != 1: m.clavier("guitare", i, "2:1 6:1 7:1 10:1 14:1" if i not in (2, 5) else "2:1 6:1 7:1", 88)
        if i > 2 and i != 5: m.clavier("piano", i, "0:2 3:2 6:3 10:2 13:2", 94)
    H = {0: "0:E5:2 3:G5:2 6:C6:2 8:B5:2 11:G5:2 14:E5:2", 2: "0:D5:2 3:G5:2 6:B5:2", 3: "0:G5:2 3:B5:2 6:D6:4 12:B5:2 14:G5:2", 4: "0:E5:2 3:G5:2 6:C6:2 10:B5:2 13:G5:2", 5: "0:A5:2 3:C6:2 6:E6:2", 6: "0:G5:2 3:B5:2 6:D6:4 12:B5:2 14:G5:2", 7: "0:G5:2 3:C6:2 6:E6:2 8:D6:2 11:C6:2 14:G5:2", 8: "0:E5:2 3:G5:2 6:C6:2 10:B5:2 13:G5:2", 9: "0:A5:2 3:C6:2 6:E6:2 8:C6:2 11:A5:2 14:C6:2", 10: "0:B5:2 3:D6:2 6:B5:2 8:G5:2 11:D5:2 14:B4:2"}
    for i, h in H.items(): m.joue("pluck", pluck, i, h, .7 if i < 3 else 1)
    m.drop(12, 1.5); m.drop(24, 1.5); m.mets("crash", m.sec(32), SONS["crash"], .7, seul=True)
    for k in range(13): s.pose(.05+.16*k*(1+.02*k), tique(1900), .3)                    # la galerie défile
    s.pose(2.2, bogue(.3), .9); s.pose(2.55, pop(220, .12), .5)                          # le mur vide
    s.pose(3.72, souffle(.4, 900, 2200, .3), .25); s.pose(4.3, pop(560), .9); s.pose(4.42, souffle(.45, 500, 2600), .3)
    s.pose(4.98, papier(.45), .7)
    for j in range(7): s.pose(5.25+.085*j, touche(j), .7)
    for x, h in ((6.05, 420), (7.42, 480), (8.2, 540)): s.pose(x-.1, souffle(.3, 600, 2600), .3); s.pose(x+.24, pop(h), .7)
    s.pose(9.38, souffle(.4, 600, 2200), .3); s.pose(10.72, pop(600), .9)
    for j in range(3): m.sync(10.86+.08*j, 1+j, 104, .7, "clochette")
    s.pose(11.4, souffle(.5, 450, 3200, .5), .35)
    for j in range(4): m.sync(12.36+.075*j, 1+2*(j % 2), 104-10*j, .7, "clochette")
    s.pose(12.4, pop(440), .7); s.pose(13.07, pop(380), .7); s.pose(15.47, papier(.4), .7)
    for j in range(11): s.pose(15.78+.05*(j+1), touche(j), .35)
    s.pose(17.2, pop(660), .6); s.pose(19.42, souffle(.35, 600, 2400), .3); s.pose(19.95, pop(520), .9); s.pose(21.38, caisse(), .7); s.pose(22.05, souffle(.35, 600, 2400), .25)
    return m, s

def annonce_ouverture():
    """Annonce d'ouverture : disco-house en ré majeur, 128 à la minute, 16 mesures. Drops quand le panneau passe sur « Ouvert », sur « Gratuite » et sur la page finale.
    La voix (voix/annonce.mp3) court du début à la fin ; les instants viennent de source/annonce-ouverture.html."""
    D_, B_, G_, A_ = ("D2", "F#4", "A4", "D5"), ("B1", "F#4", "B4", "D5"), ("G1", "G4", "B4", "D5"), ("A1", "E4", "A4", "C#5")
    A = [B_, G_, A_, D_, B_, G_, A_, D_, G_, A_, D_, B_, G_, A_, D_, D_]
    m = Prod(30, 16, A, graine=118, pompe=.62, large=-9, pluck=-7); s = Bruits(m.d); s.voix = (.1, DV/"annonce.mp3")
    m.piste("piano", 1, 105, 58, 45); m.piste("cordes", 48, 90, 74, 60); m.piste("guitare", 28, 92, 34, 30); m.piste("clochette", 9, 100, 80, 80)
    creux = [(0, 3), (10.5, 12), (36, 38), (54.5, 56)]
    m.frappe("kick", [0, 4, 8, 12], sauf=creux); m.frappe("clap", [4, 12], range(1, 16), sauf=creux); m.frappe("hat", range(16), acc=[.75, .4, .4, .5], sauf=creux)
    m.frappe("ouvert", [2, 6, 10, 14], range(3, 16), sauf=creux); m.frappe("shaker", range(16), range(3, 16), acc=[1, .5, .7, .5], sauf=creux); m.frappe("conga1", [3, 10], range(3, 16), v=.7, sauf=creux); m.frappe("conga2", [6, 13], range(3, 16), v=.7, sauf=creux)
    OCT = {"D2": "D3", "B1": "B2", "G1": "G2", "A1": "A2"}; COUPE = {2: 10, 9: 0, 13: 10}      # mesures coupées avant une reprise
    for i in range(16):
        fin = COUPE.get(i, 16); o = OCT[A[i][0]]; g = lambda t: " ".join(x for x in t.split() if int(x.split(":")[0]) < fin)
        if i: m.joue("basse", basse_fm, i, g(f"0:0:1.6 2:{o}:1.4 4:0:1.6 6:{o}:1.4 8:0:1.6 10:{o}:1.4 12:0:1.6 14:{o}:1.4"))
        m.plaque(i, g("0:2 3:2 6:2 8:1.5 11:2 14:1.5"), .7 if i < 3 else 1, bril=[1500, 1900, 2500][i] if i < 3 else 5800, sombre=800)
        if i > 2: m.clavier("guitare", i, g("2:1 3:1 6:1 7:1 10:1 11:1 14:1 15:1"), 84); m.clavier("piano", i, g("0:2 3:2 6:2 10:2 13:2"), 92)
        if i > 2 and i not in COUPE: m.note("cordes", 4*i, 3.7, [n(h)+12 for h in A[i][2:]], 74)
    H = {0: "0:F#5:2 6:B5:2 10:D6:3", 1: "0:D6:2 3:B5:2 6:G5:3 11:B5:2", 3: "0:F#5:2 3:A5:2 6:D6:3 10:C#6:2 12:D6:2 14:A5:2", 4: "0:B5:2 3:D6:2 6:F#6:3 10:D6:2 13:B5:2", 5: "0:B5:2 3:D6:2 6:G6:3 10:F#6:2 12:D6:2 14:B5:2", 6: "0:C#6:2 3:E6:2 6:A5:3 10:C#6:2 13:E6:2",
         7: "0:F#6:2 3:D6:2 6:A5:3 10:D6:2 13:A5:2", 8: "0:B5:2 3:D6:2 6:G5:3 10:B5:2", 10: "0:F#5:2 3:A5:2 6:D6:3 10:C#6:2 12:D6:2 14:F#6:2", 11: "0:B5:2 3:D6:2 6:F#6:3 10:D6:2 13:B5:2", 12: "0:B5:2 3:D6:2 6:G6:3 10:F#6:2 12:D6:2 14:B5:2", 13: "0:C#6:2 3:E6:2 6:A5:3", 14: "0:F#5:2 3:A5:2 6:D6:3 10:C#6:2 12:D6:2 14:A5:2", 15: "0:F#6:2 3:D6:2 6:A5:2 8:D6:3"}
    for i, h in H.items(): m.joue("pluck", pluck, i, h, .7 if i < 3 else 1)
    m.drop(12, 1.5); m.drop(38, 1.75); m.drop(56, 1.5, .8); m.mets("crash", m.sec(20), SONS["crash"], .5, seul=True); m.mets("crash", m.sec(46.3), SONS["crash"], .7, seul=True)
    s.pose(.02, pop(300, .16), .8); s.pose(1.06, bogue(.2), .5); s.pose(1.3, bogue(.24), .7); s.pose(1.6, sifflet(.32, 600, 1700), .3); s.pose(1.66, pop(330, .2), 1)      # le chien sort du téléphone
    s.pose(3.3, souffle(.35, 600, 2200), .25)
    for k in range(16): s.pose(3.8+.066*k, tique(900+45*k), .3)                          # le rideau se lève
    s.pose(4.52, pop(420), .5); s.pose(5.02, pop(520), .5); s.pose(5.42, claque(), .7)
    for j in range(4): m.sync(5.62+.07*j, 1+j, 104, .8, "clochette")                      # clochette de la porte
    s.pose(6.57, pop(400), .6); s.pose(7.35, souffle(.3, 600, 2600), .3); s.pose(7.43, pop(500), .6); s.pose(8.13, pop(620), .7); s.pose(8.27, pop(700), .7)
    for x, h in ((9.01, 420), (10.19, 480), (11.39, 540)): s.pose(x-.1, souffle(.3, 600, 2600), .3); s.pose(x+.2, pop(h), .7)
    s.pose(13, souffle(.5, 500, 2600), .35); s.pose(13.54, pop(560), .8); s.pose(13.92, papier(.3), .5); s.pose(14.6, pop(640), .9)
    for j in range(3): m.sync(14.68+.07*j, 1+j, 100, .7, "clochette")
    for k in range(9): s.pose(15.12+.1*k, crayon(.09, 2), .5)                             # l'imprimante
    s.pose(16, papier(.4), .7)
    s.pose(16.95, souffle(.4, 500, 2000), .3); s.pose(17.94, pop(460, .16), .9); s.pose(18.1, caisse(), .45)
    for j in range(9): s.pose(18.8+.085*j, pop(430+45*j, .1), .55, -.4+.1*j)               # les colis arrivent
    s.pose(20.45, papier(.4), .6); s.pose(20.9, pop(400), .5); s.pose(21.1, pop(480), .5); s.pose(21.7, claque(), .6); s.pose(21.74, pop(360, .18), .9)
    for j in range(11): s.pose(23.38+.055*j, touche(j), .4)
    s.pose(24.58, pop(520), .7); s.pose(24.96, pop(660), .7)
    s.pose(26.12, pop(480), .7); s.pose(26.45, papier(.35), .5); s.pose(28.38, pop(620), .9); s.pose(28.5, caisse(), .7)
    return m, s

TOUT = {"annonce-ouverture": annonce_ouverture, "reel-ouverture": reel_ouverture, "v1-prenom": v1_prenom, "v2-photo-affiche-chien": v2_chien, "v2-photo-affiche-chat": v2_chat, "v3-vote": v3_vote,
        "v4-pov": v4_pov, "v5-bientot": v5_bientot, "v5-ouverture": v5_ouverture, "v6-etapes": v6_etapes}
