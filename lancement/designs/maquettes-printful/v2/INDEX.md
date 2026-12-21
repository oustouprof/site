# Visuels des fiches produits, v2 (21/12/2026)

> **22/12/2026 : images refaites** (textes alternatifs à jour ci-dessous, aussi dans `marque/palettes/correspondance-images.json`) avec les designs imprimés de la palette A (fonds blanc / bleu nuit, rose poudré, voir `marque/palettes/REBRAND-22-12.md`). Planches agrandies : affiche et toile = modèle 1 en grand à gauche, modèles 2 et 3 à droite ; mugs = 1 en haut, 2 en bas. Maquettes v1 des coffrets, duos et mugs portrait : produits en diagonale. Maquettes v1 avec photo (affiche, toile, mug portrait, coffrets) : animal illustré (chien Biscuit pour Arche et Géométrique, chat Caramel pour Médaillon, prénom du mug des coffrets assorti).

Généré par `designs/outils/visuels_fiches_v2.py` (photos Printful dans le dossier donné par `--photos`). JPG 1600 x 1600 px, tous sous 400 Ko (de 120 à 240 Ko). **Rien n'est encore envoyé dans Shopify.**

**Ce que montrent ces images :**
- les produits sont les **photos officielles Printful des produits vierges** (catalogue public), avec notre design posé dessus ; aucune image générée par IA ;
- l'animal est un **dessin fait en code** (`designs/outils/illustrations_animaux.py` : chien « Biscuit », chat « Caramel »), jamais une photo ; chaque image qui le montre le dit (« Exemple illustré » ou « animal illustré ») ;
- chaque image porte en bas la mention « Maquette … » ; les infographies portent « Maquette : infographie Petite Truffe, ce n'est pas une photo du produit » ;
- mug noir : rendu **volontairement plus sombre** que les maquettes v1 (sans encre blanche), signalé comme estimé ;
- dimensions : relevées le 21/12/2026 sur `https://api.printful.com/products/{268,19,300,403,3}` (affiche 21 × 30 cm, 189 g/m² ; mug blanc 9,6 cm × Ø 8,2 cm ; mug noir 9,8 cm × Ø 8,5 cm ; mug intérieur rose 9,6 cm × Ø 8,3 cm ; toile 8 × 10 po = 20,3 × 25,4 cm, châssis 1,25 po ≈ 3,2 cm). « 11 oz ≈ 33 cl » est une conversion (11 oz liquides US = 325 ml), Printful ne donne pas de contenance en ml ;
- aucune image ne parle de Noël ni d'un délai de livraison avant une date.

**Ordre conseillé sur chaque fiche :** 1) maquette v1 du modèle 1 (image principale), 2) planche des 3 modèles, 3) avant / après (produits avec photo), 4) comment ça marche, 5) dimensions, 6) maquettes v1 des modèles 2 et 3 (déjà reliées aux variantes), 7) comparaison noir / blanc pour le mug portrait.

**Nombre d'images par produit (3 maquettes v1 + v2) :** affiche 7, toile 7, mug portrait 8, coffret affiche + mug 7, coffret toile + mug 7, mug « Maman de » 6, duo de mugs 6.

---

## affiche-portrait-animal (7 images)

