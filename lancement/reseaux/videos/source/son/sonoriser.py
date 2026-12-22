"""python3 sonoriser.py [nom…] : fabrique le son et le pose dans ../../<nom>.mp4 sans toucher à l'image."""
import sys, os, subprocess, pathlib, numpy as np
from concurrent.futures import ProcessPoolExecutor
from morceaux import *
V = pathlib.Path(__file__).resolve().parents[2]
IMG = pathlib.Path(os.environ.get("SON_IMAGES", V))      # vidéos dont on garde l'image
TMP = pathlib.Path(os.environ.get("SON_TMP", "/tmp/son")); TMP.mkdir(exist_ok=True, parents=True)
CREUX = {}      # part de musique retirée sous la voix (0,66 par défaut)
ECLAT = {"v2-photo-affiche-chat": .4, "v4-pov": .4, "v3-vote": .5}      # un peu plus de brillant pour les mixages les plus sourds
def un(nom):
    m, s = TOUT[nom](); mu = m.rendre(); mu = mu+ECLAT.get(nom, 0)*haut(np.tile(mu, (2, 1)), 2500, 1)[len(mu):]; mu = mu/np.sqrt((mu**2).mean())*.085      # niveau de musique commun
    B = s.x*.55
    vo, trou = parole(s.voix[1], s.voix[0], len(mu)); g = (1-CREUX.get(nom, .66)*trou)[:, None]      # sous la voix, la musique baisse d'environ 9 dB
    x, L = mixer(mu*g, B*(1-.35*trou)[:, None], voix=vo); w = TMP/f"{nom}.wav"
    wavfile.write(w, SR, (x*32767).astype(np.int16)); wavfile.write(TMP/f"{nom}-musique.wav", SR, (mu*32767).astype(np.int16)); wavfile.write(TMP/f"{nom}-voix.wav", SR, (np.clip(vo, -1, 1)*32767).astype(np.int16)); wavfile.write(TMP/f"{nom}-bruits.wav", SR, (np.clip(B, -1, 1)*32767).astype(np.int16))
    out = TMP/f"{nom}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", IMG/f"{nom}.mp4", "-i", w, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(m.d), out], check=True)
    z = trou > .99; k = lambda y: 20*np.log10(np.sqrt((sosfilt(butter(2, [300, 5000], "band", fs=SR, output="sos"), y[z], axis=0)**2).mean())); clair = k(vo)-k(mu*g+B*(1-.35*trou)[:, None])
    r = lambda y: 20*np.log10(np.sqrt((y**2).mean())+1e-9)
    return f"{nom:26s} {L:6.1f} LUFS, crête {20*np.log10(np.abs(x).max()):5.1f} dB, musique {r(mu):.1f}, bruitages {r(B):.1f}, voix +{clair:.1f} dB au-dessus du reste, m.d {m.d:.3f}, raccord {np.abs(x[0]-x[-1]).max():.4f}"
if __name__ == "__main__":
    with ProcessPoolExecutor(4) as ex: print(*ex.map(un, sys.argv[1:] or TOUT), sep="\n")
