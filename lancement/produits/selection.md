# Sélection des produits et marges : Petite Truffe

*Rédigé le 21/12/2026 vers 05h00 (heure de Paris), mis à jour le 21/12/2026 avec les coûts réels. Tableau détaillé avec formules : `/home/user/site/lancement/produits/marges.xlsx` (onglets « Hypothèses », « Marges », « Sources »). Recalculé avec LibreOffice, aucune erreur de formule.*

> **À lire d'abord.** Pour les 3 produits vendus (affiche, mug, coffret), les coûts sont **réels** : relevé printful.com le 21/12/2026 (TTC, livraison Europe), plus les frais Shopify Payments du forfait Basic (1,5 % + 0,25 € par carte européenne standard). **Une seule exception : la livraison du coffret (7,98 €) est une estimation, à vérifier** (4,99 € pour le 1er article + environ 3 € pour le 2e). Les produits écartés (section 3) gardent les coûts estimés de la nuit, à vérifier dans Printful. Le classeur recalcule tout dès qu'on change un montant (statut OK/ÉCARTÉ compris).

## 1. Résultat en une phrase

Avec les coûts réels, **les 3 produits retenus passent largement la règle** (marge nette avant publicité ≥ 40 % et ≥ 10 € par commande) à un prix cohérent avec le marché : l'**affiche portrait**, le **mug « Maman de [prénom] »** et le **coffret affiche + mug**. Le plaid, le coussin, le bandana, la gamelle et le tote bag sont **écartés pour l'instant** : en impression à la demande, avec la TVA non récupérable et environ 5 à 16 € de port par article, leur coût livré est trop élevé pour leur prix de marché.

## 2. Gamme retenue (livraison incluse dans le prix)

| Handle Shopify | Produit | Rôle | Prix TTC | Produit TTC | Livraison TTC | Frais de paiement | Cotisations | Marge nette | Marge après -10 % |
|---|---|---|---|---|---|---|---|---|---|
| `affiche-portrait-animal` | Affiche portrait de votre animal, 21 x 30 cm (A4), papier mat (Printful Enhanced Matte Paper Poster) | Produit d'appel émotionnel (remplace le plaid) | **39,90 €** | 8,41 € (réel) | 4,99 € (réel) | 0,85 € | 4,95 € | **20,70 € (51,9 %)** | 17,27 € (48,1 %) |
| `mug-maman-de` | Mug « Maman de [prénom] » 11 oz, céramique blanc brillant (Printful White Glossy Mug) | Produit pour le propriétaire | **32,90 €** | 6,64 € (réel) | 4,49 € (réel) | 0,74 € | 4,08 € | **16,95 € (51,5 %)** | 14,11 € (47,7 %) |
| `coffret-affiche-mug` | Coffret cadeau : affiche portrait + mug « Maman de [prénom] » | Coffret 2 produits | **70,90 €** | 15,05 € (réel) | 7,98 € (**estimation, à vérifier**) | 1,31 € | 8,79 € | **37,76 € (53,3 %)** | 31,66 € (49,6 %) |

Détail du calcul (identique dans le classeur) : marge nette = prix encaissé - coût fournisseur TTC (produit + port) - frais de paiement (1,5 % + 0,25 €) - cotisations (12,3 % URSSAF + 0,1 % CFP). C'est une marge **avant publicité et avant coûts fixes** (abonnement Shopify, apps). Montants arrondis au centime ; le calcul exact est dans le classeur.

Si le coffret part finalement en **deux colis payés plein tarif** (4,99 + 4,49 = 9,48 € au lieu de 7,98 €), sa marge baisse de 1,50 € : 36,26 € (51,1 %), et 30,16 € (47,3 %) après -10 %. Il reste au-dessus des seuils.

Test de robustesse (classeur, colonne AB) : avec une carte non standard à 2,9 % + 0,25 € (taux non relevé), les marges restent au-dessus de 40 % : affiche 50,5 %, mug 50,1 %, coffret 51,9 %.

