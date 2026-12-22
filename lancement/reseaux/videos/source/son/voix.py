"""Voix de la page de vente : Chloé (ElevenLabs, modèle eleven_v4), créée le 22/12/2026.
python3 voix.py            : relit voix/*.json (instants de chaque lettre) et écrit ../voix.js pour l'image
python3 voix.py nom "texte" : recrée une phrase (consomme des crédits ; la clé ElevenLabs est ajoutée par le réseau de l'environnement)"""
import json, pathlib, sys, base64, subprocess
ici = pathlib.Path(__file__).parent; D = ici/"voix"
AVANCE = .1     # la voix démarre un peu avant la page de vente
PHRASE = {"v1-prenom": "sien", "v2-photo-affiche-chien": "affiche", "v2-photo-affiche-chat": "affiche", "v3-vote": "preferee", "v4-pov": "affiche",
          "v5-bientot": "bientot", "v5-ouverture": "ouvert", "v6-etapes": "affiche"}
def reperes(nom):
    """Instants comptés depuis le début de la page de vente : adresse, offre, code, fin."""
    a = json.loads((D/f"{PHRASE[nom]}.json").read_text()); s = "".join(a["characters"]); T = a["character_start_times_seconds"]
    t = lambda *m: next(T[s.find(x)] for x in m if x in s)-AVANCE
    return dict(site=round(t("atelier"), 2), offre=round(t("En ce", "Dès"), 2), code=round(t("BIENVENUE"), 2), fin=round(a["character_end_times_seconds"][-1]-AVANCE, 2))
if __name__ == "__main__":
    if len(sys.argv) == 3:
        r = json.loads(subprocess.run(["curl", "-sS", "-m", "60", "https://api.elevenlabs.io/v1/text-to-speech/Hy28BjVfgieDVMiyQpQe/with-timestamps?output_format=mp3_44100_128", "-H", "xi-api-key: placeholder", "-H", "content-type: application/json",
            "-d", json.dumps({"text": sys.argv[2], "model_id": "eleven_v4", "language_code": "fr", "seed": 7, "voice_settings": {"stability": .5, "similarity_boost": .8}})], capture_output=True, text=True, check=True).stdout)
        (D/f"{sys.argv[1]}.mp3").write_bytes(base64.b64decode(r["audio_base64"])); (D/f"{sys.argv[1]}.json").write_text(json.dumps(r["alignment"]))
    j = {n: reperes(n) for n in PHRASE}; (ici.parent/"voix.js").write_text("/* écrit par son/voix.py : ce que dit la voix, en secondes depuis le début de la page de vente */\nwindow.VOIX="+json.dumps(j, indent=1)+";\n"); print(*j.items(), sep="\n")
