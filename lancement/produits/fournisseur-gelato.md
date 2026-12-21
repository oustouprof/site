# Fournisseur Gelato : relevé pour Petite Truffe

Date de relevé : 21/12/2026 (vers 04h45, heure de Paris).
Statut : relevé PARTIEL. À compléter le matin depuis un navigateur.

## 0. Limite importante de ce relevé

Cette nuit, la session n'a pas pu ouvrir directement les pages de Gelato : les domaines `www.gelato.com`, `support.gelato.com`, `dashboard.gelato.com` et `apps.shopify.com` sont bloqués par les réglages réseau de la session (erreur de résolution et refus du proxy). Ce n'était pas un CAPTCHA, et aucun contournement n'a été tenté.

Les informations ci-dessous viennent donc des **extraits de pages officielles Gelato renvoyés par le moteur de recherche** (titres, extraits, données structurées des pages produit). Je les cite avec leur URL. Conséquences :

- les chiffres sont des « à partir de » (taille la plus petite, en général) et peuvent dater de plusieurs mois ;
- plusieurs produits pour animaux n'ont pas pu être confirmés (plaid, coussin, bandana, gamelle) ;
- tout ce qui est marqué « à vérifier » doit être contrôlé dans le catalogue Gelato, avec le pays de livraison réglé sur **France** et la devise sur **EUR**.

Pour finir le relevé, il faut soit autoriser `www.gelato.com` et `support.gelato.com` dans les réglages réseau de la session, soit le faire à la main (voir la checklist en section 7).

## 1. Tableau des produits

Les prix produits affichés par Gelato sont des prix **hors frais de port et hors taxes** (« Product cost is the starting price […] before shipping and taxes. […] taxes are extra »). Voir la TVA en section 3.

| Produit | Existe chez Gelato ? | Prix de base (EUR, HT) | Port vers la France (1er / article suppl.) | Production UE pour la France | Délai | Fichier d'impression |
|---|---|---|---|---|---|---|
| Plaid / couverture polaire | **Non confirmé.** Un article du blog Gelato cite « blankets » parmi les ajouts récents au catalogue, sans page produit trouvée | à vérifier | à vérifier | à vérifier | à vérifier | à vérifier (gabarit sur la page produit) |
| Coussin photo | **Non confirmé.** Aucune page produit trouvée dans les résultats | à vérifier | à vérifier | à vérifier | à vérifier | à vérifier |
| Bandana pour chien | **Non confirmé.** Cité seulement comme idée dans un article de blog ; la page « vêtements pour chiens » cite débardeurs, sweats à capuche et vestes, pas de bandana | à vérifier | à vérifier | à vérifier | à vérifier | à vérifier |
| Gamelle pour animal | **Non confirmé.** Citée seulement comme idée dans des articles de blog | à vérifier | à vérifier | à vérifier | à vérifier | à vérifier |
| Vêtements pour chien (débardeur, sweat, veste) | Oui (page « Custom dog clothes ») | à vérifier en EUR. Prix affiché en USD : « from $15.78 with Gelato+ » | à vérifier | à vérifier | à vérifier | à vérifier |
| Catégorie « Pet products » (5 produits selon le catalogue) | Oui, mais les produits ne sont pas nommés dans les extraits | à vérifier en EUR. Prix affiché en USD : « from $19.29 » (avec Gelato+) | à vérifier | à vérifier | à vérifier | à vérifier |
| Mug céramique 11 oz (blanc) | Oui | **4,30 € HT** (3,44 € avec Gelato+), 7 couleurs | à vérifier (non visible dans les extraits) | Production locale annoncée, pays non précisé : à vérifier | à vérifier | Zone imprimable **200 x 96 mm** ; 300 dpi à la taille finale ; PNG sRGB conseillé ; gabarit sur la page produit |
| Mug céramique 15 oz | Oui (zone imprimable publiée) | à vérifier | à vérifier | à vérifier | à vérifier | Zone imprimable **213 x 103 mm** ; 300 dpi |
| Tote bag « Classic Tote Bag » | Oui | **11,54 € HT** (prix « bas » des données de la page) ; « from $9.09 with Gelato+ » ailleurs, en USD | à vérifier (la page ne donne que le port vers les États-Unis) | à vérifier | à vérifier | 300 dpi à la taille finale (150 dpi minimum) ; PNG sRGB ; sur tote naturel, le blanc du fichier est imprimé comme transparent ; dimensions sur le gabarit de la page produit |
| Poster papier mat premium (sans cadre) | Oui | **5,29 € HT** (prix « bas », plus petit format) | Donnée publiée pour l'Allemagne seulement : 5,69 € ; France : à vérifier | à vérifier | Transit minimum 4 jours (données de la page) ; « la plupart des posters arrivent en 3 à 6 jours ouvrés » | PDF/X-4, profil de sortie GRACoL 2006 (ou sRGB pour des fichiers RVB) ; **fond perdu 4 mm de chaque côté** (ex. poster 300 x 400 mm = PDF 308 x 408 mm) ; 300 dpi idéal, 150 dpi minimum ; polices incorporées, 7 pt minimum |
| Poster papier mat premium avec baguettes (« with hanger ») | Oui | à vérifier | **France : 6,98 € (1er article) / 2,15 € (article suppl.)** ; Europe : 8,03 € / 2,47 € | à vérifier | à vérifier | Comme le poster |
| Poster mat premium cadre bois | Oui | 11,42 € HT (affiché en baisse depuis 14,28 €), 4 couleurs | à vérifier | à vérifier | à vérifier | Comme le poster |
| Poster mat premium cadre métal | Oui | environ 15,97 € HT (prix « bas ») | à vérifier | à vérifier | à vérifier | Comme le poster |

