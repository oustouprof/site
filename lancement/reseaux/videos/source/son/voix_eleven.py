"""Voix enthousiaste des vidéos n1 à n5 : Chloé (ElevenLabs, eleven_v4), jouée grâce aux indications entre crochets (elles ne sont pas lues).
python3 voix_eleven.py credits             : crédits restants
python3 voix_eleven.py dire <graine> [nom…] : enregistre voix/brut/<nom>-<graine>.mp3 et .json (consomme environ 550 crédits par vidéo ; la clé est ajoutée par le réseau de l'environnement « Default »)
python3 voix_eleven.py monter              : pose les prises choisies (PRISE) sur le tempo ; écrit voix/<nom>.mp3, voix/n.json et ../voix-n.js"""
import sys, json, re, math, base64, subprocess, pathlib
ICI = pathlib.Path(__file__).resolve().parent; D = ICI/"voix"; B = D/"brut"; VOIX = "Hy28BjVfgieDVMiyQpQe"
FIN = "[excited] Et moins dix pour cent, avec le code BIENVENUE dix !"
S = {
"n1-bandana": ["[excited] Stop ! Regarde cette bouille !", "Il est parfait ! [playful] Enfin… presque.", "[excited] Et boum ! Son bandana, avec son prénom dessus !", "[excited] Des petites pattes…", "des étoiles…", "ou des rayures !", "[laughs] Au parc, tout le monde va connaître son prénom !", "[warmly] Il est fait à la demande, rien que pour lui.", "[excited] Et la livraison est incluse !", "[excited] Commande le sien sur atelier petite truffe, point F R !", FIN],
"n2-chat": ["[whispers] Chut… il dort.", "[playful] Ce matin, il dormait. Ce midi, il dormait.", "[mischievously] Alors je l'ai mis au mur.", "[laughs] Il dort toujours !", "[excited] Je l'ai mis sur mon mug ! Il dort encore !", "[excited] Sa photo, son prénom… et tout le monde craque !", "[warmly] Tu valides l'aperçu avant l'impression.", "[excited] Et la livraison est incluse !", "[excited] Commande la sienne sur atelier petite truffe, point F R !", FIN],
"n3-maman": ["[playful] Toi aussi, tu lui dis : viens voir maman ?", "[excited] Alors ce mug, il est pour toi !", "[excited] Maman de Moka !", "Maman de Caramel !", "Maman de Pixel !", "[excited] Toi, tu écris son prénom, et c'est tout !", "[warmly] Chaque matin, ton café te fera sourire.", "[excited] Et il existe aussi en duo, avec papa !", "[excited] Et la livraison est incluse !", "[excited] Commande le tien sur atelier petite truffe, point F R !", FIN],
"n4-photo": ["[surprised] Mille photos de lui dans ton téléphone… et zéro au mur ?", "[excited] Choisis la plus belle !", "[excited] On ajoute son prénom… et hop, une affiche !", "[excited] Une toile !", "Ou ton mug du matin !", "[warmly] Tu reçois un aperçu. Tu dis oui, et on l'imprime !", "[excited] Rien que pour toi, livraison incluse !", "[excited] Commande la sienne sur atelier petite truffe, point F R !", FIN],
"n5-tarifs": ["[excited] Stop, stop, stop ! J'ai une super nouvelle !", "[shouting] On a changé nos prix !", "[excited] Le bandana, avec son prénom ? Vingt-neuf euros quatre-vingt-dix !", "[excited] Le mug, avec sa photo ? Vingt-neuf euros quatre-vingt-dix aussi !", "[amazed] Sa toile, à accrocher au mur ? Cinquante-quatre euros quatre-vingt-dix !", "[excited] Et le coffret cadeau, affiche et mug ? Cinquante-sept euros quatre-vingt-dix !", "[laughs] Et attends… la livraison est incluse !", "[playful] Alors, tu craques pour lequel ?", "[excited] Allez, fonce sur atelier petite truffe, point F R !", FIN],
"n6-lemon": ["[excited] Stop ! Regarde cette petite bouille !", "[warmly] Lui, c'est Lémone. [laughs] Et il existe pour de vrai !", "[playful] Une photo toute simple, prise à la maison…", "[excited] On ajoute son prénom…", "[amazed] Et boum ! Son affiche !", "[excited] Au mur, il est trop beau !", "[laughs] Et sur le mug du matin ? À croquer !", "[playful] Et le tien, il s'appelle comment ?", "[warmly] Tu reçois un aperçu. Tu dis oui, et on l'imprime !", "[excited] Et la livraison est incluse !", "[excited] Commande la sienne sur atelier petite truffe, point F R !", FIN],
}
PRISE = {"n6-lemon": 21, "n4-photo": 21, "n5-tarifs": 21}                      # graine choisie par vidéo (7 par défaut)
BPM = {"n1-bandana": 116, "n2-chat": 84, "n3-maman": 110, "n4-photo": 112, "n5-tarifs": 126, "n6-lemon": 118}
RESP = {"n2-chat": {1: .2}, "n3-maman": {3: .22, 5: .15}, "n5-tarifs": {2: .6, 7: .1}}   # respiration ajoutée avant une phrase
CHIFFRES = [("Vingt-neuf euros quatre-vingt-dix", "29,90\u00a0€"), ("Cinquante-quatre euros quatre-vingt-dix", "54,90\u00a0€"), ("Cinquante-sept euros quatre-vingt-dix", "57,90\u00a0€")]
def phrases(n, g):
    """Lignes de la prise : [(début, fin, [[mot, début, fin]…])…], indications retirées."""
    a = json.loads((B/f"{n}-{g}.json").read_text()); C = a["characters"]; A = a["character_start_times_seconds"]; Z = a["character_end_times_seconds"]; tout = "".join(C)
    ou = []; k = 0
    for i, c in enumerate(C): ou += [i]*len(c)
    R = []; pos = 0
    for l in S[n]:
        d = tout.index(l, pos); pos = d+len(l); M = []; t = re.sub(r"\[[^\]]*\]", lambda m: " "*len(m[0]), l)
        for m in re.finditer(r"\S+", t):
            w = m[0]
            if re.fullmatch(r"[!?:…]+", w): M[-1][0] += "\u00a0"+w; continue
            u = [ou[d+j] for j in range(m.start(), m.end()) if re.match(r"[\w'’-]", t[j])]; M.append([w, A[u[0]], Z[u[-1]]])
        for x, y in CHIFFRES:
            N = len(x.split()); 
            for i in range(len(M)-N+1):
                if " ".join(q[0].split("\u00a0")[0] for q in M[i:i+N]) == x: M[i:i+N] = [[y+M[i+N-1][0][len(x.split()[-1]):], M[i][1], M[i+N-1][2]]]; break
        R.append((M[0][1], M[-1][2], M))
    return R
