"""Associe chaque image v4 à l'image Shopify qu'elle remplace (identifiants dans marque/palettes/correspondance-images.json)."""
import json, os
L = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.."))
ids = {os.path.basename(x["path"])[:-4]: x["id"] for x in json.load(open(L+"/marque/palettes/correspondance-images.json"))}
G, V = "designs/maquettes-printful/v4/galerie/", "designs/maquettes-printful/v4/"
R = []
def r(cible, src, alt): R.append(dict(id=ids.get(cible, cible), path=src, alt=alt))
ANI = {1:"un chien et le prénom Biscuit",2:"un chat roux et le prénom Caramel",3:"un chien et le prénom Biscuit"}
MOD = {1:"modèle Arche",2:"modèle Médaillon bleu nuit",3:"modèle Géométrique"}; MM = {1:"modèle Classique",2:"modèle Badge et pattes",3:"modèle Étoiles"}
for h, k, nom in (("affiche-portrait-animal","affiche","Affiche personnalisée 21 × 30 cm"),("toile-portrait-animal","toile","Toile personnalisée 20 × 25 cm")):
    r(f"{h}-planche-3-modeles", G+f"{k}-situation.jpg", f"{nom} avec la photo d'un chien et son prénom, tenue à deux mains")
    for m in (1,2,3): r(f"{k}-modele-{m}", G+f"{k}-{m}.jpg", f"{nom}, {MOD[m]}, accrochée au mur avec {ANI[m]}")
    r(f"{h}-avant-apres", V+f"{h}/{h}-avant-apres.jpg", f"De la photo du chien à la création : {nom.lower()}")
    r(f"{h}-comment-ca-marche", V+f"{h}/{h}-planche-3-modeles.jpg", f"{nom} : les 3 modèles Arche, Médaillon et Géométrique")
    r(f"{h}-dimensions", V+f"{h}/{h}-dimensions.jpg", f"Dimensions : {nom.lower()}, comparée à une carte bancaire")
