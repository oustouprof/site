"""Musique et bruitages des vidéos n1 à n4 (photos réalistes). python3 morceaux_n.py images_muettes/ [nom…] : pose le son sur les images et écrit ../../<nom>.mp4
Voix : phrases déjà enregistrées « sien » et « affiche » (Chloé). Montages calés sur la mesure : B = durée d'une mesure."""
import sys, pathlib, subprocess
from concurrent.futures import ProcessPoolExecutor
import morceaux as mo; from morceaux import *
import sonoriser as so
for k in ("n1-bandana", "n3-maman", "n4-photo"): PHRASE[k] = "sien"
PHRASE["n2-chat"] = "affiche"
def fin(m, s, mes, nom): B = 4*m.temps; mo._vente(m, s, mes*B, nom)
def accent(m, s, t, i=0):
    s.pose(t-.12, souffle(.3, 600, 2800, .5), .35); s.pose(t, pop(430+40*i), .8)
    for j in range(3): m.sync(t+.05*j, 1+j, 96, .8)
def n1():
    """Afro house joyeuse, 116. Le premier bandana arrive avec le drop."""
    A = [("F1", "C5", "E5", "A5"), ("D2", "C5", "F5", "A5"), ("Bb1", "D5", "F5", "A5"), ("C2", "C5", "E5", "G5")]; B = 240/116
    m = Prod(4*B, 4, A, suite=(0, 1, 2, 3), graine=71, pompe=.55); s = Bruits(m.d); m.piste("marimba", 12, 100, 54); m.piste("glock", 9, 90, 84, 70); m.piste("guitare", 27, 90, 40, 30)
    c = [(0, 4)]
    m.frappe("kick", [0, 4, 8, 12], sauf=c); m.frappe("clap", [4, 12], sauf=c); m.frappe("shaker", range(16), acc=[1, .5, .8, .5]); m.frappe("conga1", [3, 10], v=.9); m.frappe("conga2", [6, 13, 15], v=.8); m.frappe("ouvert", [2, 6, 10, 14], [1, 2, 3]); m.frappe("rim", [3, 6, 12], [0])
    for i, h in enumerate(["0:C6:2 3:A5:2 6:F5:2 8:G5:2 11:A5:2", "0:A5:2 3:C6:2 6:D6:3 10:C6:1 11:A5:2 14:F5:2", "0:F5:2 3:A5:2 6:D6:2 8:C6:2 11:A5:2 14:G5:2", "0:G5:2 3:E5:2 6:G5:2 8:C6:3 12:D6:2 14:E6:2"]):
        m.air("marimba", i, h, 100); m.clavier("guitare", i, "3:1 7:1 11:1 15:1", 80, -1); m.joue("basse", basse_fm, i, "0:0:2 3:0:1.5 7:0:2 10:0:2 14:0:1.5" if i else "0:0:3"); 
        if i: m.plaque(i, "2:1 6:1 10:1 14:1", .8)
    m.drop(4, 2)
    for k, t in enumerate((1, 2, 2.5)): accent(m, s, t*B, k)
    for j in range(3): s.pose(3*B+.05+.12*j, pop(420+110*j), .8)
    fin(m, s, 4, "n1-bandana"); return m, s
def n2():
    """Lo-fi feutré, 84, avec un ronronnement : il dort."""
    A = [("D2", "F4", "A4", "C5", "E5"), ("G1", "F4", "B4", "D5"), ("C2", "E4", "G4", "B4", "D5")]; B = 240/84
    m = Prod(3*B, 3, A, suite=(0, 1, 2), swing=.18, graine=72, pompe=.35, kick=-7, hat=-16); s = Bruits(m.d); m.piste("rhodes", 4, 100, 60, 50); m.piste("vibra", 11, 90, 80, 70); m.piste("glock", 9, 80, 84, 70)
    m.frappe("kickdoux", [0, 7, 10]); m.frappe("snap", [4, 12], v=.9); m.frappe("rim", [4, 12], v=.4); m.frappe("hat", range(0, 16, 2), acc=[.8, .5]); m.frappe("shaker", [3, 7, 11, 15], v=.5)
    for i, h in enumerate(["0:A5:3 4:C6:2 7:E6:4 12:D6:2 14:C6:2", "0:B5:4 6:A5:2 8:F5:4 14:G5:2", "0:G5:3 4:B5:2 7:D6:5 13:B5:3"]): m.air("vibra", i, h, 84); m.clavier("rhodes", i, "0:6 7:3 10:5", 84); m.joue("basse", basse_onde, i, "0:0:5 7:0:2.5 10:0:4")
    y = ronron(round(3*B, 3)); y *= np.minimum(1, np.minimum(np.arange(len(y)), len(y)-np.arange(len(y)))/(.3*SR)); s.pose(0, y, .75)
    for k in (.5, 1.5, 2.5): s.pose(k*B, pop(330), .5)
    for k in (1, 2): s.pose(k*B-.15, papier(.4), .7); accent(m, s, k*B, k)
    fin(m, s, 3, "n2-chat"); return m, s
