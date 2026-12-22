# Marges réelles des 7 produits en vente

> Rédigé le 21/12/2026. Remplace `marges.xlsx` (périmé). À mettre à jour dès la **première facture Printful**.
> **Les coûts Printful ne sont pas encore vérifiés sur une vraie facture.** Tous les chiffres ci-dessous sont des estimations à partir du catalogue public.

---

## 1. Comment on calcule

**Marge nette = prix payé par le client − coût livré Printful − frais de paiement − cotisations URSSAF.**

| Élément | Valeur retenue | D'où ça vient |
|---|---|---|
| Coût livré Printful | Coûts du journal de bord (section 3) | Catalogue public Printful (prix en dollars) + barème d'expédition Europe, convertis avec 1 $ ≈ 1,104 € (taux constaté par le journal, TVA de 19 % comprise) |
| Cotisations URSSAF | **12,4 % du prix payé** = 12,3 % (vente de marchandises) + 0,1 % (formation professionnelle des commerçants) | Voir sources ci-dessous |
| Taxe chambre de commerce | 0,015 % : environ 0,01 € par vente, **non comptée** | Même source |
| Shopify Payments | 1,5 % + 0,25 € par commande (cartes européennes, forfait Basic) | Voir sources |
| PayPal seul | 2,90 % + 0,35 € (PayPal) **+ 2 % prélevés par Shopify** quand Shopify Payments n'est pas activé = 4,90 % + 0,35 € | Voir sources |
| BIENVENUE10 | −10 % sur le prix ; les frais et cotisations sont calculés sur le prix remisé | Code créé le 21/12 |

**Vérification des taux (21/12/2026).** Les sites officiels (urssaf.fr, service-public.fr, economie.gouv.fr, shopify.com) sont bloqués depuis l'environnement de Claude : les chiffres viennent des extraits de ces pages officielles affichés par un moteur de recherche. **À rouvrir une fois pour confirmer.**
- Cotisations 12,3 % (vente de marchandises, identique en 2025 et 2026), CFP 0,1 % pour les commerçants, taxe chambre 0,015 % :
  - https://www.economie.gouv.fr/entreprises/gerer-sa-micro-entreprise/micro-entreprises-quel-est-le-montant-de-vos-cotisations-sociales
  - https://www.urssaf.fr/accueil/outils-documentation/taux-baremes/taux-cotisations-ac-plnr.html
  - https://www.autoentrepreneur.urssaf.fr/portail/accueil/sinformer-sur-le-statut/lessentiel-du-statut.html
