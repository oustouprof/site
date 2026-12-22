# Relier la boutique à Printful

État au 22/12/2026 : **préparé et testé contre un faux Printful, pas encore exécuté** (il manque la clé du compte).

## Ce que le lien fait, et ce qu'il ne fait pas
- **25 variantes (7 produits) se relient** : affiche 21 × 30, grande affiche, affiche souvenir, toile, mug « Maman de », mug photo, tote brodé. Une vente payée doit alors arriver dans Printful.
- **15 variantes (3 produits) restent à créer à la main** : les 2 coffrets et le duo de mugs. Une variante Shopify ne se relie qu'à un seul article Printful, et ceux-ci en contiennent deux.
- **La photo et le prénom restent à mettre commande par commande.** Le lien porte un fichier provisoire « À PERSONNALISER » : il faut le remplacer par le fichier du client avant de confirmer.
- **Réglage obligatoire avant de relier : confirmation manuelle des commandes** dans Printful (réglages de la boutique, onglet des commandes). Sinon le fichier provisoire pourrait partir à l'impression.

## Déjà fait dans Shopify
- La « Livraison standard (incluse) » à 0 € du marché France couvre aussi le lieu « Printful » (avant, seulement l'adresse de la boutique). Sans cela, un produit relié risquait de ne plus avoir de livraison à la caisse. Pour annuler : `marketUpdate`, `originLocationsToRemove`.
- Le lieu « Printful » est aussi rattaché au « Profil général » de livraison.

## Dans l'ordre, quand la clé est là
1. `python3 relier.py etat`
2. `python3 relier.py relier --sku PT-MUG-11-M1 --executer` : une seule variante, puis comparer la fiche Shopify avant/après (prix, images, lieu d'expédition, disponibilité).
3. `python3 relier.py relier --executer`, puis revérifier les 25 dans Shopify.
4. Comparer la taille des fichiers avec `/mockup-generator/printfiles/<produit>`.
5. Commande test gratuite, sans rien confirmer dans Printful.

`relier.py` ne sait que lire et relier : il n'appelle jamais les commandes et ne peut donc rien acheter.
