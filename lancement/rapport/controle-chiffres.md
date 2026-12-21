# Contrôle qualité n° 1 : cohérence des chiffres et des liens

*21/12/2026, vers 05h00. Référence : `produits/marges.xlsx` (formules relues avec openpyxl et recalculées à part en Python) et la gamme retenue (affiche 39,90 €, mug 32,90 €, coffret 70,90 €). Tous les coûts restent « à vérifier » dans les tableaux de bord Printful et Shopify.*

## 1. Tableau des marges

| Point | Résultat |
|---|---|
| Formules de `marges.xlsx` (onglets Hypothèses, Marges, Sources) | OK. Valeurs en cache = recalcul Python indépendant, aucune erreur. |
| Affiche 39,90 € : coût 17,29 €, marge 16,61 € (41,6 %), après -10 % 13,20 € (36,8 %) | OK |
| Mug 32,90 € : coût 14,59 €, marge 13,32 € (40,5 %), après -10 % 10,50 € (35,5 %) | OK |
| Coffret 70,90 € : coût 31,88 €, marge 28,56 € (40,3 %), après -10 % 22,49 € (35,2 %) | OK |
| Écartés (plaid 9,4 %, coussin 14,2 %, bandana 5,4 %, gamelle -21,8 %, tote 15,0 %) | OK, conformes au tableau |
| Scénario pessimiste à 2,9 % de frais de paiement | **Corrigé (oubli)**. Le mug passe à 39,6 % (déjà noté), mais **le coffret aussi tombe à 39,4 % (ÉCARTÉ)**, ce qui n'était écrit nulle part. Prix à prévoir dans ce cas : mug 33,90 € (40,9 %) et coffret **71,90 €** (40,0 % ; 35,0 % après -10 %). Le coffret reste alors 1,90 € moins cher que les deux articles séparés (73,80 €). L'affiche tient (40,7 %). Ajouté dans `produits/selection.md` (section 6), `boutique/GUIDE-IMPORT.md` (checklist) et `emails/bienvenue-1.md` (notes de configuration). |

## 2. Prix identiques partout

