"""Une musique et une piste de bruitages par vidéo. Les instants viennent des fichiers source/v*.html et .js."""
import numpy as np
from outils_son import *

def basse(m, nom, plan, v=88):          # plan : [(temps de départ, note basse, quinte)]
    for b, r, q in plan: m.note(nom, b, .8, r, v); m.note(nom, b+2, .8, q, v-8)
def bat(m, b0, b1, motif):              # motif : {note: [(temps dans la mesure, force)]}
    for b in range(b0, b1, 4):
        for h, L in motif.items():
            for t, v in L: m.note("bat", b+t, .1, h, v)
K, CS, CL, SH, TB, TR, HH, HO, WB, WH = 36, 37, 39, 82, 54, 81, 42, 46, 77, 76

def v1_prenom():
    m = Morceau(11, 20, swing=.10, graine=11); s = Bruits(11)
    m.piste("pizz", 45, 104, 50); m.piste("basse", 45, 118, 64); m.piste("xylo", 13, 88, 78); m.piste("glock", 9, 78, 84, 70); m.piste("basson", 70, 74, 44); m.piste("bat", 0, 84)
    A = [("C3", "G2", ["E4", "G4", "C5"]), ("A2", "E3", ["E4", "A4", "C5"]), ("F2", "C3", ["F4", "A4", "C5"]), ("G2", "D3", ["D4", "G4", "B4"]), ("C3", "G2", ["E4", "G4", "C5"])]
    for i, (r, q, c) in enumerate(A):
        basse(m, "basse", [(4*i, r, q)]); basse(m, "basson", [(4*i, r, q)], 62)
        for b in (1, 3): m.note("pizz", 4*i+b, .3, c if (i, b) != (4, 3) else ["F4", "G4", "B4"], 80)
    m.melodie("xylo", "0:E5:.4 .5:G5:.4 1.5:C5:.4 3:E5:.4 3.5:G5:.4 4.5:A5:.4 5:E5:.4 7:C5:.4 7.5:E5:.4 8.5:F5:.4 11:A5:.4 11.5:F5:.4 12:G5:.4 14.5:D5:.4 15:F5:.4 15.5:D5:.4 16:E5:.4 16.5:G5:.4 17:C6:.8 18:A5:.4 18.5:B5:.4 19:G5:.4 19.5:B5:.4", 84)
    bat(m, 0, 20, {K: [(0, 70), (2, 60)], WB: [(1, 58), (3, 62)], SH: [(x/2, 44+12*(x % 2)) for x in range(8)]})
    P = [(.85, .14, 4, 2.35), (2.75, .085, 7, 4.15), (4.55, .11, 5, 6.0), (6.4, .075, 10, 8.35)]
    # chaque lettre joue une note : l'accord du moment monte, puis le prénom complet sonne
    G_ = [["C5", "E5", "G5", "C6"], ["A4", "C5", "E5", "A5"], ["F4", "A4", "C5", "F5"], ["G4", "B4", "D5", "G5"]]
    F_ = [["E6", "G6", "C7"], ["C6", "E6", "A6"], ["A5", "C6", "F6"], ["B5", "D6", "G6"]]
    for i, (a, p, k, e) in enumerate(P):
        for j in range(k):
            s.pose(a+j*p, touche(j), .62, -.2+.4*j/k); m.note("xylo", 0, .2, n(G_[i][j % 4])+12*(j//4 % 2), 58+3*j, t=a+j*p)
        f = a+p*(k-1)+.06; s.pose(f, pop(430), .5)
        for j, h in enumerate(F_[i]): m.note("glock", 0, 1, h, 92, t=f+.05*j)
        for j in range(k): s.pose(e+.022*j, tique(1500+90*j), .22)
        s.pose(e+.1, souffle(.45, 400, 2400), .30)
    s.pose(5.05+.3, bogue(.26), .8, -.3); s.pose(5.05+.72, bogue(.2), .8, .3)
    for j in range(3): s.pose(8.62+.14*j, pop(380+110*j), .42)
    s.pose(10.56, souffle(.3, 1800, 600), .16)
    return m, s

def _photo(m, s, prenom):
    """Bruitages communs aux deux vidéos « photo devient affiche »."""
    PAS = 242; B = lambda a, b, t: np.clip((t-a)/(b-a), 0, 1); o = lambda p: 1-(1-p)**3
    t = np.arange(0, 2.4, 1/600); y = 3*o(B(.12, .85, t))+4*o(B(.85, 1.6, t))+3*o(B(1.6, 2.35, t))
    for i in np.where(np.diff(np.floor(y*2)) > 0)[0]: s.pose(t[i], tique(1900), .30)
    for a in (.12, .85, 1.6): s.pose(a, souffle(.4, 900, 2200, .3), .16)
    s.pose(2.4, pop(560), .75); s.pose(2.62, souffle(.55, 500, 2600), .30)
    s.pose(3.95, papier(.6), .7); s.pose(4.72, crayon(.78, 4), .42)
    for j in range(len(prenom)): s.pose(5.15+.12*j, touche(j), .55)
    s.pose(5.97, crayon(.5, 6), .30)
    for j in range(5): s.pose(6.2+.08*j, pop(420+70*j, .1), .34, -.4+.2*j)
    s.pose(6.8, souffle(.85, 1600, 450), .24); s.pose(10.2, souffle(.75, 450, 2300), .28)

def v2_chien():
    m = Morceau(11.2, 20, swing=.06, graine=21); s = Bruits(11.2)
    m.piste("uke", 24, 92, 50, 35); m.piste("uke2", 24, 70, 86, 35); m.piste("basse", 32, 108); m.piste("sifflet", 78, 62, 70, 70); m.piste("glock", 9, 74, 80, 70); m.piste("bat", 0, 86)
    A = [("G2", "D2", ["D4", "G4", "B4", "G4"]), ("E2", "B2", ["E4", "G4", "B4", "E5"]), ("C3", "G2", ["E4", "G4", "C5", "E5"]), ("D3", "A2", ["D4", "F#4", "A4", "D5"]), ("G2", "D2", ["D4", "G4", "B4", "D5"])]
    for i, (r, q, c) in enumerate(A):
        basse(m, "basse", [(4*i, r, q)])
        for b, v, haut in ((0, 84, 0), (1, 92, 0), (1.5, 62, 1), (2.5, 66, 1), (3, 90, 0), (3.5, 60, 1)):
            C = ["D4", "F#4", "A4", "C5"] if i == 4 and b >= 2.5 else c
            for j, h in enumerate(C[::-1] if haut else C): m.note("uke", 0, .55, h, v-3*j, t=m.sec(4*i+b)+.011*j)
            if b in (1, 3): m.note("uke2", 4*i+b, .3, C[1:3], 60)
    m.melodie("sifflet", ".5:D5:.5 1:G5:.5 1.5:A5:.5 2:B5:1.5 4.5:B5:.5 5:A5:.5 5.5:G5:.5 6:E5:1.5 8.5:E5:.5 9:G5:.5 9.5:A5:.5 10:C6:1 11:B5:.5 11.5:G5:.5 12:A5:1 13:F#5:.5 13.5:A5:.5 14:D6:1.6 16:B5:1 17:G5:1 18:A5:.5 18.5:F#5:.5 19:D5:.8", 84)
    bat(m, 0, 20, {K: [(0, 78), (2, 68)], SH: [(x/2, 46+14*(x % 2)) for x in range(8)], TB: [(1, 40), (3, 44)]})
    for b in range(0, 20, 4):
        for k in (1, 3): s.pose(m.sec(b+k), claque(), .34, .15)
    _photo(m, s, "Biscuit")
    for j, h in enumerate(["D6", "F#6", "A6"]): m.note("glock", 0, 1, h, 92, t=7.45+.07*j)
    return m, s

def v2_chat():
    m = Morceau(11.2, 16, swing=.15, graine=22); s = Bruits(11.2)
    m.piste("rhodes", 4, 96, 56, 45); m.piste("basse", 32, 112); m.piste("vibra", 11, 82, 78, 75); m.piste("glock", 9, 58, 80, 80); m.piste("bat", 40, 74)
    A = [("F2", "C3", ["A3", "C4", "E4", "G4"]), ("E2", "B2", ["G3", "B3", "D4", "F#4"]), ("D2", "A2", ["F3", "A3", "C4", "E4"]), ("G2", "D3", ["F3", "B3", "E4", "A4"])]
    A[1] = ("E2", "B2", ["G3", "B3", "D4", "E4"])
    for i, (r, q, c) in enumerate(A):
        m.note("basse", 4*i, 1.4, r, 92); m.note("basse", 4*i+1.5, .4, r, 66); m.note("basse", 4*i+2.5, 1.2, q, 80)
        m.note("rhodes", 4*i, 1.7, c, 72); m.note("rhodes", 4*i+2.5, 1.2, c[1:], 58)
    m.melodie("vibra", ".5:A4:.5 1:C5:.5 1.5:E5:.5 2:G5:1.8 4.5:E5:.5 5:D5:.5 5.5:B4:.5 6:G4:1.8 8.5:A4:.5 9:C5:.5 9.5:D5:.5 10:F5:1 11:E5:.5 11.5:C5:.5 12:D5:1 13:B4:.5 13.5:A4:.5 14:B4:1.6", 78)
    bat(m, 0, 16, {K: [(0, 74), (2.5, 58)], 38: [(1, 52), (3, 56)], HH: [(x/2, 34+10*(x % 2)) for x in range(8)]})
    s.pose(0, craquement(11.2), .10); s.pose(0, ronron(11.2), .10)
    _photo(m, s, "Caramel")
    for j, h in enumerate(["A5", "D6", "A6"]): m.note("glock", 0, 1, h, 84, t=7.45+.09*j)
    return m, s

def v3_vote():
    m = Morceau(8.3, 16, graine=31); s = Bruits(8.3)
    m.piste("marimba", 12, 104, 70); m.piste("guitare", 25, 72, 44, 30); m.piste("basse", 33, 104); m.piste("glock", 9, 88, 80, 70); m.piste("bat", 0, 92)
    A = [("D2", ["F#4", "A4", "D5"], ["F#5", "A5", "D6"]), ("B1", ["F#4", "B4", "D5"], ["D5", "F#5", "B5"]), ("G2", ["G4", "B4", "D5"], ["D5", "G5", "B5"]), ("A2", ["E4", "A4", "C#5"], ["E5", "A5", "C#6"])]
    for i, (r, c, h) in enumerate(A):
        for b, v in ((0, 92), (1.5, 74), (2, 84), (3.5, 72)): m.note("basse", 4*i+b, .4, r, v)
        for b in (.5, 1.5, 2.5, 3.5): m.note("guitare", 4*i+b, .22, c, 70)
        for b, k, v in ((0, 0, 88), (.75, 1, 80), (1.5, 2, 92), (2.5, 1, 78), (3, 0, 82)): m.note("marimba", 4*i+b, .4, h[k], v)
    bat(m, 0, 16, {K: [(0, 92), (1, 80), (2, 90), (3, 80)], HH: [(.5, 50), (1.5, 50), (2.5, 50), (3.5, 54)], SH: [(x/2, 40) for x in range(8)]})
    for b in range(0, 16, 4):
        for k in (1, 3): s.pose(m.sec(b+k), claque(), .45, .1)
    # 1, 2, 3 petites notes pour les affiches 1, 2, 3
    for i, t0 in enumerate((.12, 1.62, 3.02)):
        for j in range(i+1): m.note("glock", 0, .8, ["A6", "F#6", "D6"][::-1][j], 100, t=t0+.12*j)
        if i: s.pose(t0-.27, souffle(.45, 500, 2600), .30); s.pose(t0+.05, crayon(.35, 2), .30)
    s.pose(4.15, souffle(.5, 500, 2600), .30)
    for j in range(2): s.pose(4.5+.13*j, papier(.3), .45, -.4+.3*j)
    for j in range(3): s.pose(4.78+.12*j, pop(420+90*j), .45, -.4+.4*j)
    for j, t0 in enumerate((5.75, 6.35, 6.95)):
        s.pose(t0, crayon(.36, 3), .55, -.4+.4*j); m.note("glock", 0, .6, ["D6", "E6", "A6"][j], 88, t=t0+.3)
    s.pose(7.62, souffle(.5, 2200, 500), .28)
    return m, s

def v4_pov():
    m = Morceau(9.9, 16, swing=.12, graine=41); s = Bruits(9.9); m.regl = dict(xylo=-9)
    m.piste("pizz", 45, 108, 56); m.piste("basson", 70, 92, 60, 30); m.piste("clarinette", 71, 78, 74, 40); m.piste("glock", 9, 84, 82, 70); m.piste("xylo", 13, 72, 80); m.piste("bat", 0, 84)
    A = [("C3", "G2", ["E4", "G4"]), ("D3", "A2", ["F4", "A4"]), ("G2", "D3", ["F4", "B4"]), ("C3", "G2", ["E4", "G4"])]
    for i, (r, q, c) in enumerate(A):
        basse(m, "basson", [(4*i, r, q)], 84)
        for b in (1, 3): m.note("pizz", 4*i+b, .3, c, 84)
        m.note("pizz", 4*i, .3, r, 88); m.note("pizz", 4*i+2, .3, q, 80)
    m.melodie("clarinette", "0:G4:.4 .5:C5:.4 1:E5:.4 1.5:D#5:.4 2:E5:.9 3.5:C5:.4 6:F5:.4 6.5:E5:.4 7:D5:.8 11:B4:.4 11.5:D5:.4 12:E5:.4 12.5:G5:.4 13:C6:.9 14:A5:.4 14.5:F5:.4 15:D5:.4 15.5:B4:.4", 80, .7)
    bat(m, 0, 16, {K: [(0, 74), (2, 62)], WB: [(1, 56), (3, 60)], WH: [(3.5, 46)], SH: [(x/2, 40+10*(x % 2)) for x in range(8)]})
    for t0 in (1.35, 2.35, 3.35, 4.35): s.pose(t0-.12, souffle(.3, 700, 2200), .18); s.pose(t0+.06, declic(), .42)
    for j in range(4): m.note("xylo", 0, .2, ["G5", "F5", "E5", "D5"][j], 74, t=1.55+.16*j)      # le chat s'en va sur la pointe des pattes
    s.pose(2.36, sifflet(.38), .34); s.pose(2.76, atchoum(), .85); m.note("bat", 0, .2, 55, 84, t=2.78)
    for j, h in enumerate(["D4", "C#4", "C4"]): m.note("basson", 0, .45, h, 88, t=3.62+.2*j)       # il boude
    for t0 in (4.62, 4.80, 5.12, 5.30): s.pose(t0, renifle(), .50)
    s.pose(5.45, souffle(.65, 500, 3000), .36); s.pose(5.93, declic(), .60)
    for j, h in enumerate(["B5", "D6", "G6", "B6"]): m.note("glock", 0, 1, h, 96, t=5.98+.06*j)
    s.pose(6.82, papier(.5), .60); s.pose(7.32, papier(.4), .50, .4)
    for j, (t0, h) in enumerate(((8.42, "E6"), (8.82, "G6"))): s.pose(t0-.3, crayon(.32, 2), .42, -.4+.8*j); m.note("glock", 0, .9, h, 96, t=t0)
    s.pose(9.35, souffle(.5, 2200, 500), .26)
    return m, s

def _enseigne(m, s, Ts, F, tours, cl):
    """Bruitages communs à « bientôt » et « ouverture » : l'enseigne se retourne, une clochette de boutique sonne."""
    for k, h in enumerate([*tours, F-.95+.12]):
        s.pose(h, souffle(.4, 600, 2400), .30); s.pose(h+.36, pop(300, .1), .40)
        if k < len(tours):
            for j, x in enumerate((cl[k]*2)[:4 if k == 0 else 2]): m.note("clochette", 0, .7, x, 98-10*j, t=h+.24+.075*j)
    s.pose(Ts[3]-.12, souffle(.6, 450, 2600), .28)
    s.pose(Ts[3]+.12, papier(.4), .55, -.4); s.pose(Ts[3]+.32, papier(.4), .55, .4); s.pose(Ts[4]+.08, papier(.45), .60)
    s.pose(Ts[5]-.12, souffle(.6, 2400, 500), .28); s.pose(Ts[5]+.3, pop(440), .5)

def v5_bientot():
    m = Morceau(8.4, 16, swing=.06, graine=51); s = Bruits(8.4)
    m.piste("guitare", 25, 92, 50, 40); m.piste("basse", 32, 104); m.piste("piano", 0, 74, 76, 50); m.piste("clochette", 9, 84, 80, 80); m.piste("bat", 0, 82)
    A = [("G2", ["G3", "D4", "G4", "B4"]), ("D2", ["A3", "D4", "F#4", "A4"]), ("E2", ["G3", "E4", "G4", "B4"]), ("C3", ["G3", "E4", "G4", "C5"])]
    for i, (r, c) in enumerate(A):
        m.note("basse", 4*i, 1.8, r, 90); m.note("basse", 4*i+2.5, 1.2, r, 74)
        for j, k in enumerate((0, 2, 1, 3, 2, 1, 3, 2)): m.note("guitare", 4*i+j/2, .9, c[k], 88 if j in (0, 3, 6) else 70)
    m.melodie("piano", "0:D5:1 1:B4:.5 1.5:D5:.5 2:G5:1.5 4:F#5:1 5:E5:.5 5.5:D5:.5 6:A4:1.5 8:B4:.5 8.5:D5:.5 9:E5:1 10:G5:1.5 12:E5:1 13:D5:.5 13.5:C5:.5 14:D5:1.5", 78)
    bat(m, 0, 16, {K: [(0, 82), (2, 70), (2.5, 58)], CS: [(1, 62), (3, 66)], SH: [(x/2, 42+12*(x % 2)) for x in range(8)]})
    _enseigne(m, s, [0, 1.8, 1.8, 3, 4.3, 5.7], 8.4, [.75, 1.75], [["D6", "B6"], ["G6", "B6"]]); return m, s

def v5_ouverture():
    m = Morceau(10, 16, swing=.05, graine=52); s = Bruits(10)
    m.piste("guitare", 25, 88, 48, 45); m.piste("basse", 32, 106); m.piste("piano", 0, 88, 74, 55); m.piste("cordes", 48, 50, 64, 70); m.piste("clochette", 9, 90, 80, 80); m.piste("bat", 0, 80)
    A = [("C3", ["G3", "C4", "E4", "G4"]), ("G2", ["G3", "B3", "D4", "G4"]), ("A2", ["A3", "C4", "E4", "A4"]), ("F2", ["A3", "C4", "F4", "A4"])]
    for i, (r, c) in enumerate(A):
        m.note("basse", 4*i, 1.8, r, 88); m.note("basse", 4*i+2, 1.6, r, 74); m.note("cordes", 4*i, 3.9, c[:3], 60)
        for j, k in enumerate((0, 1, 2, 3, 2, 1, 2, 3)): m.note("guitare", 4*i+j/2, .9, c[k], 84 if j % 4 == 0 else 68)
    m.melodie("piano", "0:E5:1 1:G5:.5 1.5:E5:.5 2:C5:1.5 4:D5:1 5:G5:.5 5.5:D5:.5 6:B4:1.5 8:C5:.5 8.5:E5:.5 9:A5:1 10:G5:1 11:E5:.8 12:F5:1 13:A5:.5 13.5:G5:.5 14:F5:.8 15:D5:.8", 82)
    bat(m, 0, 16, {K: [(0, 80), (2, 68)], CS: [(1, 54), (3, 58)], SH: [(x/2, 40+12*(x % 2)) for x in range(8)]})
    _enseigne(m, s, [0, 1.8, 3.15, 4.3, 5.5, 6.75], 10, [.75, 1.75, 3.05], [["E6", "C7"], ["G6", "C7"], ["G6", "D7"]]); return m, s

def v6_etapes():
    m = Morceau(13, 24, graine=61); s = Bruits(13); m.regl = dict(marimba=-4, flute=-2)
    m.piste("marimba", 12, 108, 56); m.piste("basse", 32, 108); m.piste("pizz", 45, 80, 78); m.piste("glock", 9, 84, 82, 70); m.piste("flute", 73, 62, 72, 60); m.piste("bat", 0, 86)
    A = [("C3", ["C4", "E4", "G4", "C5"]), ("B2", ["B3", "D4", "G4", "B4"]), ("A2", ["A3", "C4", "E4", "A4"]), ("F2", ["A3", "C4", "F4", "A4"]), ("G2", ["B3", "D4", "G4", "B4"]), ("C3", ["C4", "E4", "G4", "C5"])]
    for i, (r, c) in enumerate(A):
        m.note("basse", 4*i, .9, r, 92); m.note("basse", 4*i+1.5, .4, r, 70); m.note("basse", 4*i+2.5, .9, r, 80)
        for j, k in enumerate((0, 2, 3, 1, 2, 3, 1, 2)):
            h = c[k]
            if i == 5 and j >= 4: h = ["B3", "D4", "G4", "F4"][k]
            m.note("marimba", 4*i+j/2, .4, h, 90 if j in (0, 3, 6) else 70)
        for b in (1, 3): m.note("pizz", 4*i+b, .3, c[1:3] if (i, b) != (5, 3) else ["D4", "F4"], 70)
    m.melodie("flute", "0:G5:.9 1:E5:.4 1.5:G5:.4 2:C6:1.4 4:B5:.9 5:G5:.4 5.5:D5:.4 6:G5:1.4 8:E5:.4 8.5:A5:.4 9:C6:.9 10:B5:.4 10.5:A5:.9 12:A5:.9 13:F5:.4 13.5:A5:.4 14:C6:1.4 16:B5:.9 17:D6:.4 17.5:B5:.4 18:G5:1.4 20:C6:.9 21:G5:.4 21.5:E5:.4 22:D5:.9 23:F5:.4 23.5:D5:.4", 84)
    bat(m, 0, 24, {K: [(0, 82), (1.5, 56), (2, 72)], CS: [(1, 60), (3, 64)], SH: [(x/2, 42+12*(x % 2)) for x in range(8)]})
    Ge = [1.5, 3.65, 5.75, 8.05, 10.3]
    for i, g in enumerate(Ge[:4]):                                   # un numéro par étape
        s.pose(g-.2, souffle(.4, 500, 2400), .24); s.pose(g+.14, pop(360+80*i), .50)
        m.note("glock", 0, .8, ["C6", "D6", "E6", "A6"][i], 94, t=g+.16)
    s.pose(2.4, souffle(.4, 700, 1800), .18)
    s.pose(3.2, pop(600), .65)
    for j in range(7): s.pose(4.15+.15*j, touche(j), .62); m.note("glock", 0, .3, ["C6", "D6", "E6", "G6", "A6", "C7", "E7"][j], 52+4*j, t=4.15+.15*j)
    for j in range(2): s.pose(5.95+.14*j, papier(.35), .50, -.4+.8*j)
    s.pose(6.95, pop(600), .65); s.pose(7.1, souffle(.6, 600, 2800, .6), .30); s.pose(7.72, pop(460), .55)
    s.pose(8.02, souffle(.5, 500, 1800), .22)
    s.pose(9.35, pop(600), .65)
    for j, h in enumerate(["G5", "B5", "D6", "G6"]): m.note("glock", 0, 1, h, 100, t=9.45+.08*j)     # c'est validé
    s.pose(10.1, souffle(.7, 500, 2600), .30); s.pose(12.4, souffle(.55, 2200, 500), .22)
    return m, s

TOUT = {"v1-prenom": v1_prenom, "v2-photo-affiche-chien": v2_chien, "v2-photo-affiche-chat": v2_chat, "v3-vote": v3_vote,
        "v4-pov": v4_pov, "v5-bientot": v5_bientot, "v5-ouverture": v5_ouverture, "v6-etapes": v6_etapes}
