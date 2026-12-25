"""Musique et bruitages des vidéos n7 à n17, un style par vidéo ; mêmes outils que morceaux_n.py.
python3 morceaux_n2.py images_muettes/ [nom…] : pose le son sur les images et écrit ../../<nom>.mp4
Bruitages « type phrase mot [valeur] » : c coup, s saut, v souffle, t frappe clavier, d déclic, p pop, x crayon, b bogue, r renifle, i sifflet, k caisse, u roulement, z ronron"""
from morceaux_n import *
def fx(m, s, k, texte):
    for l in texte.split(";"):
        q, i, mot, *o = l.split(); i = int(i); rang = 0
        if "#" in mot: mot, rang = mot.split("#"); rang = int(rang)
        t = T(k, i) if mot == "-" else W(k, i, mot, rang); v = float(o[0]) if o else None
        if q == "c": choc(m, s, t, v or .8)
        elif q == "s": saut(s, t, v or 500)
        elif q == "v": s.pose(t-.14, souffle(.35, 500, 2600), .32)
        elif q == "t": [s.pose(t+.09*j, touche(j), .65) for j in range(int(v or 7))]
        elif q == "d": s.pose(t, declic(), .9)
        elif q == "p": s.pose(t, pop(v or 420), .85)
        elif q == "x": [s.pose(t+.09*j, crayon(.09, 2), .42) for j in range(int(v or 6))]
        elif q == "b": s.pose(t-.05, bogue(.28), .7)
        elif q == "r": s.pose(t, renifle(), .5); s.pose(t+.24, renifle(), .45)
        elif q == "i": s.pose(t-.32, sifflet(.32, *((1900, 500) if not v else (600, 1700))), .38)
        elif q == "k": s.pose(t+.03, caisse(), .65)
        elif q == "u": [s.pose(t-.6+.05*j, tique(1500+50*j), .42) for j in range(12)]
        elif q == "z": y = ronron(v or 3); a = np.arange(len(y)); s.pose(t, y*np.minimum(1, np.minimum(a, len(y)-a)/(.3*SR)), .5)
def morceau(k, A, instr, bat, basse, comp, chant, drop, bruits, son=basse_fm, plaq=None, muet=(), pluck_=.6, fond=None, roles={}, **o):
    """instr = (programme d'accompagnement, programme de chant) ; bat = [(frappe, pas, volume, accents)] ; comp, basse : motifs par mesure ; muet : intervalles (en temps) sans batterie ni basse."""
    m, s, N = base(k, A, **o); m.piste("compa", instr[0], 98, 56, 45); m.piste("chant", instr[1], 95, 74, 60); m.piste("glock", 9, 88, 84, 70); m.ROLES = {**m.ROLES, "compa": -7.5, "chant": -7, **roles}
    if fond: m.piste("nappe", fond, 70, 70, 60); m.ROLES["nappe"] = -11
    d = round(drop(k)/m.temps) if drop else 0; c = [(d-1.5, d)]*(d > 2)+list(muet)
    for f, pas, v, acc in bat: m.frappe(f, pas, sauf=c+([(0, d)] if f in ("kick", "ouvert", "clap") and d > 2 else []), v=v, acc=acc)
    for i in range(N):
        g = lambda x: " ".join(y for y in x.split() if not any(a <= 4*i+float(y.split(":")[0])/4 < z for a, z in c))
        if g(comp): m.clavier("compa", i, g(comp), 90, -1)
        if g(basse) and 4*i >= d-4: m.joue("basse", son, i, g(basse))
        h = chant[i % len(chant)]
        if g(h) and (i % 4 != 3 or i < 4 or 4*i > d+4): m.air("chant", i, g(h), 88)
        if g(h) and pluck_: m.joue("pluck", pluck, i, g(h), pluck_)
        if fond: m.clavier("nappe", i, "0:16", 66)
        if plaq and 4*i >= d and g(plaq): m.plaque(i, g(plaq), .8)
    if d > 2: m.drop(d, min(2, d/2))
    fx(m, s, k, bruits); n_ = len(J[k]["l"]); colis(m, s, k, n_-3); fin(m, s, k); return m, s