r("mug-maman-de-planche-3-modeles", G+"mug-maman-situation.jpg", "Femme souriante avec son mug « Maman de Biscuit » personnalisé au prénom de son chien")
for m in (1,2,3): r(f"mug-maman-de-modele-{m}", G+f"mug-maman-{m}.jpg", f"Mug « Maman de » personnalisé, {MM[m]}, avec le prénom {'Caramel' if m==2 else 'Biscuit'}")
r("mug-maman-de-comment-ca-marche", V+"mug-maman-de/mug-maman-de-planche-3-modeles.jpg", "Mug « Maman de » : les 3 modèles Classique, Badge et pattes, Étoiles")
r("mug-maman-de-dimensions", V+"mug-maman-de/mug-maman-de-dimensions.jpg", "Dimensions du mug 11 oz : hauteur 9,6 cm, diamètre 8,2 cm")
r("duo-mugs-maman-papa-planche-3-modeles", G+"duo-situation.jpg", "Une femme et un homme avec leurs mugs « Maman de Biscuit » et « Papa de Biscuit »")
for m in (1,2,3): r(f"duo-modele-{m}", G+f"duo-{m}.jpg", f"Duo de mugs « Maman de » et « Papa de », {MM[m]}, avec le prénom {'Caramel' if m==2 else 'Biscuit'}")
r("duo-mugs-maman-papa-comment-ca-marche", V+"duo-mugs-maman-papa/duo-mugs-maman-papa-planche-3-modeles.jpg", "Duo de mugs : les 3 modèles Classique, Badge et pattes, Étoiles")
r("duo-mugs-maman-papa-dimensions", V+"duo-mugs-maman-papa/duo-mugs-maman-papa-dimensions.jpg", "Dimensions des deux mugs 11 oz : hauteur 9,6 cm, diamètre 8,2 cm")
h = "mug-portrait-animal"
r(f"{h}-avant-apres", G+"rose-1.jpg", "Mug photo personnalisé blanc à intérieur rose avec la photo d'un chien et le prénom Biscuit")
r(f"{h}-noir-ou-blanc", G+"noir-ou-blanc.jpg", "Mug photo personnalisé : version noire et version blanche à intérieur rose côte à côte")
r("mug-portrait-modele-1", G+"noir-1.jpg", "Mug photo noir brillant, modèle Arche, avec la photo d'un chien et le prénom Biscuit")
r(f"{h}-planche-3-modeles", V+f"{h}/{h}-avant-apres.jpg", "De la photo du chat au mug personnalisé avec son prénom")
r(f"{h}-comment-ca-marche", V+f"{h}/{h}-planche-3-modeles.jpg", "Mug photo : les 3 modèles Arche, Médaillon et Géométrique")
r(f"{h}-dimensions", V+f"{h}/{h}-dimensions.jpg", "Dimensions des mugs photo blanc et noir, comparés à une carte bancaire")
r("mug-portrait-modele-2", G+"rose-2.jpg", "Mug photo blanc à intérieur rose, modèle Médaillon, avec la photo d'un chat et le prénom Caramel")
r("mug-portrait-modele-3", G+"rose-3.jpg", "Mug photo blanc à intérieur rose, modèle Géométrique, avec la photo d'un chien et le prénom Biscuit")
for h, k, nom in (("coffret-affiche-mug","coffret-affiche","Coffret cadeau affiche et mug"),("coffret-toile-mug","coffret-toile","Coffret cadeau toile et mug")):
    r(f"{h}-planche-3-modeles", G+f"{k}-1.jpg", f"{nom} personnalisés avec la photo d'un chien et le prénom Biscuit")
    r(f"{h}-modele-1", V+f"{h}/{h}-planche-3-modeles.jpg", f"{nom} : les 3 duos assortis")
    for m in (2,3): r(f"{h}-modele-{m}", G+f"{k}-{m}.jpg", f"{nom}, duo assorti {m}, avec {ANI[m]}")
    r(f"{h}-avant-apres", V+f"{h}/{h}-avant-apres.jpg", f"De la photo du chien au {nom[0].lower()+nom[1:]}")
    r(f"{h}-dimensions", V+f"{h}/{h}-dimensions.jpg", f"Dimensions du {nom[0].lower()+nom[1:]}")
r("coffret-affiche-mug-comment-ca-marche", G+"affiche-situation.jpg", "L'affiche du coffret, 21 × 30 cm, tenue à deux mains"); r("coffret-toile-mug-comment-ca-marche", G+"toile-situation.jpg", "La toile du coffret, 20 × 25 cm, tenue à deux mains")
for m,s in ((1,"arche"),(2,"medaillon"),(3,"geometrique")):
    r(f"affiche-30x40-modele-{m}-{s}", G+f"affiche40-{m}.jpg", f"Grande affiche personnalisée 30 × 40 cm, {MOD[m]}, avec {ANI[m]}")
    r(f"housse-modele-{m}-{s}", G+f"housse-{m}.jpg", f"Housse de coussin personnalisée 45 × 45 cm, {MOD[m]}, sur un canapé, avec {ANI[m]}")
    r(f"plaid-modele-{m}-{s}", G+f"plaid-{m}.jpg", f"Plaid personnalisé 76 × 102 cm, {MOD[m]}, avec {ANI[m]}")
