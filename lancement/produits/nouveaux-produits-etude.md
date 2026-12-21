# Étude des nouveaux produits Printful (idées 1 à 16 du prompt maître, partie 6.3)

> Rédigé le 21/12/2026. **Rien n'a été créé dans Shopify.** Le fondateur décide ; un produit « GO » ou « À TESTER » ne passe en brouillon qu'avec son accord, et en actif seulement après validation.
> Les coûts viennent du catalogue public Printful : ils **ne sont pas vérifiés sur facture**.

---

## 1. Méthode

**Sources, relevées le 21/12/2026 :**
- Prix des produits, variantes et ateliers : API publique Printful, `https://api.printful.com/products/{id}` (sans clé). Prix en dollars, hors TVA.
- **Lieu de fabrication :** champ `availability_status` de chaque variante dans la même API. Il indique les régions d'expédition et, pour l'Europe, l'atelier : `EU_LV` (Lettonie), `EU_ES` (Espagne). Quand l'API dit seulement « EU » sans atelier, j'écris « Europe, atelier non précisé ». Les pages d'aide Printful (help.printful.com) sont bloquées depuis l'environnement de Claude : **non consultées**.
- **Port vers la France :** barème « Europe » de https://www.printful.com/shipping (1er article + article supplémentaire).
- Conversion : 1 $ ≈ 1,104 € TTC, comme dans le journal de bord (TVA de 19 % comprise). Une TVA à 20 % ajouterait environ 1 % au coût.

**Attention, deux règles Printful qui pèsent sur les coûts :**
1. Printful expédie **toujours séparément** les mugs, affiches, toiles, coussins garnis, casquettes, carnets et stickers, et facture leur port comme un produit seul. Un « petit article en plus » paie donc souvent un port plein.
2. « Imprimé en Europe » ne veut pas dire « fabriqué en Europe » : l'API indique aussi l'origine du produit vierge (souvent Chine, Pakistan, Bangladesh). Sur les fiches, on n'écrira que « imprimé en Europe », après avoir désactivé les ateliers de secours hors UE dans Printful.

**Délais annoncés par Printful pour l'Europe :** fabrication 2 à 5 jours ouvrés, puis 5 à 20 jours ouvrés de transport en tarif standard (page shipping). C'est plus long que les 4 à 10 jours du journal : à confirmer sur les premières commandes.

**Formule de marge :** prix − coût livré − (1,5 % + 0,25 €) − 12,4 % (cotisations URSSAF + formation professionnelle), comme `marges-reelles.md`.
**Règle :** marge ≥ 40 % et ≥ 10 €, et ≥ 35 % après BIENVENUE10.
**Prix conseillé :** le premier prix de la grille (29,90 / 34,90 / 39,90 / 49,90 / 54,90 / 69,90 / 82,90) qui respecte la règle. Je n'ai pas pu vérifier les prix du marché depuis cet environnement : quand le prix me semble trop haut pour ce type d'objet, je le signale, mais **le fondateur doit comparer avant de décider**.

**Score /100** (critères du prompt, 6.3) :
- Marge (30) : 30 si la règle est respectée avec au moins 3 points d'avance ; 20 si elle l'est de justesse ; 10 si elle ne l'est qu'à un prix sans doute trop haut pour le marché ; 0 si jamais.
- Fabriqué en UE (20) : 20 si l'API nomme un atelier en Lettonie ou en Espagne ; 10 si « Europe » sans atelier ; 0 sinon.
- Effet « waouh » en photo et vidéo (20), simplicité de personnalisation (15), cohérence avec la marque (15) : mon appréciation.
- Risque de retour, casse ou réclamation : de 0 à −15.

---

## 2. Tableau de décision