q4, tout = [0, 4, 8, 12], range(16)
def n7():
    """Dembow pop, steel pan, 104 : le marché du samedi matin."""
    return morceau("n7-tote", [("C2", "E5", "G5", "C6"), ("G1", "D5", "G5", "B5"), ("A1", "E5", "A5", "C6"), ("F1", "F5", "A5", "C6")], (24, 114),
        [("kick", q4, 1, None), ("snap", [3, 6, 11, 14], 1, None), ("rim", [3, 6, 11, 14], .6, None), ("shaker", tout, 1, [1, .5, .8, .5]), ("conga1", [7, 15], .8, None)], "0:0:2.5 3:0:2 6:0:2 8:0:2.5 11:0:2 14:0:2", "0:2 3:2 6:2 8:2 11:2 14:2",
        ["0:G5:2 3:E5:2 6:G5:2 8:C6:3 12:G5:2 14:A5:2", "0:B5:2 3:G5:2 6:B5:2 8:D6:4 14:B5:2", "0:C6:2 3:A5:2 6:C6:2 8:E6:3 12:D6:2 14:C6:2", "0:A5:2 3:C6:2 6:A5:2 8:F5:3 12:G5:2 14:B5:2"], lambda k: W(k, 1, "Maman"),
        "u 0 broder;x 0 broder 8;s 0 sac 560;c 1 Maman 1;s 1 Biscuit 640;p 2 tout 380;p 2 monde 440;p 2 demander 500;p 2 mais 560;p 2 Biscuit 620;v 3 -;t 3 sors 10;c 3 photos .9;s 4 chien 430;s 4 chat 500;s 4 pattes 570;t 4 brode 7;d 4 prénom", pluck_=.5, graine=77, pompe=.4)
def n8():
    """Funk malicieux, clavinet et pizzicatos, 100."""
    return morceau("n8-surnoms", [("D2", "F4", "A4", "C5"), ("G1", "F4", "B4", "D5"), ("D2", "F4", "A4", "C5"), ("Bb1", "F4", "Bb4", "D5")], (7, 45),
        [("kick", [0, 6, 8, 11], 1, None), ("clap", [4, 12], 1, None), ("snap", [4, 12], 1, None), ("hat", tout, 1, [.9, .4, .7, .5]), ("ouvert", [14], .8, None)], "0:0:1.5 3:0:1 4:0:1 6:0:1.5 8:0:1.5 10:0:1 11:0:1 14:0:1.5", "0:1 2:1 3:1 6:1 7:1 10:1 11:1 14:1",
        ["0:D6:1 2:C6:1 3:A5:1 6:F5:1 8:A5:1 10:C6:2 14:D6:1", "0:B5:1 2:G5:1 3:F5:1 6:D5:1 8:G5:1 10:B5:2 14:D6:1", "0:D6:1 2:F6:1 3:D6:1 6:C6:1 8:A5:1 10:F5:2 14:G5:1", "0:F5:1 2:Bb5:1 3:D6:1 6:F6:1 8:D6:1 10:Bb5:2 14:C6:1"], lambda k: W(k, 4, "mug"),
        "p 0 Officiellement 300;c 0 Biscuit .7;s 1 Bibou 560;i 1 Patate;c 1 Patate .8;p 1 Gros 170;b 2 aucun;p 2 aucun 260;p 2 des 220;v 3 -;d 3 t'ouvres;r 3 t'ouvres;c 3 frigo .7;i 4 mug;c 4 mug 1;t 4 son 7;c 5 Maman .7;s 5 Biscuit 640;i 6 Patate;c 6 Patate .7;s 6 hein 380;s 6 toi 460;t 7 même 12;s 7 rentre 640;v 8 -", graine=78, pompe=.35)
