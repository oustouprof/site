# Le plus simple : une seule commande (`preparer_commande.py`)
**Installation, une seule fois**, dans ce dossier : `python3 -m pip install -r requirements.txt` (Windows : `py -m pip install -r requirements.txt`, puis `py` à la place de `python3`). Les polices sont lues dans le dépôt, il n'y a rien d'autre à installer.

`python3 preparer_commande.py --commande 1001 --produit affiche-portrait-animal --modele 1 --prenom "Câline" --photo photo.heic --centre 50,35`

- Crée dans `PetiteTruffe-commandes/1001/` (dossier de l'utilisateur, **hors du dépôt**) : les fichiers `IMPRESSION.png` pour Printful, `APERCU-CLIENT.jpg` avec le filigrane « APERÇU » à envoyer au client, et `fiche.txt` à relire.
- Marche pour les 13 produits : coffrets et duo de mugs (deux fichiers), souvenir (`--taille 21x30` ou `30x40`, `--naissance`, `--depart`), bandana (`--taille S`, `M` ou `L` ; modèle 1 Pattes, 2 Rayures, 3 Étoiles). Mug portrait noir : ajouter `--couleur noir`.
- **`--centre x,y` : toujours regarder où est la tête.** Position de la tête dans la photo, en % (0,0 en haut à gauche, 50,50 au milieu). Sans ce réglage, l'arche ou le médaillon peut couper le museau. `--zoom 1.4` resserre.
- Accepte les photos d'iPhone (HEIC), les remet à l'endroit et convertit leurs couleurs. S'arrête si la photo est trop petite ou floue, si le prénom est trop long ou contient un emoji.
- Vérifier l'outil après une modification : `python3 test_preparer_commande.py` (environ 30 secondes).
- Les tailles en pixels restent **à vérifier dans l'éditeur Printful**.

Le détail produit par produit, avec l'ancien script, est ci-dessous.

# Préparer les fichiers d'une commande
1. Ouvrir un terminal dans ce dossier (`lancement/designs/outils`). Garder la photo du client et noter le prénom et le numéro du modèle (1, 2 ou 3).
2. Vérifier d'abord la photo : `python3 petite_truffe_designs.py --controle-seul --produit toile-portrait-animal --modele 2 --photo photo.jpg`. Si « Refus », demander une autre photo. Si « Limite », prévenir le client.
3. Affiche : `python3 petite_truffe_designs.py --produit affiche-portrait-animal --modele 1 --prenom "Biscuit" --photo photo.jpg --sortie affiche-1001.png`
4. Mug « Maman de » : `--produit mug-maman-de --modele 1 --prenom "Biscuit" --sortie mug-1001.png` (ajouter `--prefixe "Papa de"` pour le mug papa du duo).
5. Toile : `--produit toile-portrait-animal --modele 1 --prenom "Biscuit" --photo photo.jpg --sortie toile-1001.png` (ajouter `--bord-toile miroir` si l'éditeur Printful demande des bords).
6. Mug portrait (noir ou blanc intérieur rose, même fichier) : `--produit mug-portrait-animal --modele 1 --prenom "Biscuit" --photo photo.jpg --sortie mug-portrait-1001.png`
7. Coffrets : `--produit coffret-toile-mug --modele 1 ... --sortie coffret-1001.png` donne `coffret-1001-toile.png` et `coffret-1001-mug.png`. Le coffret affiche + mug se fait en lançant les étapes 3 et 4 avec le même numéro.
8. « À REFAIRE » veut dire que le prénom est trop long : proposer un prénom plus court ou un autre modèle.
9. Ouvrir chaque PNG, relire le prénom lettre par lettre, puis le déposer dans la commande Printful. Toile et mugs : tailles en pixels à confirmer dans l'éditeur Printful (voir `gabarits.json`).

# Collection souvenir « Pour toujours dans nos cœurs » (`souvenir.py`)
Deux modèles sobres pour un animal disparu, sur l'affiche 21 x 30 cm ou la toile 8 x 10 po : **1 « Étoiles »** (photo en arche, fines étoiles rose poudré, fond blanc) et **2 « Arc discret »** (photo en médaillon sous un arc-en-ciel très pâle, fond rose très pâle). Prénom, dates facultatives (naissance – départ, les deux ou aucune, texte libre : « 2011 », « mars 2011 »), phrase « Pour toujours dans nos cœurs ». Pas de pattes, pas d'humour.
- Commande : `python3 souvenir.py --produit affiche --modele 1 --prenom "Biscuit" --naissance 2011 --depart 2025 --photo photo.jpg --sortie souvenir-1001.png` (toile : `--produit toile`, ajouter `--bord-toile miroir` si l'éditeur Printful demande des bords). Le contrôle de la photo est le même que pour l'affiche (cadres identiques aux modèles 1 et 2). « À REFAIRE » = prénom trop long.
- Exemples (animal illustré, pas de photo réelle) : `python3 souvenir.py --exemples` écrit dans `../souvenir/` les aperçus affiche et toile des 2 modèles, avec et sans dates, les SVG vierges modifiables et une maquette sur la photo Printful de la toile.
- Pas encore en vente : produit, collection et texte d'accompagnement à créer après validation du fondateur (ton très attentionné, jamais de publicité ciblée sur le deuil, voir prompt maître 6.5). Photos anciennes ou imparfaites : toujours vérifier à la main et envoyer l'aperçu avant impression.

# Visuels des fiches produits v2 (`visuels_fiches_v2.py`)
`python3 visuels_fiches_v2.py` écrit dans `../maquettes-printful/v2/<handle>/` la planche des 3 modèles, l'infographie « Comment ça marche », l'image des dimensions, l'avant / après (produits avec photo) et la comparaison mug noir / blanc intérieur rose. Liste et textes alternatifs : `../maquettes-printful/v2/INDEX.md`. Animaux d'exemple dessinés en code : `illustrations_animaux.py` (chien « Biscuit », chat « Caramel »).

# Nouveaux produits v3 (`petite_truffe_designs.py` + `maquettes_v3.py`)
Cinq produits ajoutés au même outil. Le contrôle de la photo (`--controle-seul`) marche pour les quatre produits avec photo (housse et plaid sont à 150 dpi : refus sous 100 dpi, OK dès 150). Toutes les tailles en pixels sont **à vérifier dans l'éditeur Printful** (voir `gabarits.json`). `python3 petite_truffe_designs.py --help` liste les produits.
- Affiche 30 x 40 cm (modèles 1 Arche, 2 Médaillon, 3 Géométrique, comme l'affiche 21 x 30) : `--produit affiche-portrait-animal-30x40 --modele 1 --prenom "Biscuit" --photo photo.jpg --sortie a40-1001.png` (3543 x 4724 px).
- Housse de coussin 45 x 45 cm (mêmes 3 modèles) : `--produit housse-coussin-portrait-animal --modele 2 --prenom "Biscuit" --photo photo.jpg --sortie housse-1001.png` donne `housse-1001.png` (recto, 2850 px) et `housse-1001-verso.png` (verso uni). Coussin intérieur non fourni : le dire au client.
- Tote bag brodé « Maman de » (modèles 1 Chien, 2 Chat, 3 Pattes, sans photo) : `--produit tote-bag-brode-maman-de --modele 1 --prenom "Biscuit" --sortie tote-1001.png`. Fichier transparent 1200 px (≈ 10 cm), 2 couleurs de fil : l'outil affiche les fils à choisir dans l'éditeur Printful (broderie avant). Prénom de 14 caractères au plus, sinon avertissement et « À REFAIRE ».
- Plaid 76 x 102 cm (modèles 1 Arche, 2 Médaillon, 3 Géométrique) : `--produit plaid-portrait-animal --modele 3 --prenom "Biscuit" --photo photo.jpg --sortie plaid-1001.png` (4500 x 6000 px). Il faut une grande photo nette (au moins ~2000 px de large).
- Affiche souvenir (modèles 1 Étoiles, 2 Arc discret) : `--produit affiche-souvenir-animal --modele 1 --taille 30x40 --prenom "Biscuit" --naissance 2011 --depart 2025 --photo photo.jpg --sortie souvenir-1001.png` (`--taille 21x30` par défaut ; dates facultatives, les deux ou aucune).
- Visuels des fiches : `python3 maquettes_v3.py --telecharger --photos /tmp/pfv3` (récupère les photos officielles Printful des produits vierges, dossier au choix, hors du dépôt) puis `python3 maquettes_v3.py --photos /tmp/pfv3` écrit dans `../maquettes-printful/v3/<handle>/`. Liste, ordre et textes alternatifs : `../maquettes-printful/v3/INDEX.md`. Broderie du tote simulée en code, signalée sur l'image.

# Bandana au prénom (`bandana_designs.py`)
**Chaque commande se compose avec ce script** ; les fichiers de `../bandana/` sont seulement des exemples (« Biscuit », taille M). Pas de photo.
- Commande : `python3 bandana_designs.py --prenom "Biscuit" --modele pattes --taille M --sortie bandana-1001.png` (modèles `pattes`, `rayures`, `etoiles` ; tailles `S`, `M`, `L` = variantes Printful 16031, 16032, 16033). « À REFAIRE » = plus de 14 caractères ou caractère non imprimable (emoji).
- Fichier : 2598, 3189 ou 3780 px de côté (150 dpi, **calculé, à vérifier dans l'éditeur Printful**). Si l'éditeur demande une autre taille : ajouter `--px 3300` par exemple. Couture conseillée : « Black ».
- Le prénom est dans le coin bas-droit, en biais : c'est voulu, il est droit une fois le bandana plié en triangle. Ne pas tourner le fichier.
- Visuels de la fiche : `python3 bandana_designs.py --maquettes` écrit dans `../maquettes-printful/v3/bandana-personnalise/`.
