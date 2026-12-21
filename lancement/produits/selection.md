# Sélection des produits et marges : Petite Truffe

*Relevé du 21/12/2026, vers 05h00 (heure de Paris). Tableau détaillé avec formules : `/home/user/site/lancement/produits/marges.xlsx` (onglets « Hypothèses », « Marges », « Sources »). Recalculé avec LibreOffice, aucune erreur de formule.*

> **À lire d'abord.** Les sites printful.com, gelato.com et shopify.com étaient **inaccessibles cette nuit** (réglages réseau de la session). Tous les coûts viennent d'extraits de recherche de pages officielles. Ils sont **à vérifier** dans les tableaux de bord (région France, devise EUR) avant de fixer les prix pour de bon. Le classeur est fait pour ça : il suffit de remplacer les montants et tout se recalcule (statut OK/ÉCARTÉ compris).

## 1. Résultat en une phrase

Avec des hypothèses prudentes, **seuls 3 produits passent la règle** (marge nette avant publicité ≥ 40 % et ≥ 10 € par commande) à un prix cohérent avec le marché : l'**affiche portrait**, le **mug « Maman de [prénom] »** et le **coffret affiche + mug**. Le plaid, le coussin, le bandana, la gamelle et le tote bag sont **écartés pour l'instant** : en impression à la demande, avec la TVA non récupérable et 7 à 16 € de port par article, leur coût livré est trop élevé pour leur prix de marché.

## 2. Gamme retenue (livraison incluse dans le prix)

| Handle Shopify | Produit | Rôle | Prix TTC | Coût livré TTC (estimé) | Marge nette | Marge après -10 % |
|---|---|---|---|---|---|---|
| `affiche-portrait-animal` | Affiche portrait de votre animal, 21 x 30 cm (A4), papier mat (Printful Enhanced Matte Paper Poster) | Produit d'appel émotionnel (remplace le plaid) | **39,90 €** | 17,29 € | **16,61 € (41,6 %)** | 13,20 € (36,8 %) |
| `mug-maman-de` | Mug « Maman de [prénom] » 11 oz, céramique blanc brillant (Printful) | Produit pour le propriétaire | **32,90 €** | 14,59 € | **13,32 € (40,5 %)** | 10,50 € (35,5 %) |
| `coffret-affiche-mug` | Coffret cadeau : affiche portrait + mug « Maman de [prénom] » | Coffret 2 produits | **70,90 €** | 31,88 € (2 colis comptés) | **28,56 € (40,3 %)** | 22,49 € (35,2 %) |

Détail du calcul (identique dans le classeur) : marge nette = prix encaissé - coût fournisseur TTC (produit + port) - frais de paiement (2 % + 0,25 €) - cotisations (12,3 % URSSAF + 0,1 % CFP). C'est une marge **avant publicité et avant coûts fixes** (abonnement Shopify, apps).

Pourquoi ces produits :
- **Affiche portrait** : c'est la transformation la plus directe (pilier P1 : la photo de l'animal devient un objet), pour le chien comme pour le chat. Repère marché : 35,17 € chez Monsieur T-Shirt (`concurrents.md`). Le coût est faible, le port d'un tube reste raisonnable, et elle se décline pour tous les moments du pilier P4.
- **Mug « Maman de [prénom] »** : produit pour l'humain, petit prix, cadeau facile. Repère marché : 24,90-35,17 €. Variante possible sur la même fiche : mug avec la photo de l'animal.
- **Coffret** : affiche + mug, « prêt à offrir ». Les deux articles achetés séparément coûtent 72,80 € ; le coffret est à **70,90 €, soit 1,90 € de moins**. C'est une remise réelle et permanente, sans prix barré. Le calcul compte **deux colis et deux frais de port** (l'affiche et le mug peuvent partir de deux sites différents). Si Printful confirme un envoi groupé (tarif « article suivant »), le coffret pourra baisser.

Fiches produit : production 2 à 5 jours ouvrés + livraison UE 4 à 10 jours ouvrés, soit **environ 6 à 15 jours ouvrés, à vérifier**, plus long en période de fêtes. Pays de fabrication : **à vérifier** (champ « Fulfilled in » du tableau de bord Printful). N'afficher « fabriqué en Europe » qu'une fois ce champ vérifié pour chaque produit.

Fichiers d'impression : affiche en PNG ou JPEG sRGB, 150 dpi minimum (Printful) ; à 300 dpi, 21 x 30 cm donne 2480 x 3543 px (calcul de ma part, à confirmer avec le gabarit). Mug : un fichier par taille, gabarit dans « File guidelines », dimensions en pixels à vérifier.

## 3. Produits écartés et pourquoi

