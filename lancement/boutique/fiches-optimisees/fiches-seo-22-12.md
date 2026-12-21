# Fiches produits optimisées (SEO et conversion) : 12 produits actifs

> **Proposition du 22/12/2026, rien n'a été modifié dans Shopify.** Données lues en direct (API Admin, lecture seule) le 22/12. Les valeurs « après » sont prêtes à appliquer avec `productUpdate` depuis `fiches-seo-22-12.json` (même dossier). À relire par le fondateur avant application.

## Règles suivies

- **Titre produit ≤ 70 caractères**, mot-clé principal d'abord (« affiche personnalisée », « mug photo », « plaid personnalisé »…), puis « chien ou chat », puis le format.
- **Titre SEO ≤ 60 caractères** (au-delà, Google coupe). « | Petite Truffe » ajouté seulement quand il tient ; Google affiche de toute façon le nom du site.
- **Méta-description ≤ 155 caractères**, sans prix (un prix dans la méta se périme et un « au lieu de » ressemble à une promo).
- **Description** : accroche de 1-2 phrases, puis un bloc « l'essentiel » à puces (ce que vous recevez, personnalisation, format et matière, aperçu, livraison incluse, livré en janvier), puis les détails existants. Aucune caractéristique ajoutée : dimensions, matières, origines et entretien sont **repris mot pour mot** des fiches en ligne. Les sections juridiques (rétractation, garanties, sécurité produit) sont **conservées telles quelles**.
- **Aperçu avant impression** promis **uniquement** pour les produits avec photo (9 sur 12). Pour les 3 produits « texte seul » (mug « Maman de », duo de mugs, tote bag), la fiche parle de l'**aperçu en direct du prénom** affiché sur la page, qui existe vraiment dans le thème ; aucun aperçu par e-mail n'est promis.
- **Photo** : chaque fiche « avec photo » mentionne le bouton « Choisir sa photo » (présent dans le thème publié) **ou** l'envoi après la commande.
- **Maquettes** : chaque fiche se termine par « Les visuels de cette page sont des maquettes… ».
- **Interdits vérifiés par script** sur les 12 fiches : aucun nom de marque tierce (le nom du fournisseur a été retiré du texte du mug portrait et des tags), aucune allégation santé/sécurité animale, pas de « stock », « premium », « fait main », « fabriqué en Europe », pas de mention lave-vaisselle/micro-ondes, aucune promesse avant Noël (seule mention : « pas avant Noël »), aucun crochet, HTML équilibré.
- **Mots-clés** : intentions de recherche françaises courantes (« cadeau chien personnalisé », « portrait chien personnalisé », « affiche chat personnalisée », « mug maman de chien », « mug photo chien », « plaid personnalisé chien », « coussin photo chat », « tote bag maman de chat », « souvenir chien disparu »). **Aucun volume de recherche n'est avancé** : à mesurer ensuite dans Google Search Console.

## Tags : attention avant d'appliquer

`productUpdate` avec `tags` **remplace toute la liste**. Le JSON contient donc la liste complète : les tags actuels (dont les **tags techniques**, indispensables) + les nouveaux tags de recherche.

| Tag technique conservé | Rôle vérifié dans la boutique |
|---|---|
| `personnalisable` | affiche le champ prénom (thème) + collection Personnalisé |
| `photo-par-email` | bouton « Choisir sa photo » (thème) + bloc photo des e-mails |
| `souvenir` | champ « Ses années » (thème) + e-mail souvenir |
| `chien` | collection Pour mon chien |
| `chat` | collection Pour mon chat |
| `cadeau` | collection Idées cadeaux |
| `accueil`, `maman-de`, `maman`, `mug`, `affiche`, `coffret`, `duo`, `toile`, `coussin`, `plaid`, `tote`, `portrait` | Tags descriptifs existants, gardés (aucun risque, utiles à la recherche de la boutique) |

**Retiré :** `fournisseur-printful` (4 produits) : nom d'une marque tierce, utilisé nulle part (ni thème, ni collections, ni e-mails, vérifié le 22/12). Si une procédure interne s'en sert, le remettre.

