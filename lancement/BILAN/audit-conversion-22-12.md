# Audit conversion (CRO) : Petite Truffe, avant l'ouverture du 22/12

> **Audit en lecture seule**, fait le 21/12/2026 au soir (environ 19h45-20h30), sur le thème `gid://shopify/OnlineStoreTheme/215160553811` (MAIN, derrière le mot de passe) et l'API Admin. Rien n'a été modifié : aucune validation de thème, aucune publication, aucune écriture GraphQL.
>
> **Attention, la boutique a changé pendant l'audit.** Une autre session a renommé les 12 produits (19h54-19h57), réécrit les fiches, puis republié le thème avec la nouvelle palette (blanc, bleu nuit `#1B2A4A`, rose `#E8A0B4` / `#FCEFF3`) et le nouveau logo. L'accueil (bureau et mobile) et la fiche plaid (mobile) ont été **recapturés après la republication**. Ce qui était déjà réglé a été retiré de la liste.
>
> **Hors périmètre :** la palette et le logo (décision séparée), ainsi que les **images produits** (refonte en cours). Je signale seulement les problèmes de contraste.
>
> **Interdits respectés :** aucune proposition de faux avis, faux stock, compte à rebours, prix barré fictif, fausse urgence, promesse de livraison avant Noël, ni affirmation de santé ou de sécurité animale.

## Pages capturées

| Page | Mobile (390 px) | Bureau (1440 px) |
|---|---|---|
| Accueil `/` | oui, deux fois (avant et après la republication) | oui, deux fois |
| Collection `/collections/personnalise` | oui | oui |
| Fiche `affiche-portrait-animal-30x40` | oui | oui |
| Fiche `mug-maman-de` | oui | non |
| Fiche `plaid-portrait-animal` | oui (après la republication) | oui (avant) |
| Panier `/cart` (vide) | oui | non |
| FAQ `/pages/faq` | oui | non |
| Contact `/pages/contact` | oui | non |
| Recherche `/search?q=chat` | oui | non |
| Politiques | lues par l'API (texte intégral) | |

**Limites.** L'outil de capture ne remplit pas de panier et n'ouvre pas le menu mobile : le panier rempli, le tiroir panier et le paiement sont à vérifier pendant la commande test (journal, point 5.7).

**Ce qui marche déjà bien (à garder) :** la promesse est claire au-dessus de la ligne de flottaison (« Son portrait, sur un objet unique » et deux boutons) ; la réassurance est honnête (aperçu avant impression, livraison incluse, imprimé en Europe, « Un souci ? On le règle ») ; le bandeau « Commandes de fin d'année livrées en janvier » est présent ; le champ prénom est obligatoire et l'aperçu du prénom s'affiche en direct ; le bouton « Choisir sa photo » permet d'ajouter la photo directement sur la fiche ; le champ code promo est actif dans le panier ; le site est en français partout sur les pages capturées.

---

## 1. Problèmes, par gravité

Légende de l'effort : **XS** < 10 min · **S** < 30 min · **M** < 1 h 30 · **L** > 1 h 30.

### BLOQUANTS (avant de retirer le mot de passe)

#### B1. Panier et paiement : un tarif de livraison à 7,99 € est encore actif
- **Page :** paiement (zone France).
- **Observation (API, 21/12 vers 20h20) :** le Profil général, zone France, a 3 tarifs actifs :
  - « Standard » à **7,99 €**, sans condition ;
  - « Standard » à 0 € dès 65 € ;
  - « Livraison standard (incluse) » à 0 €.

  Le site promet partout « Livraison incluse, sans frais ajoutés au panier ». Au paiement, le client voit deux lignes « Standard », dont une à 7,99 €. C'est la première cause d'abandon de panier, et la promesse affichée devient trompeuse.
