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
Deux modèles sobres pour un animal disparu, sur l'affiche 21 x 30 cm ou la toile 8 x 10 po : **1 « Étoiles »** (photo en arche, fines étoiles sauge, fond crème) et **2 « Arc discret »** (photo en médaillon sous un arc-en-ciel très pâle, fond sable). Prénom, dates facultatives (naissance – départ, les deux ou aucune, texte libre : « 2011 », « mars 2011 »), phrase « Pour toujours dans nos cœurs ». Pas de pattes, pas d'humour.
- Commande : `python3 souvenir.py --produit affiche --modele 1 --prenom "Biscuit" --naissance 2011 --depart 2025 --photo photo.jpg --sortie souvenir-1001.png` (toile : `--produit toile`, ajouter `--bord-toile miroir` si l'éditeur Printful demande des bords). Le contrôle de la photo est le même que pour l'affiche (cadres identiques aux modèles 1 et 2). « À REFAIRE » = prénom trop long.
- Exemples (animal illustré, pas de photo réelle) : `python3 souvenir.py --exemples` écrit dans `../souvenir/` les aperçus affiche et toile des 2 modèles, avec et sans dates, les SVG vierges modifiables et une maquette sur la photo Printful de la toile.
- Pas encore en vente : produit, collection et texte d'accompagnement à créer après validation du fondateur (ton très attentionné, jamais de publicité ciblée sur le deuil, voir prompt maître 6.5). Photos anciennes ou imparfaites : toujours vérifier à la main et envoyer l'aperçu avant impression.

# Visuels des fiches produits v2 (`visuels_fiches_v2.py`)
`python3 visuels_fiches_v2.py` écrit dans `../maquettes-printful/v2/<handle>/` la planche des 3 modèles, l'infographie « Comment ça marche », l'image des dimensions, l'avant / après (produits avec photo) et la comparaison mug noir / blanc intérieur rose. Liste et textes alternatifs : `../maquettes-printful/v2/INDEX.md`. Animaux d'exemple dessinés en code : `illustrations_animaux.py` (chien « Biscuit », chat « Simba »).