Nouveaux tags au format maison (minuscules, sans accent, mots reliés par des tirets, comme `photo-par-email`). Ils servent à la **recherche de la boutique** et aux filtres ; ils n'ont **pas d'effet direct sur Google**.

## Vue d'ensemble : titres avant / après

| # | Produit (handle) | Titre avant | Titre après (car.) | Titre SEO après (car.) |
|---|---|---|---|---|
| 1 | `affiche-portrait-animal` | Affiche portrait de votre animal 21 x 30 cm | Affiche personnalisée portrait de chien ou chat – 21×30 cm (58) | Affiche portrait chien ou chat personnalisée \| Petite Truffe (60) |
| 2 | `mug-maman-de` | Mug « Maman de » au prénom de votre animal, 11 oz | Mug « Maman de » personnalisé au prénom de votre chien ou chat (62) | Mug Maman de chien ou chat personnalisé \| Petite Truffe (55) |
| 3 | `coffret-affiche-mug` | Coffret cadeau affiche portrait + mug « Maman de » | Coffret cadeau personnalisé chien ou chat : affiche portrait + mug (66) | Coffret cadeau chien ou chat personnalisé \| Petite Truffe (57) |
| 4 | `toile-portrait-animal` | Toile portrait de votre animal | Toile personnalisée portrait de chien ou chat – 20×25 cm (56) | Toile portrait chien ou chat personnalisée \| Petite Truffe (58) |
| 5 | `mug-portrait-animal` | Mug portrait de votre animal, 11 oz | Mug photo personnalisé de votre chien ou chat – noir ou blanc (61) | Mug photo chien ou chat personnalisé \| Petite Truffe (52) |
| 6 | `duo-mugs-maman-papa` | Duo de mugs « Maman de » et « Papa de » au prénom de votre animal | Duo de mugs personnalisés « Maman de » et « Papa de » chien ou chat (67) | Duo de mugs Maman de et Papa de chien ou chat (45) |
| 7 | `coffret-toile-mug` | Coffret cadeau toile portrait + mug « Maman de » | Coffret cadeau personnalisé chien ou chat : toile portrait + mug (64) | Coffret toile + mug chien ou chat personnalisé (46) |
| 8 | `affiche-portrait-animal-30x40` | Grande affiche portrait de votre animal 30 x 40 cm | Grande affiche personnalisée portrait de chien ou chat – 30×40 cm (65) | Grande affiche chien ou chat personnalisée 30x40 (48) |
| 9 | `housse-coussin-portrait-animal` | Housse de coussin portrait de votre animal 45 x 45 cm | Housse de coussin personnalisée photo de chien ou chat – 45×45 cm (65) | Housse de coussin photo chien ou chat personnalisée (51) |
| 10 | `tote-bag-brode-maman-de` | Tote bag brodé « Maman de » au prénom de votre animal | Tote bag brodé « Maman de » personnalisé au prénom de chien ou chat (67) | Tote bag brodé Maman de chien ou chat personnalisé (50) |
| 11 | `plaid-portrait-animal` | Plaid portrait de votre animal 76 x 102 cm | Plaid personnalisé avec la photo de votre chien ou chat – 76×102 cm (67) | Plaid personnalisé photo chien ou chat \| Petite Truffe (54) |
| 12 | `affiche-souvenir-animal` | Affiche souvenir « Pour toujours dans nos cœurs » | Affiche souvenir chien ou chat « Pour toujours dans nos cœurs » (63) | Affiche souvenir chien ou chat disparu personnalisée (52) |

## Détail par produit

### 1. Affiche personnalisée portrait de chien ou chat – 21×30 cm

`affiche-portrait-animal` · `gid://shopify/Product/15663690842451`

