"""ABANDONNÉE le 22/12/2026 (le fondateur la trouve nulle) : utiliser voix_eleven.py.
Voix des vidéos n1 à n4, du début à la fin. Voix de synthèse libre (Supertonic 3, voix n° 2, code MIT), calculée sur la machine : gratuite, sans compte ni clé.
1. pip install sherpa-onnx==2.0.4 soundfile ; décompresser le modèle Supertonic 3 (publications GitHub de k2-fsa/sherpa-onnx, « tts-models ») dans st/ et se placer dans le dossier qui contient st/
2. python3 voix_locale.py dire    : enregistre les phrases dans lignes/ (celles qui ont changé)
3. python3 voix_locale.py monter  : les pose sur le tempo, écrit voix/<nom>.mp3, voix/n.json et ../voix-n.js (instant de chaque mot, dont l'image et le son se servent)
Pour revenir à la voix de Chloé : remplacer les fichiers de lignes/ par des phrases ElevenLabs, puis « monter »."""
import sys, os, json, re, math, itertools, subprocess, pathlib, numpy as np, soundfile as sf
ICI=pathlib.Path(__file__).resolve().parent
S={
'n1-bandana': ['Stop ! Regarde cette bouille.', 'Il est parfait. Enfin… presque.', 'Et boum ! Son bandana, avec son prénom dessus !', 'Des petites pattes…', 'des étoiles…', 'ou des rayures !', 'Au parc, tout le monde va connaître son prénom.', 'Il est fait à la demande, rien que pour lui.', 'Et la livraison est incluse !', 'Commande le sien sur atelier petite truffe, point F R !', 'Et moins dix pour cent, avec le code BIENVENUE dix !'],
'n2-chat': ['Chut… il dort.', 'Ce matin, il dormait. Ce midi, il dormait.', "Alors je l'ai mis au mur.", 'Il dort toujours !', "Je l'ai mis sur mon mug. Il dort encore !", 'Sa photo, son prénom… et tout le monde craque.', "Tu valides l'aperçu avant l'impression.", 'Et la livraison est incluse !', 'Commande la sienne sur atelier petite truffe, point F R !', 'Et moins dix pour cent, avec le code BIENVENUE dix !'],
'n3-maman': ['Toi aussi, tu lui dis : viens voir maman ?', 'Alors ce mug, il est pour toi.', 'Maman de Moka.', 'Maman de Caramel.', 'Maman de Pixel !', "Toi, tu écris son prénom, et c'est tout.", 'Chaque matin, ton café te fera sourire.', 'Et il existe aussi en duo, avec papa !', 'Et la livraison est incluse !', 'Commande le tien sur atelier petite truffe, point F R !', 'Et moins dix pour cent, avec le code BIENVENUE dix !'],
'n4-photo': ['Mille photos de lui dans ton téléphone… et zéro au mur ?', 'Choisis la plus belle.', 'On ajoute son prénom… et hop, une affiche !', 'Une toile !', 'Ou ton mug du matin !', "Tu reçois un aperçu. Tu dis oui, et on l'imprime.", 'Rien que pour toi, livraison incluse !', 'Commande la sienne sur atelier petite truffe, point F R !', 'Et moins dix pour cent, avec le code BIENVENUE dix !'],
}
def moteur():
    import sherpa_onnx as so
    c=so.OfflineTtsConfig(); m=c.model.supertonic; D='st/'
    m.duration_predictor=D+'duration_predictor.int8.onnx'; m.text_encoder=D+'text_encoder.int8.onnx'; m.vector_estimator=D+'vector_estimator.int8.onnx'; m.vocoder=D+'vocoder.int8.onnx'; m.tts_json=D+'tts.json'; m.unicode_indexer=D+'unicode_indexer.bin'; m.voice_style=D+'voice.bin'; c.model.num_threads=1
    return so.OfflineTts(c)
def dire(t,texte,sid=0,vit=1.05,pas=16):
    import sherpa_onnx as so; g=so.GenerationConfig(); g.sid=sid; g.speed=vit; g.num_steps=pas; g.extra={'lang':'fr'}
    a=t.generate(texte,g); return np.array(a.samples,dtype=np.float32),a.sample_rate
def enregistre():
    os.makedirs("lignes",exist_ok=True); t=moteur()
    for nom,L in S.items():
        for i,l in enumerate(L):
            f=f"lignes/{nom}-{i}"
            if os.path.exists(f+".txt") and open(f+".txt").read()==l: continue
            x,sr=dire(t,l,2,1.08,24); a=np.flatnonzero(np.abs(x)>.02); sf.write(f+".wav",x[max(0,a[0]-400):a[-1]+1800],sr); open(f+".txt","w").write(l)
