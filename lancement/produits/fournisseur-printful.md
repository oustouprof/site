# Fournisseur Printful : relevé produits, prix, livraison, GPSR

**Date du relevé : 21/12/2026 (vers 04h40-05h00, heure de Paris)**
**Statut : relevé partiel de la nuit.** **Mise à jour du 21/12/2026 : coûts réels relevés sur printful.com (TTC, livraison Europe) pour les 2 produits vendus** : affiche Enhanced Matte Paper Poster 21 x 30 cm 8,41 € + livraison 4,99 € ; mug White Glossy 11 oz 6,64 € + livraison 4,49 € ; coffret (les deux) 15,05 € + livraison estimée à 7,98 € (4,99 € + environ 3 € pour le 2e article, **à vérifier**). Ils sont reportés dans `marges.xlsx`. Les autres chiffres ci-dessous restent ceux de la nuit, à vérifier.

## 0. À lire d'abord : ce qui a bloqué

- **Le site printful.com n'a pas pu être ouvert depuis cette session.** Les hôtes `www.printful.com` et `api.printful.com` sont refusés par les réglages réseau de la session (refus du proxy, erreur 403). Ce n'est pas un blocage de Printful (pas de CAPTCHA) : c'est l'environnement de travail qui n'autorise pas ces domaines.
- Toutes les données ci-dessous viennent donc des **extraits que le moteur de recherche donne des pages officielles** printful.com et help.printful.com / support.printful.com. Je n'ai pas pu voir la page elle-même, choisir la France comme pays, ni savoir à quelle date l'extrait a été indexé.
- Conséquences :
  - beaucoup de prix ne sont trouvés **qu'en USD** (prix de la zone Amérique du Nord), pas en EUR ;
  - les quelques prix en EUR trouvés viennent de pages vues depuis un autre pays européen (Allemagne, Pays-Bas), parfois avec la mention « indisponible dans votre région » ;
  - les tarifs de livraison du tableau Europe ne sont pas rattachés clairement à un produit.
- **Action du matin (5 minutes)** : se connecter à Printful (compte gratuit), régler la région de vente sur France et la devise sur EUR, puis relever pour chaque produit de la gamme : prix EUR, case « Fulfilled in » (lieu de production), tarif de livraison France 1er article / article suivant, et télécharger le gabarit de la rubrique « File guidelines ». Remplir les cases « à vérifier » du tableau ci-dessous.

## 1. Règles de prix et de TVA chez Printful (centre d'aide officiel)

| Point | Ce que dit Printful | Source |
|---|---|---|
| Prix fixe en EUR | Les produits fabriqués en Europe ont un prix fixe en EUR ; un produit fabriqué dans une région mais payé dans une autre devise a un prix « flottant ». | help.printful.com, « How does Printful's product pricing work? » |
| Prix affichés TTC ou HT | Les prix sont affichés TVA incluse si la région de vente par défaut est France, Allemagne, Italie, Lettonie, Espagne, Royaume-Uni ou « Europe ». Taux France indiqué : 20 %. Si la devise est l'EUR, on peut choisir d'afficher les prix hors TVA dans les préférences. | help.printful.com, « Do the product prices I see include tax? » |
| Vendeur non assujetti à la TVA | Printful facture la TVA sur les commandes livrées dans l'UE (taux du pays de destination, donc 20 % pour la France), quel que soit le lieu de production. Le vendeur n'a alors pas à facturer la TVA au client, mais doit l'intégrer dans son prix de vente. | help.printful.com, « How is VAT applied to my EU-bound orders? » et « How do I comply with VAT regulations when selling to EU customers? » |
| Vendeur assujetti (n° de TVA UE) | En transmettant son numéro de TVA (validé avant la commande), le vendeur obtient en général 0 % de TVA, avec des exceptions dans les pays où Printful a un site de production. Cas d'un vendeur français : non précisé, **à vérifier auprès du support Printful et d'un comptable**. | mêmes pages + printful.com/taxes-guide |
| Envoi depuis hors UE | Si une commande est expédiée depuis hors UE : moins de 150 EUR, TVA du pays de destination via IOSS ; plus de 150 EUR, 0 % de TVA mais droits d'import possibles. | help.printful.com, « How will VAT apply to orders shipped to Europe? » |