| Champ | Avant | Après |
|---|---|---|
| Titre | Affiche portrait de votre animal 21 x 30 cm (43 car.) | **Affiche personnalisée portrait de chien ou chat – 21×30 cm** (58 car.) |
| Titre SEO | Affiche portrait personnalisée de votre chien ou chat \| Petite Truffe (69 car.) | **Affiche portrait chien ou chat personnalisée \| Petite Truffe** (60 car.) |
| Méta-description | Votre chien ou votre chat en affiche 21 x 30 cm, avec sa photo et son prénom. Imprimée à la demande en Europe, livraison incluse en France métropolitaine. (154 car.) | **Le portrait de votre chien ou chat en affiche 21 x 30 cm, avec sa photo et son prénom. 3 modèles, aperçu avant impression, livraison incluse en France.** (151 car.) |
| Tags | accueil, affiche, cadeau, chat, chien, personnalisable, photo-par-email, portrait | accueil, affiche, cadeau, chat, chien, personnalisable, photo-par-email, portrait, portrait-chien, portrait-chat, cadeau-chien, cadeau-chat, affiche-photo, deco-murale, 21x30 |
| Tags de recherche ajoutés | | portrait-chien, portrait-chat, cadeau-chien, cadeau-chat, affiche-photo, deco-murale, 21x30 |
| Description | Texte long, sections empilées, l'essentiel noyé au milieu | Accroche + bloc « l'essentiel » à puces en tête, détails et mentions légales inchangés (HTML complet dans le JSON) |

**Pourquoi :** Titre : « affiche personnalisée » et « portrait de chien ou chat » en tête (requêtes du type « affiche chien personnalisée », « portrait chien personnalisé »), format en fin. Accroche plus concrète, bloc « l'essentiel » lisible en 5 secondes sur mobile, mention de l'ajout de la photo sur la fiche (bouton réel du thème), lien interne vers le 30×40.

### 2. Mug « Maman de » personnalisé au prénom de votre chien ou chat

`mug-maman-de` · `gid://shopify/Product/15663691727187`

| Champ | Avant | Après |
|---|---|---|
| Titre | Mug « Maman de » au prénom de votre animal, 11 oz (49 car.) | **Mug « Maman de » personnalisé au prénom de votre chien ou chat** (62 car.) |
| Titre SEO | Mug « Maman de » au prénom de votre chien ou chat \| Petite Truffe (65 car.) | **Mug Maman de chien ou chat personnalisé \| Petite Truffe** (55 car.) |
| Méta-description | Mug en céramique 11 oz « Maman de » suivi du prénom de votre chien ou de votre chat, 3 modèles au choix. Livraison incluse en France métropolitaine. (148 car.) | **Mug « Maman de » suivi du prénom de votre chien ou de votre chat, céramique 33 cl, 3 modèles. Sans photo à envoyer. Livraison incluse en France.** (144 car.) |
| Tags | accueil, cadeau, chat, chien, maman-de, mug, personnalisable | accueil, cadeau, chat, chien, maman-de, mug, personnalisable, mug-personnalise, mug-chien, mug-chat, maman-de-chien, maman-de-chat, cadeau-chien, cadeau-chat |
| Tags de recherche ajoutés | | mug-personnalise, mug-chien, mug-chat, maman-de-chien, maman-de-chat, cadeau-chien, cadeau-chat |
| Description | Texte long, sections empilées, l'essentiel noyé au milieu | Accroche + bloc « l'essentiel » à puces en tête, détails et mentions légales inchangés (HTML complet dans le JSON) |

**Pourquoi :** Titre et SEO calés sur « mug maman de chien / chat » et « mug personnalisé prénom ». « 33 cl » ajouté en méta (unité parlante en France ; 11 oz reste dans la fiche). Pas d'aperçu e-mail promis (produit texte seul : seul l'aperçu en direct du prénom existe). Lien vers le duo.

### 3. Coffret cadeau personnalisé chien ou chat : affiche portrait + mug

`coffret-affiche-mug` · `gid://shopify/Product/15663692415315`