Pourquoi ces produits :
- **Affiche portrait** : c'est la transformation la plus directe (pilier P1 : la photo de l'animal devient un objet), pour le chien comme pour le chat. Repère marché : 35,17 € chez Monsieur T-Shirt (`concurrents.md`). Coût réel : 8,41 € + 4,99 € de port, et elle se décline pour tous les moments du pilier P4.
- **Mug « Maman de [prénom] »** : produit pour l'humain, petit prix, cadeau facile. Repère marché : 24,90-35,17 €. Variante possible sur la même fiche : mug avec la photo de l'animal.
- **Coffret** : affiche + mug, « prêt à offrir ». Les deux articles achetés séparément coûtent 72,80 € ; le coffret est à **70,90 €, soit 1,90 € de moins**. C'est une remise réelle et permanente, sans prix barré. Le calcul compte une livraison estimée à 7,98 € (1er article + environ 3 € pour le 2e), **à vérifier** : l'affiche et le mug peuvent partir de deux sites différents, et donc en deux colis.

Fiches produit : production 2 à 5 jours ouvrés + livraison UE 4 à 10 jours ouvrés, soit **environ 6 à 15 jours ouvrés, à vérifier**, plus long en période de fêtes. Origine : **imprimé en Europe** (Espagne ou Lettonie) ; mug vierge fabriqué en Chine, papier fabriqué au Japon (à vérifier dans Printful, champ « Fulfilled in »). Afficher « imprimé en Europe », jamais « fabriqué en Europe ».

Fichiers d'impression : affiche en PNG ou JPEG sRGB, 150 dpi minimum (Printful) ; à 300 dpi, 21 x 30 cm donne 2480 x 3543 px (calcul de ma part, à confirmer avec le gabarit). Mug : un fichier par taille, gabarit dans « File guidelines », dimensions en pixels à vérifier.

## 3. Produits écartés et pourquoi

| Handle | Prix testé | Coût livré TTC estimé | Marge nette | Prix minimum pour passer la règle | Coût livré maximum au prix testé |
|---|---|---|---|---|---|
| `plaid-photo-personnalise` (Throw Blanket 127 x 153 cm, polyester, **pas polaire**) | 59,90 € | 45,37 € | 5,95 € (9,9 %) | 98,96 € | 27,36 € |
| `coussin-photo-personnalise` (Premium Pillow 45 x 45 cm) | 44,90 € | 31,80 € | 6,61 € (14,7 %) | 69,52 € | 20,45 € |
| `bandana-prenom` (bandana All-Over Print, version UE) | 24,90 € | 19,73 € | 1,46 € (5,9 %) | 43,34 € | 11,19 € |
| `gamelle-prenom` (Pet Bowl inox 18 oz) | 36,90 € | 39,37 € | -7,85 € (perte) | 85,95 € | 16,76 € |
| `tote-bag-maman-de` (Eco Tote EC8000) | 29,90 € | 20,86 € | 4,64 € (15,5 %) | 45,79 € | 13,53 € |

- **Plaid** : le port seul (13,19 USD HT dans un ancien tableau Europe, soit 15,83 € TTC) mange la marge. Il faudrait le vendre environ 99 €, en haut du marché (46,70-99 €). Il redevient viable à 59,90 € si le **coût réel livré TTC est ≤ 27,36 €** (seuil recalculé avec les frais de paiement réels). À relever dans Printful, car c'était le produit d'appel prévu.
- **Coussin** : il faudrait le vendre environ 70 €, contre 32-39 € conseillés. Piste : la **housse seule** (Premium Pillow Case, 14,34 € TTC relevé), si le port réel est bas.
- **Bandana** : le produit seul coûte déjà environ 12,40 € TTC, pour un prix de marché de 15 à 25 €. Il ne tient pas seul. Piste : le proposer plus tard dans un coffret avec envoi groupé confirmé.
- **Gamelle** : vendue à perte au prix du marché. De plus, c'est un produit pour animaux sous-traité, disponible seulement dans certains pays.
- **Tote bag** : il faudrait le vendre environ 46 €, contre 19-25 € au marché.