def n9():
    """Soul hip-hop, piano électrique et vibraphone, 96."""
    return morceau("n9-canape", [("F1", "E4", "A4", "C5"), ("E1", "D4", "G4", "B4"), ("D2", "F4", "A4", "C5"), ("G1", "F4", "B4", "D5")], (4, 11),
        [("kick", [0, 3, 10], 1, None), ("clap", [4, 12], 1, None), ("rim", [7, 15], .5, None), ("hat", range(0, 16, 2), 1, [1, .6]), ("shaker", [3, 7, 11, 15], .6, None)], "0:0:3 3:0:2 7:0:2 10:0:4", "0:3 3:4 10:5",
        ["0:C6:3 4:A5:2 7:E6:4 12:C6:3", "0:B5:3 4:G5:2 7:D6:4 12:B5:3", "0:A5:3 4:C6:2 7:F6:4 12:E6:3", "0:D6:3 4:B5:2 7:G5:4 12:A5:3"], lambda k: W(k, 3, "gagné"),
        "c 0 interdit .9;p 1 voilà#1 200;v 2 -;s 2 tête 480;s 2 non 560;u 3 gagné;c 3 gagné 1;k 3 gagné;v 4 -;s 4 mur 520;v 5 -;c 5 toile .8;s 5 prénom 620;v 6 -;p 6 toile 420;s 6 tendue 360;p 6 cadre 500;p 6 quoi 580;d 7 oui;s 7 oui 660", son=basse_onde, graine=79, pompe=.35, swing=.16)
def n10():
    """Bossa-pop, guitare nylon et flûte, 98 ; ronron sur « dormir »."""
    return morceau("n10-resolutions", [("C2", "E4", "G4", "B4"), ("A1", "E4", "G4", "C5"), ("D2", "F4", "A4", "C5"), ("G1", "F4", "A4", "B4")], (24, 73),
        [("kickdoux", [0, 6, 8, 14], 1, None), ("rim", [0, 3, 6, 10, 12], .9, None), ("shaker", tout, 1, [1, .4, .7, .4]), ("snap", [4, 12], .8, None), ("conga2", [7, 15], .7, None)], "0:0:4 6:0:2 8:0:4 14:0:2", "0:2 3:2 6:2 10:2 12:2",
        ["0:G5:3 4:B5:2 6:E6:4 12:D6:2 14:B5:2", "0:C6:4 6:A5:2 8:G5:5", "0:A5:3 4:C6:2 6:F6:4 12:E6:2 14:C6:2", "0:B5:4 6:A5:2 8:D6:5"], lambda k: W(k, 5, "toi"),
        "s 0 quatre 480;c 0 résolutions .8;z 1 dormir 2.4;d 1 dormir;v 2 -;s 2 mais 420;s 2 ailleurs 360;v 3 -;c 3 réveiller .6;u 3 matin;u 3 cinq;p 4 rien 200;c 4 parfait .9;v 5 -;t 5 Sortir 9;s 5 Sortir 540;s 6 photo 480;c 6 mug .9;v 7 -;u 7 cinq;s 7 souris 640", son=basse_onde, graine=80, pompe=.3)
def n11():
    """House de défilé, 122 : basse ronde, nappes de cordes, appareils photo."""
    return morceau("n11-defile", [("A1", "E5", "A5", "C6"), ("A1", "E5", "G5", "C6"), ("F1", "F5", "A5", "C6"), ("G1", "D5", "G5", "B5")], (1, 48),
        [("kick", q4, 1, None), ("clap", [4, 12], 1, None), ("ouvert", [2, 6, 10, 14], 1, None), ("hat", tout, .9, [.7, .4, .6, .5]), ("conga1", [3, 11], .7, None)], "0:0:1 2:0:1.5 6:0:1.5 8:0:1 10:0:1.5 14:0:1.5", "2:2 5:1 8:2 11:1 14:2",
        ["0:E6:4 6:C6:2 8:A5:4 14:B5:2", "0:C6:4 6:G5:2 8:E5:6", "0:F6:4 6:C6:2 8:A5:4 14:C6:2", "0:D6:4 6:B5:2 8:G5:4 12:B5:3"], lambda k: W(k, 1, "premier"),
        "i 0 bandana;c 0 bandana .7;s 0 maintenant 420;i 0 mannequin;c 0 mannequin .9;v 1 -;c 1 pattes .8;d 1 Un;d 1 classique;v 2 -;c 2 étoiles .8;d 2 Monsieur;d 2 signe;d 2 d'autographes;v 3 -;c 3 rayures .8;d 3 Oh;d 3 quelle;d 3 allure;v 4 -;x 4 prénom 7;s 4 juste 620;v 5 -;p 5 trois 380;p 5 tailles 460;x 5 mesure 8;s 6 pattes 440;s 6 étoiles 520;s 6 rayures 600", plaq="2:1.5 6:1.5 10:1.5 14:1.5", graine=81, pompe=.6)