r("affiche-30x40-comparaison-tailles", V+"affiche-portrait-animal-30x40/affiche-30x40-comparaison-tailles.jpg", "Comparaison des affiches 21 × 30 cm et 30 × 40 cm")
r("housse-seule-coussin-non-fourni", V+"housse-coussin-portrait-animal/housse-seule-coussin-non-fourni.jpg", "Vous recevez la housse seule, le coussin intérieur n'est pas fourni")
r("housse-dimensions", V+"housse-coussin-portrait-animal/housse-dimensions.jpg", "Dimensions de la housse de coussin : 45 × 45 cm")
r("plaid-dimensions", V+"plaid-portrait-animal/plaid-dimensions.jpg", "Dimensions du plaid : 76 × 102 cm")
r("tote-broderie-gros-plan", G+"tote-detail.jpg", "Broderie « Maman de Biscuit » en gros plan sur le tote bag en coton")
for m,s,n in ((1,"chien","Biscuit"),(2,"chat","Caramel"),(3,"pattes","Biscuit")): r(f"tote-modele-{m}-{s}", G+f"tote-{m}.jpg", f"Tote bag en coton brodé « Maman de {n} », modèle {s.capitalize()}")
r("tote-dimensions", V+"tote-bag-brode-maman-de/tote-dimensions.jpg", "Dimensions du tote bag : 38 × 42 cm")
r("souvenir-modele-1-etoiles-30x40", G+"souvenir-1-40.jpg", "Affiche souvenir 30 × 40 cm, modèle Étoiles, avec la photo du chien, son prénom et ses années")
r("souvenir-modele-2-arc-discret-21x30", G+"souvenir-2-21.jpg", "Affiche souvenir 21 × 30 cm, modèle Arc discret, avec la photo du chat et son prénom")
r("souvenir-modele-1-etoiles-21x30", G+"souvenir-1-21.jpg", "Affiche souvenir 21 × 30 cm, modèle Étoiles, avec la photo du chien, son prénom et ses années")
r("souvenir-modele-2-arc-discret-30x40", G+"souvenir-2-40.jpg", "Affiche souvenir 30 × 40 cm, modèle Arc discret, avec la photo du chat, son prénom et ses années")
r("souvenir-comparaison-tailles", V+"affiche-souvenir-animal/souvenir-comparaison-tailles.jpg", "Affiche souvenir : comparaison des formats 21 × 30 cm et 30 × 40 cm")
M = "gid://shopify/MediaImage/"; B = "designs/maquettes-printful/v3/bandana-personnalise/"
for i,k,n in ((64717363708243,"pattes","Pattes"),(64717363741011,"rayures","Rayures"),(64717363773779,"etoiles","Étoiles")): r(M+str(i), G+f"bandana-porte-{k}.jpg", f"Chien portant le bandana personnalisé au prénom Biscuit, modèle {n}")
r(M+"64717363806547", B+"bandana-4-pliage.jpg", "Comment plier et nouer le bandana en 3 étapes"); r(M+"64717363839315", B+"bandana-5-tailles.jpg", "Guide des tailles du bandana : S 44 cm, M 54 cm, L 64 cm")
N = [("mug-portrait-animal","noir-2","Mug photo noir brillant, modèle Médaillon, avec la photo d'un chat et le prénom Caramel"),("mug-portrait-animal","noir-3","Mug photo noir brillant, modèle Géométrique, avec la photo d'un chien et le prénom Biscuit"),
     ("affiche-portrait-animal-30x40","affiche40-situation","Grande affiche 30 × 40 cm accrochée au mur d'une cuisine"),("plaid-portrait-animal","plaid-detail","Plaid personnalisé plié : toucher doux et couleurs en gros plan"),
     ("bandana-personnalise","bandana-pattes","Bandana personnalisé à plat, modèle Pattes, avec le prénom Biscuit"),("bandana-personnalise","bandana-detail","Bandana personnalisé en gros plan : tissu, ourlet et prénom imprimé")]
manque = [x["path"] for x in R if not os.path.exists(L+"/"+x["path"])]; oublies = set(ids.values())-{x["id"] for x in R}
print(len(R), "remplacements, manquants", manque, "oubliés", [k for k,v in ids.items() if v in oublies], "doublons", len(R)-len({x["id"] for x in R}))
json.dump({"remplacements":R,"ajouts":[dict(handle=h,path=G+f+".jpg",alt=a) for h,f,a in N]}, open(L+"/designs/maquettes-printful/v4/correspondance.json","w"), ensure_ascii=False, indent=1)
