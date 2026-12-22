# Plaid photo personnalisé : designs (kit OPTIONNEL)

*Préparé dans la nuit du 21/12/2026.* **Le plaid n'est pas lancé** : il est écarté tant que son coût livré TTC réel n'est pas connu (voir `../../boutique/optionnel/README.md`). Ces fichiers servent seulement s'il redevient viable.

Trois modèles originaux qui reprennent ceux de l'affiche (arche, médaillon, géométrique), recomposés pour les proportions du plaid. Ils sont faits uniquement de typographie, de formes simples et de petites illustrations dessinées en code (pattes, os, poisson, coeurs, étoiles). Aucune marque, aucune photo réelle, aucune image générée par IA. Dans les aperçus, la « photo » est une composition abstraite de cercles.

## 1. Modèles

| Modèle | Dossier | Fond | Polices | Prénom « Biscuit » | Test « Princesse Caramel » (17 car.) | Longueur max. mesurée |
|---|---|---|---|---|---|---|
| 1 Arche | `modele-1-arche/` | blanc, filet rose poudré | Fraunces Bold (prénom), Caveat Bold (sous-titre) | 380 unités | tient sur 1 ligne (203) | 18 caractères |
| 2 Médaillon | `modele-2-medaillon/` | bleu nuit | Fraunces Bold (prénom dans le ruban), Inter Bold (sous-titre en capitales) | 310 unités | tient sur 1 ligne (169) | 18 caractères |
| 3 Géométrique | `modele-3-geometrique/` | blanc | Inter Bold en capitales (prénom), Caveat Bold | 280 unités | tient sur 1 ligne (153) | 18 (mot seul), 19 (avec espace) |

Tailles en unités du SVG (1 unité = 3 px d'impression). La règle de la boutique (14 caractères dans le champ actuel, 17 au maximum prévu) convient donc aux 3 modèles du plaid.

Contenu de chaque dossier :
- `modele-N-nom.svg` : fichier modifiable. Le prénom est un vrai texte (`id="prenom"`) dans une police nommée ; sous-titre `id="sous-titre"` ; la photo va dans le groupe `id="zone-photo"`, découpé par un masque (`clipPath`), marqué « VOTRE PHOTO ICI ». `viewBox` de 2500 x 3000 unités, rendu à 7500 x 9000 px.
- `impression-7500x9000px.png` : PNG d'impression, 7500 x 9000 px, enregistré à 150 dpi, prénom d'exemple « Biscuit » et cadre photo vide. **Ce n'est pas un fichier à envoyer tel quel pour une commande.**
- `apercu.png` : aperçu 1200 x 1200 px avec la mention « Visuel de design, ce n'est pas une photo du produit ».
- `test-nom-long.png` : le même aperçu avec « Princesse Caramel ».

## 2. Dimensions : À CONFIRMER avec le gabarit Printful

- Produit : Printful « Throw Blanket » 50 x 60 po (127 x 153 cm), polyester, **pas polaire** (`produits/fournisseur-printful.md`).
- Fichier : **7500 x 9000 px à 150 dpi, en portrait** = 50 x 60 po x 150. C'est **mon calcul, à confirmer avec le gabarit « File guidelines » de Printful** (pixels, orientation, fond perdu). Printful demande 150 dpi minimum, sRGB, image à fond perdu, détails importants loin des bords (relevé).
- **Si le gabarit est en paysage (9000 x 7500)** : tourner le PNG de 90° suffit, c'est le même plaid tenu dans l'autre sens. Si les pixels diffèrent, modifier `PW, PH` (et au besoin `VW, VH`) dans `outils/plaid_designs.py`, relancer `--tout` et revérifier les aperçus.
- Marge de sécurité choisie : textes et photo à plus de 450 px (3 po, environ 7,5 cm) des bords, à cause de l'ourlet. Seuls les décors (filet, cercles, étoiles) vont jusqu'au bord. À ajuster selon le gabarit.

## 3. Point d'attention : la résolution de la photo client

Le cadre photo du plaid est grand (environ 4 800 à 5 100 px de côté à l'impression). Une photo de téléphone de 12 Mpx (4 032 x 3 024 px) n'y donne qu'**environ 90 dpi** (test fait avec le script), sous les 150 dpi recommandés par Printful. Sur un plaid regardé à distance, c'est souvent acceptable, mais **à valider sur un échantillon** avant de lancer le produit. Le script affiche un avertissement sous 100 dpi effectifs. La fiche produit demande donc le fichier d'origine en pleine résolution et annonce qu'on prévient le client avant impression si la photo risque d'être floue.

## 4. Préparer un fichier final de commande

```bash
cd /home/user/site/lancement/designs/outils
python3 plaid_designs.py --modele 2 --prenom "Princesse Caramel" \
    --photo ~/commandes/1001/photo.jpg --sortie ~/commandes/1001/plaid-1001.png
# tout régénérer (SVG, PNG d'impression, aperçus, tests) : environ 20 secondes
python3 plaid_designs.py --tout
```
Le script réutilise les fonctions de `petite_truffe_designs.py` (mêmes couleurs, polices, illustrations). Il réduit la taille du prénom si besoin, recadre la photo dans le masque sans la déformer (remplissage centré, orientation EXIF respectée), affiche la résolution effective de la photo, écrit le PNG 7500 x 9000 px à 150 dpi et le SVG final à côté. Si le prénom ne tient pas, il affiche « À REFAIRE (prénom trop long) » et s'arrête avec le code 2. Méthode manuelle dans Inkscape : la même que pour l'affiche (`../README.md`, section 5, méthode B), avec une largeur d'export de 7500 px.

## 5. Avant d'utiliser ces fichiers
- [ ] Gabarit Printful du Throw Blanket 50 x 60 po : pixels, orientation, fond perdu, marge de couture.
- [ ] Échantillon : rendu des couleurs (bleu nuit et roses sur polyester) et netteté d'une photo de téléphone à environ 90 dpi.
- [ ] Impression sur une face ou deux (fiche Printful).