- **Correction (fondateur, l'API refuse) :** Paramètres > Expédition et livraison > Profil général > France. Supprimer les deux tarifs « Standard » et garder seulement « Livraison standard (incluse) » à 0 €. Vérifier ensuite pendant la commande test qu'une seule option à 0 € apparaît.
- **Effort :** XS.

#### B2. Les politiques en ligne sont des brouillons visibles, avec des notes internes
- **Pages :** `/policies/refund-policy`, `/policies/shipping-policy`, `/policies/legal-notice`, `/policies/terms-of-sale`, `/policies/contact-information`. Elles sont toutes dans le pied de page.
- **Observation (API) :**

  | Politique | Crochets « [ … ] » visibles |
  |---|---|
  | Contact | 7 |
  | Mentions légales | 21 |
  | Remboursement | 15 |
  | Expédition | 28 |
  | CGV | 25 |

  Elles commencent par « Brouillon, à faire relire… ». La politique de remboursement affiche en clair **« Note pour le fondateur, à ne pas publier »**. La politique d'expédition commence par un titre brut, « politique d expedition », et contient « [NOM DU FOURNISSEUR] » et un tableau « [DÉLAI À CONFIRMER] » limité à 3 produits.

  Un acheteur prudent qui clique sur « Livraison » ou « Retours » avant de payer voit un site inachevé. C'est rédhibitoire pour la confiance, en plus d'être un problème juridique (journal, points 5.2 et 5.11).
- **Correction :** coller les versions de `boutique/politiques-a-coller/` complétées avec les valeurs du fondateur. Supprimer toute ligne « Note pour le fondateur » et le titre brut. Pour un contrôle rapide après collage, ouvrir chaque politique et chercher « [ » et « Brouillon ».
- **Effort :** M (fondateur).

#### B3. Ajout de la photo sur la fiche : jamais testé de bout en bout
- **Pages :** les 9 fiches avec photo (tag `photo-par-email`).
- **Observation (code) :** `blocks/personnalisation.liquid` ajoute un champ fichier `properties[Photo]` relié au formulaire. Or `assets/product-form.js` envoie l'ajout au panier en AJAX (`new FormData(form)` puis `fetch(Theme.routes.cart_add_url)`), et le panier est un tiroir (`cart_type: drawer`).

  Si Shopify n'enregistre pas le fichier dans ce mode, le client croit avoir envoyé sa photo (« Photo choisie : … »). Il ne l'enverra donc pas par e-mail, et la commande restera bloquée.
- **Correction :** pendant la commande test (journal, point 5.7), ajouter une photo sur la fiche, puis vérifier deux choses :
  1. la ligne « Photo » est visible dans le tiroir panier et dans la commande Admin, avec un lien qui ouvre le fichier en pleine résolution ;
  2. l'e-mail de confirmation version 3 ne redemande pas la photo.

  **Si le test échoue :** retirer le bouton en attendant. Dans `blocks/personnalisation.liquid`, remplacer `{%- if pt_photo -%}` (bloc du champ fichier) par `{%- if false -%}` et garder le message « envoyez-la en répondant à l'e-mail de confirmation ».
- **Effort :** S pour le test, XS pour le repli.

#### B4. Textes contradictoires sur l'envoi de la photo
- **Pages :**
  - FAQ (`/pages/faq`, « Comment vous envoyer la photo… ») ;
  - Guide photo (« Comment nous l'envoyer ») ;
  - collections `personnalise`, `pour-mon-chien`, `pour-mon-chat`, `cadeau-moins-de-40-euros`, `pour-les-amoureux`, `pour-la-maison`.
- **Observation :** les fiches et l'accueil ont été corrigés (« ajoutez sa photo directement sur cette page »). Mais la FAQ dit encore « répondez simplement à cet e-mail avec la photo en pièce jointe ». L'intro de la collection Personnalisé dit « vous nous envoyez sa plus belle photo par simple réponse à l'e-mail de confirmation ». Les autres collections disent « vous nous l'envoyez après la commande ». Le client ne sait plus quoi faire au moment décisif.
- **Correction :** utiliser partout la même phrase. Proposition :
  > « Ajoutez sa photo directement sur la fiche du produit, ou envoyez-la après la commande en répondant à l'e-mail de confirmation. Dans les deux cas, vous validez un aperçu avant l'impression. »

  Elle se met à jour avec `pageUpdate` (FAQ, guide photo) et `collectionUpdate` (descriptions), ou à la main dans Admin > Pages et Collections. Si B3 échoue, revenir à « par e-mail » partout.
- **Effort :** S.

### IMPORTANTS (à faire le 22/12 si possible)

#### I1. Délais de livraison incohérents entre les pages
- **Pages :** fiches, FAQ, accueil, guide photo, collection « Idées cadeaux », politique d'expédition.
- **Observation :** les fiches, la FAQ, l'accueil et les collections annoncent « 4 à 10 jours ouvrés de livraison ». Or le journal (22/12, nuit) indique que Printful annonce 5 à 20 jours ouvrés de transport en Europe, et c'est pour cela que « livrées en janvier » a été adopté. Autres écarts :
  - la collection « Idées cadeaux » dit encore « livrées **début** janvier », alors que le reste du site dit « en janvier » ;
  - la politique d'expédition n'a aucun délai chiffré.

  Un délai trop optimiste crée des réclamations dès la première semaine.
- **Correction :** choisir un seul délai, vérifié dans Printful (Shipping), et le reporter partout :
  - texte `text_delai` de `templates/product.json` (et des modèles `product.coffret`, `product.toile`, `product.souvenir`) ;
  - descriptions des fiches ;
  - FAQ de l'accueil (`templates/index.json`) et page FAQ ;
  - collections ;
  - politique d'expédition.

  Dans « Idées cadeaux », remplacer « livrées début janvier » par « livrées en janvier ».
- **Effort :** M.

#### I2. Fiche produit : trop de petites lignes grises entre le prénom et le bouton « Ajouter au panier »
- **Pages :** toutes les fiches personnalisables (capture mobile du plaid : le bouton n'apparaît qu'après environ 1,5 écran).
- **Observation :** entre le champ prénom et le bouton, on trouve dans l'ordre :
  1. l'aide pour le prénom ;
  2. le titre de la photo ;
  3. le bouton photo ;
  4. « Aucune photo choisie » ;
  5. un paragraphe de 3 lignes sur la photo ;
  6. « Aperçu envoyé… » ;
  7. l'encadré d'aperçu ;
  8. la phrase sur la rétractation ;
  9. la phrase sur les maquettes Printful (désormais en double avec la fin de la description).

  Cela fait environ 9 éléments en petit texte grisé : beaucoup de lecture, et un bouton repoussé.
- **Correction (`blocks/personnalisation.liquid`) :**
  - réduire le paragraphe photo à une ligne : `Facultatif : ajoutez-la maintenant ou envoyez-la après la commande (JPG ou PNG, 20 Mo max).` ;
  - supprimer la ligne « Aperçu envoyé par e-mail avant impression · Notre guide photo » (l'encadré d'aperçu le dit déjà) ;
  - supprimer le paragraphe `pt-personnalisation__maquette` (la mention est déjà à la fin de la description) ;
  - **garder** la phrase sur la rétractation (information légale avant achat) ;
  - ajouter un exemple dans le champ prénom : `placeholder="Ex. : Biscuit"`.
- **Effort :** S.

#### I3. « Livraison incluse » n'apparaît pas à côté du prix
- **Pages :** toutes les fiches.
- **Observation :** sous le titre, on ne voit que « 82,90 € ». « Livraison incluse » n'arrive que dans la liste à puces, sous le bouton. Sur les prix de 49,90 € à 87,90 €, l'acheteur se demande tout de suite combien coûtera la livraison.
- **Correction :** dans `templates/product.json` (et dans `product.coffret`, `product.toile`, `product.souvenir`), ajouter un bloc `text` juste après `price_tVjtKg` dans `group_icgrde`, contenant `<p>Livraison incluse en France métropolitaine</p>` (taille petite). Ne le faire **qu'après** B1, sinon le texte devient faux au paiement.
- **Effort :** S.

#### I4. Encart « Pour offrir : le coffret affiche + mug » sur des fiches où il n'a rien à faire
- **Pages :** toutes celles qui utilisent le modèle `product` par défaut : plaid, housse de coussin, tote, grande affiche 30×40, mug « Maman de », mug portrait.
- **Observation :** sur la fiche du plaid (82,90 €), on propose un coffret affiche + mug à 70,90 € : c'est hors sujet et ça disperse l'attention. Sur la grande affiche 30×40, le coffret contient l'affiche 21×30, pas celle-ci.
- **Correction :** retirer `text_coffret` de `templates/product.json`. Le remettre seulement sur l'affiche 21×30 et le mug « Maman de », par exemple avec un modèle `product.cadeau` qui contient l'encart, attribué à ces 2 produits.
- **Effort :** S.

#### I5. « Vous aimerez aussi » sur les fiches : 4 cases vides dans les captures
- **Pages :** toutes les fiches (bureau et mobile).
- **Observation :** la section `product-recommendations` (type `related`) affiche 4 cases grises sans produit. La cause est peut-être le chargement différé non déclenché par la capture, ou l'absence de recommandations pour une boutique sans trafic.
- **Correction :** vérifier sur un vrai téléphone. Si les cases restent vides, remplacer la section par une section `product-list` reliée à la collection `idees-cadeaux` (4 produits), comme celle du panier. Dans tous les cas, exclure l'affiche souvenir des suggestions sur les fiches festives (voir I6).
- **Effort :** S.

#### I6. Panier : le produit de deuil est proposé dans les suggestions
- **Page :** `/cart` (panier vide, et probablement panier rempli).
- **Observation :** « Vous aimerez aussi » (`templates/cart.json`, section `product_list_NNFgcy`, collection `all`) affiche l'affiche souvenir « Pour toujours dans nos cœurs » à côté des coffrets cadeaux. C'est maladroit, et ça peut blesser.
- **Correction :** dans `templates/cart.json`, régler `"collection": "idees-cadeaux"` sur `product_list_NNFgcy`. Vérifier que l'affiche souvenir n'est pas dans « Idées cadeaux » (elle n'y est pas d'après le journal).
- **Effort :** XS.

#### I7. Collection : le texte d'introduction repousse les produits sous la ligne de flottaison sur mobile
- **Page :** `/collections/personnalise`, et de la même façon les autres collections.
- **Observation :** deux paragraphes, soit environ 13 lignes sur mobile, avant le premier produit. Le texte ne cite que les 7 produits d'origine (ni plaid, ni coussin, ni tote, ni grande affiche), et il contient la phrase périmée sur l'e-mail (voir B4).
- **Correction :** garder une à deux phrases au-dessus de la grille, par exemple :
  > « Créé à partir de la photo et du prénom de votre chien ou de votre chat. Aperçu avant impression, livraison incluse, imprimé en Europe. »

  Le reste du texte (utile pour le référencement) peut aller dans une section de texte **sous** la grille (`templates/collection.json`), ou être raccourci.
- **Effort :** S.

#### I8. Fiche produit : description très longue, sans accordéons
- **Pages :** toutes les fiches. Sur mobile, la description du plaid fait environ 3 écrans.
- **Observation :** les titres « Délais », « Entretien », « Livraison et retours » et « Informations sur la sécurité du produit » sont affichés en grands titres à la suite. L'essentiel (ce que vous recevez, les modèles) est noyé.
- **Correction :** garder dans la description « Ce que vous recevez », « Les modèles » et « Comment ça se passe ». Déplacer le reste dans un bloc `accordion` du thème Horizon, sous le bouton d'achat, avec les rangées « Délais et livraison », « Entretien », « Retours et garanties » et « Informations produit (sécurité) ». À faire en dernier : le contenu des fiches vient d'être réécrit par une autre session, il faut s'aligner avec elle.
- **Effort :** M.

#### I9. FAQ : un mur de texte avec des titres énormes sur mobile
- **Page :** `/pages/faq`. Sur mobile, la page fait environ 14 écrans ; chaque question est un titre H2 de 3 à 4 lignes.
- **Observation :** l'accueil utilise déjà des accordéons pour ses questions ; la page FAQ, non. Les réponses à jour se perdent. De plus :
  - « Comment vous envoyer la photo » est périmé (voir B4) ;
  - la réponse sur les délais cite seulement le mug et le duo comme produits « sans photo » : le tote brodé manque ;
  - l'entretien ne parle ni du plaid, ni de la housse, ni du tote.
- **Correction :** créer un modèle `page.faq` avec une section d'accordéons (même bloc que « Vos questions » de l'accueil, dans `templates/index.json`), une rangée par question, et l'attribuer à la page FAQ. Solution minimale : passer les `<h2>` du corps en `<h3>`. Corriger les deux réponses ci-dessus.
- **Effort :** M (accordéons) ou XS (h3).

#### I10. Page Contact : listes centrées difficiles à lire et adresse e-mail absente
- **Page :** `/pages/contact` (mobile).
- **Observation :**
  - le texte et les listes à puces sont centrés : les puces flottent loin du texte, et la lecture devient difficile dès 2 lignes ;
  - le titre « Contact » est suivi d'un second grand titre « Une question ? Écrivez-nous » ;
  - le formulaire n'arrive qu'après environ 1,5 écran ;
  - l'adresse contact@atelierpetitetruffe.fr et le délai de réponse (« sous 24 h », promis dans la FAQ) ne figurent pas sur la page.
- **Correction :**
  - dans `templates/page.contact.json`, aligner le contenu à gauche ;
  - réduire le corps de la page à : 2 lignes d'introduction, « contact@atelierpetitetruffe.fr · réponse sous 24 h (jours ouvrés) », puis le formulaire ;
  - déplacer « Les questions les plus fréquentes » sous le formulaire, ou le remplacer par un lien vers la FAQ.

  Ne promettre « 24 h » que si le fondateur peut le tenir. Sinon, écrire « sous 48 h ouvrées ».
- **Effort :** S.

### CONFORT (après l'ouverture, ou s'il reste du temps)

| # | Page | Observation | Correction | Effort |
|---|---|---|---|---|
| C1 | Accueil, hero | Le premier écran ne donne aucun prix : on ne sait pas si c'est 15 € ou 150 €. | Ajouter au texte du hero (`templates/index.json`, section hero) : « Dès 32,90 €, livraison incluse. » (prix réel du mug « Maman de », aucun prix barré). Après B1. | XS |
| C2 | Pied de page, toutes les pages | « Commerce électronique propulsé par Shopify » fait amateur. | `sections/footer-group.json` > `footer_copyright_jweRK8` : `"show_powered_by": false` (ou Personnaliser > Pied de page > décocher). | XS |
| C3 | Collections | Le filtre « Disponibilité » ne sert à rien : tout est fabriqué à la demande, donc toujours disponible. | App Search & Discovery > Filtres : retirer « Disponibilité », garder « Prix » (et ajouter « Type de produit » si possible). | XS |
| C4 | Fiche duo de mugs | L'aperçu du prénom affiche toujours « Maman de », même pour la combinaison « Papa de + Papa de », car le code teste `product.handle contains "maman"`. | Dans `blocks/personnalisation.liquid`, n'afficher `pt-apercu__avant` que si le handle ne commence pas par `duo-` ; sinon afficher « Maman de / Papa de ». | S |
| C5 | Fiches | Le mot « Printful » apparaît dans les petits textes des fiches et dans le guide photo. Ce n'est pas faux, mais ça rappelle la revente d'un produit standard. | Remplacer, dans les textes destinés au client, par « notre atelier d'impression partenaire en Europe ». Garder « Printful » dans la politique de confidentialité (sous-traitant à nommer). | S |
| C6 | Fiches | Le sélecteur de quantité laisse commander 2 exemplaires avec le même prénom, alors qu'on veut souvent 2 prénoms différents. | Sous la quantité, ajouter « Deux animaux ? Ajoutez chaque objet séparément avec son prénom. » ou masquer la quantité dans `buy_buttons_eYQEYi`. | XS |
| C7 | Collections, recherche | Les nouveaux titres (optimisés pour le référencement) tiennent sur 3 ou 4 lignes dans les cartes mobiles. Le prix est repoussé et le titre est coupé au mauvais endroit (« Maman de » / « Papa de » sur deux lignes). | Garder les titres, mais régler la taille du texte des cartes un cran plus petit, ou limiter à 2 lignes (CSS `-webkit-line-clamp: 2` sur le titre de carte). | S |
| C8 | Fiches et cartes de l'affiche souvenir | La carte affiche « 39,90 € » alors que le format 30×40 coûte 49,90 €. | Vérifier que le prix « à partir de » s'affiche sur la carte (variantes à prix différents). Sinon, mentionner « 21×30 ou 30×40 » dans le titre. | XS |
| C9 | Fiches | La galerie est en grille de 2 colonnes avec `hide_variants: true`. Sur ordinateur, la colonne de gauche reste vide sous les 2 images pendant la longue description (pure question de mise en page, sans lien avec le contenu des images). | Passer `media_presentation` en `carousel`, ou `large_first_image: true`, dans `templates/product.json`. À décider avec la refonte des images. | XS |
| C10 | Accueil | Les 4 boutons d'occasions sous « Pour qui ? » incluent « Pour toujours dans nos cœurs » au même niveau que « Pour les amoureux ». | Le sortir de la rangée festive : garder le lien dans le pied de page (déjà présent) et éventuellement une petite ligne de texte à part. | XS |
| C11 | Mobile, fiches | Le bouton « Ajouter au panier » disparaît en faisant défiler la longue description. | La section `product-information` a un réglage `enable_sticky_add_to_cart` : l'activer dans Personnaliser > Fiche produit (dans `templates/product.json` et les modèles `product.*`), puis vérifier sur mobile que la barre ne masque pas le champ prénom (il est obligatoire : la barre doit renvoyer au champ s'il est vide). | XS |

### Contraste (palette et logo non remis en cause)

- Sur l'accueil republié, le bandeau rose `#E8A0B4` porte un texte bleu nuit `#1B2A4A`. Contraste calculé : environ **6,9:1**, conforme (AA).
- **À ne jamais faire :** du texte blanc sur le rose `#E8A0B4`. Contraste d'environ **2,3:1**, non conforme. Cela concerne les futurs boutons, badges et bandeaux.
- Les petits textes d'aide grisés du bloc de personnalisation (opacité « subdued », taille 0,9 em) sont à vérifier avec un outil de contraste sur fond blanc : il faut au moins 4,5:1.
- Vérifié après la republication : plus aucune couleur de l'ancienne palette (`#C8623E`, `#A84E2E`, `#7C9A82`, `#5E7A64`, `#F7F1E8`, `#2B2622`) n'est codée en dur dans `blocks/`, `snippets/`, `sections/`, `templates/` et `layout/`.

### Éléments en anglais

Aucun texte anglais repéré sur les pages capturées : menus, panier, recherche, formulaire, pied de page et page « Conditions d'utilisation » sont en français. Seules les adresses des politiques restent en anglais (`/policies/refund-policy`, etc.), ce qui est imposé par Shopify et sans effet. Le paiement n'a pas été vérifié : à regarder pendant la commande test.

---

## 2. Top 10 à faire avant l'ouverture

| Ordre | Action | Qui | Effort |
|---|---|---|---|
| 1 | **B1** Supprimer les 2 tarifs « Standard » (7,99 € et gratuit dès 65 €) : garder seulement « Livraison standard (incluse) » à 0 € | Fondateur | XS |
| 2 | **B2** Coller les politiques complètes : zéro « [ », zéro « Brouillon », zéro « Note pour le fondateur » | Fondateur + Claude | M |
| 3 | **B3** Commande test avec photo ajoutée sur la fiche : vérifier la ligne « Photo » dans le tiroir panier et la commande ; sinon masquer le bouton | Fondateur | S |
| 4 | **B4** Même phrase partout sur l'envoi de la photo (FAQ, guide photo, 6 collections) | Claude | S |
| 5 | **I1** Un seul délai de livraison, vérifié dans Printful, partout (fiches, FAQ, accueil, collections, expédition) ; corriger « début janvier » | Claude | M |
| 6 | **I6** Panier : suggestions reliées à `idees-cadeaux` au lieu de `all` (plus d'affiche de deuil à côté des cadeaux) | Claude | XS |
| 7 | **I2 + I3** Fiche : alléger les petites lignes sous le prénom, ajouter « Ex. : Biscuit », ajouter « Livraison incluse » sous le prix (après le point 1) | Claude | S |
| 8 | **I4 + I5** Retirer l'encart coffret des fiches hors sujet ; vérifier ou remplacer le bloc « Vous aimerez aussi » vide | Claude | S |
| 9 | **I7 + I10** Raccourcir l'intro des collections (produits visibles dès le premier écran mobile) ; page Contact alignée à gauche, avec e-mail et délai de réponse | Claude | S |
| 10 | **C2 + C3** Retirer « propulsé par Shopify » et le filtre « Disponibilité » | Claude | XS |

**Juste après, si le temps le permet :** I9 (FAQ en accordéons), I8 (accordéons sur les fiches, à coordonner avec la session qui réécrit les fiches) et C1 (« Dès 32,90 € » dans le hero).

---

*Audit en lecture seule. Aucune modification n'a été faite sur la boutique ni sur le thème.*