| Handle | Prix testé | Coût livré TTC estimé | Marge nette | Prix minimum pour passer la règle | Coût livré maximum au prix testé |
|---|---|---|---|---|---|
| `plaid-photo-personnalise` (Throw Blanket 127 x 153 cm, polyester, **pas polaire**) | 59,90 € | 45,37 € | 5,65 € (9 %) | 100,05 € | 27,06 € |
| `coussin-photo-personnalise` (Premium Pillow 45 x 45 cm) | 44,90 € | 31,80 € | 6,38 € (14 %) | 70,29 € | 20,22 € |
| `bandana-prenom` (bandana All-Over Print, version UE) | 24,90 € | 19,73 € | 1,34 € (5 %) | 43,81 € | 11,06 € |
| `gamelle-prenom` (Pet Bowl inox 18 oz) | 36,90 € | 39,37 € | -8,04 € (perte) | 86,89 € | 16,58 € |
| `tote-bag-maman-de` (Eco Tote EC8000) | 29,90 € | 20,86 € | 4,49 € (15 %) | 46,29 € | 13,38 € |

- **Plaid** : le port seul (13,19 USD HT dans un ancien tableau Europe, soit 15,83 € TTC) mange la marge. Il faudrait le vendre environ 100 €, au-dessus du marché (46,70-99 €). Il redevient viable à 59,90 € si le **coût réel livré TTC est ≤ 27,06 €**. À vérifier en premier ce matin, car c'était le produit d'appel prévu.
- **Coussin** : il faudrait le vendre environ 70 €, contre 32-39 € conseillés. Piste : la **housse seule** (Premium Pillow Case, 14,34 € TTC relevé), si le port réel est bas.
- **Bandana** : le produit seul coûte déjà environ 12,40 € TTC, pour un prix de marché de 15 à 25 €. Il ne tient pas seul. Piste : le proposer plus tard dans un coffret avec envoi groupé confirmé.
- **Gamelle** : vendue à perte au prix du marché. De plus, c'est un produit pour animaux sous-traité, disponible seulement dans certains pays.
- **Tote bag** : il faudrait le vendre environ 46 €, contre 19-25 € au marché.

Ces chiffres reposent sur des prix américains en USD comptés à parité (1 USD = 1 €) et sur des frais de port tirés d'un ancien tableau. Ils peuvent baisser avec les vrais prix EUR. La colonne « Coût livré maximum » du classeur donne le seuil à comparer ce matin.

## 4. Fournisseur choisi : Printful (fournisseur unique au lancement)

- **Pourquoi Printful** : c'est le seul des deux qui a, de façon confirmée, toute la gamme visée (plaid, coussin, bandana, gamelle, plus mug et affiche). Un seul fournisseur veut dire une seule app, une seule facture, et la possibilité d'**envois groupés** (tarif « article suivant ») pour les coffrets. L'app est sans abonnement.
- **Limite importante** : Printful **ne gère pas la personnalisation par photo** sur Shopify, et la personnalisation texte demande une saisie manuelle. Au lancement : la cliente envoie sa photo et le prénom après la commande (e-mail « photo-personnalisation » déjà rédigé), le fichier est préparé à la main, puis la commande est validée dans Printful. C'est gratuit et suffisant pour de petits volumes. Plus tard, une app payante (gfx, Personalize.design, Zepto ; prix à vérifier) pourra automatiser.
- **Gelato en comparaison** : le mug Gelato serait moins cher (4,30 € HT, soit une marge de 14,38 €, 43,7 %, dans le classeur ; le port France du mug n'est pas connu et je l'ai remplacé par une hypothèse). Gelato propose aussi un outil de personnalisation photo (Personalization Studio, inclus dans Gelato+, environ 20 à 30 USD par mois selon la source). Mais Gelato n'a confirmé aucun plaid, coussin, bandana ni gamelle, et un 2e fournisseur imposerait deux colis pour le coffret. **À reconsidérer si les produits pour animaux restent écartés** : la gamme affiche + mug + coffret fonctionnerait aussi chez Gelato.

## 5. Politique de livraison

**Livraison incluse dans le prix, en France métropolitaine** (0 € ajouté au panier). Sur le site, écrire « Livraison incluse », et non « gratuite ».
- Avantages : le prix affiché est le prix payé, sans surprise au panier. Chaque article porte son propre coût de port, donc une commande de 2 articles qui partent en 2 colis ne fait jamais perdre d'argent. Si les colis sont groupés, c'est un gain.
- Pas de seuil « offerte dès X € » au lancement, puisque la livraison est déjà incluse.
- Pour tester une livraison facturée (par exemple 5,90 €), il suffit de changer la cellule B14 de l'onglet « Hypothèses ».

## 6. Décision sur BIENVENUE10 (-10 %)

