# Designs de personnalisation : Petite Truffe

Préparés dans la nuit du 21/12/2026. Six modèles originaux (3 pour l'affiche et 3 pour le mug). Ils sont faits uniquement de typographie, de formes simples et de petites illustrations dessinées en code : pattes, os, poisson, coeurs, étoiles, cercles. Ils n'utilisent aucune marque, aucun personnage, aucune oeuvre protégée, aucune photo réelle et aucune image générée par IA. Dans les aperçus, la « photo » est une composition abstraite de cercles.

Le coffret cadeau (`coffret-affiche-mug`) n'a pas de design propre : il reprend une paire assortie, l'affiche et le mug du même numéro de modèle (1 : Arche + Classique ; 2 : Médaillon + Badge et pattes ; 3 : Géométrique + Étoiles), avec le même prénom.

## 1. Tableau des modèles

| Produit | Modèle | Dossier | Fichier d'impression | Fond | Polices | Prénom « Biscuit » | Test « Princesse Caramel » (17 car.) | Longueur max. mesurée (limite du design, la boutique applique 14) |
|---|---|---|---|---|---|---|---|---|
| Affiche 21 x 30 cm | 1 Arche | `affiche-portrait-animal/modele-1-arche/` | 2480 x 3543 px, 300 dpi | plein (blanc) | Fraunces Bold (prénom), Caveat Bold (sous-titre) | 400 px | tient sur 1 ligne (214 px) | **17 caractères** (18 au maximum testé) |
| Affiche 21 x 30 cm | 2 Médaillon | `affiche-portrait-animal/modele-2-medaillon/` | 2480 x 3543 px, 300 dpi | plein (bleu nuit) | Fraunces Bold, Inter Bold (sous-titre en capitales) | 330 px | tient sur 1 ligne (180 px) | **17 caractères** (18 au maximum testé) |
| Affiche 21 x 30 cm | 3 Géométrique | `affiche-portrait-animal/modele-3-geometrique/` | 2480 x 3543 px, 300 dpi | plein (blanc) | Inter Bold en capitales (prénom), Caveat Bold | 300 px | tient sur 1 ligne (160 px) | **17 caractères** (17 pour un mot sans espace) |
| Mug 11 oz | 1 Classique | `mug-maman-de/modele-1-classique/` | 2700 x 1050 px, 300 dpi (**à vérifier**) | **transparent** | Caveat Bold (« Maman de »), Fraunces Bold | 288 px | passe sur 2 lignes (205 px) | 14 pour un mot sans espace, 24 avec un espace |
| Mug 11 oz | 2 Badge et pattes | `mug-maman-de/modele-2-badge-pattes/` | 2700 x 1050 px, 300 dpi (**à vérifier**) | **transparent** | Inter Bold (« MAMAN DE »), Fraunces Bold | 179 px | passe sur 2 lignes (130 px) | **12 pour un mot sans espace**, 22 avec un espace |
| Mug 11 oz | 3 Étoiles | `mug-maman-de/modele-3-etoiles/` | 2700 x 1050 px, 300 dpi (**à vérifier**) | **transparent** | Inter Bold (« MAMAN DE »), Fraunces Regular | 280 px | passe sur 2 lignes (221 px) | 16 pour un mot sans espace, 27 avec un espace |

Ces longueurs ont été mesurées par le script : le prénom doit tenir dans sa zone sans descendre sous la taille minimale fixée pour chaque modèle. Sur l'affiche, le prénom reste sur une seule ligne. Sur le mug, il passe sur 2 lignes s'il contient un espace.

**Règle appliquée sur la boutique : 14 caractères au maximum, espaces compris** (`maxlength="14"`), pour tous les produits et le coffret, comme dans `boutique/personnalisation-snippet.liquid`, les fiches produits, la FAQ et la maquette.

Pourquoi 14 et pas 17 : les trois affiches tiennent jusqu'à 17-18 caractères (« Princesse Caramel », 17 caractères, tient dans les 6 modèles ; 18 caractères passent encore sur l'affiche si les lettres ne sont pas trop larges). Mais le mug est plus étroit, surtout le **modèle 2** (badge rond) : un prénom d'un seul mot y tient seulement jusqu'à 11 ou 12 lettres environ (test du 21/12 : « Choupinettes », 12 lettres, passe ; « Bouledegomme », 12 lettres, et « Chouquettinet », 13 lettres, ne passent pas), et le modèle 1 jusqu'à 14 lettres. La limite de 14 est donc gardée **par prudence pour le mug modèle 2** : elle réduit fortement les cas à refaire sans gêner l'affiche. Elle ne les supprime pas tous : un prénom d'un seul mot de 12 à 14 lettres sur le mug modèle 2 peut encore dépasser. Le script le signale (« À REFAIRE », voir section 5) : il faut alors proposer au client le modèle 1 ou 3, ou un prénom plus court.