Remarque sur les prix barrés de Gelato : ce sont des prix d'achat fournisseur, pas des prix de vente. Ils ne doivent jamais être recopiés comme « prix barré » sur la boutique.

Repères de structure du port (produits hors gamme, pour comprendre le calcul) :

- sweat à capuche femme premium : 25,55 € HT ; port France 6,99 € puis 1,99 € par article suppl. ;
- coque de téléphone « Bio case » : 14,60 € HT ; port France 5,83 € puis 2,33 €.

Formule Gelato : port total = port du 1er article + port de l'article suppl. x (quantité - 1). Les tarifs forfaitaires sont fixés en EUR par zone géographique ; certains produits n'ont pas de forfait et ont un port variable.

## 2. Production dans l'UE pour une commande française

- Gelato annonce un réseau de production locale (selon les pages : « 250+ partenaires dans 32 pays », « 130+ » ou « 140+ » partenaires : chiffres contradictoires) et dit produire **environ 95 % des commandes près du client**.
- La page « Print On Demand in France » annonce une impression locale en France, **sans dire quels produits** y sont fabriqués.
- Gelato précise qu'une commande peut parfois être envoyée à un producteur d'un autre pays (stock, capacité).
- Conclusion : la production dans l'UE pour la France est **probable mais pas garantie produit par produit**. À vérifier dans le catalogue (filtre région de livraison « Europe » / « France ») et, si besoin, par écrit auprès du support Gelato avant d'écrire « imprimé en Europe » sur la boutique. Ne jamais écrire « fabriqué en Europe » : les supports vierges peuvent venir d'ailleurs (chez Printful, fournisseur retenu au lancement, le mug vierge vient de Chine et le papier du Japon ; à vérifier dans Printful).

## 3. TVA

- Les prix du catalogue Gelato sont hors taxes.
- Selon le centre d'aide Gelato, **sans numéro de TVA intracommunautaire valide** dans l'adresse de facturation, Gelato facture la TVA du pays de livraison pour les commandes livrées dans l'UE. Pour une livraison en France, cela signifie **TVA française ajoutée (taux normal 20 %, à confirmer sur la facture)**.
- Un vendeur non assujetti (micro-entreprise en franchise de TVA) **ne récupère en général pas** cette TVA : elle devient un coût. Dans le tableau des marges, compter donc prix Gelato HT + port HT, **x 1,20**.
- Gelato rappelle qu'il n'est pas conseiller fiscal : à faire confirmer par un comptable.

## 4. GPSR (règlement européen sur la sécurité générale des produits)

Brouillon, à faire relire.

Ce que dit l'article d'aide Gelato sur le GPSR (extraits relevés par recherche) :

