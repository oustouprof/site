"""Construit page/sortie/index.html à partir de modele.html et kit.json."""
import json, pathlib, re
ici = pathlib.Path(__file__).parent; R = ici.parent
k = json.loads((R/"kit.json").read_text())
J = ["","mardi 22","mercredi 23","jeudi 24","vendredi 25","samedi 26","dimanche 27","lundi 28","mardi 29","mercredi 30","jeudi 31","vendredi 1er","samedi 2","","lundi 4","","mercredi 6","","vendredi 8","","dimanche 10"]
H = {(1,"TikTok"):"18 h 30",(1,"Instagram"):"19 h",(2,"TikTok"):"12 h 30",(2,"Instagram"):"18 h 30",(3,"TikTok"):"11 h",(3,"Instagram"):"11 h 30",(4,"TikTok et Instagram"):"18 h",(5,"TikTok"):"10 h",(5,"Instagram"):"11 h",(6,"TikTok"):"18 h 30",(6,"Instagram"):"19 h",(7,"TikTok et Instagram"):"18 h 30"}
N = {(1,"Instagram"):"À épingler en haut du profil.",(5,"TikTok"):"À épingler en haut du profil TikTok."}
C = {"boutique ouverte":"Seulement si la boutique est ouverte.","boutique pas encore ouverte":"Seulement si la boutique est encore fermée."}
pubs=[]
for p in k["publications"]:
    j,r=p["jour"],p["reseau"]; notes=[C.get(p["condition"],""),N.get((j,r),"")]
    if "v5-ouverture" in p["fichiers"][0]: notes=["À publier le jour où tu retires le mot de passe, seulement s’il y a encore 0 commande."]
    if j==0: notes=["Seulement si tu ouvres cet après-midi et que le paiement marche. Sinon, publie « v5-bientot ». Active l’étiquette IA d’Instagram : la voix est artificielle."]  # reel-ouverture
    if p["condition"]=="annonce": notes=["À publier dès que la boutique est ouverte et que le paiement marche. Tu peux l’épingler jusqu’à la mi-janvier. Active l’étiquette IA, la voix est artificielle."]
    pubs.append(dict(jour=j,quand="dès que la boutique est ouverte" if p["condition"]=="annonce" else J[j] or "le matin de l’ouverture",heure="vers 18 h" if p["condition"]=="annonce" else H.get((j,r),"vers 8 h" if j==0 else "vers 18 h"),titre=p["titre"],reseau=r,fichiers=p["fichiers"],
      couverture=p["couverture"] if p["fichiers"][0].endswith("mp4") else "",legende=p["legende"],sans=p.get("sans_offre"),note=" ".join(filter(None,notes))))
def esp(x):  # espaces insécables devant la ponctuation française
    if isinstance(x,list): return [esp(y) for y in x]
    return re.sub(r" (?=[»:;?!€])","\u00a0",re.sub(r"« ","«\u00a0",x))
stories=[]
for s in k["stories"]:
    m=re.search(r",? vers (https://\S+)",s["quoi_faire"])
    stories.append(dict(fichier=s["fichier"],quoi_faire=esp(s["quoi_faire"].replace(m[0],".") if m else s["quoi_faire"]),lien=m[1] if m else ""))