| Fichier | Texte alternatif proposé | Mention sur l'image |
|---|---|---|
| `../affiche-portrait-animal/affiche-modele-1.jpg` (v1) | Affiche portrait animal personnalisée 21 × 30 cm tenue à deux mains, modèle Arche avec un chien illustré et le prénom Biscuit (maquette Petite Truffe) | Maquette : photo du produit Printful + notre design (animal illustré, prénom d'exemple) |
| `../affiche-portrait-animal/affiche-modele-2.jpg` (v1) | Affiche portrait animal personnalisée 21 × 30 cm, modèle Médaillon sur fond bleu nuit avec un chat roux illustré et le prénom Caramel (maquette Petite Truffe) | idem |
| `../affiche-portrait-animal/affiche-modele-3.jpg` (v1) | Affiche portrait animal personnalisée 21 × 30 cm, modèle Géométrique avec un chien illustré et le prénom BISCUIT en capitales (maquette Petite Truffe) | idem |
| `affiche-portrait-animal/affiche-portrait-animal-planche-3-modeles.jpg` | Les 3 modèles de l'affiche portrait animal personnalisée : Arche en grand avec un chien illustré, Médaillon avec un chat roux illustré, Géométrique (maquette Petite Truffe) | Maquette : photo du produit Printful + notre design (animal illustré, prénom d'exemple) ; « Exemple illustré » |
| `affiche-portrait-animal/affiche-portrait-animal-avant-apres.jpg` | Exemple illustré d'affiche portrait animal personnalisée : à gauche le dessin d'un chien, à droite l'affiche Arche avec ce chien et le prénom Biscuit (maquette Petite Truffe) | idem, badge « Exemple illustré » |
| `affiche-portrait-animal/affiche-portrait-animal-comment-ca-marche.jpg` | Comment commander une affiche portrait animal personnalisée en 4 étapes : modèle, prénom, photo à ajouter, aperçu reçu par e-mail et validé avant impression (maquette Petite Truffe) | Maquette : infographie Petite Truffe, ce n'est pas une photo du produit |
| `affiche-portrait-animal/affiche-portrait-animal-dimensions.jpg` | Dimensions de l'affiche portrait animal personnalisée : 21 × 30 cm, comparée à une carte bancaire à la même échelle (maquette Petite Truffe) | Maquette : photo du produit Printful + notre design · dimensions d'après la fiche Printful |

## toile-portrait-animal (7 images)