def monte():
    OUT=str(ICI.parent)+'/'; BPM={"n1-bandana":116,"n2-chat":84,"n3-maman":110,"n4-photo":112}
    RESP={"n2-chat":{1:.25,2:.1},"n1-bandana":{2:.05},"n3-maman":{1:.1}}; J={}
    def mots(l,x,sr):
        W=l.split(); W2=[]
        for w in W:
            if re.fullmatch(r'[!?:…]+',w): W2[-1]+='\u00a0'+w
            else: W2.append(w)
        h=int(.01*sr); e=np.array([np.abs(x[i:i+h]).max() for i in range(0,len(x)-h,h)]); q=e<.045*e.max()/.6*.6
        sil=[];i=0
        while i<len(q):
            j=i
            while j<len(q) and q[j]: j+=1
            if j-i>=5: sil.append((i*.01,j*.01))
            i=max(j,i+1)
        a=0;b=len(x)/sr
        if sil and sil[0][0]<.02: a=sil[0][1]; sil=sil[1:]
        if sil and sil[-1][1]>b-.05: b=sil[-1][0]; sil=sil[:-1]
        p=[max(1.6,len(re.sub(r'[^\wéèêàçùîïôœ]','',w))-(.8 if re.search(r'(es|e|s|t)[^\w]*$',w) else 0))*(1.5 if re.search(r'\b[FR]\b',w) else 1) for w in W2]
        coup=[i+1 for i,w in enumerate(W2[:-1]) if re.search(r'[,.!?:…]$',w)]
        best=(1e9,None); n=len(coup)
        for k in range(min(n,len(sil)),-1,-1):
            for cs in itertools.combinations(sil,k):
                for cc in itertools.combinations(coup,k):
                    pts=[(0,a,a)]+[(c,s[0],s[1]) for c,s in zip(cc,cs)]+[(len(W2),b,b)]; V=[]
                    for u,v in zip(pts,pts[1:]): V.append((v[1]-u[2])/max(.1,sum(p[u[0]:v[0]])))
                    cost=np.std(V)/np.mean(V)-.25*k-.3*sum(s[1]-s[0] for s in cs) if min(V)>0 else 1e9
                    if cost<best[0]: best=(cost,pts)
        T=[]
        for u,v in zip(best[1],best[1][1:]):
            s=sum(p[u[0]:v[0]]); t=u[2]
            for i in range(u[0],v[0]): d=(v[1]-u[2])*p[i]/s; T.append([W2[i],round(t,3),round(t+d,3)]); t+=d
        return T
    for nom,L in S.items():
        b=60/BPM[nom]; t=.1; y=np.zeros(44100*60,'f'); R=[]
        for i,l in enumerate(L):
            x,sr=sf.read(f'lignes/{nom}-{i}.wav',dtype='float32'); x=x/np.sqrt((x[np.abs(x)>.03]**2).mean())*.13
            if i: t=math.ceil((t+RESP.get(nom,{}).get(i,0)+.06)/(b/2))*b/2
            if i==len(L)-2: t+=.0
            k=round(t*sr); y[k:k+len(x)]+=x; M=[[w,round(t+a,3),round(t+c,3)] for w,a,c in mots(l,x,sr)]; R.append(dict(t=round(t,3),fin=round(M[-1][2],3),m=M)); t=M[-1][2]
        f=R[-1]['fin']; D=math.ceil((f+.75)/(4*b))*4*b; y=y[:round(D*44100)]
        sf.write(f'{nom}.wav',y,44100); subprocess.run(['ffmpeg','-v','error','-y','-i',f'{nom}.wav','-ar','44100','-b:a','160k',OUT+f'son/voix/{nom}.mp3'],check=True)
        J[nom]=dict(duree=round(D,4),bpm=BPM[nom],l=R); print(nom,round(D,2),'fin voix',f,[r['t'] for r in R])
    open(OUT+'voix-n.js','w').write('/* écrit par son/voix_locale : instants de chaque mot de la voix, en secondes */\nwindow.VN='+json.dumps(J,ensure_ascii=False)+';\n'); json.dump(J,open(OUT+'son/voix/n.json','w'),ensure_ascii=False)
    for n in J:
        print(n,' '.join(f"{w}@{a}" for r in J[n]['l'] for w,a,_ in r['m']))

if __name__=="__main__": {"dire":enregistre,"monter":monte}[sys.argv[1]]()