def n12():
    """Disco-funk, guitare et cuivres, 112."""
    return morceau("n12-team", [("E1", "D5", "G5", "B5"), ("A1", "C#5", "G5", "A5"), ("D2", "D5", "F#5", "A5"), ("B1", "D5", "F#5", "B5")], (27, 61),
        [("kick", q4, 1, None), ("clap", [4, 12], 1, None), ("ouvert", [2, 6, 10, 14], 1, None), ("hat", tout, .9, [.8, .4, .6, .4]), ("conga2", [3, 6, 11], .6, None)], "0:0:1.5 3:0:1 4:0:1.5 7:0:1 8:0:1.5 11:0:1 12:0:1.5 14:0:1.5", "0:1 2:1 3:1 6:1 8:1 10:1 11:1 14:1",
        ["0:B5:2 3:D6:2 6:B5:2 10:G5:2 12:A5:3", "0:A5:2 3:C#6:2 6:E6:2 10:C#6:2 12:A5:3", "0:F#5:2 3:A5:2 6:D6:2 10:F#6:2 12:E6:3", "0:D6:2 3:B5:2 6:F#5:2 10:A5:2 12:B5:3"], lambda k: W(k, 1, "fête"),
        "s 0 t'adore 620;v 0 chat;b 0 tolère;p 0 tolère 160;c 1 fête .9;r 1 même;i 1 poubelles;c 1 poubelles .7;v 2 -;z 2 vu 2;p 2 fiche 200;v 3 -;s 3 cœur 600;v 3 chat;i 3 chaise;c 3 chaise .7;v 4 -;c 4 affiche .9;s 4 sont 560;c 5 Biscuit .7;c 5 Caramel .7;v 6 -;s 6 chien 480;s 6 chat 560;t 6 Dis 14", roles={"chant": -9}, graine=82, pompe=.5)
def n13():
    """Reggae-swing de bistrot, accordéon et contretemps, 106."""
    return morceau("n13-duo", [("C2", "E4", "G4", "C5"), ("A1", "E4", "A4", "C5"), ("D2", "F4", "A4", "D5"), ("G1", "F4", "G4", "B4")], (24, 21),
        [("kickdoux", [0, 8], 1, None), ("kick", [0, 8], .6, None), ("snap", [4, 12], 1, None), ("clap", [4, 12], .6, None), ("hat", range(0, 16, 2), 1, [.6, 1]), ("shaker", tout, .7, [1, .4, .7, .4])], "0:0:3 4:0:2 8:0:3 11:0:1.5 14:0:2", "2:1.2 6:1.2 10:1.2 14:1.2",
        ["0:G5:2 2:C6:2 4:E6:3 8:D6:2 10:C6:2 12:A5:3", "0:C6:2 2:A5:2 4:E5:3 8:A5:2 10:C6:2 12:E6:3", "0:F6:2 2:E6:2 4:D6:3 8:A5:2 10:D6:2 12:F6:3", "0:D6:2 2:B5:2 4:G5:3 8:B5:2 10:D6:2 12:G5:3"], lambda k: W(k, 5, "paix"),
        "s 0 maman 480;s 0 papa 420;b 1 Attention;c 1 ça .5;c 1 se .6;c 1 disputer .9;v 2 -;p 2 friandise 420;p 2 dans 480;c 2 poche .6;v 3 -;t 3 fait 12;c 3 balades .6;b 4 lui;i 4 facteur;c 4 facteur 1;k 4 facteur;c 5 paix .9;c 5 chacun .7;v 6 -;s 6 Maman 520;s 6 Papa 460;v 7 -;s 7 mamans 500;s 7 papas 560", graine=83, pompe=.35, swing=.14)