Pour ces 5 produits, les coûts restent des **estimations de la nuit** : prix américains en USD comptés à parité (1 USD = 1 €) et frais de port tirés d'un ancien tableau. Seuls les frais de paiement (1,5 % + 0,25 €) sont réels. Les coûts peuvent baisser avec les vrais prix EUR. La colonne « Coût livré maximum » du classeur donne le seuil à comparer au relevé Printful.

## 4. Fournisseur choisi : Printful (fournisseur unique au lancement)

- **Pourquoi Printful** : c'est le seul des deux qui a, de façon confirmée, toute la gamme visée (plaid, coussin, bandana, gamelle, plus mug et affiche). Un seul fournisseur veut dire une seule app, une seule facture, et la possibilité d'**envois groupés** (tarif « article suivant ») pour les coffrets. L'app est sans abonnement.
- **Limite importante** : Printful **ne gère pas la personnalisation par photo** sur Shopify, et la personnalisation texte demande une saisie manuelle. Au lancement : la cliente envoie sa photo et le prénom après la commande (e-mail « photo-personnalisation » déjà rédigé), le fichier est préparé à la main, puis la commande est validée dans Printful. C'est gratuit et suffisant pour de petits volumes. Plus tard, une app payante (gfx, Personalize.design, Zepto ; prix à vérifier) pourra automatiser.
- **Gelato en comparaison** : avec les coûts réels Printful, le mug Printful (11,13 € livré TTC, marge 16,95 €) revient **moins cher** que l'estimation Gelato (4,30 € HT, soit 13,54 € livré TTC et une marge de 14,54 €, 44,2 % ; le port France du mug Gelato n'est pas connu et reste une hypothèse). Gelato propose aussi un outil de personnalisation photo (Personalization Studio, inclus dans Gelato+, environ 20 à 30 USD par mois selon la source). Mais Gelato n'a confirmé aucun plaid, coussin, bandana ni gamelle, et un 2e fournisseur imposerait deux colis pour le coffret. La gamme affiche + mug + coffret fonctionnerait aussi chez Gelato, mais rien ne pousse à changer avec les coûts réels Printful.

## 5. Politique de livraison

**Livraison incluse dans le prix, en France métropolitaine** (0 € ajouté au panier). Sur le site, écrire « Livraison incluse », et non « gratuite ».
- Avantages : le prix affiché est le prix payé, sans surprise au panier. Chaque article porte son propre coût de port, donc une commande de 2 articles qui partent en 2 colis ne fait jamais perdre d'argent. Si les colis sont groupés, c'est un gain.
- Pas de seuil « offerte dès X € » au lancement, puisque la livraison est déjà incluse.
- Pour tester une livraison facturée (par exemple 5,90 €), il suffit de changer la cellule B14 de l'onglet « Hypothèses ».

## 6. Décision sur BIENVENUE10 (-10 %)

**Feu vert pour créer le code**, car la règle (≥ 30 % après remise) est largement respectée sur les 3 produits retenus, avec les coûts réels du 21/12/2026 :

| Produit | Prix après -10 % | Marge après remise |
|---|---|---|
| Affiche | 35,91 € | **17,27 € (48,1 %)** |
| Mug | 29,61 € | **14,11 € (47,7 %)** |
| Coffret | 63,81 € | **31,66 € (49,6 %)** ; 30,16 € (47,3 %) si deux colis plein tarif |

Avec la livraison incluse, la remise porte sur tout le prix, et c'est bien ce que calcule le classeur.
- Conditions : une seule utilisation par client, réservé à l'inscription à la newsletter, non cumulable, **sans date limite artificielle ni compte à rebours**.
- Les prix de vente restent 39,90 €, 32,90 € et 70,90 €. Aucun produit n'est près du seuil : il n'y a plus de prix de repli.
- Le code n'est pas encore créé dans Shopify (à faire par toi, ou sur ta demande).

## 7. Hypothèses (toutes modifiables dans l'onglet « Hypothèses »)