### Contenu de chaque dossier de modèle
- `modele-N-nom.svg` : fichier modifiable. Le prénom est un vrai texte (`id="prenom"`, et `id="prenom-2"` pour la 2e face du mug) écrit dans une police nommée. Le texte avant le prénom sur le mug porte `id="prefixe"` et le sous-titre de l'affiche `id="sous-titre"`. Sur l'affiche, la photo va dans le groupe `id="zone-photo"`, découpé par un masque (`clipPath`). Ce cadre est marqué « VOTRE PHOTO ICI ».
- `impression-LxHpx.png` : PNG haute résolution aux dimensions du fichier d'impression, enregistré à 300 dpi. Il contient le prénom d'exemple « Biscuit » et le cadre photo vide. **Ce n'est pas un fichier à envoyer tel quel pour une commande.**
- `apercu.png` : aperçu de 1200 x 1200 px sur fond uni, avec un cadre photo abstrait. Il porte la mention « Visuel de design, ce n'est pas une photo du produit ». Pour le mug, il montre un mug stylisé et le fichier à plat.
- `test-nom-long.png` : le même aperçu avec « Princesse Caramel ».

Outil : `outils/petite_truffe_designs.py` (Python 3, Pillow, cairosvg) régénère tout (`--tout`) et prépare les fichiers des commandes (section 5).

## 2. Dimensions et sources

| Produit | Dimensions utilisées | Statut | Source |
|---|---|---|---|
| Affiche Printful « Enhanced Matte Paper Poster (cm) » 21 x 30 cm | 2480 x 3543 px à 300 dpi (21 x 30 cm) | Calcul, **à confirmer avec le gabarit « File guidelines »**. Printful demande 150 dpi au minimum (relevé). Fond perdu : **à vérifier**. Le texte et la photo restent à plus de 120 px des bords ; seules les formes décoratives vont jusqu'au bord. | `produits/fournisseur-printful.md` et `produits/selection.md` |
| Mug Printful « White Glossy Mug 11 oz » | 2700 x 1050 px (9 x 3,5 po à 300 dpi), fond transparent | **Hypothèse, à vérifier** : le relevé indique seulement « un fichier par taille, gabarit dans File guidelines, pixels à vérifier ». L'anse se trouve aux bords gauche et droit du fichier : rien d'important à moins de 150 px des bords. Les modèles 1 et 3 répètent le motif sur les deux faces (centres à x = 675 et x = 2025). Le modèle 2 est centré (x = 1350) avec des pattes tout autour. | `produits/fournisseur-printful.md` |
| Si l'on passe le mug chez Gelato | zone imprimable 200 x 96 mm, soit 2362 x 1134 px à 300 dpi (calcul) | Les proportions diffèrent (2,08 contre 2,57) : il faudrait **réajuster la mise en page** (constantes `MW`, `MH` et coordonnées dans le script). | `produits/fournisseur-gelato.md` |

**Action du matin :** télécharger les gabarits Printful de l'affiche 21 x 30 cm et du mug 11 oz. Si les pixels diffèrent, modifier `AW, AH` ou `MW, MH` dans le script, relancer `--tout` et vérifier les aperçus.

## 3. Polices (toutes sous licence OFL, usage commercial autorisé)
- **Fraunces** (Bold et Regular) : prénoms.
- **Caveat** (Bold) : « Maman de » et sous-titres manuscrits.
- **Inter** (Bold) : capitales espacées et mentions.