- **Note :** la consigne parlait de 12,3 %, le journal de 12,4 %. Les deux sont justes : 12,3 % de cotisations + 0,1 % de CFP. J'ai gardé 12,4 % (formule du journal), c'est le chiffre prudent.
- **ACRE** (aide à la création) : si le fondateur l'a obtenue, le taux baisse la première année (environ 9,3 % au lieu de 12,3 % pour une création après le 1er juillet 2026, d'après economie.gouv.fr). **Non compté ici, à vérifier dans l'espace URSSAF.**
- Shopify Payments 1,5 % + 0,25 € (cartes de l'Espace économique européen, forfait Basic) et frais de 2 % sur Basic avec un prestataire de paiement externe : https://www.shopify.com/fr/tarifs et https://help.shopify.com/en/manual/intro-to-shopify/pricing-plans/pricing-overview. Les cartes hors Europe (certaines American Express, cartes britanniques ou américaines) coûtent plus cher : **à vérifier dans Paramètres > Paiements**.
- PayPal 2,90 % + 0,35 € (transactions commerciales en euros, France) : https://www.paypal.com/fr/business/paypal-business-fees
- Bonne nouvelle : **si Shopify Payments est activé, les paiements PayPal ne paient pas les 2 % de Shopify** (aide Shopify : https://help.shopify.com/en/manual/international/pricing/fees). Le scénario « PayPal seul » ne concerne donc que le cas où Shopify Payments n'est pas encore actif.

---

## 2. Marge nette par produit, 4 scénarios

Chiffres par commande d'un seul produit. Entre parenthèses : la marge en pourcentage du prix payé.
**En gras :** les cases sous la règle de la boutique (40 % et 10 €, 35 % après BIENVENUE10).

| Produit | Prix | Coût livré | Shopify Payments | Shopify Payments + BIENVENUE10 | PayPal seul | PayPal seul + BIENVENUE10 |
|---|---|---|---|---|---|---|
| Affiche portrait 21×30 | 39,90 € | 15,58 € | 18,52 € (46,4 %) | 15,09 € (42,0 %) | 17,07 € (42,8 %) | 13,77 € (38,3 %) |
| Mug « Maman de » | 32,90 € | 12,65 € | 15,43 € (46,9 %) | 12,59 € (42,5 %) | 14,21 € (43,2 %) | 11,49 € (38,8 %) |
| Coffret affiche + mug | 70,90 € | 28,23 € | 32,56 € (45,9 %) | 26,46 € (41,5 %) | 30,05 € (42,4 %) | 24,19 € (37,9 %) |
| Toile 8×10 po (20×25 cm) | 54,90 € | 24,95 € | 22,07 € (40,2 %, limite) | 17,34 € (35,1 %, limite) | **20,10 € (36,6 %)** | **15,56 € (31,5 %)** |
| Mug portrait | 34,90 € | 14,90 € | 14,90 € (42,7 %) | 11,89 € (37,9 %) | **13,61 € (39,0 %)** | **10,73 € (34,1 %)** |
| Duo de mugs (calcul du journal) | 54,90 € | 21,61 € | 25,41 € (46,3 %) | 20,68 € (41,9 %) | 23,44 € (42,7 %) | 18,90 € (38,3 %) |
| Duo de mugs (calcul prudent, voir 2.1) | 54,90 € | 25,30 € | **21,72 € (39,6 %)** | **16,99 € (34,4 %)** | **19,75 € (36,0 %)** | **15,21 € (30,8 %)** |
| Coffret toile + mug | 82,90 € | 37,60 € | 33,53 € (40,4 %, limite) | 26,39 € (35,4 %, limite) | **30,61 € (36,9 %)** | **23,75 € (31,8 %)** |

**Ce qu'il faut retenir :**
- Avec Shopify Payments, les 7 produits respectent la règle, mais la toile et le coffret toile + mug sont **à quelques centimes de la limite**.
- Avec PayPal seul, la toile, le mug portrait et le coffret toile + mug passent **sous 40 %**. Obtenir Shopify Payments est donc aussi une question de marge.

### 2.1 Point nouveau : le port du duo de mugs est peut-être sous-estimé
- Le journal compte le 2e mug au tarif « article supplémentaire » (2,05 $, soit 2,26 €).
- Or la page d'expédition Printful (https://www.printful.com/shipping, lue le 21/12/2026) indique que les **mugs sont toujours expédiés séparément** et que leur port est alors facturé « comme un produit seul ».
- Dans ce cas, le duo paie deux ports pleins : 25,30 € de coût au lieu de 21,61 €, et la marge tombe à **39,6 %** (34,4 % après BIENVENUE10).
- **À vérifier** sur la commande test ou la première commande de duo. Si c'est confirmé, il faudra choisir entre : accepter 39,6 %, passer le duo à 55,90 € (hors grille de prix ; 55,42 € suffit pour 40 %), ou l'exclure de BIENVENUE10 (ça ne suffit pas : 39,6 % reste sous 40 %).

### 2.2 Sensibilité : si Printful facture la TVA française (20 %) au lieu de 19 %
| Produit | Coût livré | Marge Shopify Payments | Après BIENVENUE10 |
|---|---|---|---|
| Toile | 25,16 € | **21,86 € (39,8 %)** | **17,13 € (34,7 %)** |
| Coffret toile + mug | 37,92 € | 33,21 € (40,1 %) | **26,07 € (34,9 %)** |
| Affiche | 15,71 € | 18,40 € (46,1 %) | 14,96 € (41,7 %) |
| Mug « Maman de » | 12,76 € | 15,32 € (46,6 %) | 12,49 € (42,2 %) |

Avec 1 point de TVA en plus, la toile passe sous la règle. Le taux de change du jour de la facture joue dans le même sens. Raison de plus pour lire la vraie facture.

---

## 3. L'abonnement Shopify ramené à chaque commande

**Prix du forfait Basic en France : à vérifier sur la facture Shopify.** Les sources ne sont pas d'accord : 36 € par mois en paiement mensuel, 27 € par mois en paiement annuel d'après la plupart des guides 2026 ; certaines pages parlent de prix hors TVA. La page officielle https://www.shopify.com/fr/tarifs n'a pas pu être ouverte. Une offre de lancement (1 € par mois pendant 3 mois) a pu s'appliquer.

| Abonnement par mois | 5 commandes/mois | 20 commandes/mois | 50 commandes/mois |
|---|---|---|---|
| 27 € (annuel) | 5,40 € par commande | 1,35 € | 0,54 € |
| 36 € (mensuel) | 7,20 € par commande | 1,80 € | 0,72 € |
| 43,20 € (36 € + TVA 20 %, si Shopify ajoute la TVA) | 8,64 € par commande | 2,16 € | 0,86 € |

**Marge après abonnement** (36 € par mois, Shopify Payments, sans code promo) :

| Produit | 5 commandes/mois | 20 commandes/mois | 50 commandes/mois |
|---|---|---|---|
| Affiche | 11,32 € (28,4 %) | 16,72 € (41,9 %) | 17,80 € (44,6 %) |
| Mug « Maman de » | 8,23 € (25,0 %) | 13,63 € (41,4 %) | 14,71 € (44,7 %) |
| Coffret affiche + mug | 25,36 € (35,8 %) | 30,76 € (43,4 %) | 31,84 € (44,9 %) |
| Toile | 14,87 € (27,1 %) | 20,27 € (36,9 %) | 21,35 € (38,9 %) |
| Mug portrait | 7,70 € (22,1 %) | 13,10 € (37,5 %) | 14,18 € (40,6 %) |
| Duo de mugs (prudent) | 14,52 € (26,4 %) | 19,92 € (36,3 %) | 21,00 € (38,3 %) |
| Coffret toile + mug | 26,33 € (31,8 %) | 31,73 € (38,3 %) | 32,81 € (39,6 %) |

**En clair :** à 5 commandes par mois, l'abonnement mange un quart à un tiers de la marge. Il faut environ **20 commandes par mois** pour que les produits d'entrée gardent 40 % une fois l'abonnement payé. La règle des 40 % est calculée **avant** abonnement, applis, médiateur et publicité : c'est un plancher, pas un confort.

---

## 4. Toile et coffret toile + mug : deux options (partie 6.2)

Les deux produits sont à la limite. Le fondateur décide (le prix de vente demande sa validation).

### Option A : hausse de prix
| Prix | Shopify Payments | + BIENVENUE10 | PayPal seul | PayPal seul + BIENVENUE10 |
|---|---|---|---|---|
| **Toile 54,90 € (actuel)** | 22,07 € (40,2 %) | 17,34 € (35,1 %) | 20,10 € (36,6 %) | 15,56 € (31,5 %) |
| Toile 57,90 € (+3 €) | 24,65 € (42,6 %) | 19,67 € (37,7 %) | 22,58 € (39,0 %) | 17,79 € (34,1 %) |
| Toile 59,90 € (+5 €) | 26,37 € (44,0 %) | 21,22 € (39,4 %) | 24,24 € (40,5 %) | 19,28 € (35,8 %) |
| **Coffret toile + mug 82,90 € (actuel)** | 33,53 € (40,4 %) | 26,39 € (35,4 %) | 30,61 € (36,9 %) | 23,75 € (31,8 %) |
| Coffret 85,90 € (+3 €) | 36,11 € (42,0 %) | 28,71 € (37,1 %) | 33,09 € (38,5 %) | 25,99 € (33,6 %) |
| Coffret 87,90 € (+5 €) | 37,83 € (43,0 %) | 30,26 € (38,3 %) | 34,74 € (39,5 %) | 27,47 € (34,7 %) |

Gain par vente : +2,58 € (toile +3 €), +4,30 € (toile +5 €), +2,58 € et +4,30 € pour le coffret.

**Cohérence du coffret** (il doit rester moins cher que les deux achetés séparément, mug « Maman de » à 32,90 €) :
- toile 57,90 € + mug = 90,80 € ; coffret 85,90 € : **4,90 € d'économie** ;
- toile 59,90 € + mug = 92,80 € ; coffret 87,90 € : **4,90 € d'économie** ;
- attention : si seul le coffret monte à 87,90 € et que la toile reste à 54,90 €, le coffret coûte **plus cher** que les deux séparés (87,80 €). Il faut monter les deux ensemble.

57,90 € et 59,90 € ne sont pas dans la grille de prix du prompt (54,90 puis 69,90), mais 59,90 € reste un prix « en ,90 » courant.

### Option B : exclure ces deux produits de BIENVENUE10
- Marge inchangée à prix plein : 40,2 % et 40,4 %. Aucune vente remisée sous 40 %.
- Ne protège **pas** contre PayPal seul (36,6 % et 36,9 %) ni contre une TVA à 20 % chez Printful (39,8 % pour la toile).
- Dans Shopify, le code doit alors s'appliquer à « des produits précis » : il faudra y ajouter à la main chaque nouveau produit.
- Il faut l'écrire clairement là où le code est annoncé (« valable sur toute la boutique, sauf la toile et le coffret toile + mug »), sinon le client se sent trompé au paiement.

### Recommandation
**Option A à +5 € : toile à 59,90 €, coffret toile + mug à 87,90 €.**
- C'est la seule option qui garde **au moins 40 % même avec PayPal seul** et au moins 35 % avec BIENVENUE10 dans tous les cas.
- Elle absorbe aussi une TVA Printful à 20 % ou un dollar plus cher.
- Le moment est bon : aucune vente n'a eu lieu, aucun client n'a vu l'ancien prix. Ce n'est donc pas une fausse promotion.
- À changer en même temps si le fondateur valide : le prix des deux fiches, les phrases qui citent 82,90 € et 87,80 € (fiche coffret, description Google, encart « Pour offrir » de la fiche toile, e-mails et plan pub).
- Si le fondateur préfère ne pas toucher au prix : option B, **et** attendre Shopify Payments avant d'ouvrir.

---

## 5. Coffret affiche + mug : 1,90 € d'économie réelle (partie 6.2)

Aujourd'hui : 70,90 € contre 72,80 € pour l'affiche (39,90 €) et le mug (32,90 €) achetés séparément. Les deux objets partent déjà en **deux colis** chez Printful (les fiches le disent honnêtement). Le coût compte donc deux ports pleins.

| Option | Prix | Économie affichée | Marge Shopify Payments | + BIENVENUE10 | PayPal seul | Ce qu'il faut faire |
|---|---|---|---|---|---|---|
| 1. Garder et dire la vérité | 70,90 € | 1,90 € | 32,56 € (45,9 %) | 26,46 € (41,5 %) | 30,05 € (42,4 %) | Rien : la fiche affiche déjà « 72,80 € séparément, le coffret est à 70,90 € » |
| 2. Prix de la grille | 69,90 € | 2,90 € | 31,70 € (45,4 %) | 25,69 € (40,8 %) | 29,23 € (41,8 %) | Changer le prix et les phrases « 1,90 € » (fiche, e-mail bienvenue 3, plan pub) |
| 3. Ajouter une vraie valeur, sans coût | 70,90 € ou 69,90 € | 1,90 € ou 2,90 € + une carte | Identique | Identique | Identique | Offrir la carte A5 « Votre cadeau est en préparation » en PDF à imprimer (`designs/cartes/`, déjà prête) |
| 4. Carte ou message glissé dans le colis par Printful | À chiffrer | | | | | **Non vérifié** : Printful propose des bordereaux personnalisés et des encarts (« pack-ins »), payants ou non selon l'option. À regarder dans l'app Printful avant d'en parler. Il n'y aurait de toute façon qu'une carte dans un seul des deux colis. |

**Jamais :** un prix barré « 72,80 € » ou une « valeur » gonflée.

**Recommandation : option 2 + option 3.** Passer à 69,90 € (2,90 € d'économie, prix de la grille) coûte 0,86 € de marge par coffret et la règle reste largement respectée (40,8 % après BIENVENUE10). Ajouter la carte PDF offerte, qui ne coûte rien et répond au manque d'emballage cadeau. À valider par le fondateur.

---

## 6. Offre sur le 2e article (partie 6.6)

Idée : une vraie remise sur le 2e produit du panier (le moins cher des deux), à la place d'un seuil de livraison gratuite (la livraison est déjà incluse).

### 6.1 Marge du produit remisé, pris seul (Shopify Payments)
| Produit | à −10 % | à −15 % |
|---|---|---|
| Affiche | 15,09 € (42,0 %) | 13,37 € (39,4 %) |
| Mug « Maman de » | 12,59 € (42,5 %) | 11,17 € (40,0 %) |
| Toile (54,90 €) | 17,34 € (35,1 %) | **14,97 € (32,1 %)** |
| Mug portrait | 11,89 € (37,9 %) | 10,39 € (35,0 %) |
| Coffret affiche + mug | 26,46 € (41,5 %) | 23,41 € (38,8 %) |
| Coffret toile + mug (82,90 €) | 26,39 € (35,4 %) | **22,82 € (32,4 %)** |
| Duo de mugs (prudent) | **16,99 € (34,4 %)** | **14,62 € (31,3 %)** |

### 6.2 Marge du panier entier (2 produits, la remise porte sur le moins cher, un seul frais fixe de paiement)
| Panier | Sans offre | 2e à −10 % | 2e à −15 % | 2e à −10 %, PayPal seul |
|---|---|---|---|---|
| Affiche + mug « Maman de » | 34,20 € (47,0 %) | 31,37 € (45,1 %) | 29,95 € (44,1 %) | |
| Mug + mug portrait | 30,58 € (45,1 %) | 27,74 € (43,0 %) | 26,32 € (41,9 %) | |
| Affiche + toile | 40,84 € (43,1 %) | 37,41 € (41,2 %) | 35,69 € (40,2 %) | |
| Toile + mug portrait | 37,22 € (41,4 %) | 34,21 € (39,6 %) | 32,71 € (38,7 %) | 31,18 € (36,1 %) |
| 2 toiles (pire cas) | | 39,66 € (38,0 %) | 37,29 € (36,7 %) | **36,01 € (34,5 %)** |

### Recommandation
- **−10 % sur le 2e article**, pas −15 %. À −15 %, une toile remisée tombe à 32 % ; à −10 %, le pire panier reste à 38 % avec Shopify Payments.
- **Exclure les coffrets et le duo** : ils sont déjà des offres groupées.
- **Non cumulable avec BIENVENUE10** (règle déjà prévue pour le code).
- **Seulement une fois Shopify Payments actif** : avec PayPal seul, le pire panier passe sous 35 %.
- Mise en place possible dans Shopify avec une réduction automatique « Achetez X, obtenez Y ». À valider par le fondateur avant toute mise en ligne, et à afficher sobrement (« −10 % sur le 2e article »), sans compte à rebours.
- Si l'option A (toile à 59,90 €) est retenue, la toile remisée à −10 % passe à 39,4 % : l'offre devient encore plus sûre.

---

## 7. À vérifier dès la première commande (puis mettre à jour ce fichier)

1. **Facture Printful** : coût réel de chaque article, port réel, TVA appliquée (19 % ou 20 %), devise, frais de change de la carte bancaire.
2. **Port du duo de mugs** : 2e mug au tarif réduit ou plein tarif (section 2.1).
3. **Frais Shopify Payments réels** sur la commande (Paramètres > Paiements, détail de la transaction), y compris pour une carte hors Europe.
4. **Prix réel de l'abonnement Shopify** et TVA éventuelle (Paramètres > Facturation).
5. **ACRE** obtenue ou non (espace URSSAF) : si oui, les marges montent d'environ 3 points la première année.
6. Reporter les vrais chiffres dans `operations/suivi-commandes.csv` (colonnes « coût réel », « frais de paiement », « marge réelle »).

### Recoupement avec l'API publique Printful (21/12/2026)
Prix des articles nus relus sur `https://api.printful.com/products/{id}`, en dollars, conformes au journal :

| Produit Printful | ID produit / variante | Prix API | En euros (×1,104) | Atelier Europe indiqué par l'API |
|---|---|---|---|---|
| Affiche 21×30 | 268 / 8947 | 8,32 $ | 9,19 € | Lettonie, Espagne |
| Mug blanc 11 oz | 19 / 1320 | 6,07 $ | 6,70 € | Lettonie |
| Mug noir 11 oz | 300 / 9323 | 8,11 $ | 8,95 € | Lettonie |
| Mug intérieur rose 11 oz | 403 / 12578 | 8,11 $ | 8,95 € | Lettonie, Espagne |
| Toile 8×10 po | 3 / 19293 | 15,81 $ | 17,45 € | Espagne |

Port Europe relu sur https://www.printful.com/shipping : mugs 11 oz 5,39 $ (+2,05 $), affiches 21×30 5,79 $ (+0,30 $), toiles 6×6 à 10×10 6,79 $ (+6,49 $). Délai annoncé par Printful pour l'Europe : fabrication 2 à 5 jours ouvrés, puis **5 à 20 jours ouvrés** de transport en tarif standard. C'est plus long que les « 4 à 10 jours ouvrés » du journal : à confirmer sur les premières commandes.