| Champ | Avant | Après |
|---|---|---|
| Titre | Coffret cadeau affiche portrait + mug « Maman de » (50 car.) | **Coffret cadeau personnalisé chien ou chat : affiche portrait + mug** (66 car.) |
| Titre SEO | Coffret affiche + mug personnalisés chien ou chat \| Petite Truffe (65 car.) | **Coffret cadeau chien ou chat personnalisé \| Petite Truffe** (57 car.) |
| Méta-description | L'affiche portrait 21 x 30 cm et le mug « Maman de » au prénom de son animal, modèles assortis. 70,90 € au lieu de 72,80 € séparément. Livraison incluse. (153 car.) | **Idée cadeau pour une maman de chien ou de chat : son affiche portrait 21 x 30 cm et le mug « Maman de » à son prénom, modèles assortis. Livraison incluse.** (154 car.) |
| Tags | accueil, cadeau, chat, chien, coffret, personnalisable, photo-par-email | accueil, cadeau, chat, chien, coffret, personnalisable, photo-par-email, coffret-cadeau, cadeau-chien, cadeau-chat, portrait-chien, portrait-chat, maman-de-chien, maman-de-chat |
| Tags de recherche ajoutés | | coffret-cadeau, cadeau-chien, cadeau-chat, portrait-chien, portrait-chat, maman-de-chien, maman-de-chat |
| Description | Texte long, sections empilées, l'essentiel noyé au milieu | Accroche + bloc « l'essentiel » à puces en tête, détails et mentions légales inchangés (HTML complet dans le JSON) |