def monter(noms=None):
    import numpy as np, soundfile as sf
    J = {}; SR = 44100
    for n in noms or S:
        g = PRISE.get(n, 7); b = 60/BPM[n]; x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(B/f"{n}-{g}.mp3"), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32); P = phrases(n, g)
        x = x/np.sqrt((x[np.abs(x) > .03]**2).mean())*.13; y = np.zeros(SR*70, np.float32); R = []; t = .08
        h = SR//200; niv = np.array([np.abs(x[i:i+h]).max() for i in range(0, len(x)-h, h)])
        coupe = [0]                 # on coupe au plus calme entre deux phrases
        for i in range(1, len(P)):
            u, v = P[i-1][1]-.08, P[i][0]+.08; k0 = max(0, round(u*200)); k1 = max(k0+1, round(v*200)); f = np.convolve(niv, np.ones(5)/5, "same")[k0:k1]; coupe.append((k0+int(np.argmin(f)))/200)
        coupe.append(len(x)/SR)
        for i, (d, f, M) in enumerate(P):
            d0 = max(coupe[i], d-.12); f0 = min(coupe[i+1], f+.35)
            if i: t = max(math.ceil((t+RESP.get(n, {}).get(i, 0)+.05)/(b/2))*b/2, .0)
            s = x[round(d0*SR):round(f0*SR)].copy(); r = min(220, len(s)//2); s[:r] *= np.linspace(0, 1, r); s[-r*3:] *= np.linspace(1, 0, r*3); dec = t-d; k = round((d0+dec)*SR)
            if k < 0: s = s[-k:]; k = 0
            y[k:k+len(s)] += s; W = [[w, round(p+dec, 3), round(q+dec, 3)] for w, p, q in M]; R.append(dict(t=round(t, 3), fin=round(f+dec, 3), m=W)); t = f+dec
        fin = R[-1]["fin"]; D = math.ceil((fin+.75)/(4*b))*4*b; y = y[:round(D*SR)]; tmp = f"/tmp/voix-{n}.wav"; sf.write(tmp, y, SR)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-b:a", "192k", str(ICI/"voix"/f"{n}.mp3")], check=True)
        J[n] = dict(duree=round(D, 4), bpm=BPM[n], l=R); print(n, "prise", g, round(D, 2), "s, la voix finit à", fin)
        print("  ", " ".join(f"{w}@{a}" for r in R for w, a, _ in r["m"]))
    (ICI.parent/"voix-n.js").write_text("/* écrit par son/voix_eleven.py : instants de chaque mot de la voix, en secondes */\nwindow.VN="+json.dumps(J, ensure_ascii=False)+";\n"); (ICI/"voix"/"n.json").write_text(json.dumps(J, ensure_ascii=False))
def api(chemin, corps=None):
    r = subprocess.run(["curl", "-sS", "-m", "90", "https://api.elevenlabs.io/v1/"+chemin, "-H", "xi-api-key: placeholder"]+(["-H", "content-type: application/json", "-d", json.dumps(corps)] if corps else []), capture_output=True, text=True, check=True); return json.loads(r.stdout)
def dire(graine, noms):
    B.mkdir(exist_ok=True)
    for n in noms:
        for stab in (.3, .5):
            r = api(f"text-to-speech/{VOIX}/with-timestamps?output_format=mp3_44100_128", dict(text=" ".join(S[n]), model_id="eleven_v4", language_code="fr", seed=graine, voice_settings=dict(stability=stab, similarity_boost=.8)))
            if "audio_base64" in r: break
            print(n, "erreur", json.dumps(r)[:400])
        else: sys.exit(1)
        (B/f"{n}-{graine}.mp3").write_bytes(base64.b64decode(r["audio_base64"])); (B/f"{n}-{graine}.json").write_text(json.dumps(r["alignment"], ensure_ascii=False)); print(n, graine, "stabilité", stab, "durée", r["alignment"]["character_end_times_seconds"][-1])
if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "credits": u = api("user/subscription"); print({k: u.get(k) for k in ("tier", "character_count", "character_limit", "detail")})
    elif a[0] == "monter": monter()
    elif a[0] == "dire": dire(int(a[1]), a[2:] or list(S))