| Fichier | Texte alternatif proposé | Mention sur l'image |
|---|---|---|
| `../toile-portrait-animal/toile-modele-1.jpg` (v1) | Toile portrait animal personnalisée 20 × 25 cm sur châssis, modèle Arche avec un chien illustré et le prénom Biscuit (maquette Petite Truffe) | Maquette : photo du produit Printful + notre design (animal illustré, prénom d'exemple) |
| `../toile-portrait-animal/toile-modele-2.jpg` (v1) | Toile portrait animal personnalisée 20 × 25 cm, modèle Médaillon sur fond bleu nuit avec un chat roux illustré et le prénom Caramel (maquette Petite Truffe) | idem |
| `../toile-portrait-animal/toile-modele-3.jpg` (v1) | Toile portrait animal personnalisée 20 × 25 cm, modèle Géométrique avec un chien illustré et le prénom BISCUIT (maquette Petite Truffe) | idem |
| `toile-portrait-animal/toile-portrait-animal-planche-3-modeles.jpg` | Les 3 modèles de la toile portrait animal personnalisée : Arche en grand avec un chien illustré, Médaillon avec un chat roux illustré, Géométrique (maquette Petite Truffe) | Maquette … (animal illustré, prénom d'exemple) ; « Exemple illustré » |
| `toile-portrait-animal/toile-portrait-animal-avant-apres.jpg` | Exemple illustré de toile portrait animal personnalisée : le dessin d'un chien devient une toile modèle Arche au prénom de Biscuit (maquette Petite Truffe) | idem, badge « Exemple illustré » |
| `toile-portrait-animal/toile-portrait-animal-comment-ca-marche.jpg` | Comment commander une toile portrait animal personnalisée en 4 étapes : modèle, prénom, photo à ajouter, aperçu reçu par e-mail et validé avant impression (maquette Petite Truffe) | Maquette : infographie Petite Truffe, ce n'est pas une photo du produit |
| `toile-portrait-animal/toile-portrait-animal-dimensions.jpg` | Dimensions de la toile portrait animal personnalisée : 20,3 × 25,4 cm, châssis de 3,2 cm, comparée à une carte bancaire (maquette Petite Truffe) | Maquette … · dimensions d'après la fiche Printful |

## mug-portrait-animal (8 images)

| Fichier | Texte alternatif proposé | Mention sur l'image |
|---|---|---|
| `../mug-portrait-animal/mug-portrait-modele-1.jpg` (v1) | Mug portrait animal personnalisé, noir brillant et blanc intérieur rose, modèle Arche avec un chien illustré et le prénom Biscuit (maquette Petite Truffe) | Maquette : photo du produit Printful + notre design (animal illustré, prénom d'exemple) |
| `../mug-portrait-animal/mug-portrait-modele-2.jpg` (v1) | Mug portrait animal personnalisé, noir brillant et blanc intérieur rose, modèle Médaillon avec un chat roux illustré et le prénom Caramel (maquette Petite Truffe) | idem |
| `../mug-portrait-animal/mug-portrait-modele-3.jpg` (v1) | Mug portrait animal personnalisé, noir brillant et blanc intérieur rose, modèle Géométrique avec un chien illustré et le prénom BISCUIT (maquette Petite Truffe) | idem |
| `mug-portrait-animal/mug-portrait-animal-planche-3-modeles.jpg` | Les 3 modèles du mug portrait animal personnalisé sur le mug blanc intérieur rose : Arche, Médaillon, Géométrique, avec un chien et un chat illustrés (maquette Petite Truffe) | Maquette … (animal illustré, prénom d'exemple) |
| `mug-portrait-animal/mug-portrait-animal-noir-ou-blanc.jpg` | Comparaison du mug portrait animal noir et blanc intérieur rose avec le même design : sur le mug noir, imprimé sans encre blanche, les couleurs sont plus sombres (maquette Petite Truffe) | Maquette (simulation) : photos des mugs Printful + notre design, rendu du mug noir estimé |
| `mug-portrait-animal/mug-portrait-animal-avant-apres.jpg` | Exemple illustré de mug portrait animal personnalisé : le dessin d'un chat roux devient un mug blanc intérieur rose au prénom de Caramel (maquette Petite Truffe) | Maquette … (animal illustré, prénom d'exemple), badge « Exemple illustré » |
| `mug-portrait-animal/mug-portrait-animal-comment-ca-marche.jpg` | Comment commander un mug portrait animal personnalisé en 4 étapes : modèle, prénom, photo à ajouter, aperçu reçu par e-mail et validé avant impression (maquette Petite Truffe) | Maquette : infographie Petite Truffe, ce n'est pas une photo du produit |
| `mug-portrait-animal/mug-portrait-animal-dimensions.jpg` | Dimensions du mug portrait animal personnalisé 11 oz : blanc intérieur rose 9,6 cm × Ø 8,3 cm, noir 9,8 cm × Ø 8,5 cm (maquette Petite Truffe) | Maquette … · dimensions d'après la fiche Printful |

## mug-maman-de (6 images)

| Fichier | Texte alternatif proposé | Mention sur l'image |
|---|---|---|
| `../mug-maman-de/mug-maman-de-modele-1.jpg` (v1) | Mug « Maman de » personnalisé au prénom du chien ou du chat, modèle Classique, « Maman de » rose et prénom Biscuit bleu nuit (maquette Petite Truffe) | Maquette : photo du produit Printful + notre design (prénom d'exemple) |
| `../mug-maman-de/mug-maman-de-modele-2.jpg` (v1) | Mug « Maman de » personnalisé, modèle Badge et pattes : badge rond bleu nuit au prénom Biscuit, petites pattes roses (maquette Petite Truffe) | idem |
| `../mug-maman-de/mug-maman-de-modele-3.jpg` (v1) | Mug « Maman de » personnalisé, modèle Étoiles, prénom Biscuit en bleu nuit entouré de petits motifs (maquette Petite Truffe) | idem |
| `mug-maman-de/mug-maman-de-planche-3-modeles.jpg` | Les 3 modèles du mug « Maman de » personnalisé : Classique, Badge et pattes, Étoiles, avec le prénom Biscuit (maquette Petite Truffe) | Maquette : photo du produit Printful + notre design (prénom d'exemple) |
| `mug-maman-de/mug-maman-de-comment-ca-marche.jpg` | Comment commander un mug « Maman de » personnalisé en 4 étapes : modèle, prénom, aucune photo à envoyer, fabrication puis expédition (maquette Petite Truffe) | Maquette : infographie Petite Truffe, ce n'est pas une photo du produit |
| `mug-maman-de/mug-maman-de-dimensions.jpg` | Dimensions du mug « Maman de » personnalisé 11 oz : hauteur 9,6 cm, diamètre 8,2 cm, environ 33 cl (maquette Petite Truffe) | Maquette … · dimensions d'après la fiche Printful |

## duo-mugs-maman-papa (6 images)

| Fichier | Texte alternatif proposé | Mention sur l'image |
|---|---|---|
| `../duo-mugs-maman-papa/duo-modele-1.jpg` (v1) | Duo de mugs personnalisés « Maman de » et « Papa de » Biscuit, modèle Classique (maquette Petite Truffe) | Maquette : photo du produit Printful + notre design (prénom d'exemple) |
| `../duo-mugs-maman-papa/duo-modele-2.jpg` (v1) | Duo de mugs personnalisés « Maman de » et « Papa de » Biscuit, modèle Badge et pattes bleu nuit (maquette Petite Truffe) | idem |
| `../duo-mugs-maman-papa/duo-modele-3.jpg` (v1) | Duo de mugs personnalisés « Maman de » et « Papa de » Biscuit, modèle Étoiles (maquette Petite Truffe) | idem |
| `duo-mugs-maman-papa/duo-mugs-maman-papa-planche-3-modeles.jpg` | Les 3 modèles du duo de mugs personnalisés « Maman de » et « Papa de » : Classique, Badge et pattes, Étoiles (maquette Petite Truffe) | Maquette : photo du produit Printful + notre design (prénom d'exemple) |
| `duo-mugs-maman-papa/duo-mugs-maman-papa-comment-ca-marche.jpg` | Comment commander le duo de mugs personnalisés « Maman de » et « Papa de » en 4 étapes, sans photo à envoyer (maquette Petite Truffe) | Maquette : infographie Petite Truffe, ce n'est pas une photo du produit |
| `duo-mugs-maman-papa/duo-mugs-maman-papa-dimensions.jpg` | Dimensions du duo de mugs personnalisés : 2 mugs de 11 oz, hauteur 9,6 cm, diamètre 8,2 cm (maquette Petite Truffe) | Maquette … · dimensions d'après la fiche Printful |

## coffret-affiche-mug (7 images)

| Fichier | Texte alternatif proposé | Mention sur l'image |
|---|---|---|
| `../coffret-affiche-mug/coffret-affiche-mug-modele-1.jpg` (v1) | Coffret cadeau affiche portrait animal et mug personnalisés : affiche Arche avec un chien illustré et mug Classique, prénom Biscuit (maquette Petite Truffe) | Maquette : photo du produit Printful + notre design (animal illustré, prénom d'exemple) |
| `../coffret-affiche-mug/coffret-affiche-mug-modele-2.jpg` (v1) | Coffret affiche et mug personnalisés : affiche Médaillon avec un chat roux illustré et mug Badge et pattes, prénom Caramel (maquette Petite Truffe) | idem |
| `../coffret-affiche-mug/coffret-affiche-mug-modele-3.jpg` (v1) | Coffret affiche et mug personnalisés : affiche Géométrique avec un chien illustré et mug Étoiles, prénom Biscuit (maquette Petite Truffe) | idem |
| `coffret-affiche-mug/coffret-affiche-mug-planche-3-modeles.jpg` | Les 3 duos assortis du coffret affiche et mug personnalisés, avec un chien et un chat illustrés et leurs prénoms Biscuit et Caramel (maquette Petite Truffe) | Maquette … (animal illustré, prénom d'exemple) ; « Exemple illustré » |
| `coffret-affiche-mug/coffret-affiche-mug-avant-apres.jpg` | Exemple illustré du coffret affiche et mug personnalisés : le dessin d'un chien devient une affiche Arche et un mug « Maman de Biscuit » (maquette Petite Truffe) | idem, badge « Exemple illustré » |
| `coffret-affiche-mug/coffret-affiche-mug-comment-ca-marche.jpg` | Comment commander le coffret affiche et mug personnalisés en 4 étapes : modèle, prénom, photo à ajouter, aperçu reçu par e-mail et validé avant impression (maquette Petite Truffe) | Maquette : infographie Petite Truffe, ce n'est pas une photo du produit |
| `coffret-affiche-mug/coffret-affiche-mug-dimensions.jpg` | Dimensions du coffret affiche et mug personnalisés : affiche 21 × 30 cm et mug 9,6 cm de haut, à l'échelle avec une carte bancaire (maquette Petite Truffe) | Maquette … · dimensions d'après la fiche Printful |

## coffret-toile-mug (7 images)

| Fichier | Texte alternatif proposé | Mention sur l'image |
|---|---|---|
| `../coffret-toile-mug/coffret-toile-mug-modele-1.jpg` (v1) | Coffret cadeau toile portrait animal et mug personnalisés : toile Arche avec un chien illustré et mug Classique, prénom Biscuit (maquette Petite Truffe) | Maquette : photo du produit Printful + notre design (animal illustré, prénom d'exemple) |
| `../coffret-toile-mug/coffret-toile-mug-modele-2.jpg` (v1) | Coffret toile et mug personnalisés : toile Médaillon avec un chat roux illustré et mug Badge et pattes, prénom Caramel (maquette Petite Truffe) | idem |
| `../coffret-toile-mug/coffret-toile-mug-modele-3.jpg` (v1) | Coffret toile et mug personnalisés : toile Géométrique avec un chien illustré et mug Étoiles, prénom Biscuit (maquette Petite Truffe) | idem |
| `coffret-toile-mug/coffret-toile-mug-planche-3-modeles.jpg` | Les 3 duos assortis du coffret toile et mug personnalisés, avec un chien et un chat illustrés et leurs prénoms Biscuit et Caramel (maquette Petite Truffe) | Maquette … (animal illustré, prénom d'exemple) ; « Exemple illustré » |
| `coffret-toile-mug/coffret-toile-mug-avant-apres.jpg` | Exemple illustré du coffret toile et mug personnalisés : le dessin d'un chien devient une toile Arche et un mug « Maman de Biscuit » (maquette Petite Truffe) | idem, badge « Exemple illustré » |
| `coffret-toile-mug/coffret-toile-mug-comment-ca-marche.jpg` | Comment commander le coffret toile et mug personnalisés en 4 étapes : modèle, prénom, photo à ajouter, aperçu reçu par e-mail et validé avant impression (maquette Petite Truffe) | Maquette : infographie Petite Truffe, ce n'est pas une photo du produit |
| `coffret-toile-mug/coffret-toile-mug-dimensions.jpg` | Dimensions du coffret toile et mug personnalisés : toile 20,3 × 25,4 cm et mug 9,6 cm de haut, à l'échelle avec une carte bancaire (maquette Petite Truffe) | Maquette … · dimensions d'après la fiche Printful |

---

## Points à vérifier avant de publier ces images
1. **« Aperçu envoyé avant impression »** (infographies et avant / après des produits avec photo) : c'est la procédure de `operations/traitement-commande.md`, mais le paragraphe correspondant de l'e-mail de confirmation est encore **facultatif** (`emails/notifications/confirmation-commande.md`, paragraphe A). Si le fondateur ne l'active pas, il faut retirer cette mention des images (régénérer après avoir modifié `ETAPES_PHOTO` et `avant_apres()`).
2. **Délais** écrits sur les infographies (fabrication 2 à 5 jours ouvrés, livraison 4 à 10 jours ouvrés) : ceux du journal de bord, à confirmer sur les premières commandes.
3. **Mug noir** : rendu estimé. Les maquettes v1 du mug portrait montrent le mug noir **plus clair** que la comparaison v2 : à remplacer par une vraie photo dès la première commande.
4. **Duo de mugs** : la façon dont le client saisit les deux textes n'est pas encore vérifiée (journal, section 7) ; les images montrent le même prénom sur les deux mugs.