def n14():
    """Pop lumineuse, célesta et piano, 114."""
    return morceau("n14-cadeau", [("D2", "F#5", "A5", "D6"), ("B1", "F#5", "B5", "D6"), ("G1", "G5", "B5", "D6"), ("A1", "E5", "A5", "C#6")], (0, 8),
        [("kick", q4, 1, None), ("clap", [4, 12], 1, None), ("snap", [4, 12], 1, None), ("hat", tout, .9, [.8, .4, .7, .4]), ("shaker", tout, .8, [1, .5, .8, .5])], "0:0:2 3:0:2 6:0:2 8:0:2 11:0:2 14:0:1.5", "0:2 3:2 6:2 10:2 12:2",
        ["0:A5:2 2:D6:2 4:F#6:2 8:E6:2 10:D6:2 12:A5:3", "0:B5:2 2:D6:2 4:F#6:2 8:D6:2 10:B5:2 12:F#5:3", "0:B5:2 2:D6:2 4:G6:2 8:F#6:2 10:D6:2 12:B5:3", "0:C#6:2 2:E6:2 4:A6:2 8:G6:2 10:E6:2 12:C#6:3"], lambda k: W(k, 1, "cadeau"),
        "p 0 Elle 420;p 0 parle 480;p 0 son 420;p 0 chien 480;p 0 parler 360;c 0 enfants .7;s 1 trouvé 440;s 1 son 500;c 1 cadeau 1;c 2 affiche .8;s 2 chien 600;c 3 mug .8;s 3 Biscuit 640;v 4 -;t 4 prénom 7;c 4 photo .7;d 4 photo;v 5 -;p 5 demandes 380;p 5 l'air 330;p 5 rien 480;d 6 oui;s 6 oui 660", fond=48, graine=84, pompe=.45)
def n15():
    """Électro-funk, 118 : déclics d'appareil photo, tout s'arrête sur la photo noire."""
    k = "n15-photo"; b = 60/J[k]["bpm"]; a = W(k, 3, "sombre")/b; z = W(k, 4, "oui")/b
    return morceau(k, [("G1", "F4", "Bb4", "D5"), ("Eb2", "G4", "Bb4", "D5"), ("Bb1", "F4", "Bb4", "D5"), ("F1", "F4", "A4", "C5")], (7, 80),
        [("kick", q4, 1, None), ("clap", [4, 12], 1, None), ("ouvert", [2, 6, 10, 14], .9, None), ("hat", tout, 1, [.8, .5, .6, .5]), ("rim", [3, 6, 11], .6, None)], "0:0:1 1:0:1 3:0:1.5 6:0:1.5 8:0:1 10:0:1.5 13:0:1 14:0:1.5", "0:1 3:1 6:1 7:1 10:1 12:1 14:1",
        ["0:D6:2 3:Bb5:1 4:G5:2 8:Bb5:2 11:D6:1 12:F6:2", "0:Eb6:2 3:D6:1 4:Bb5:2 8:G5:2 11:Bb5:1 12:D6:2", "0:F6:2 3:D6:1 4:Bb5:2 8:D6:2 11:F6:1 12:D6:2", "0:C6:2 3:A5:1 4:F5:2 8:A5:2 11:C6:1 12:D6:2"], lambda k: W(k, 5, "boum"),
        "d 0 gâche;d 0 les;c 0 photos .7;d 0 photos;v 1 -;b 1 floue;c 1 floue .5;v 2 -;b 2 oreille;c 2 oreille .5;v 3 -;b 3 sombre;p 3 où 200;c 4 oui 1;s 4 Nette 480;s 4 lumineuse 540;s 4 yeux 600;t 5 ajoute 7;c 5 boum 1;s 5 grande 420;v 6 -;p 6 On 460;s 6 avant 540", muet=[(a, z)], roles={"chant": -11}, graine=85, pompe=.55)
def n16():
    """Tendre et joyeux, guitare, piano et glockenspiel, 90 ; la batterie arrive sur « Aujourd'hui »."""
    return morceau("n16-adoption", [("G1", "D5", "G5", "B5"), ("D2", "D5", "F#5", "A5"), ("E2", "E5", "G5", "B5"), ("C2", "E5", "G5", "C6")], (24, 0),
        [("kick", [0, 6, 8], 1, None), ("clap", [4, 12], .8, None), ("snap", [4, 12], 1, None), ("shaker", tout, .9, [1, .4, .7, .4]), ("hat", range(0, 16, 2), .7, [.7, 1])], "0:0:5 6:0:2 8:0:5 14:0:2", "0:3 3:3 6:2 8:3 11:3 14:2",
        ["0:B5:3 4:D6:3 8:G6:4 12:D6:3", "0:A5:3 4:D6:3 8:F#6:4 12:D6:3", "0:G5:3 4:B5:3 8:E6:4 12:D6:3", "0:C6:3 4:E6:3 8:G6:3 12:E6:3"], lambda k: W(k, 2, "Aujourd'hui"),
        "p 0 dormait 260;s 1 peur 420;c 1 l'aspirateur .5;c 2 Aujourd'hui .9;p 2 toi 420;b 2 bord;v 3 -;s 3 monde 600;v 4 -;s 4 affiche-le 520;s 5 photo 460;t 5 prénom 7;c 5 voilà 1;s 5 chez 640;v 6 -;p 6 imprimée 440;p 6 rien 520;v 7 -", fond=48, son=basse_onde, graine=86, pompe=.3)
