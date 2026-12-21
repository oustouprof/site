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