**Pourquoi :** « Coffret cadeau » + « chien ou chat » en tête : c'est l'intention « cadeau pour un proche » (persona offreuse). Prix retirés de la méta (évite l'effet « au lieu de » façon promo et un texte périmé si un prix bouge) ; la comparaison exacte reste dans la fiche. Honnêteté conservée : deux colis possibles, pas de boîte cadeau.

### 4. Toile personnalisée portrait de chien ou chat – 20×25 cm

`toile-portrait-animal` · `gid://shopify/Product/15664476094803`

| Champ | Avant | Après |
|---|---|---|
| Titre | Toile portrait de votre animal (30 car.) | **Toile personnalisée portrait de chien ou chat – 20×25 cm** (56 car.) |
| Titre SEO | Toile portrait personnalisée de votre chien ou chat \| Petite Truffe (67 car.) | **Toile portrait chien ou chat personnalisée \| Petite Truffe** (58 car.) |
| Méta-description | Le portrait de votre chien ou chat avec son prénom, imprimé sur toile tendue sur châssis. 3 modèles, fabriquée à la demande, livraison incluse. (143 car.) | **Le portrait de votre chien ou chat avec son prénom, sur toile tendue sur châssis en bois, environ 20 x 25 cm. Aperçu avant impression, livraison incluse.** (153 car.) |
| Tags | cadeau, chat, chien, fournisseur-printful, personnalisable, photo-par-email, portrait, toile | cadeau, chat, chien, personnalisable, photo-par-email, portrait, toile, toile-personnalisee, portrait-chien, portrait-chat, cadeau-chien, cadeau-chat, deco-murale, 20x25 |
| Tags de recherche ajoutés | | toile-personnalisee, portrait-chien, portrait-chat, cadeau-chien, cadeau-chat, deco-murale, 20x25 |
| Description | Texte long, sections empilées, l'essentiel noyé au milieu | Accroche + bloc « l'essentiel » à puces en tête, détails et mentions légales inchangés (HTML complet dans le JSON) |

**Pourquoi :** Ancien titre sans « chien », « chat » ni dimension : invisible pour « toile chien personnalisée ». Le format (donnée déjà sur la fiche) passe dans le titre et la méta. Tag interne « fournisseur-printful » retiré (nom de marque tiers, inutilisé par le thème, les collections et les e-mails).

### 5. Mug photo personnalisé de votre chien ou chat – noir ou blanc

`mug-portrait-animal` · `gid://shopify/Product/15664478650707`

| Champ | Avant | Après |
|---|---|---|
| Titre | Mug portrait de votre animal, 11 oz (35 car.) | **Mug photo personnalisé de votre chien ou chat – noir ou blanc** (61 car.) |
| Titre SEO | Mug photo personnalisé de votre chien ou chat \| Petite Truffe (61 car.) | **Mug photo chien ou chat personnalisé \| Petite Truffe** (52 car.) |
| Méta-description | Mug céramique 11 oz noir brillant ou à intérieur coloré, avec la photo et le prénom de votre chien ou chat. Livraison incluse en France. (136 car.) | **Mug avec la photo et le prénom de votre chien ou chat, céramique 33 cl, noir ou blanc à intérieur rose. Aperçu avant impression, livraison incluse.** (147 car.) |
| Tags | cadeau, chat, chien, fournisseur-printful, mug, personnalisable, photo-par-email, portrait | cadeau, chat, chien, mug, personnalisable, photo-par-email, portrait, mug-photo, mug-personnalise, mug-chien, mug-chat, cadeau-chien, cadeau-chat |
| Tags de recherche ajoutés | | mug-photo, mug-personnalise, mug-chien, mug-chat, cadeau-chien, cadeau-chat |
| Description | Texte long, sections empilées, l'essentiel noyé au milieu | Accroche + bloc « l'essentiel » à puces en tête, détails et mentions légales inchangés (HTML complet dans le JSON) |

**Pourquoi :** « Mug photo personnalisé » (requête très tapée) en tête ; méta corrigée : « intérieur coloré » devient « blanc à intérieur rose », la vraie variante. La mise en garde honnête sur le mug noir est conservée.

### 6. Duo de mugs personnalisés « Maman de » et « Papa de » chien ou chat

`duo-mugs-maman-papa` · `gid://shopify/Product/15664481141075`

| Champ | Avant | Après |
|---|---|---|
| Titre | Duo de mugs « Maman de » et « Papa de » au prénom de votre animal (65 car.) | **Duo de mugs personnalisés « Maman de » et « Papa de » chien ou chat** (67 car.) |
| Titre SEO | Duo de mugs Maman de et Papa de au prénom de votre animal \| Petite Truffe (73 car.) | **Duo de mugs Maman de et Papa de chien ou chat** (45 car.) |
| Méta-description | Deux mugs céramique 11 oz « Maman de » et « Papa de » suivis du prénom de votre chien ou chat. 54,90 € les deux, livraison incluse. (131 car.) | **Deux mugs « Maman de » et « Papa de » au prénom de votre chien ou chat, même modèle, céramique 33 cl. Idée cadeau de couple, livraison incluse en France.** (153 car.) |
| Tags | cadeau, chat, chien, coffret, duo, fournisseur-printful, maman-de, mug, personnalisable | cadeau, chat, chien, coffret, duo, maman-de, mug, personnalisable, mug-personnalise, maman-de-chien, papa-de-chien, maman-de-chat, papa-de-chat, cadeau-couple, cadeau-chien, cadeau-chat |
| Tags de recherche ajoutés | | mug-personnalise, maman-de-chien, papa-de-chien, maman-de-chat, papa-de-chat, cadeau-couple, cadeau-chien, cadeau-chat |
| Description | Texte long, sections empilées, l'essentiel noyé au milieu | Accroche + bloc « l'essentiel » à puces en tête, détails et mentions légales inchangés (HTML complet dans le JSON) |

**Pourquoi :** Ancien titre SEO trop long (73 car., coupé par Google). « Papa de chien / chat » ajouté en tags (on ne pense souvent qu'à « maman de »). Angle « cadeau de couple » en méta. Pas d'aperçu e-mail promis (produit texte seul).

### 7. Coffret cadeau personnalisé chien ou chat : toile portrait + mug

`coffret-toile-mug` · `gid://shopify/Product/15664483762515`

| Champ | Avant | Après |
|---|---|---|
| Titre | Coffret cadeau toile portrait + mug « Maman de » (48 car.) | **Coffret cadeau personnalisé chien ou chat : toile portrait + mug** (64 car.) |
| Titre SEO | Coffret toile portrait + mug « Maman de » personnalisé \| Petite Truffe (70 car.) | **Coffret toile + mug chien ou chat personnalisé** (46 car.) |
| Méta-description | La toile portrait et le mug « Maman de » au prénom de son animal, modèles assortis. 87,90 € au lieu de 92,80 € séparément. Livraison incluse. (141 car.) | **Le grand cadeau pour une maman de chien ou de chat : sa toile portrait et le mug « Maman de » à son prénom, modèles assortis. Livraison incluse.** (144 car.) |
| Tags | cadeau, chat, chien, coffret, fournisseur-printful, mug, personnalisable, photo-par-email, toile | cadeau, chat, chien, coffret, mug, personnalisable, photo-par-email, toile, coffret-cadeau, toile-personnalisee, portrait-chien, portrait-chat, maman-de-chien, cadeau-chien, cadeau-chat |
| Tags de recherche ajoutés | | coffret-cadeau, toile-personnalisee, portrait-chien, portrait-chat, maman-de-chien, cadeau-chien, cadeau-chat |
| Description | Texte long, sections empilées, l'essentiel noyé au milieu | Accroche + bloc « l'essentiel » à puces en tête, détails et mentions légales inchangés (HTML complet dans le JSON) |

**Pourquoi :** Même logique que le coffret affiche : intention cadeau en tête, prix retirés de la méta (comparaison exacte gardée dans la fiche). Titre SEO raccourci (l'ancien, 68 car., était tronqué).

### 8. Grande affiche personnalisée portrait de chien ou chat – 30×40 cm

`affiche-portrait-animal-30x40` · `gid://shopify/Product/15664933470547`

| Champ | Avant | Après |
|---|---|---|
| Titre | Grande affiche portrait de votre animal 30 x 40 cm (50 car.) | **Grande affiche personnalisée portrait de chien ou chat – 30×40 cm** (65 car.) |
| Titre SEO | Grande affiche portrait personnalisée 30 x 40 cm, chien ou chat \| Petite Truffe (79 car.) | **Grande affiche chien ou chat personnalisée 30x40** (48 car.) |
| Méta-description | Le portrait de votre chien ou de votre chat en grand format 30 x 40 cm, avec sa photo et son prénom. Imprimée à la demande en Europe, livraison incluse en France. (162 car.) | **Le portrait de votre chien ou chat en grand format 30 x 40 cm, avec sa photo et son prénom, papier mat épais. Aperçu avant impression, livraison incluse.** (153 car.) |
| Tags | affiche, cadeau, chat, chien, personnalisable, photo-par-email, portrait | affiche, cadeau, chat, chien, personnalisable, photo-par-email, portrait, portrait-chien, portrait-chat, affiche-photo, grand-format, deco-murale, cadeau-chien, cadeau-chat, 30x40 |
| Tags de recherche ajoutés | | portrait-chien, portrait-chat, affiche-photo, grand-format, deco-murale, cadeau-chien, cadeau-chat, 30x40 |
| Description | Texte long, sections empilées, l'essentiel noyé au milieu | Accroche + bloc « l'essentiel » à puces en tête, détails et mentions légales inchangés (HTML complet dans le JSON) |

**Pourquoi :** Ancien titre SEO de 78 car. (tronqué). « 30x40 » écrit sans espace dans le titre SEO et en tag, comme on le tape dans Google et dans la recherche de la boutique ; la fiche garde « 30 x 40 cm ».

### 9. Housse de coussin personnalisée photo de chien ou chat – 45×45 cm

`housse-coussin-portrait-animal` · `gid://shopify/Product/15664933503315`

| Champ | Avant | Après |
|---|---|---|
| Titre | Housse de coussin portrait de votre animal 45 x 45 cm (53 car.) | **Housse de coussin personnalisée photo de chien ou chat – 45×45 cm** (65 car.) |
| Titre SEO | Housse de coussin personnalisée avec la photo de votre chien ou chat \| Petite Truffe (84 car.) | **Housse de coussin photo chien ou chat personnalisée** (51 car.) |
| Méta-description | Housse de coussin 45 x 45 cm avec la photo et le prénom de votre animal. Housse seule, imprimée à la demande en Europe, livraison incluse en France. (148 car.) | **Housse de coussin 45 x 45 cm avec la photo et le prénom de votre chien ou chat. Housse seule, coussin intérieur non fourni. Livraison incluse en France.** (152 car.) |
| Tags | cadeau, chat, chien, coussin, personnalisable, photo-par-email, portrait | cadeau, chat, chien, coussin, personnalisable, photo-par-email, portrait, coussin-photo, coussin-personnalise, housse-coussin, cadeau-chien, cadeau-chat, deco-maison, 45x45 |
| Tags de recherche ajoutés | | coussin-photo, coussin-personnalise, housse-coussin, cadeau-chien, cadeau-chat, deco-maison, 45x45 |
| Description | Texte long, sections empilées, l'essentiel noyé au milieu | Accroche + bloc « l'essentiel » à puces en tête, détails et mentions légales inchangés (HTML complet dans le JSON) |

**Pourquoi :** « Housse » gardé en premier mot (le client doit savoir avant de cliquer que le garnissage n'est pas fourni : moins de déçus et de litiges). « Coussin photo » et « coussin personnalisé » en tags pour la recherche. Ancien titre SEO de 83 car.

### 10. Tote bag brodé « Maman de » personnalisé au prénom de chien ou chat

`tote-bag-brode-maman-de` · `gid://shopify/Product/15664933536083`

| Champ | Avant | Après |
|---|---|---|
| Titre | Tote bag brodé « Maman de » au prénom de votre animal (53 car.) | **Tote bag brodé « Maman de » personnalisé au prénom de chien ou chat** (67 car.) |
| Titre SEO | Tote bag brodé « Maman de » personnalisé, chien ou chat \| Petite Truffe (71 car.) | **Tote bag brodé Maman de chien ou chat personnalisé** (50 car.) |
| Méta-description | Tote bag en coton naturel brodé « Maman de » et le prénom de votre chien ou de votre chat. Brodé à la demande en Europe, livraison incluse en France. (149 car.) | **Tote bag en coton naturel brodé « Maman de » et le prénom de votre chien ou de votre chat. Sans photo à envoyer. Brodé en Europe, livraison incluse.** (148 car.) |
| Tags | cadeau, chat, chien, maman, personnalisable, tote | cadeau, chat, chien, maman, personnalisable, tote, tote-bag-personnalise, sac-personnalise, broderie, maman-de-chien, maman-de-chat, cadeau-chien, cadeau-chat |
| Tags de recherche ajoutés | | tote-bag-personnalise, sac-personnalise, broderie, maman-de-chien, maman-de-chat, cadeau-chien, cadeau-chat |
| Description | Texte long, sections empilées, l'essentiel noyé au milieu | Accroche + bloc « l'essentiel » à puces en tête, détails et mentions légales inchangés (HTML complet dans le JSON) |

**Pourquoi :** Déjà bien construit ; titre resserré sur « tote bag brodé » + « maman de » + « chien ou chat ». Le texte précise que l'aperçu affiché est celui du prénom (la broderie part sans aperçu e-mail, comme aujourd'hui).

### 11. Plaid personnalisé avec la photo de votre chien ou chat – 76×102 cm

`plaid-portrait-animal` · `gid://shopify/Product/15664933568851`

| Champ | Avant | Après |
|---|---|---|
| Titre | Plaid portrait de votre animal 76 x 102 cm (42 car.) | **Plaid personnalisé avec la photo de votre chien ou chat – 76×102 cm** (67 car.) |
| Titre SEO | Plaid personnalisé avec la photo de votre chien ou chat \| Petite Truffe (71 car.) | **Plaid personnalisé photo chien ou chat \| Petite Truffe** (54 car.) |
| Méta-description | Plaid 76 x 102 cm toucher doux avec la photo et le prénom de votre animal. Imprimé à la demande en Europe, livraison incluse en France métropolitaine. (150 car.) | **Plaid toucher doux 76 x 102 cm avec la photo et le prénom de votre chien ou chat. Aperçu avant impression, livraison incluse en France métropolitaine.** (150 car.) |
| Tags | cadeau, chat, chien, personnalisable, photo-par-email, plaid, portrait | cadeau, chat, chien, personnalisable, photo-par-email, plaid, portrait, plaid-personnalise, plaid-photo, couverture-photo, cadeau-chien, cadeau-chat, deco-maison |
| Tags de recherche ajoutés | | plaid-personnalise, plaid-photo, couverture-photo, cadeau-chien, cadeau-chat, deco-maison |
| Description | Texte long, sections empilées, l'essentiel noyé au milieu | Accroche + bloc « l'essentiel » à puces en tête, détails et mentions légales inchangés (HTML complet dans le JSON) |

**Pourquoi :** « Plaid personnalisé » (requête citée dans la mission) en premier mot, puis « photo » et « chien ou chat ». « Couverture photo » ajouté en tag (synonyme courant). « Petit plaid » gardé en avant pour éviter la déception sur la taille.

### 12. Affiche souvenir chien ou chat « Pour toujours dans nos cœurs »

`affiche-souvenir-animal` · `gid://shopify/Product/15664933601619`

| Champ | Avant | Après |
|---|---|---|
| Titre | Affiche souvenir « Pour toujours dans nos cœurs » (49 car.) | **Affiche souvenir chien ou chat « Pour toujours dans nos cœurs »** (63 car.) |
| Titre SEO | Affiche souvenir personnalisée pour un chien ou un chat disparu \| Petite Truffe (79 car.) | **Affiche souvenir chien ou chat disparu personnalisée** (52 car.) |
| Méta-description | Une affiche douce pour garder près de vous le souvenir de votre chien ou de votre chat : sa photo, son prénom et, si vous le souhaitez, ses années. (147 car.) | **Une affiche douce pour garder près de vous le souvenir de votre chien ou de votre chat : sa photo, son prénom et, si vous le souhaitez, ses années.** (147 car.) |
| Tags | affiche, chat, chien, personnalisable, photo-par-email, souvenir | affiche, chat, chien, personnalisable, photo-par-email, souvenir, souvenir-chien, souvenir-chat, hommage-animal, animal-disparu, affiche-photo, portrait-chien, portrait-chat |
| Tags de recherche ajoutés | | souvenir-chien, souvenir-chat, hommage-animal, animal-disparu, affiche-photo, portrait-chien, portrait-chat |
| Description | Texte long, sections empilées, l'essentiel noyé au milieu | Accroche + bloc « l'essentiel » à puces en tête, détails et mentions légales inchangés (HTML complet dans le JSON) |

**Pourquoi :** Ton volontairement inchangé (deuil) : pas d'argument « cadeau », pas de « pas avant Noël » appuyé, aucune pression. Titre : « affiche souvenir » + « chien ou chat » en tête, la phrase du modèle gardée. Tags « hommage » et « animal disparu » pour la recherche interne. Tag « souvenir » conservé (il affiche le champ « Ses années »).

## Points à vérifier avant d'appliquer

1. **Tags** : appliquer la liste complète du JSON (ou utiliser `tagsAdd` pour les seuls nouveaux tags). Ne jamais envoyer seulement les tags de recherche : le champ prénom et le bouton photo disparaîtraient.
2. **Aperçu : cohérence avec les CGV.** Les fiches actuelles disent « nous n'imprimons qu'après votre accord », ce qui contredit la règle décidée (article 4.4 des CGV : sans réponse 3 jours ouvrés après le rappel, l'aperçu vaut validation). Les nouvelles fiches suivent l'article 4.4 (sauf l'affiche souvenir : jamais sans accord écrit). **Ce texte n'est juste que si les CGV avec l'article 4.4 sont recollées en ligne** (journal 5.11) ; sinon, garder l'ancienne phrase.
3. **Handles (URL) inchangés** : volontaire, ils sont déjà propres et liés dans les menus, collections et e-mails.
4. **Prix écrits dans les fiches** (coffrets, duo, lien vers l'affiche 21×30) : à mettre à jour si un prix change (toile et coffret toile + mug sont encore « à valider » par le fondateur).
5. **Section « sécurité du produit »** reprise telle quelle : elle reste **insuffisante** au regard du GPSR (voir journal, 5.5) ; à compléter quand le fondateur aura relevé les données dans Printful.
6. **« Pas avant Noël »** ajouté dans le bloc « l'essentiel » (sauf l'affiche souvenir) : cohérent avec le bandeau et le journal ; le retirer après le 25/12.
7. **« 30x40 », « 21x30 »… en tags** : vérifier dans l'éditeur de thème que les tags ne s'affichent pas comme filtres visibles sur les collections ; sinon, les garder quand même (lisibles) ou les retirer.
8. **Champ « Ses années »** et e-mail souvenir : dépendent du tag `souvenir`, conservé.
9. Après application : tester une fiche avec photo et une fiche texte seul sur mobile (champ prénom, bouton photo, aperçu du prénom), puis demander l'indexation dans Google Search Console une fois le mot de passe retiré.