| # | Produit (variante étudiée) | ID Printful produit / variante | Imprimé en UE ? (source : API Printful) | Coût livré (produit + port) | Prix conseillé | Marge nette | Après BIENVENUE10 | Score | Décision |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Plaid imprimé 76×102 cm (« Throw Blanket 30×40 ») | 395 / 22609 | Oui, Lettonie (vierge : Chine) | 35,23 € (24,62 $ + 7,29 $) | 82,90 € | 35,90 € (43,3 %) | 28,76 € (38,5 %) | 62 | À TESTER |
| 1b | Plaid 127×152 cm | 395 / 10986 | Oui, Lettonie | 40,46 € | aucun prix de la grille (88,52 € minimum) | | | | NON |
| 1c | Plaid sherpa 94×145 cm | 711 / 17483 | Oui, Lettonie | 41,04 € | aucun (89,77 € minimum) | | | | NON |
| 1d | Plaid sherpa brodé / plaid d'été | 536 / 1426 | Non (aucun atelier UE) | | | | | | NON |
| 2 | **Housse de coussin 45×45 cm, sans garnissage** | 89 / 4568 | Oui, Lettonie (vierge : Chine et Pologne) | 21,53 € (14,51 $ + 4,99 $) | 49,90 € | 21,19 € (42,5 %) | 16,89 € (37,6 %) | 76 | **GO** (prix à valider) |
| 2b | Coussin garni 35×35 cm | 83 / 49853 | Oui, Lettonie | 30,21 € (13,57 $ + 13,79 $) | 69,90 € | 29,73 € (42,5 %) | 23,71 € (37,7 %) | 67 | À TESTER |
| 2c | Coussin garni 45×45 cm | 83 / 4532 | Oui, Lettonie | 33,55 € | 82,90 € | 37,58 € (45,3 %) | 30,44 € (40,8 %) | | NON (prix trop haut) |
| 3 | **Tote bag brodé « Maman de [prénom] »** (coton naturel) | 1553 / 49323 | Oui, Lettonie (vierge : Pakistan) | 16,75 € (10,18 $ + 4,99 $) | 39,90 € | 17,36 € (43,5 %) | 13,92 € (38,8 %) | 74 | À TESTER |
| 3b | Même tote si la broderie avant est facturée 2,95 $ en plus | 1553 | Oui, Lettonie | 20,00 € | 49,90 € (39,90 € ne passe plus : 35,3 %) | 22,71 € (45,5 %) | 18,41 € (41,0 %) | | à vérifier |
| 3c | Tote imprimé tout-over (photo) / tote Stanley/Stella | 84 / 4533 ; 1641 / 52109 | Oui, Lettonie (et Espagne pour 1641) | 23,72 € ; 24,66 € | 54,90 € | 42,4 % ; 40,7 % | 37,6 % ; 35,7 % | | NON (prix trop haut) |
| 4 | Sweat brodé « Maman de [prénom] » (Gildan 18000) | 145 / ex. 18757 (Ash L) | Oui, Lettonie | 29,21 € (19,17 $ + 7,29 $), 32,47 € si broderie facturée | 69,90 € | 30,72 € (44,0 %) | 24,70 € (39,3 %) | 52 | NON pour l'instant |
| 4b | Sweat bio SOL'S / Stanley/Stella Changer | 506 / 12695 ; 826 | SOL'S : Lettonie, Espagne ; Stanley/Stella : aucun atelier UE dans l'API | 37,86 € (SOL'S) | 82,90 € | 40,1 % | 35,0 % | | NON |
| 5 | Casquette brodée au prénom (Yupoong 6245CM) | 206 / 7853 | Oui, Lettonie, Espagne (vierge : Vietnam ou Bangladesh) | 22,00 € (14,94 $ + 4,99 $) | 49,90 € | 20,71 € (41,5 %) | 16,41 € (36,6 %) | 55 | NON pour l'instant |
| 6 | Coque de téléphone (Snap Case iPhone) | 683 / ex. 16888 | Europe, atelier non précisé | 22,48 € (13,07 $ + 7,29 $) | 49,90 € | 20,24 € (40,6 %) | 15,94 € (35,5 %) | 31 | NON |
| 7 | Puzzle photo | 534 ; 906 | Non (États-Unis seulement) | | | | | 28 | NON |
| 8 | Calendrier mural 2027 | 1643 | Non (États-Unis seulement) | | | | | 21 | NON |
| 9 | Carnet « Le carnet de [prénom] » (spirale) | 474 / 12141 | Oui, Lettonie (vierge : États-Unis et Suède) | 19,81 € (12,95 $ + 4,99 $) | 49,90 € | 22,91 € (45,9 %) | 18,61 € (41,4 %) | 53 | NON (prix trop haut) |
| 9b | Carnets à couverture rigide ou souple | 682 ; 867 ; 1013 | Non | | | | | | NON |
| 10 | Tapis de souris | 518 / 13097 | Oui, Lettonie | 15,79 € (9,31 $ + 4,99 $) | 34,90 € | 14,01 € (40,1 %) | 11,01 € (35,0 %, limite) | 54 | NON |
| 10b | Stickers 7,5×7,5 cm | 358 / 10163 | Oui, Lettonie | 7,22 € (port 4,29 $ même en complément) | 29,90 € pour passer la règle des 10 € | | | 43 | NON |
| 10c | Magnets | 656 | Non (États-Unis seulement) | | | | | | NON |
| 11 | Sac pour friandises / pochette (sac à cordon) | 262 / 8894 | Oui, Lettonie | 22,69 € | 49,90 € | 20,03 € (40,1 %) | 15,73 € (35,0 %) | 42 | NON (contact avec la nourriture pour les friandises, prix) |
| 12 | Gamelle au prénom | 678 / 16785 | Europe, atelier non précisé | 36,22 € (21,92 $ + 10,89 $) | 82,90 € | 34,90 € (42,1 %) | 27,77 € (37,2 %) | 35 | **NON** : pas de déclaration de conformité contact alimentaire, prix |
| 13 | Tapis de repas | 1429 | Non (États-Unis seulement) | | | | | 30 | NON |
| 14 | Bandana pour animal (« Pet Bandana Collar ») | 902 | Aucune région disponible dans l'API | | | | | | NON |
| 14b | Bandana tout-over (modèle humain S/M/L, que Printful propose aussi « pour votre animal ») | 630 / 16032 | Oui, Lettonie | 16,94 € (10,35 $ + 4,99 $, catégorie de port à vérifier) | 39,90 € | 17,17 € (43,0 %) | 13,73 € (38,2 %) | 62 | NON (39,90 € pour un bandana : trop cher) |
| 15 | Collier, laisse, ensemble | 749 ; 745 ; 750 | Non (Chine seulement) | | | | | 21 | NON (et sécurité) |
| 16 | Pull tricoté pour chien | 964 / ex. 24568 | Non (Chine seulement) | 54,24 € | aucun (118 € minimum) | | | 23 | NON |