Les fichiers de Fraunces et Caveat installés ne contiennent que le jeu latin de base, donc pas de « œ ». C'est pour cela que les textes écrivent « coeur ». Les accents français (é, è, à, ç…) sont bien présents. Pour ouvrir les SVG dans Inkscape, installer les trois familles (Google Fonts) sur l'ordinateur. Sans elles, le SVG s'affiche avec une police de remplacement.

## 4. Choix du modèle et saisie de la personnalisation (choix documenté)

### Ce que permettent les fournisseurs (d'après les relevés)
- **Printful** (fournisseur retenu) : son outil de personnalisation natif accepte **le texte seulement**, et le marchand doit **saisir le texte à la main**. Les commandes arrivent en brouillon « Personalization required ». Printful **ne recueille pas le texte du client sur la boutique Shopify**, et **il n'y a pas de personnalisation par photo native**. Une page récente parle d'une fonction réservée à Etsy : à vérifier. Les apps tierces sont payantes (gfx 25 USD/mois + 2,50 USD par article ; Personalize.design à partir de 29 USD/mois + 0,45 USD par article ; prix à vérifier).
- **Gelato** : le Personalization Studio permet le texte et la photo, mais il fait partie de **Gelato+ (abonnement payant)**. Gelato n'est pas le fournisseur retenu.

### Décision pour le lancement (aucun abonnement)
1. **Choix du design : option de variante Shopify « Modèle »**, toutes les valeurs au même prix.
   - Affiche : « Modèle 1 : Arche », « Modèle 2 : Médaillon », « Modèle 3 : Géométrique ».
   - Mug : « Modèle 1 : Classique », « Modèle 2 : Badge et pattes », « Modèle 3 : Étoiles ».
   - Coffret : une seule option « Modèle », 3 valeurs, soit 3 variantes. Chaque valeur est une paire assortie (même numéro de modèle) : « Modèle 1 » = affiche Arche + mug Classique, « Modèle 2 » = affiche Médaillon + mug Badge et pattes, « Modèle 3 » = affiche Géométrique + mug Étoiles.
   - Dans `boutique/produits-import.csv`, les valeurs importées sont « Modèle 1 », « Modèle 2 », « Modèle 3 » ; les noms (Arche, Classique…) figurent dans la description. On peut renommer les valeurs dans l'admin si l'on préfère les libellés complets.
   - Chaque variante a pour image son `apercu.png` (pour le coffret, les deux aperçus de la paire ou un montage), ce qui montre le bon visuel quand le client change d'option.
2. **Prénom : champ texte de commande « Prénom de l'animal »** (propriété de ligne Shopify), obligatoire, 14 caractères au maximum (voir section 1). Le snippet complet à utiliser est `boutique/personnalisation-snippet.liquid` ; exemple simplifié pour le formulaire produit du thème (à adapter au thème, champ placé dans le `<form>` d'ajout au panier) :
   ```liquid
   <label for="prenom-animal">Prénom de l'animal (14 caractères max., espaces compris)</label>
   <input id="prenom-animal" type="text" name="properties[Prénom de l'animal]"
          maxlength="14" required autocomplete="off">
   <p>Le prénom est imprimé tel que vous l'écrivez (majuscules et accents compris).</p>
   ```
   Le mug porte toujours « Maman de ». Une propriété « Texte avant le prénom » (Maman de / Papa de) pourra s'ajouter plus tard, car le script la gère déjà (`--prefixe "Papa de"`).
3. **Photo (affiche et coffret) : envoi par e-mail après la commande**, avec le numéro de commande. Une phrase sur la fiche produit et dans l'e-mail de confirmation l'annonce : « Après votre commande, envoyez la photo de votre animal à contact@atelierpetitetruffe.fr en indiquant votre numéro de commande. » Recommandations à donner au client : photo nette, bien éclairée, animal centré, fichier d'origine (pas une capture d'écran). Côté technique, le grand côté du cadre fait environ 1 600 à 2 000 px. La photo devrait donc faire **au moins 1 800 px de large pour une qualité optimale (300 dpi)**. **En dessous de 900 px** (environ 150 dpi, le minimum de Printful), il faut demander une autre photo. Le script affiche un avertissement dans ce cas.
4. **Printful ne doit pas imprimer le fichier d'exemple.** Il faut régler l'envoi des commandes Shopify vers Printful pour qu'elles **attendent une validation manuelle** (nom exact du réglage à vérifier dans le tableau de bord). On remplace ensuite le fichier par le fichier final de la commande avant de valider.
5. Il est conseillé d'envoyer au client par e-mail un aperçu du fichier final avant de valider la production (bon à tirer). C'est manuel, puis on attend sa réponse.