d=dict(pseudo=k["pseudo"],nom=k["nom"],replis=k["replis"],bios=k["bios"],
 lien="https://atelierpetitetruffe.fr/?utm_source=instagram&utm_medium=bio&utm_campaign=lancement",
 grille=["posts-simples/1-phrase-chat.jpg","videos/v1-prenom-couverture.jpg","posts/01-a-bienvenue.jpg","posts-simples/6-phrase-chien.jpg","posts/03-a-photo.jpg","videos/v3-vote-couverture.jpg"],
 publications=pubs,stories=stories,
 unes=[["Mode d’emploi","profil/une-1-comment-ca-marche.png"],["Modèles","profil/une-2-modeles.png"],["Délais","profil/une-3-delais.png"],["Guide photo","profil/une-4-guide-photo.png"],["Questions","profil/une-5-questions.png"]],
 demain=[
 ["d0","Envoie les trois messages ci-dessous","Shopify, PayPal et le médiateur. Leurs réponses diront si tu peux ouvrir avant de recevoir ton SIRET. Garde-les en capture d’écran."],
 ["d1","Vérifie que l’e-mail de la boutique reçoit bien","Envoie un message à contact@atelierpetitetruffe.fr. Les codes de confirmation arriveront là."],
 ["d2","Tape « petite truffe » sur data.inpi.fr, recherche de marques","Gratuit, 5 minutes. Si une marque proche existe pour des mugs, affiches ou accessoires d’animaux, arrête-toi et demande conseil."],
 ["d3","Essaie le pseudo sur les deux applications","atelierpetitetruffe. Pris sur l’une ? Prends le même repli sur les deux. Je ne peux pas savoir d’ici s’il est libre."],
 ["d4","Crée le compte Instagram avec l’e-mail de la boutique","Ta vraie date de naissance, contacts refusés. Ajoute photo, nom et bio « boutique fermée »."],
 ["d5","Passe Instagram en compte professionnel, « Entreprise »","Affiche l’e-mail de la boutique seulement. Ni téléphone, ni adresse."],
 ["d6","Crée le compte TikTok et garde un compte normal","La vérification d’entreprise demande ton SIRET. Le pseudo ne se change qu’une fois tous les 30 jours."],
 ["d7","Active la double authentification sur les deux","Avec une application de codes. Note les codes de secours sur papier."],
 ["d8","Publie les stories du jour 1, puis crée les 5 « à la une »","Dans l’ordre de la page. Les couvertures sont dans la partie Textes."],
 ["d9","Publie la vidéo TikTok à 18 h 30 et le carrousel Instagram à 19 h","Réponds ensuite aux commentaires pendant 15 minutes."]],
 ouvrir=[
 ["o1","Recevoir ton numéro SIRET","Ta demande est en cours. Surveille ton espace sur le guichet unique, ta boîte mail et ton courrier."],
 ["o2","Brancher le paiement","Shopify Payments ou PayPal. Avec l’accord écrit du support, peut-être possible avant le SIRET. N’invente jamais de numéro."],
 ["o3","Choisir un médiateur de la consommation","Obligatoire pour vendre à des particuliers, et payant. Le dossier du projet donne un exemple à 48 € pour 3 ans."],
 ["o4","Recoller les 5 pages légales sans crochets ni « Brouillon »","Mentions légales, coordonnées, conditions de vente, expédition, remboursement. Fais-les relire. Vide aussi « Conditions d’utilisation »."],
 ["o5","Supprimer le tarif de livraison « Standard » à 7,99 €","Paramètres, Expédition, zone France. Sinon il s’affiche alors que le site promet la livraison incluse."],
 ["o6","Relier Printful à un moyen de paiement","C’est lui qui fabrique. Garde seulement les ateliers situés dans l’Union européenne."],
 ["o7","Compléter les coordonnées du fabricant et le bandeau cookies","Exigés pour vendre en Europe."],
 ["o8","Faire la commande test gratuite","Paiement « Bogus Gateway », numéro de carte « 1 ». Avec affiche, mug et BIENVENUE10, le total attendu est 58,32 €. Désactive ensuite ce paiement test."],
 ["o9","En tout dernier : retirer le mot de passe","Change alors les deux bios et ajoute le lien Instagram."]])
d["messages"]=[
 ["Au support Shopify","Dans l’administration Shopify : icône « ? », puis Contacter le support.","Bonjour,\n\nJ’ai déposé ma déclaration de micro-entreprise en France sur le guichet unique. J’ai le récépissé, mais pas encore le numéro SIRET.\n\nMa boutique est czitmg-q1.myshopify.com, domaine atelierpetitetruffe.fr, forfait Basic.\n\n1. Votre aide indique de choisir le type « Particulier » quand on n’a pas de SIRET. Est-ce la bonne option dans mon cas ?\n2. Pourrai-je passer à « Entreprise individuelle » dès que j’aurai le SIRET, sans bloquer mes virements ?\n3. Pourrai-je encaisser tout de suite, et y a-t-il un délai ou un plafond avant le premier virement ?\n\nMerci beaucoup."],
 ["Au service client PayPal","Solution de secours. Sur paypal.com/fr : Aide, puis Nous contacter.","Bonjour,\n\nJ’ai déposé ma déclaration de micro-entreprise en France. J’ai le récépissé, mais pas encore le numéro SIRET. Je veux vendre en ligne des objets personnalisés, sur une boutique Shopify.\n\n1. Puis-je ouvrir un compte professionnel dès maintenant avec le récépissé ?\n2. Pourrai-je ajouter le SIRET plus tard sans bloquer le compte ?\n3. L’argent des premières ventes est-il retenu, et combien de temps ?\n\nMerci beaucoup."],
 ["Au médiateur CM2C","Par le formulaire de contact de cm2c.net. Poser la question est gratuit.","Bonjour,\n\nJe crée une micro-entreprise de vente en ligne à des particuliers. J’ai le récépissé de ma déclaration, mais pas encore le numéro SIRET.\n\n1. Puis-je adhérer dès maintenant et vous envoyer le SIRET dès que je le reçois ?\n2. Quel est le tarif total pour 3 ans, et le coût d’un dossier ?\n3. Quand pourrai-je afficher vos coordonnées sur mon site ?\n\nMerci beaucoup."]]
d["demain"]=[[a]+esp(b) for a,*b in d["demain"]]; d["ouvrir"]=[[a]+esp(b) for a,*b in d["ouvrir"]]
s=(ici/"modele.html").read_text().replace("__DATA__",json.dumps(d,ensure_ascii=False).replace("<","\\u003c"))
(ici/"index.html").write_text(s)
f=sorted({x for p in pubs for x in p["fichiers"]+([p["couverture"]] if p["couverture"] else [])+([p["sans"]["fichier"]] if p["sans"] else [])}|{s["fichier"] for s in k["stories"]}|set(d["grille"])|{u[1] for u in d["unes"]}|{"profil/photo-profil-instagram.png","profil/photo-profil-tiktok.png"})
for x in f: assert (R/x).exists(), x
print(json.dumps([{"as":"index.html","path":str((ici/"index.html").resolve())}]+[{"as":x,"path":str((R/x).resolve())} for x in f]))