**En pratique pour la micro-entreprise en franchise en base de TVA** (cas probable, à confirmer) : le coût réel d'un produit Printful = prix affiché **TTC** (TVA française de 20 % non récupérable) + livraison TTC. Tous les calculs de marge doivent partir des prix TTC.

## 2. Tableau des produits

Légende : TTC = TVA incluse ; « USD » = prix de la zone Amérique du Nord, **à ne pas utiliser tel quel** pour la France.

| Produit | Variante relevée | Prix de base trouvé | Livraison France | Production UE | Matière, dimensions, entretien | Fichier d'impression |
|---|---|---|---|---|---|---|
| **Plaid « Throw Blanket »** (couverture imprimée) | 50″ × 60″ (127 × 153 cm) | 24,62 USD (HT, zone US). EUR : **à vérifier** | à vérifier (la page indique « à partir de 8,29 USD » pour les États-Unis) | à vérifier | 100 % polyester, face douce « silk-touch », 0,6 cm d'épaisseur. **Ce n'est pas un plaid polaire.** Laver une fois avant usage (forte pression à l'impression). Lavage à froid, 30 °C max, pas d'eau de Javel ni de nettoyage à sec, séchage à l'air ou sèche-linge doux. | PNG ou JPEG, 150 dpi min., sRGB, image à fond perdu, détails importants loin des bords. 50 × 60″ à 150 dpi = 7 500 × 9 000 px (mon calcul, à confirmer avec le gabarit). |
| **Couverture « Lightweight Summer Blanket »** (URL « arctic-fleece-blanket ») | taille non précisée | **24,10 EUR TTC**, impression incluse, mais la page affichait « indisponible dans votre région » ; aussi « à partir de 23,31 USD » | à vérifier | à vérifier (indisponible dans la région de la page) | à vérifier | voir plaid |
| **Couverture « Sublimated Sherpa Blanket »** (la plus proche d'un plaid polaire) | plusieurs tailles | de 29,88 à 47,81 USD (HT). EUR : **à vérifier** | « à partir de 13,99 USD » (zone non précisée) ; un ancien tableau Europe indiquait 13,19 USD pour une couverture 30×40″ et 50×60″ (page ancienne) | à vérifier | sherpa (polyester), détails à vérifier | voir plaid |
| **Coussin « All-Over Print Premium Pillow »** | 18″ × 18″ à 22″ × 22″ | 15,61 à 16,50 USD (HT). EUR : **à vérifier** | à vérifier | à vérifier (produits « all-over print » surtout fabriqués à Tijuana (MX) et Riga (LV) selon le centre d'aide) | à vérifier | à vérifier (gabarit « File guidelines ») |
| **Housse « Premium Pillow Case »** | taille non précisée | **14,34 EUR TTC** | à vérifier | à vérifier | à vérifier | à vérifier |
| **Coussin découpé « Custom Shaped Pillow »** (forme de l'animal) | taille non précisée | **14,88 EUR TTC**, mais « indisponible dans votre région » sur la page vue ; 14,23 USD | à vérifier | **à vérifier : peut-être pas disponible en Europe** | à vérifier | à vérifier |
| **Bandana « All-Over Print Bandana »** (carré à nouer) | S 44 × 44 cm (petits animaux), M 54 × 54 cm, L 64 × 64 cm | 10,35 USD (HT) toutes tailles. EUR : **à vérifier** | à vérifier | version UE mentionnée sur la page (« EU bandanas… ») : fabrication en Europe probable, **lieu exact à vérifier** | Version UE : 65 % polyester recyclé, 35 % polyester, 100 g/m². Étiquette d'entretien détachable. Entretien : à vérifier. Note : la page parle d'une protection « UPF50+ » ; **ne pas reprendre cette mention sur notre site** (non vérifiée pour un animal). | Zone d'impression = tout le recto ; garder textes et logos loin des bords. Pixels : à vérifier. |
| **Bandana à collier « Pet Bandana Collar »** (avec sangle réglable) | S, M, L, XL (sangle L env. 36-58 cm, XL env. 39-60 cm) | 17,58 USD (HT). EUR : **à vérifier** | à vérifier | à vérifier (produit pour animaux, voir remarque « produits sous-traités » plus bas) | 100 % polyester, sangle réglable, lavable en machine 30 °C max, impression recto, verso blanc ; tolérance de taille ± 2,5 cm. | à vérifier |
| **Gamelle « Pet Bowl »** | 18 oz et 32 oz (environ 0,53 L et 0,95 L, conversion de ma part) | 21,92 USD (HT). Un extrait indiquait **27,77 EUR TTC** avec une estimation de livraison aux Pays-Bas, mais une seconde recherche ne l'a pas retrouvé : **à vérifier** | « à partir de 10,89 USD » (zone non précisée) ; tarifs différents pour 18 oz et 32 oz : à vérifier | **à vérifier** : la page dit « disponible seulement dans certains pays » ; une source tierce (podvector.ai) dit qu'il est stocké en UE, non confirmé par Printful | Inox double paroi, base antidérapante en caoutchouc, passe au lave-vaisselle une fois la base retirée. | à vérifier |
| **Tapis de gamelle « Pet Feeding Mat »** | forme d'os 19″ × 14″ et 30″ × 18″ (env. 48 × 36 et 76 × 46 cm) | à vérifier | à vérifier | à vérifier | à vérifier | à vérifier |
| **Collier « Pet Collar » et laisse « Pet Leash »** | à vérifier | à vérifier | à vérifier | à vérifier | Collier : lavage à la main, savon doux, ou machine en filet, cycle délicat ; séchage à l'air. | à vérifier |
| **Mug blanc brillant 11 oz** (pour le propriétaire) | 11 oz (env. 33 cl) | 6,07 USD (HT). EUR : **à vérifier** | un tableau Europe indiquait **6,09 USD** pour un mug 11 oz + **2,05 USD** par article supplémentaire (date de la page inconnue) | impression en Espagne ou en Lettonie ; mug vierge fabriqué en Chine (information du propriétaire, 21/12/2026, à vérifier dans Printful) | céramique, détails à vérifier | un fichier par taille de mug ; gabarit dans « File guidelines » ; pixels à vérifier |
| **Mug noir brillant 11 oz** | 11 oz | 8,11 USD (HT) | voir ci-dessus | à vérifier | à vérifier | à vérifier |
| **Tote bag « Eco Tote Bag – Econscious EC8000 »** | taille unique | **15,47 EUR TTC**, une face imprimée (15,01 EUR TTC en quantité, -3 %) ; impression recto-verso : +5,25 EUR | « à partir de 4,49 EUR » (estimation de livraison affichée pour l'Allemagne) | probable (prix fixe en EUR et livraison Allemagne), **lieu exact à vérifier** | coton bio selon la gamme « Econscious », détails à vérifier | à vérifier |
| **Poster « Enhanced Matte Paper Poster »** | 21 × 30 cm et formats en pouces | 5,50 USD (petit format, HT) ; 21 × 30 cm « à partir de 8,32 » (devise non précisée) | à vérifier | impression en Espagne ou en Lettonie ; papier fabriqué au Japon (information du propriétaire, 21/12/2026, à vérifier dans Printful) | papier mat | 150 dpi min. ; exemple officiel : poster 10 × 10″ = 1 500 × 1 500 px |
| **Lit pour animal** | — | aucun résultat trouvé | — | — | — | — |

### Remarques importantes sur les produits pour animaux

- Le centre d'aide Printful a une page « Are there shipping restrictions for certain outsourced products? » qui cite les **produits pour animaux parmi les produits « sous-traités »** (fabriqués par des partenaires, avec restrictions de pays). Le pays de fabrication des gamelles, colliers et bandanas à collier n'est donc **pas garanti dans l'UE** : à vérifier produit par produit dans le catalogue (champ « Fulfilled in »).
- **Pas de plaid polaire « fleece » clairement identifié chez Printful** : le « Throw Blanket » est en polyester « silk-touch », la « Sherpa » est l'option la plus chaude. À comparer avec Gelato pour le produit d'appel.

## 3. Délais

| Élément | Valeur | Source |
|---|---|---|
| Production (moyenne) | 2 à 5 jours ouvrés ; plus de 97 % des commandes expédiées sous 5 jours ouvrés | help.printful.com, « How long does fulfillment take? » |
| Livraison dans l'UE | 4 à 10 jours ouvrés (estimation donnée pour les boutiques Etsy) | help.printful.com, « What are the delivery details on my Etsy store? » |
| Total à annoncer prudemment | environ 6 à 15 jours ouvrés (addition de ma part) ; plus long en période de fêtes. À vérifier. | — |

## 4. Livraison : comment Printful calcule

- Tableau par région (« Europe ») et par catégorie : un tarif « Single product » (premier article) et un tarif « Additional product » (article suivant). Si deux articles sont de catégories différentes : tarif le plus élevé + tarif « article supplémentaire » de l'autre catégorie. Des articles produits dans des sites différents sont facturés séparément (exemple officiel : toile 6,49 USD + mug 5,19 USD = 11,68 USD).
- Lignes du tableau Europe vues dans les extraits, **sans nom de produit** : 4,99 USD + 1,45 USD ; 10,89 USD + 6,50 USD. Page datée d'environ 4 ans dans l'index : inutilisable telle quelle.
- Printful conseille de facturer le tarif « premier article » pour chaque article afin de ne pas perdre d'argent.
- Option « Live rates » (tarif calculé en temps réel) possible sur certaines boutiques.
- Sources : printful.com/shipping ; help.printful.com, « How do I calculate shipping costs for different types of orders? »

## 5. Sites de production en Europe

- Printful annonce des sites en propre en **Lettonie (Riga)** et en **Espagne**, plus le **Royaume-Uni** (hors UE : à éviter pour la France à cause des formalités douanières). Les produits « all-over print » (bandana, coussins, plaids) sont surtout fabriqués à Tijuana (Mexique) et Riga (Lettonie), plus des partenaires.
- Le centre d'aide indique l'arrêt du **stockage** (warehousing) en Lettonie, Espagne, Royaume-Uni et Canada, avec transfert vers l'Allemagne. Cela concerne le stockage de produits du marchand, pas forcément l'impression à la demande : **à vérifier**.
- **Mise à jour du 21/12/2026 (information du propriétaire)** : l'affiche et le mug sont imprimés en Espagne ou en Lettonie ; le mug vierge vient de Chine et le papier du Japon (à vérifier dans Printful, champ « Fulfilled in »). Sur la boutique, écrire « imprimé en Europe », jamais « fabriqué en Europe ».
- Sources : printful.com/print-on-demand-europe ; help.printful.com, « What do I need to know about product storage changes in the EU, UK, and Canada facilities? » ; printful.com/blog/printfuls-next-chapter-were-expanding-to-europe

## 6. GPSR (sécurité des produits, UE)

- Printful demande que chaque fiche produit visible par des clients de l'UE indique les coordonnées du fabricant et/ou d'une personne responsable dans l'UE, ainsi que les informations produit utiles.
- Coordonnées « personne responsable UE » données par Printful (pour garder le marquage blanc) : **SINDEN VENTURES LIMITED, Markou Evgenikou 11, Mesa Geitonia 4002 Limassol, Chypre** (relevé dans l'extrait de l'article d'aide ; à recopier depuis la page officielle à jour).
- **Cas d'un vendeur établi dans l'UE (notre cas)** : Printful indique d'utiliser ses **propres coordonnées** comme personne responsable ; les vendeurs sans adresse UE peuvent utiliser les coordonnées par défaut de l'affilié Printful, visibles dans les « Store settings ». Donc pour Petite Truffe : [NOM], [ADRESSE], contact@atelierpetitetruffe.fr du vendeur, et coordonnées fabricant à relever dans les réglages Printful.
- Une source tierce (euverify.com, non officielle) confirme le principe.
- Sources : help.printful.com/hc/en-us/articles/17146629877788 ; support.printful.com/hc/en-us/articles/41396606797073 ; support.printful.com/hc/en-us/articles/41396590225297 ; support.printful.com/hc/en-us/articles/41396575509009 ; support.printful.com/hc/en-us/articles/41396575578385 (visibilité pour les clients).
- **Brouillon, à faire relire** (mention juridique).

## 7. Outil de personnalisation client dans l'app Shopify

- **Outil Printful natif** : personnalisation **texte uniquement** (par exemple le prénom de l'animal). On ajoute un champ texte dans le Design Maker et on coche « personnalisation ». Les commandes arrivent en **brouillon** avec le statut « Personalization required » : le marchand doit saisir le texte à la main puis valider. Gratuit (aucun prix indiqué), mais manuel.
- **Printful ne recueille pas le texte du client sur la boutique Shopify** : il faut un champ de commande, un e-mail ou une app tierce. Printful recommande **Zepto Product Personalizer** (prix non relevé : à vérifier).
- **Pas de personnalisation par photo native** : pour « la photo de l'animal devient un objet », il faut une app tierce compatible Printful ou un traitement manuel des commandes.
- Une page support récente indique que la personnalisation est « actuellement disponible pour l'intégration Etsy » : contradiction avec l'article Shopify plus ancien, **à vérifier**.
- Apps tierces compatibles Printful (prix vus sur l'App Store Shopify, à vérifier) : gfx Product Personalizer (25 USD/mois + 2,50 USD par article, essai 14 jours) ; Personalize.design (à partir de 29 USD/mois + 0,45 USD par article personnalisé) ; Customily, teeinblue, Customix, CAI Customizer (prix non relevés).
- Sources : help.printful.com/hc/en-us/articles/20196872271516 ; help.printful.com/hc/en-us/articles/20196978480028 ; help.printful.com/hc/en-us/articles/20687263758364 ; support.printful.com/hc/en-us/articles/41396545783697 ; apps.shopify.com/gfx ; apps.shopify.com/personalize-design-pod

## 8. Abonnement

- Printful et son app Shopify : sans abonnement obligatoire (on paie les produits commandés).
- **Printful Growth** (facultatif) : **24,99 EUR/mois** (24,99 USD ; 19,99 GBP), essai gratuit 14 jours, renouvellement automatique tous les 30 jours ; jusqu'à 33 % de remise sur les produits, 9 % sur le branding, 25 % sur les échantillons ; gratuit pendant un an une fois 12 000 USD de ventes annuelles atteints. Inutile au lancement.
- Sources : printful.com/plans ; help.printful.com/hc/en-us/articles/10720462952988

## 9. Toutes les sources consultées (extraits de recherche, pages non ouvertes)

- https://www.printful.com/custom/pet-products/personalized
- https://www.printful.com/custom/pet-products/personalized/pet-bowl
- https://www.printful.com/custom/pet-products/personalized/pet-bandana-collar
- https://www.printful.com/uk/custom/pet-products/personalized/pet-bandana-collar
- https://www.printful.com/custom/pet-products/personalized/pet-collar
- https://www.printful.com/custom/pet-products/personalized/pet-leash
- https://www.printful.com/custom/pet-products/personalized/pet-feeding-mat
- https://www.printful.com/custom/hair-accessories/personalized/all-over-print-bandana
- https://www.printful.com/custom/products/all/all-over-print-bandana
- https://www.printful.com/custom-bandanas
- https://www.printful.com/custom/blankets/personalized/throw
- https://www.printful.com/custom/blankets/personalized/sublimated-sherpa-blanket
- https://www.printful.com/custom/decor/personalized/arctic-fleece-blanket
- https://www.printful.com/custom-photo-blankets
- https://www.printful.com/custom/pillows/decorative/premium-pillow
- https://www.printful.com/custom/decor/personalized/premium-pillow-case
- https://www.printful.com/custom/decor/personalized/custom-shaped-pillow
- https://www.printful.com/custom-pillows
- https://www.printful.com/custom/mugs/personalized
- https://www.printful.com/custom/mugs/personalized/black-glossy-mug
- https://www.printful.com/ca/blog/11-oz-vs-15-oz-mug
- https://www.printful.com/custom/collections/holiday-season/eco-tote-bag-econscious-ec8000
- https://www.printful.com/custom/wall-art/posters/enhanced-matte-paper-poster-in
- https://www.printful.com/custom-posters
- https://www.printful.com/shipping
- https://www.printful.com/plans
- https://www.printful.com/taxes-guide
- https://www.printful.com/print-on-demand-europe
- https://www.printful.com/blog/printfuls-next-chapter-were-expanding-to-europe
- https://printful.com/docs/generator
- https://help.printful.com/hc/en-us/articles/360014068839-How-does-Printful-s-product-pricing-work
- https://help.printful.com/hc/en-us/articles/50264503776401-Do-the-product-prices-I-see-include-tax
- https://help.printful.com/hc/en-us/articles/4402032573586-How-is-VAT-applied-to-EU-bound-orders
- https://help.printful.com/hc/en-us/articles/50264501459089-How-do-I-comply-with-VAT-regulations-when-selling-to-EU-customers
- https://help.printful.com/hc/en-us/articles/360014067279-How-will-VAT-apply-to-orders-shipped-to-Europe
- https://help.printful.com/hc/en-us/articles/20583931065372-How-do-I-calculate-shipping-costs-for-different-types-of-orders
- https://help.printful.com/hc/en-us/articles/360014007980-How-long-does-fulfillment-take
- https://help.printful.com/hc/en-us/articles/4406603758354-What-are-the-delivery-details-on-my-Etsy-store
- https://help.printful.com/hc/en-us/articles/5230183901724-In-which-countries-are-the-shoes-windbreakers-track-pants-crossbody-bags-and-pet-products-available
- https://help.printful.com/hc/en-us/articles/50265413710993-What-do-I-need-to-know-about-product-storage-changes-in-the-EU-UK-and-Canada-facilities
- https://help.printful.com/hc/en-us/articles/360014066579-Care-Instructions
- https://help.printful.com/hc/en-us/articles/50264019148177-How-should-I-prepare-my-print-file-for-the-best-results
- https://help.printful.com/hc/en-us/articles/17146629877788-What-is-the-General-Product-Safety-Regulation-for-the-EU
- https://support.printful.com/hc/en-us/articles/41396606797073
- https://support.printful.com/hc/en-us/articles/41396590225297-How-do-I-make-my-products-compliant-with-the-GPSR-requirements
- https://support.printful.com/hc/en-us/articles/41396575509009
- https://help.printful.com/hc/en-us/articles/20196872271516-How-does-Printful-s-personalization-feature-for-Shopify-work
- https://help.printful.com/hc/en-us/articles/20196978480028-How-can-I-set-up-a-personalized-product-on-my-Shopify-store
- https://help.printful.com/hc/en-us/articles/20687263758364-How-do-I-use-Zepto-product-personalization-with-Printful
- https://support.printful.com/hc/en-us/articles/41396545783697-How-does-Printful-s-personalization-feature-work
- https://help.printful.com/hc/en-us/articles/10720462952988-What-should-I-know-about-the-Printful-Growth-plan
- https://apps.shopify.com/gfx ; https://apps.shopify.com/personalize-design-pod (apps tierces)
- Sources tierces non officielles, citées pour contexte seulement : https://podvector.ai/articles/suppliers-and-fulfillment/running-printful/printful-pet-products ; https://euverify.com/?p=17273

## 10. Conclusion provisoire pour le tableau des marges

- Printful est solide pour le **tote bag** (prix EUR TTC trouvé) et probablement le **mug** et le **bandana** (version UE mentionnée).
- Points faibles pour notre concept : pas de plaid polaire clair, gamelle et produits pour animaux en partie **sous-traités** (fabrication UE non garantie), et **pas de personnalisation par photo native** dans l'app Shopify.
- Ne pas trancher avant d'avoir les prix EUR TTC réels du tableau de bord.
- **Mise à jour du 21/12/2026** : coûts réels de l'affiche et du mug relevés (voir l'en-tête) ; avec eux, l'affiche, le mug et le coffret dépassent 51 % de marge nette avant publicité (`selection.md`).
- **Origine (21/12/2026, information du propriétaire)** : impression en Espagne ou en Lettonie ; mug vierge fabriqué en Chine, papier fabriqué au Japon (à vérifier dans Printful). Formule à utiliser : « imprimé en Europe ».