1. **Frais Shopify Payments** : forfait **Basic**, **1,5 % + 0,25 €** par carte européenne standard (donnée du propriétaire, 21/12/2026). Les autres cartes (hors UE, cartes professionnelles) peuvent coûter plus : la colonne « Marge % si paiement 2,9 % » du classeur sert de test de robustesse (taux non relevé).
2. **Cotisations sociales** : 12,3 % du CA encaissé (donnée de la mission, vente de marchandises).
3. **CFP** : **0,1 % du CA** pour un micro-entrepreneur commerçant (confirmé ; 0,3 % artisan, 0,2 % libéral). Sources : https://www.entreprises.gouv.fr/espace-entreprises/faq/mon-entreprise-au-quotidien/quel-est-le-taux-de-contribution-la-formation ; https://www.centre-inffo.fr/fiche/contribution-et-formation-des-micro-entrepreneurs
4. **TVA** : micro-entrepreneur en **franchise en base**, qui ne facture pas la TVA et ne la récupère pas. Printful et Gelato facturent la TVA française (20 %) au vendeur non assujetti, donc **tous les coûts sont comptés TTC**, produit et port compris. Les montants relevés « HT » sont multipliés par 1,20.
5. **Coûts réels** (affiche, mug, coffret) : relevé printful.com le 21/12/2026, en EUR TTC, livraison Europe. **Conversion USD vers EUR** : parité **1 USD = 1 €** par prudence, seulement pour les produits écartés (prix trouvés en USD cette nuit).
6. **Port** : affiche 4,99 € TTC et mug 4,49 € TTC (**réels**, relevé du 21/12/2026). Estimations à vérifier pour les autres : plaid 13,19 USD (ancien tableau Europe) ; coussin et gamelle 10,89 USD (« à partir de ») ; bandana 6,09 USD (ligne mug d'un ancien tableau Europe) ; tote 4,49 € (estimation pour l'Allemagne, comptée HT par prudence) ; mug Gelato 6,98 € HT (seul tarif France publié par Gelato, celui du poster à baguettes).
7. **Coffret** : produits 15,05 € TTC (réel : 8,41 + 6,64) ; livraison **7,98 € TTC estimée, à vérifier** (4,99 € pour le 1er article + environ 3 € pour le 2e). Si les deux articles partent en deux colis plein tarif (9,48 €), la marge baisse de 1,50 € et reste au-dessus des seuils.
8. **Hors calcul par commande** : abonnement Shopify Basic (montant à vérifier), apps éventuelles, publicité, échantillons, retours et réimpressions. La marge de 40 % doit couvrir ces postes.
9. Mentions fiscales et sociales : **Brouillon, à faire relire** par un comptable (régime de TVA, taux URSSAF).

## 8. À faire ensuite (dans cet ordre)

- [x] Coûts réels de l'affiche et du mug, et frais Shopify Payments : relevés le 21/12/2026 et reportés dans `marges.xlsx`.
- [ ] Printful : vérifier la livraison du **coffret** (envoi groupé avec tarif « article suivant », ou deux colis), puis remplacer 7,98 € dans `marges.xlsx` (cellule J10 de l'onglet « Marges »).
- [ ] Printful, région France, devise EUR : relever le prix TTC et le port du **plaid**, du coussin et de la housse, du bandana et de l'affiche 30 x 40 cm, et les reporter dans `marges.xlsx` (colonnes F à L). Relever aussi le champ « Fulfilled in ».
- [ ] Vérifier si le plaid passe sous 27,36 € de coût livré. S'il passe, il redevient un produit d'appel possible à 59,90 €.
- [ ] Admin Shopify : vérifier le prix de l'abonnement Basic (coût fixe mensuel, hors calcul par commande).
- [ ] Commander un échantillon de chaque produit retenu avant de publier les photos (paiement à faire par toi, non fait cette nuit).
- [ ] Prévenir les autres livrables (scripts, fiches, pubs) : le plaid n'est plus le produit d'appel tant que ses coûts réels ne sont pas connus.