grep des « € » dans tous les fichiers (CSV, fiches, page d'accueil, e-mails, pubs, scripts, saisonnalité, plan 30 jours, programme créateurs).

| Point | Résultat |
|---|---|
| CSV `produits-import.csv` : 39.90 / 32.90 / 70.90 sur les 9 variantes | OK |
| `fiches-produits.md`, `fiche-produit-elements.md`, `gen_produits.py` | OK (39,90 €, 32,90 €, 70,90 €, 72,80 €, 1,90 €) |
| `page-accueil.md` | OK (aucun prix écrit en dur) |
| E-mails (`bienvenue-1` à `3`, README) | OK |
| `pubs/plan-pub.md` | OK (11 mentions de 39,90 €, 4 de 32,90 €, 5 de 70,90 €) |
| `contenu/saisonnalite.md`, `script-13.md` | OK |
| « 1,90 € de moins » (72,80 € - 70,90 €) | OK, juste |
| Programme créateurs : 20 affiches 345,80 €, 20 mugs 291,80 €, 10 + 10 318,80 € | OK (calculs justes) |
| 33,90 € (prix de repli du mug) | OK : toujours présenté comme une option conditionnelle, jamais comme le prix actuel |

## 3. Règles d'arrêt publicitaires et budget (`pubs/plan-pub.md`)

| Point | Résultat |
|---|---|
| CPA maximum = marge nette : 16,61 € / 13,32 € / 28,56 € | OK |
| Coupure sans vente à 1,5 fois : 24,92 € / 19,98 € / 42,84 € | OK (1,5 x 28,56 = 42,84 ; valeur exacte du tableur 42,83 €, écart de 1 centime, sans effet) |
| Seuils indicatifs « 1/3 du CPA » : 5,54 € / 4,44 € / 9,52 € | OK |
| Budget : 150,00 € = 17,29 € (échantillon affiche) + 70,00 + 40,00 + 22,71 € | OK, ≤ 150 € |
| Variante avec échantillon mug : 150 - 17,29 - 14,59 = 118,12 € ; phase 3 à 8,12 € (2,71 €/jour) | OK |
| Report TikTok sur Meta : 62,71 € sur 5 jours = 12,54 €/jour | OK |
| Programme créateurs (environ 290 à 350 € de produits offerts) | **Corrigé** : il n'était pas dit que ce budget s'ajoute aux 150 €. Phrase ajoutée dans `contenu/programme-createurs.md` (section 9) : non compris dans les 150 €, décision du fondateur. |

## 4. Décision BIENVENUE10

Décision de référence : code validé (≥ 30 % après remise sur les 3 produits), une utilisation par client, newsletter, non cumulable, **sans date limite artificielle**, à activer seulement après vérification des coûts réels ; non créé cette nuit.

| Fichier | Avant → après |
|---|---|
| `emails/bienvenue-1.md` (pied du code) | « Durée de validité : [À DÉFINIR, ou sans date de fin] » → « Sans date de fin. » |
| `emails/bienvenue-1.md` (notes) | « non cumulable, date de fin [À DÉFINIR] » → « non cumulable, sans date de fin (pas de date limite artificielle…) » |
| `emails/bienvenue-2.md` | « reste valable [jusqu'au [À DÉFINIR] / sans date de fin] » → « reste valable, sans date de fin. Non cumulable avec d'autres codes. » + ligne **Statut : ne pas activer tant que BIENVENUE10 n'est pas créé** (l'e-mail rappelle le code ; sinon retirer la ligne de rappel) |
| `emails/bienvenue-3.md` | idem : « valable sans date de fin, non cumulable » + même ligne **Statut** |
| `emails/README.md` | « date de fin [À DÉFINIR] » → « sans date de fin » ; « durée [À DÉFINIR] » → « non cumulable, sans date de fin » |
| `boutique/page-accueil.md` (newsletter version A / version B) | OK : version A sans code tant que le code n'existe pas |
| `emails/panier-abandonne-2.md`, `pubs/plan-pub.md`, `GUIDE-IMPORT.md`, `APPLIQUER-AVEC-CLAUDE.md`, `selection.md` | OK, même décision |

Aucun fichier ne promet un code actif aujourd'hui.

## 5. Délais

| Point | Résultat |
|---|---|
| 2 à 5 j ouvrés de production + 4 à 10 j ouvrés de livraison = environ 6 à 15 j ouvrés, « à confirmer » | OK dans le CSV, les fiches, la page d'accueil, les e-mails, les CGV et la page contact, les pubs, la saisonnalité, le plan 30 jours, les scripts 13 et 20 |
| `contenu/scripts/script-08.md` (légende) | **Corrigé** : « 6 à 15 jours ouvrés entre la commande et la livraison » → « entre la réception de la photo et la livraison » (comme partout ailleurs) |

## 6. Handles et liens

| Point | Résultat |
|---|---|
| `/products/affiche-portrait-animal`, `/products/mug-maman-de`, `/products/coffret-affiche-mug` | OK, identiques aux handles du CSV |
| `/collections/pour-mon-chien`, `/collections/pour-mon-chat`, `/collections/idees-cadeaux`, `/collections/all` | OK, conformes à `collections.md` |
| Tags du CSV utilisés par les collections (`chien`, `chat`, `cadeau`) | OK |
| Tag `photo-par-email` demandé par `emails/README.md` (bloc « envoyez-nous la photo » de la confirmation de commande) | **Corrigé** : absent du CSV. Ajouté à l'affiche et au coffret dans `produits-import.csv`, `gen_produits.py` et `fiches-produits.md` ; ajouté à la liste des tags de `collections.md` |
| `/pages/comment-ca-marche`, `/pages/faq`, `/pages/contact`, `/pages/liens`, `/policies/...` | OK : pages à créer, signalées comme telles dans `traductions.md`, `page-accueil.md`, `bios-et-lien.md` |
| Liens externes (`concurrents.md`, `fournisseur-printful.md`) | Non contrôlés en ligne (sites inaccessibles cette nuit) |

## 7. CSV Shopify

| Point | Résultat |
|---|---|
| Relecture avec le module `csv` de Python | OK : 1 en-tête + 9 lignes, 28 colonnes partout |
| Status | OK : `draft` sur la 1re ligne de chaque produit (vide sur les lignes de variantes, c'est normal) ; Published = FALSE |
| Variant Compare At Price | OK : vide partout (pas de prix barré) |
| Variant Grams = 0 | À savoir : sans effet tant que la livraison est incluse ; à renseigner si des tarifs au poids sont créés un jour |

## 8. Dates et jours de la semaine (vérifiés par script Python)

| Point | Résultat |
|---|---|
| 33 couples « jour + date » en toutes lettres dans tous les fichiers | OK, 0 erreur |
| Calendrier J1-J30 (`plan-30-jours.md`) : mardi 22/12/2026 → mercredi 20/01/2027 | OK, 30 lignes, 0 erreur |
| Saint-Valentin dimanche 14/02/2027 ; J-30 = vendredi 15/01 ; J-21 = dimanche 24/01 | OK |
| Fête des mères dimanche 30/05/2027 (Pâques 28/03, Pentecôte 16/05, donc pas de report en juin) | OK |
| Dates limites, 19 j ouvrés : lundi 18/01/2027 (Saint-Valentin) et jeudi 29/04/2027 (Fête des mères) ; 11 j ouvrés : jeudi 28/01 et mercredi 12/05 | OK (recalculées avec les jours fériés) |
| Échantillons : 30/12 (J9), 6-7/01 (J16-J17), 13/01 (J23) | OK |
| Répartition par pilier (12/9/11/6 sur 38 = 32/24/29/16 %) et vidéos par semaine (6/9/9/9/5 = 38) | OK |
| Calendrier Saint-Valentin : `saisonnalite.md` (date limite prudente lundi 18/01, vidéo phare 10/01) contre `plan-30-jours.md` (date limite 28/01, vidéo phare 24/01, annoncé « repris de saisonnalite.md ») | **Corrigé (contradiction)** : `plan-30-jours.md` section 6 précise maintenant qu'il suit la variante à 11 jours ouvrés et que le scénario prudent (18/01 = J28) s'applique tant que les délais ne sont pas relevés ; note symétrique ajoutée dans `saisonnalite.md` |

## 9. Scripts

`contenu/scripts/script-01.md` à `script-30.md` : OK, les 30 fichiers existent et ne sont pas vides. Plus aucun script ne montre le plaid (seule « gamelle » restante : la gamelle habituelle de l'animal, scripts 21 et 29, pas le produit).

## 10. Autres corrections

| Fichier | Avant → après |
|---|---|
| `marque/kit-marque.md` (bannière) | « Sa bouille, en grand, sur votre canapé. », photo du plaid, bouton « Personnaliser avec ma photo » → titre et bouton de `page-accueil.md` (« Son prénom, sa photo, son style », « Créer son affiche »), photo de l'affiche une fois l'échantillon reçu |

## 11. Reste à vérifier (pour le fondateur)

1. **Coûts réels** dans Printful (région France, EUR, HT/TTC) et **frais Shopify Payments** réels : si 2,9 %, passer le mug à 33,90 € **et le coffret à 71,90 €**, puis mettre à jour CSV, fiches, e-mails, pubs, saisonnalité et règles d'arrêt (nouvelle marge et 1,5 fois cette marge).
2. **Délais réels** et lieu de fabrication (« Fulfilled in ») ; recalculer la date limite de la Saint-Valentin et choisir entre le scénario 18/01 et le scénario 28/01.
3. **Mug, modèles 2 et 3** : ils demandent une photo (fiche produit), mais `emails/README.md` exclut le mug du tag `photo-par-email`. Soit ajouter le tag au mug (l'e-mail partira aussi pour le modèle 1, sans photo), soit tester la variante dans le bloc Liquid. À trancher.
4. **Délai du mug, modèle 1** : la fiche dit « à partir de la réception de votre photo », alors que le modèle 1 n'en demande pas. Préciser « à partir de la commande pour le modèle 1 » si besoin.
5. Collection saisonnière « Valentin à quatre pattes » : citée dans `saisonnalite.md` et `plan-30-jours.md`, mais sans handle dans `collections.md`. À créer le moment venu.
6. `marque/brand-profile.md` présente encore la gamme d'origine (plaid, coussin, bandana, gamelle, tote) et des exemples de ton autour du plaid : sans chiffre, mais à mettre à jour avec la gamme retenue.
7. Le minimum de budget quotidien TikTok Ads (environ 20 €) est « à vérifier » : si plus élevé, appliquer le report sur Meta prévu dans `plan-pub.md`.