## 5. Préparer le fichier d'impression final

### Méthode A (conseillée) : le script
```bash
cd /home/user/site/lancement/designs/outils
# Affiche, modèle 2, avec la photo reçue par e-mail
python3 petite_truffe_designs.py --produit affiche-portrait-animal --modele 2 \
    --prenom "Princesse Caramel" --photo ~/commandes/1001/photo.jpg --sortie ~/commandes/1001/affiche-1001.png
# Mug, modèle 1
python3 petite_truffe_designs.py --produit mug-maman-de --modele 1 --prenom "Biscuit" --sortie ~/commandes/1001/mug-1001.png
```
- Le script réduit la taille du prénom si besoin et le passe sur 2 lignes sur le mug s'il contient un espace. Il recadre la photo dans le masque sans la déformer (remplissage centré), en tenant compte de l'orientation EXIF. Il exporte le PNG aux dimensions exactes, à 300 dpi, sur fond transparent pour le mug.
- Il écrit aussi le SVG final à côté du PNG.
- Si le prénom ne tient pas, il affiche « À REFAIRE (prénom trop long) » et s'arrête avec un code d'erreur. Il faut alors contacter le client.
- Le recadrage est centré. Si la tête de l'animal n'est pas au centre, recadrer la photo avant de lancer le script (ou utiliser la méthode B).
- Ensuite : ouvrir le PNG, vérifier le prénom lettre par lettre par rapport à la commande, puis le téléverser dans la commande Printful.

### Méthode B : à la main dans Inkscape (logiciel gratuit)
1. Ouvrir `modele-N-nom.svg` (avec les polices Fraunces, Caveat et Inter installées).
2. **Prénom** : double-cliquer sur « Biscuit » et taper le prénom. Sur le mug, faire de même sur la 2e face (`prenom-2`). Si le texte dépasse la zone (sur l'affiche : plus de 2 000 px de large pour l'arche, 1 700 px pour le médaillon dans sa bannière, 1 900 px pour le géométrique), réduire la taille de police, sans aller sous la taille minimale du modèle (affiche : environ 150 à 200 px ; mug : environ 95 à 130 px).
3. **Photo** (affiche) : dans le panneau Calques et objets, entrer dans le groupe `zone-photo` et supprimer son contenu (fond hachuré et textes « VOTRE PHOTO ICI »). Importer la photo (Fichier > Importer, option « Incorporer ») **dans ce groupe**, puis la déplacer et l'agrandir pour couvrir tout le cadre. Le masque découpe ce qui dépasse.
4. **Export** : Fichier > Exporter > Page, en PNG, avec la largeur en pixels exacte (2480 pour l'affiche, 2700 pour le mug). Pour le mug, laisser le fond transparent (pas de rectangle de fond).
5. Contrôler le PNG (prénom, accents, netteté de la photo) avant de l'envoyer à Printful.

## 6. Points à vérifier (checklist du matin)
- [ ] Pixels exacts des gabarits Printful : affiche 21 x 30 cm et mug 11 oz (le mug est une hypothèse).
- [ ] Fond perdu de l'affiche Printful.
- [ ] Réglage Printful pour que les commandes Shopify attendent une validation manuelle avant production.
- [ ] Ajout du champ « Prénom de l'animal » dans le thème et de l'option de variante « Modèle » sur les 3 fiches.
- [ ] Phrase « envoyez la photo à contact@atelierpetitetruffe.fr avec votre numéro de commande » sur la fiche de l'affiche, sur celle du coffret et dans l'e-mail de confirmation.
- [ ] Commander un échantillon de chaque produit pour valider les couleurs (bleu nuit et roses à l'impression) : à décider, car c'est payant.