def n3():
    """Disco pop, 110."""
    A = [("G1", "D5", "G5", "B5"), ("E2", "D5", "G5", "B5"), ("C2", "E5", "G5", "B5"), ("D2", "D5", "F#5", "A5")]; B = 240/110
    m = Prod(4*B, 4, A, suite=(0, 1, 2, 3), graine=73, pompe=.45); s = Bruits(m.d); m.piste("piano", 1, 100, 60, 45); m.piste("guitare", 27, 95, 36, 30); m.piste("glock", 9, 90, 84, 70); m.piste("cordes", 48, 80, 80, 60); m.ROLES = {**m.ROLES, "cordes": -9}
    c = [(0, 3.9)]
    m.frappe("kick", [0, 4, 8, 12], sauf=c); m.frappe("clap", [4, 12]); m.frappe("ouvert", [2, 6, 10, 14], sauf=c); m.frappe("hat", range(16), acc=[.8, .4, .5, .4])
    for i in range(4):
        m.clavier("guitare", i, "0:1 2:1 3:1 6:1 7:1 10:1 11:1 14:1", 84, -1); m.clavier("piano", i, "0:3 6:2 10:3", 90, -1)
        m.joue("basse", basse_fm, i, "0:0:1.5 2:0:1.5 4:0:1.5 6:0:1.5 8:0:1.5 10:0:1.5 12:0:1.5 14:0:1.5" if i else "0:0:3 8:0:3"); 
    for i, h in enumerate(["0:D6:3 4:B5:3 8:D6:2 10:E6:2 12:D6:4", "0:B5:3 4:G5:3 8:B5:2 10:D6:2 12:B5:4", "0:C6:3 4:E6:3 8:G6:4 12:E6:4", "0:F#6:3 4:D6:3 8:A5:2 10:B5:2 12:D6:4"]): m.air("cordes", i, h, 86); m.joue("pluck", pluck, i, h, .6)
    m.drop(4, 2)
    for k in (1, 2, 3): accent(m, s, k*B, k)
    s.pose(.05, renifle(), .5); s.pose(.3, renifle(), .5); fin(m, s, 4, "n3-maman"); return m, s
def n4():
    """House légère, 112. L'appareil photo lance le drop."""
    A = [("A1", "E5", "A5", "C6"), ("F1", "E5", "A5", "C6"), ("C2", "E5", "G5", "C6"), ("G1", "D5", "G5", "B5")]; B = 240/112
    m = Prod(4*B, 4, A, suite=(0, 1, 2, 3), graine=74, pompe=.6); s = Bruits(m.d); m.piste("piano", 0, 100, 58, 45); m.piste("glock", 9, 90, 84, 70); m.piste("xylo", 13, 90, 78)
    c = [(0, 4)]
    m.frappe("kick", [0, 4, 8, 12], sauf=c); m.frappe("clap", [4, 12], [1, 2, 3]); m.frappe("snap", [4, 12], [0]); m.frappe("hat", range(16), acc=[.7, .4, .9, .4], sauf=c); m.frappe("rim", [3, 6, 11, 14], v=.7)
    for i in range(4): m.clavier("piano", i, "0:2 3:2 6:3 10:2 12:3", 94, -1); m.joue("basse", basse_fm, i, "0:0:2 3:0:2 6:0:2 10:0:2 13:0:1.5" if i else "0:0:4"); i and m.plaque(i, "2:1.5 6:1.5 10:1.5 14:1.5", .8)
    for i, h in enumerate(["0:E6:2 3:C6:2 6:A5:3 10:C6:2 12:E6:3", "0:F6:2 3:E6:2 6:C6:3 10:A5:2 12:C6:3", "0:G6:2 3:E6:2 6:C6:3 10:E6:2 12:G6:3", "0:D6:2 3:B5:2 6:G5:3 10:B5:2 12:D6:3"]): m.air("xylo", i, h, 84); m.joue("pluck", pluck, i, h, .7)
    m.drop(4, 1.5); s.pose(B-.6, declic(), 1)
    for k, t in enumerate((1, 2, 2.5, 3)): accent(m, s, t*B, k)
    s.pose(3*B+1.05, pop(620), .9); fin(m, s, 4, "n4-photo"); return m, s
so.TOUT = {"n1-bandana": n1, "n2-chat": n2, "n3-maman": n3, "n4-photo": n4}
if __name__ == "__main__":
    so.IMG = pathlib.Path(sys.argv[1])
    with ProcessPoolExecutor(4) as ex: print(*ex.map(so.un, sys.argv[2:] or so.TOUT), sep="\n")
    for n in sys.argv[2:] or so.TOUT: (so.V/f"{n}.mp4").write_bytes((so.TMP/f"{n}.mp4").read_bytes())