- **Si le marchand est établi dans l'UE**, il doit **s'identifier lui-même comme fabricant** et donner ses propres coordonnées. C'est le cas d'une entreprise française : Petite Truffe devra donc indiquer [NOM], [ADRESSE], contact@atelierpetitetruffe.fr comme fabricant / opérateur responsable.
- Si le marchand **n'a pas** de personne responsable dans l'UE (cas d'un vendeur hors UE), Gelato propose d'indiquer **Gelato Estonia OÜ** comme personne responsable dans l'UE.
- Adresse de Gelato Estonia OÜ : non visible dans l'extrait officiel. Les registres d'entreprises estoniens (sources tierces, pas Gelato) donnent **Rotermanni tn 6, 10111 Tallinn, Estonie**, code registre 12862451. À recopier uniquement depuis l'article officiel de Gelato.
- Sur les pages produit, Gelato affiche comme contact fabricant : **Gelato, support@gelato.com, Dronning Eufemias gate 8, 0191 Oslo, Norvège** (la Norvège est dans l'EEE, pas dans l'UE), avec une garantie de 2 ans pour les ventes aux consommateurs.
- L'article d'aide a environ 416 jours selon le moteur de recherche : à revérifier.

## 5. Outil de personnalisation client (app Shopify)

- Nom : **Gelato Personalization Studio**, pour Shopify et Etsy.
- Fonctionnement : sur la fiche produit Shopify, le client modifie lui-même les calques texte et image (prénom, photo), voit un aperçu en direct, peut modifier l'article depuis le panier, et Gelato génère le fichier d'impression. Chaque calque peut être verrouillé, partiellement modifiable (contenu seulement) ou libre.
- Limites relevées dans le centre d'aide :
  - l'aperçu en direct ne gère **qu'une image à la fois** (limite reconnue par Gelato) ;
  - 2 000 caractères maximum par zone de texte ;
  - il faut un **thème Shopify compatible** (guide de dépannage dédié) ;
  - limites Shopify : 2 048 variantes et 3 options par produit ;
  - liste des produits compatibles : non trouvée, à vérifier.
- Autre solution sans abonnement : un circuit « par e-mail » non automatisé, où le client envoie son image après la commande (disponible sur Shopify).
- Prix : **contradictoire, à vérifier**. Le Studio est désormais inclus dans **Gelato+**. Une page annonce aussi le Studio seul à 19 $ / mois, une autre le présente comme « 100 % gratuit ». Une offre de bienvenue limite la remise sur la première commande à 50 €.

## 6. Abonnements Gelato

- Gratuit : création de produits et commandes à l'unité, sans minimum de commande (le plan gratuit n'inclut pas le Personalization Studio selon la comparaison des plans).
- **Gelato+** (prix en USD, sources officielles contradictoires) :
  - mensuel : 29,99 $ / mois (centre d'aide) ou 23,99 $ / mois (pages Personalization Studio et offres) ;
  - annuel : 19,99 $ / mois, soit 239,88 $ / an (centre d'aide) ;
  - avantages annoncés : jusqu'à 25 % de remise sur les produits (« up to 25% off ») et le Personalization Studio.
- **Gelato+ Gold** : 119 $ / mois ou 199 $ / mois selon deux articles de blog : non confirmé par une page de tarifs officielle, à vérifier.
- Prix en EUR de l'abonnement : à vérifier (une page indique que le prix peut varier selon la région).

## 7. Délais

- Production : démarre dans un centre proche du client ; Gelato retient une moyenne d'environ 6 jours de traitement complet dans ses consignes Amazon (à vérifier pour la France).
- Livraison : standard / économique domestique 2 à 4 jours, international économique 4 à 6 jours (centre d'aide) ; page France : 1 à 6 jours ouvrés en moyenne ; express disponible dans la plupart des pays.
- Délai exact par produit : affiché au moment de la commande, à vérifier.

## 8. Checklist du matin (à faire dans un navigateur, compte Gelato gratuit déjà existant ou à créer par vous)

1. Catalogue Gelato, région « Europe », livraison « France », devise EUR : chercher « blanket », « fleece », « pillow / cushion », « bandana », « bowl », « pet ». Noter si chaque produit existe.
2. Pour chaque produit retenu : prix HT de la variante visée, port France 1er article et article suppl., délai, matière, dimensions, entretien, gabarit à télécharger.
3. Page produit : pays de production indiqué pour la France.
4. Article d'aide GPSR : recopier l'adresse officielle de Gelato Estonia OÜ.
5. Page des abonnements : prix de Gelato+ en EUR, et si le Personalization Studio est inclus dans le plan gratuit ou non.
6. Si plaid, coussin, bandana et gamelle n'existent pas chez Gelato : les prendre chez Printful (voir le relevé Printful) et garder Gelato pour mug, tote bag et poster.

## 9. Sources (pages officielles Gelato, consultées via le moteur de recherche le 21/12/2026)

- Catalogue : https://www.gelato.com/custom et https://www.gelato.com/en-US/catalog
- Catalogue en français : https://www.gelato.com/fr/personnalise
- Vêtements pour chiens : https://www.gelato.com/custom-pet-apparel
- Prix « Pet products » : https://www.gelato.com/print-on-demand
- Blog (idées de produits pour animaux, couvertures) : https://www.gelato.com/blog/pet-business-ideas
- Mugs : https://www.gelato.com/custom/mugs
- Zone imprimable des mugs : https://support.gelato.com/en/articles/8996273-what-is-the-printable-area-for-mugs
- Optimiser l'impression mugs : https://support.gelato.com/en/articles/10244779-optimizing-print-results-for-mugs-and-bottles
- Tote bag : https://www.gelato.com/custom/tote-bags/classic-tote-bag
- Optimiser l'impression tote bags : https://support.gelato.com/en/articles/9587816-optimizing-print-results-for-tote-bags
- Poster mat premium : https://www.gelato.com/custom/wall-art/posters/premium-matte-paper-poster
- Poster avec baguettes : https://www.gelato.com/custom/framed-wall-art/premium-matte-paper-poster-with-hanger
- Poster cadre bois : https://www.gelato.com/custom/wall-art/wooden-framed-posters
- Poster cadre métal : https://www.gelato.com/custom/wall-art/metal-framed-posters/premium-matte-paper-metal-framed-poster
- Fichiers PDF : https://support.gelato.com/en/articles/8996349-what-are-the-design-requirements-for-pdf-uploads
- Optimiser l'impression posters : https://support.gelato.com/en/articles/9587689-optimizing-print-results-for-posters
- Images floues / résolution : https://support.gelato.com/en/articles/8996360-why-is-my-image-blurry-or-pixelated
- Taille maximale des fichiers : https://support.gelato.com/en/articles/8996359-what-is-the-maximum-file-size-you-can-upload
- Sweat (exemple de port France) : https://www.gelato.com/custom/apparel/hoodies/premium-womens-pullover-hoodie
- Coque (exemple de port France) : https://www.gelato.com/custom/phone-cases/bio-case
- Estimer le port : https://support.gelato.com/en/articles/8996175-how-do-i-estimate-the-shipping-price
- Forfaits de port : https://support.gelato.com/en/articles/8996177-where-can-i-find-the-flat-rates-for-shipping
- Options d'expédition : https://support.gelato.com/en/articles/8996176-what-are-the-shipping-options-for-my-orders
- Délais : https://support.gelato.com/en/articles/8996050-how-quickly-do-you-deliver
- Impression en France : https://www.gelato.com/print-on-demand/france
- Impression locale : https://support.gelato.com/en/articles/8996076-where-do-you-print-locally
- TVA (règles B2C, IOSS/OSS) : https://support.gelato.com/en/articles/8996379-vat-rules-for-b2c-ecommerce-and-ioss-oss
- TVA en Europe : https://support.gelato.com/en/articles/8996154-taxes-in-europe
- Pourquoi la TVA sur certaines commandes : https://support.gelato.com/en/articles/8996147-why-do-i-get-charged-vat-tax-on-some-orders-and-not-others
- GPSR : https://support.gelato.com/en/articles/10272622-general-product-safety-regulation-gpsr-in-the-eu
- Contact fabricant sur une page produit : https://www.gelato.com/custom/womens-clothing/t-shirts/performance-unisex-crewneck-t-shirt
- Personalization Studio : https://www.gelato.com/personalization-studio
- Qu'est-ce que le Personalization Studio : https://support.gelato.com/en/articles/8996331-what-is-gelato-s-personalization-studio
- Dépannage du Studio : https://support.gelato.com/en/articles/10243830-troubleshooting-gelato-personalization-studio
- Personnalisation par e-mail : https://support.gelato.com/en/articles/8996353-non-automated-email-workflow-for-product-personalization
- Limites Shopify : https://support.gelato.com/en/articles/8996414-are-there-any-limitations-to-publishing-new-products-on-shopify
- Prix de Gelato+ : https://support.gelato.com/en/articles/8996313-how-much-does-gelato-subscription-cost
- Plans d'abonnement : https://www.gelato.com/subscription-plans
- Offres : https://www.gelato.com/offers
- Source tierce (adresse au registre, pas Gelato) : https://regia.ee/en/entity/12862451-gelato-estonia-ou
