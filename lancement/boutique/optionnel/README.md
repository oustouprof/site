# Kit optionnel : plaid photo personnalisé

*Préparé dans la nuit du 21/12/2026.* **NE PAS IMPORTER `plaid-import.csv` tant que la condition ci-dessous n'est pas vérifiée.** Le plaid était le produit d'appel prévu, mais il est **écarté provisoirement** : avec les coûts estimés cette nuit (prix US en USD, port tiré d'un ancien tableau), son coût livré TTC serait de 45,37 €, pour une marge nette de 5,95 € (9,9 %) à 59,90 €, avec les frais de paiement réels (1,5 % + 0,25 €) (`produits/selection.md`, section 3). Ce kit permet de l'activer en 15 minutes si les vrais coûts le permettent.

## Contenu

| Fichier | Rôle |
|---|---|
| `plaid-import.csv` | Fiche Shopify prête à importer : mêmes en-têtes que `../produits-import.csv`, statut **Brouillon** (`Status = draft`, `Published = FALSE`), prix **59,90 €**, **sans prix barré**, option « Modèle » (Modèle 1, 2, 3), SKU `PT-PLA-5060-M1` à `M3`. |
| `../../designs/plaid-photo-personnalise/` | 3 modèles (arche, médaillon, géométrique) : SVG modifiable, PNG d'impression 7500 x 9000 px, aperçus, tests nom long, et son `README.md` (dimensions à confirmer, résolution de la photo). |
| `../../designs/outils/plaid_designs.py` | Script qui régénère les modèles et prépare le fichier final d'une commande. |

## Condition d'activation (les deux doivent être vraies)

1. **Coût livré TTC réel ≤ 27,36 €** pour un prix de 59,90 € (produit + port France, TVA comprise, dans le tableau de bord Printful, région France, devise EUR).
   **Ou**, si le coût est plus haut, un **nouveau prix** calculé par le classeur `produits/marges.xlsx` (onglet « Marges », ligne 2, colonne Z « Prix minimum pour passer la règle »), à condition que ce prix reste crédible face au marché (repère : 46,70 à 99 €).
2. Statut **« OK »** dans le classeur (colonne V, ligne 2) : marge nette ≥ 40 % et ≥ 10 € par commande.

Si la condition n'est pas remplie : ne rien importer, laisser le kit de côté.

## Étapes, dans l'ordre

1. **Mettre les vrais coûts dans le classeur** `produits/marges.xlsx`, onglet « Marges », ligne 2 (`plaid-photo-personnalise`) :
   - F2 : prix du plaid relevé ; G2 : devise (`EUR`) ; H2 : `HT` ou `TTC` selon l'affichage Printful ;
   - J2 : port France du 1er article ; K2 : devise ; L2 : `HT` ou `TTC` ;
   - AC2 : remplacer « Faible » par la source et la date du relevé.
   Ouvrir le classeur dans LibreOffice ou Excel pour qu'il se recalcule.
2. **Vérifier « OK »** en V2. Lire aussi AA2 (coût livré maximum au prix affiché) et N2 (coût livré calculé). Si le prix doit changer, mettre le nouveau prix en O2 et revérifier V2.
3. **Code BIENVENUE10** : vérifier Y2 (marge après -10 %) ≥ 30 %. Sinon, exclure le plaid du code de réduction (dans Shopify, limiter le code aux autres produits ou collections).
4. **Si le prix n'est plus 59,90 €** : remplacer `59.90` dans les 3 lignes du CSV (colonne « Variant Price ») avec un éditeur de texte (pas Excel, qui casse les accents). Laisser « Variant Compare At Price » vide : pas de prix barré.
5. **Compléter les emplacements** de la description du CSV avant import (ou dans la fiche après import) :
   - délai total : `[À CONFIRMER avant publication]` (production du plaid + livraison France, relevés dans Printful) ;
   - « Impression sur une face » et « Composition : 100 % polyester » : à confirmer avec la fiche Printful ;
   - bloc « Informations sur la sécurité du produit » (GPSR) : fabricant (réglages GPSR de l'app Printful), personne responsable dans l'UE (nom, adresse, e-mail), lieu de fabrication (champ « Fulfilled in » ; l'origine connue, impression en Espagne ou en Lettonie, concerne l'affiche et le mug, pas encore le plaid). Écrire au plus « imprimé en Europe » une fois ce champ vérifié, jamais « fabriqué en Europe » ;
   - entretien : repris du relevé Printful (laver une fois avant usage, 30 °C maximum, sans eau de Javel, séchage à l'air ou au sèche-linge doux, pas de nettoyage à sec) ; vérifier qu'il n'a pas changé.
6. **Importer le CSV** : Produits > Importer > `plaid-import.csv`, sans cocher « Remplacer les produits existants ». Résultat attendu : 1 produit, 3 variantes, statut Brouillon. Si « Product Category » est refusée, vider la colonne et choisir la catégorie dans la fiche (« Couvertures » / « Blankets »).
7. **Images** : ajouter à chaque variante son `apercu.png` (`designs/plaid-photo-personnalise/modele-N-.../apercu.png`) et un texte alternatif (par exemple « Plaid modèle 1 arche : visuel de design avec prénom Biscuit »). Remplacer par de vraies photos dès qu'un échantillon est reçu.
8. **Collections** : les collections automatiques « Pour mon chien », « Pour mon chat » et « Idées cadeaux » reposent sur les tags `chien`, `chat`, `cadeau`, déjà présents dans le CSV. Vérifier que le plaid y apparaît (Produits > Collections). Le champ « Prénom de l'animal » s'affiche grâce au tag `personnalisable`, déjà présent.
9. **Si le plaid redevient le produit héros** :
   - ajouter le tag `accueil` (grille « Nos créations ») ;
   - page d'accueil, section 1 « Haut de page » (`../page-accueil.md`) : changer le lien du bouton vers `/products/plaid-photo-personnalise` et adapter le sous-titre ; garder une bannière sans photo tant qu'il n'y a pas d'échantillon ;
   - prévenir les autres livrables (scripts vidéo, publicités, fiches) qui présentent aujourd'hui l'affiche comme produit d'appel.
10. **Photo client** : la phrase « envoyez la photo de votre animal avec votre numéro de commande » doit aussi s'appliquer au plaid (fiche produit et e-mail de confirmation), comme pour l'affiche.
11. **Échantillon** avant de passer la fiche en « Actif » : couleurs sur polyester, netteté d'une photo de téléphone (environ 90 dpi dans le cadre du plaid, voir le README des designs). Commande et paiement à faire par toi.
12. Passer la fiche en **Actif** seulement après tout cela.

## Ce que le CSV ne contient pas, volontairement
- Aucun prix barré, aucune promotion, aucun avis, aucun compteur, aucune urgence.
- Aucune allégation de santé ou de bien-être animal.
- Le mot « polaire » n'apparaît pas : le Throw Blanket de Printful est un plaid imprimé en polyester doux, pas un plaid polaire.
- « Fabriqué en Europe » n'apparaît pas : le lieu de fabrication du plaid reste à vérifier dans Printful (au mieux, on écrira « imprimé en Europe »).