def n17():
    """Électro-swing de boutique, piano et clarinette, 120 : une clochette de porte à l'ouverture, un tiroir-caisse à chaque prix."""
    k = "n17-chez-biscuit"; COUPES[k] = W(k, 9, "sur")-.18
    m, s = morceau(k, [("C2", "E5", "G5", "A5"), ("A1", "C#5", "G5", "A5"), ("D2", "F5", "A5", "C6"), ("G1", "F5", "G5", "B5")], (0, 71),
        [("kick", q4, 1, None), ("clap", [4, 12], 1, None), ("snap", [4, 12], 1, None), ("ouvert", [2, 6, 10, 14], .9, None), ("hat", tout, .8, [.7, .3, .6, .5]), ("rim", [7, 15], .5, None)], "0:0:2 4:0:2 6:0:1.5 8:0:2 12:0:2 14:0:1.5", "2:1.2 6:1.2 10:1.2 14:1.2",
        ["0:G5:2 2:A5:1 3:C6:3 8:E6:2 10:C6:1 11:A5:3", "0:G5:2 2:A5:1 3:C#6:3 8:E6:3 12:G5:2 14:A5:2", "0:F6:2 2:D6:1 3:A5:3 8:C6:2 10:A5:1 11:F5:3", "0:G5:2 2:B5:1 3:D6:3 8:F6:3 12:D6:2 14:B5:2"], lambda k: W(k, 1, "tête"),
        "c 0 boutique .8;s 0 ouvert 560;s 1 vend 380;s 1 quoi 460;c 1 tête 1;p 1 tête 640;v 2 -;c 2 mug .5;v 3 -;c 3 affiche .5;v 4 -;c 4 bandana .5;s 4 nom 620;v 5 -;t 5 payé 8;s 5 mon 480;v 6 -;s 6 brodé 560;u 6 euros;c 6 euros .9;k 6 euros;v 7 -;s 7 Normal 420;c 7 croquettes .6;b 8 mais;p 8 le 260;c 8 chat .8;v 9 -;s 9 préféré 640", graine=87, pompe=.5, swing=.2)
    s.pose(.02, pop(980, .5), .5); s.pose(.16, pop(1310, .6), .45)          # clochette de la porte
    for l, x in ((2, "22"), (3, "23"), (4, "24"), (5, "20")): t = W(k, l, x)+.12; choc(m, s, t, .85); s.pose(t+.04, caisse(), .7)
    for i in range(10): s.pose(T(k, 7)-.05+.085*i, pop(360+45*i), .55)
    for i in range(14): s.pose(W(k, 7, "payé")+.25+.07*i, pop(200+(i*7 % 5)*40, .05), .35)
    return m, s
so.CREUX = {k: .77 for k in J}
so.TOUT = {"n7-tote": n7, "n8-surnoms": n8, "n9-canape": n9, "n10-resolutions": n10, "n11-defile": n11, "n12-team": n12, "n13-duo": n13, "n14-cadeau": n14, "n15-photo": n15, "n16-adoption": n16, "n17-chez-biscuit": n17}
if __name__ == "__main__":
    so.IMG = pathlib.Path(sys.argv[1])
    with ProcessPoolExecutor(4) as ex: print(*ex.map(so.un, sys.argv[2:] or so.TOUT), sep="\n")
    for n in sys.argv[2:] or so.TOUT: (so.V/f"{n}.mp4").write_bytes((so.TMP/f"{n}.mp4").read_bytes())