**Hors liste, pour comparaison (variantes de produits déjà en vente) :**

| Produit | ID | Imprimé en UE ? | Coût livré | Prix conseillé | Marge nette | Après BIENVENUE10 | Score | Décision |
|---|---|---|---|---|---|---|---|---|
| Affiche portrait 30×40 cm (taille au-dessus de l'actuelle) | 268 / 8948 | Oui, Lettonie, Espagne | 19,02 € (11,44 $ + 5,79 $) | 49,90 € | 23,69 € (47,5 %) | 19,40 € (43,2 %) | 92 | GO (nouvelle taille sur la fiche affiche) |
| Mug « Maman de » 15 oz (grand mug) | 19 / 4830 | Oui, Lettonie, Espagne | 15,68 € (8,11 $ + 6,09 $) | 34,90 € | 14,12 € (40,5 %) | 11,12 € (35,4 %) | | À TESTER (marge limite) |

### Détail des scores des produits retenus
| Produit | Marge (30) | UE (20) | Waouh (20) | Simplicité (15) | Risque (−15) | Cohérence (15) | Total |
|---|---|---|---|---|---|---|---|
| Affiche 30×40 (hors liste) | 30 | 20 | 14 | 15 | −2 | 15 | 92 |
| Housse de coussin 45×45 | 20 | 20 | 14 | 12 | −4 | 14 | 76 |
| Tote bag brodé | 20 | 20 | 10 | 14 | −2 | 12 | 74 |
| Coussin garni 35×35 | 10 | 20 | 16 | 12 | −5 | 14 | 67 |
| Plaid 76×102 | 10 | 20 | 18 | 8 | −8 | 14 | 62 |
| Bandana tout-over | 5 | 20 | 18 | 12 | −8 | 15 | 62 |
| Casquette brodée | 10 | 20 | 8 | 13 | −4 | 8 | 55 |
| Tapis de souris | 10 | 20 | 6 | 14 | −2 | 6 | 54 |
| Carnet spirale | 5 | 20 | 8 | 13 | −3 | 10 | 53 |
| Sweat brodé | 10 | 20 | 12 | 10 | −12 | 12 | 52 |

---

## 3. Ce que montrent les chiffres (en clair)

- **La recommandation de départ du prompt (plaid, coussin, tote, bandana) ne tient qu'en partie.** Le port Printful des coussins garnis (13,79 $) et des plaids, et le prix des produits pour animaux, poussent les prix au-dessus de ce qui se vend.
- **Les produits pour l'animal sont presque tous exclus** : collier, laisse, pull, tapis de repas et bandana pour animal ne sont pas fabriqués en Europe chez Printful (Chine, États-Unis ou indisponibles). La gamelle est en Europe mais touche la nourriture : NON sans déclaration de conformité contact alimentaire (règlement CE 1935/2004).
- **Le plaid 127×152 cm**, pour lequel un kit existe déjà (`boutique/optionnel/`, à 59,90 €), ne passe à aucun prix de la grille : à 59,90 €, il rapporterait environ 10,86 € (18 %). Le kit doit rester de côté.
- **La meilleure idée n'est pas dans la liste** : une affiche 30×40 cm à 49,90 € (même design, même photo, même gabarit agrandi) fait 47,5 % de marge. C'est aussi un moyen de monter le panier moyen sans nouveau produit.
- **Rien sur la santé ou la sécurité de l'animal** ne doit apparaître sur les fiches (bandana, sacs, coussins pour l'animal…). Les mentions de la fiche Printful du plaid (« hypoallergénique », « ignifugé ») ne doivent pas être reprises sans certificat.

