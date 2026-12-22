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
}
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
    elif a[0] == "dire": dire(int(a[1]), a[2:] or list(S))