**Feu vert pour créer le code**, car la règle (≥ 30 % après remise) est respectée sur les 3 produits retenus : affiche 36,8 %, mug 35,5 %, coffret 35,2 %. Avec la livraison incluse, la remise porte sur tout le prix, et c'est bien ce que calcule le classeur.
- Conditions : une seule utilisation par client, réservé à l'inscription à la newsletter, non cumulable, **sans date limite artificielle ni compte à rebours**.
- **À activer seulement après la vérification des coûts réels**. Le mug est juste au seuil : 10,50 € de marge après remise. Si les frais de paiement réels sont de 2,9 % au lieu de 2 %, il passe à 39,6 % avant remise et devient ÉCARTÉ. Il faudrait alors le passer à 33,90 €. **Contrôle qualité du 21/12 :** dans ce même scénario à 2,9 %, le **coffret** tombe aussi à 39,4 % (ÉCARTÉ) ; il faudrait alors le passer à **71,90 €** (40,0 % ; 35,0 % après -10 %). Avec le mug à 33,90 €, les deux articles séparés coûtent 73,80 € et le coffret reste 1,90 € moins cher. L'affiche tient (40,7 %).
- Shopify n'étant pas connecté cette nuit, le code n'a pas été créé.

## 7. Hypothèses (toutes modifiables dans l'onglet « Hypothèses »)

1. **Frais Shopify Payments** : forfait **Basic** retenu, le plus probable pour un lancement. **2 % + 0,25 €** par transaction (cartes européennes en ligne), d'après la grille officielle de Shopify Belgique. Les sources pour la France se contredisent (1,5 % à 2,9 % + 0,25 €), et shopify.com était inaccessible cette nuit : **à vérifier** dans l'admin Shopify (Paramètres > Paiements). La colonne « Marge % si paiement 2,9 % » donne le scénario pessimiste. Sources : https://www.shopify.com/be-en/payments ; https://help.shopify.com/en/manual/payments/shopify-payments/supported-countries/france/accepting-payments ; https://www.shopify.com/fr/blog/taux-de-commission-carte-bancaire ; https://getkanal.com/fr/blog/shopify-payments-frais ; https://trueprofit.io/fr/blog/shopify-payment-fees
2. **Cotisations sociales** : 12,3 % du CA encaissé (donnée de la mission, vente de marchandises).
3. **CFP** : **0,1 % du CA** pour un micro-entrepreneur commerçant (confirmé ; 0,3 % artisan, 0,2 % libéral). Sources : https://www.entreprises.gouv.fr/espace-entreprises/faq/mon-entreprise-au-quotidien/quel-est-le-taux-de-contribution-la-formation ; https://www.centre-inffo.fr/fiche/contribution-et-formation-des-micro-entrepreneurs
4. **TVA** : micro-entrepreneur en **franchise en base**, qui ne facture pas la TVA et ne la récupère pas. Printful et Gelato facturent la TVA française (20 %) au vendeur non assujetti, donc **tous les coûts sont comptés TTC**, produit et port compris. Les montants relevés « HT » sont multipliés par 1,20.
5. **Conversion USD vers EUR** : parité **1 USD = 1 €** par prudence, pour les prix Printful trouvés seulement en USD (zone US).
6. **Port** : plaid 13,19 USD (ancien tableau Europe) ; coussin et gamelle 10,89 USD (« à partir de ») ; bandana, affiche et mug 6,09 USD (ligne mug du tableau Europe, appliquée par hypothèse au bandana et à l'affiche) ; tote 4,49 € (estimation pour l'Allemagne, comptée HT par prudence) ; mug Gelato 6,98 € HT (seul tarif France publié par Gelato, celui du poster à baguettes). **Tous à vérifier.**
7. **Coffret** : deux colis et deux frais de port complets.
8. **Hors calcul par commande** : abonnement Shopify Basic (montant à vérifier), apps éventuelles, publicité, échantillons, retours et réimpressions. La marge de 40 % doit couvrir ces postes.
9. Mentions fiscales et sociales : **Brouillon, à faire relire** par un comptable (régime de TVA, taux URSSAF).

## 8. À faire ce matin (dans cet ordre)

- [ ] Tableau de bord Printful, région France, devise EUR : relever le prix TTC et le port France (1er article et article suivant) du **plaid**, du coussin et de la housse, du bandana, de l'affiche 21 x 30 et 30 x 40 cm, et du mug. Relever aussi le champ « Fulfilled in ». Reporter les montants dans `marges.xlsx` (colonnes F à L).
- [ ] Vérifier si le plaid passe sous 27,06 € de coût livré. S'il passe, il redevient le produit d'appel à 59,90 €.
- [ ] Admin Shopify : vérifier les frais Shopify Payments du forfait Basic et le prix de l'abonnement.
- [ ] Gelato, livraison France : vérifier le port du mug et de l'affiche, et l'existence de plaid et de coussin, pour trancher Printful ou Gelato.
- [ ] Commander un échantillon de chaque produit retenu avant de publier les photos (paiement à faire par toi, non fait cette nuit).
- [ ] Prévenir les autres livrables (scripts, fiches, pubs) : le plaid n'est plus le produit d'appel tant que ses coûts réels ne sont pas connus.