---

## 4. Top 5 recommandé, et ce qu'il faut pour créer chaque fiche

Ordre de priorité. Pour chacun : décision du fondateur sur le prix, puis brouillon dans Shopify, puis passage en actif seulement après validation.

**Pour tous :**
- **Maquettes (mockups)** : photos officielles Printful du produit vierge (adresse de l'image dans l'API : champ `image` de la variante) + notre design incrusté, avec l'outil `designs/outils/maquettes_printful.py`, et la mention « Maquette : photo du produit Printful + notre design (prénom d'exemple) ». 3 images minimum par produit, comme pour les 7 produits actuels. Ou le générateur de maquettes de l'app Printful (fondateur).
- **Gabarit** : à ajouter dans `designs/outils/gabarits.json` avec le statut « à vérifier ». Les fichiers officiels de Printful demandent une connexion : **les tailles en pixels ci-dessous sont des calculs** (dimension réelle × résolution), à confirmer dans l'éditeur Printful avant la première commande.
- **Fiche** : bloc GPSR (fabricant et personne responsable UE), délais honnêtes, mention « imprimé en Europe », phrase sur la rétractation des produits personnalisés, tags `personnalisable` et collection.

| Rang | Produit | Prix conseillé | Maquettes | Gabarit d'impression | Zone d'impression (calcul, à vérifier) | Points à régler avant la fiche |
|---|---|---|---|---|---|---|
| 1 | Affiche portrait **30×40 cm** (nouvelle taille de la fiche affiche) | 49,90 € | 3 maquettes 30×40 (une par modèle : Arche, Médaillon, Géométrique) ; une image qui compare les deux tailles | Reprendre le gabarit 21×30 agrandi, même marge de sécurité | 3543 × 4724 px (30 × 40 cm à 300 ppp) | Photo du client assez grande (contrôle `--controle-seul`) ; ajouter la variante à la fiche existante ; GPSR identique à l'affiche |
| 2 | **Housse de coussin 45×45 cm** (sans garnissage) | 49,90 € | Photo officielle de la housse + design ; une image qui dit clairement « housse seule, coussin intérieur non fourni » | Recto photo + prénom ; verso uni ou motif (l'API ne facture pas le verso) | 2700 × 2700 px (18 × 18 po à 150 ppp), visage et prénom à plus de 2,5 cm des bords (couture) | Écrire en gros « housse seule » pour éviter les réclamations ; entretien repris de la fiche Printful |
| 3 | **Tote bag brodé « Maman de [prénom] »** | 39,90 € (49,90 € si la broderie avant est facturée en plus) | Photo officielle du tote naturel + broderie simulée (texte + petite silhouette chien ou chat, pas de photo) | Fichier de broderie : texte et silhouette simples, peu de couleurs de fil | Environ 10 × 10 cm sur le devant, soit 1181 × 1181 px à 300 ppp (à vérifier : la zone de broderie maximale n'est pas publiée dans l'API) | Vérifier dans l'éditeur si l'emplacement avant est compris dans le prix ; vérifier les prénoms longs (14 caractères) en broderie |
| 4 | **Coussin garni 35×35 cm** | 69,90 € | Comme la housse, avec un coussin rempli | Même design que la housse, recadré | 2100 × 2100 px (14 × 14 po à 150 ppp) | Prix élevé pour la taille : à comparer au marché ; à lancer seulement si la housse se vend |
| 5 | **Plaid imprimé 76×102 cm** | 82,90 € | Photo officielle du plaid + design ; préciser la taille (76 × 102 cm, petit plaid) | Adapter le kit existant (`plaid_designs.py`, pensé pour le 127×152) aux proportions 30×40 | 4500 × 6000 px (30 × 40 po à 150 ppp) | Une photo de téléphone sera agrandie : préférer le modèle Médaillon (photo plus petite) et refuser les photos floues ; prix à comparer au marché |

**Non retenus pour l'instant, à rouvrir plus tard :**
- casquette brodée (49,90 €, faible lien avec la marque) ;
- bandana : à rouvrir si Printful remet un bandana pour animal fabriqué en Europe ;
- sweat brodé : à rouvrir avec un vrai guide des tailles et une fois le service client rodé (pas d'échange possible sur un produit personnalisé, donc risque de litige sur la taille).

**Décisions à prendre par le fondateur :** valider les prix (49,90 € pour l'affiche 30×40 et la housse ; 39,90 € pour le tote) ; accepter ou non de créer les brouillons ; plus tard, commander une première pièce de chaque produit pour de vraies photos (il a décidé de ne pas commander d'échantillons pour l'instant).
