# Changement d'identité du 22/12/2026 : palette A et nouvelle truffe

**Pourquoi :** l'ancienne identité (fond crème `#F7F1E8`, terracotta `#C8623E` / `#A84E2E`, vert sauge) était trop proche de celle de Claude. Le fondateur a choisi la **palette A** : blanc `#FFFFFF`, bleu nuit `#1B2A4A`, rose poudré `#E8A0B4`, rose très pâle `#FCEFF3`, gris texte `#5B6475`. Règle : jamais de texte rose sur blanc ; texte bleu nuit sur blanc ou rose pâle, ou blanc sur bleu nuit.

**Rien n'a été envoyé dans Shopify et rien n'a été commité.** Tous les fichiers ci-dessous ont été régénérés **sous le même nom** (sauf le logo sur fond blanc, nouveau nom). Il faut les ré-uploader à la main.

**Deux passes le 22/12 :**
1. **Présentation** (1re passe) : fond de la vignette, cartes, titres, pastilles, bandeau « Maquette », pictos, cotes, flèches, logo, pubs.
2. **Designs imprimés** (2e passe, aucune commande n'existait) : Arche, Médaillon, Géométrique (affiche, toile, mug portrait, housse, plaid), mugs « Maman de », tote brodé, souvenir et l'illustration de l'animal sont passés en palette A, **scripts d'impression et images ensemble** : chaque maquette montre ce que le script d'impression produit (vérifié, § 0). Plus aucun design ne garde le crème, la sauge ou la terracotta.

La mention « Maquette » est présente sur toutes les images comme avant.

**Prénom d'exemple :** « Simba » (nom d'un personnage connu) est remplacé par **« Caramel »** dans tous les visuels régénérés, les scripts et les textes alternatifs (`v2/INDEX.md`, `v3/INDEX.md`). Il ne reste aucun « Simba » incrusté dans une image du dépôt.

---

## 0. Designs imprimés en palette A (2e passe)

Contrastes calculés (WCAG) : bleu nuit sur blanc 14,22:1 ; **rose soutenu `#B84A70` sur blanc 4,94:1** (≥ 4,5, seul rose utilisé pour du texte, et seulement sur blanc) ; blanc sur bleu nuit 14,22:1 ; gris `#5B6475` sur blanc 5,96:1, sur rose très pâle 5,33:1. Le rose poudré `#E8A0B4` ne sert qu'aux formes (pattes, cœurs, pointes, étoiles).

| Modèle | Fond | Prénom | Le reste |
|---|---|---|---|
| Arche (affiche, toile, mug portrait, housse, plaid) | blanc | bleu nuit | filet de l'arche et petite phrase rose soutenu `#B84A70`, petites pattes rose poudré ; plaid : cadre fin rose poudré |
| Médaillon (idem) | bleu nuit | bleu nuit sur ruban blanc | pointes du ruban et cœurs rose poudré, étoiles, anneaux et petite phrase blancs |
| Géométrique (idem) | blanc | bleu nuit | grand rond bleu nuit, rond, carré et cadre décalé rose poudré, points et petite phrase bleu nuit |
| Mug 1 Classique | blanc (mug) | bleu nuit | « Maman de » et cœur rose soutenu, pattes rose poudré |
| Mug 2 Badge et pattes | blanc (mug) | blanc dans un badge bleu nuit | « MAMAN DE » blanc, étoile et pattes rose poudré |
| Mug 3 Étoiles | blanc (mug) | bleu nuit | « MAMAN DE » bleu nuit, trait et motifs rose poudré / rose soutenu, étoiles bleu nuit |
| Housse (verso uni) | recto selon le modèle ; verso blanc, bleu nuit, blanc | | |
| Souvenir 1 Étoiles (sobre) | blanc | bleu nuit | arche fine bleu nuit, étoiles fines rose poudré, dates gris, phrase bleu nuit |
| Souvenir 2 Arc discret (sobre) | rose très pâle `#FCEFF3` | bleu nuit | arc de 4 bandes très pâles (roses et bleus), anneau et étoiles gris doux, dates gris, phrase bleu nuit |
| Tote brodé | coton naturel | fil **1966 Navy** `#333366` | motif et « Maman de » en fil **1910 Flamingo** `#CC3366` (modèle 2 Chat : silhouette Navy, « Maman de » Flamingo) |
| Animal illustré | zone photo rose très pâle | | poil, yeux et truffe inchangés ; collier bleu nuit, médaille rose poudré |

**Fils du tote :** Navy et Flamingo figurent dans la liste officielle Printful (`thread_colors_apparel` de l'API `products/1553`, relevé du 21/12/2026, déjà utilisée par le script). Ils remplacent 1800 Black, 1672 Old Gold et 1987 Orange (aussi dans `designs/outils/gabarits.json`).

**Vérification image = livraison** (pixels comptés, fichier de `build_final` contre maquette) :
- affiche Médaillon, prénom Caramel : bleu nuit `#1B2A4A` dans le fichier d'impression, `#1B294A` sur la maquette v3 30 × 40 et sur la maquette v1 (même couleur, à 1 près) ;
- tote modèle 1 : fils `#CC3366` et `#333366` dans le fichier de broderie, `#BC305F` et `#30305D` sur le gros plan (même teinte, assombrie par l'ombrage simulé du tissu).

**Fichiers d'impression régénérés** (`lancement/designs/`) : `affiche-portrait-animal/modele-*/` et `mug-maman-de/modele-*/` (`modele-*.svg`, `impression-*.png`, `apercu.png`, `test-nom-long.png`), `plaid-photo-personnalise/modele-*/` (idem, 7500 × 9000 px), `souvenir/` (2 SVG + 8 exemples). Housse, tote, plaid 76 × 102, affiche 30 × 40 et souvenir n'ont pas de fichier vierge dans le dépôt : ils sont produits à la commande par `petite_truffe_designs.py`, déjà en palette A. Longueurs de prénom inchangées (mêmes polices et tailles).

**Planches agrandies** (`visuels_fiches_v2.py`) : affiche et toile = modèle 1 en grand à gauche, 2 et 3 empilés à droite (photo Printful agrandie 3 fois avant de poser le design, pour rester net) ; mug « Maman de » et mug portrait = 3 cartes de même taille, 1 en haut et 2 en bas ; duo et coffrets : mise en page inchangée. Maquettes v1 des coffrets, duos et mugs portrait (`maquettes_printful.py`) : les deux produits en diagonale au lieu de côte à côte. Tote v3 : cadrage resserré sur le sac. Le blanc des produits n'est plus teinté en rose : seul le fond de la photo prend la couleur de la carte.

**Correctifs avant mise en ligne (22/12/2026) :** les maquettes v1 avec photo (affiche, toile, mug portrait, coffrets, 15 images) montrent l'animal illustré (chien Biscuit pour Arche et Géométrique, chat Caramel pour Médaillon ; le mug des coffrets porte le même prénom, aussi sur les planches v2 des coffrets), bandeau « Maquette : photo du produit Printful + notre design (animal illustré, prénom d'exemple) ». Schémas « Comment ça marche » : étape 3 « Ajoutez sa photo », étape 4 « Validez l'aperçu », délais « fabrication 2 à 5 jours ouvrés, puis livraison 4 à 10 jours ouvrés le plus souvent » sur les 7 schémas. **Les 71 textes alternatifs à jour, avec le chemin de chaque image : `marque/palettes/correspondance-images.json`** (aussi dans `v2/INDEX.md` et `v3/INDEX.md`).

## 1. Logo et icônes (`lancement/marque/`)

| Fichier | Où le mettre |
|---|---|
| `marque/logo.png` (ou `logo.svg`) | Shopify > Boutique en ligne > Thèmes > Personnaliser > En-tête : logo |
| `marque/logo-blanc.png` | Pied de page ou toute zone sur fond bleu nuit |
| `marque/logo-fond-blanc.png` (**nouveau**, remplace `logo-creme.png`) | En-tête des e-mails (Paramètres > Notifications > Personnaliser les modèles d'e-mail : logo, largeur 200 px) |
| `marque/favicon-32.png` | Thème > Paramètres du thème > Favicon |
| `marque/favicon-180.png` | Icône d'écran d'accueil (si le thème la demande) |
| `marque/icone-1080.png` | Photo de profil Instagram, TikTok, Pinterest, Facebook (hors Shopify) |
| `marque/icone.svg`, `marque/logo.svg`, `marque/logo-blanc.svg` | Sources vectorielles (Canva, impression) |

Ancien logo crème gardé : `marque/logo-creme-ancien.png` (ne plus l'utiliser).

**Truffe :** 3 variantes testées sur `marque/palettes/truffes-variantes.png` (256 px et 32 px). Retenue : **A « coussin à deux lobes »**, parce que ses narines en virgule basses et l'encoche du sillon en bas font lire un nez de chien même à 32 px, alors que B et C (narines rondes plus hautes + sillon isolé) se lisent comme un visage. Icône : truffe rose poudré sur bleu nuit (contraste 6,85:1, plus forte que bleu nuit sur rose pâle dans un fil à fond blanc).

## 2. Images des fiches produits, par produit (handle Shopify)

Chemins relatifs à `lancement/designs/maquettes-printful/`. Même ordre que dans `v2/INDEX.md` et `v3/INDEX.md`. **Toutes ces images ont été refaites une 2e fois** (designs en palette A). Textes alternatifs : recopier **tous** ceux de `v2/INDEX.md` et `v3/INDEX.md` (★ = « Simba » devenu « Caramel » ; en plus, les textes qui citaient « fond vert sauge », « fond crème », « fond sable », « terracotta » ou les fils doré / orange / noir du tote ont été corrigés).

### affiche-portrait-animal (7)
- `affiche-portrait-animal/affiche-modele-1.jpg`, `affiche-modele-2.jpg`, `affiche-modele-3.jpg` (images des variantes)
- `v2/affiche-portrait-animal/affiche-portrait-animal-planche-3-modeles.jpg` (image principale ; le chat du modèle 2 s'appelle maintenant Caramel)
- `v2/affiche-portrait-animal/affiche-portrait-animal-avant-apres.jpg`
- `v2/affiche-portrait-animal/affiche-portrait-animal-comment-ca-marche.jpg`
- `v2/affiche-portrait-animal/affiche-portrait-animal-dimensions.jpg`

### toile-portrait-animal (7)
- `toile-portrait-animal/toile-modele-1.jpg`, `toile-modele-2.jpg`, `toile-modele-3.jpg`
- `v2/toile-portrait-animal/toile-portrait-animal-planche-3-modeles.jpg`
- `v2/toile-portrait-animal/toile-portrait-animal-avant-apres.jpg`
- `v2/toile-portrait-animal/toile-portrait-animal-comment-ca-marche.jpg`
- `v2/toile-portrait-animal/toile-portrait-animal-dimensions.jpg`

### mug-portrait-animal (8)
- `mug-portrait-animal/mug-portrait-modele-1.jpg`, `mug-portrait-modele-2.jpg`, `mug-portrait-modele-3.jpg`
- `v2/mug-portrait-animal/mug-portrait-animal-avant-apres.jpg` (image principale) ★
- `v2/mug-portrait-animal/mug-portrait-animal-planche-3-modeles.jpg`
- `v2/mug-portrait-animal/mug-portrait-animal-noir-ou-blanc.jpg`
- `v2/mug-portrait-animal/mug-portrait-animal-comment-ca-marche.jpg`
- `v2/mug-portrait-animal/mug-portrait-animal-dimensions.jpg`

### mug-maman-de (6)
- `mug-maman-de/mug-maman-de-modele-1.jpg`, `mug-maman-de-modele-2.jpg`, `mug-maman-de-modele-3.jpg`
- `v2/mug-maman-de/mug-maman-de-planche-3-modeles.jpg`
- `v2/mug-maman-de/mug-maman-de-comment-ca-marche.jpg`
- `v2/mug-maman-de/mug-maman-de-dimensions.jpg`

### duo-mugs-maman-papa (6)
- `duo-mugs-maman-papa/duo-modele-1.jpg`, `duo-modele-2.jpg`, `duo-modele-3.jpg`
- `v2/duo-mugs-maman-papa/duo-mugs-maman-papa-planche-3-modeles.jpg`
- `v2/duo-mugs-maman-papa/duo-mugs-maman-papa-comment-ca-marche.jpg`
- `v2/duo-mugs-maman-papa/duo-mugs-maman-papa-dimensions.jpg`

### coffret-affiche-mug (7)
- `coffret-affiche-mug/coffret-affiche-mug-modele-1.jpg`, `coffret-affiche-mug-modele-2.jpg`, `coffret-affiche-mug-modele-3.jpg`
- `v2/coffret-affiche-mug/coffret-affiche-mug-planche-3-modeles.jpg`
- `v2/coffret-affiche-mug/coffret-affiche-mug-avant-apres.jpg`
- `v2/coffret-affiche-mug/coffret-affiche-mug-comment-ca-marche.jpg`
- `v2/coffret-affiche-mug/coffret-affiche-mug-dimensions.jpg`

### coffret-toile-mug (7)
- `coffret-toile-mug/coffret-toile-mug-modele-1.jpg`, `coffret-toile-mug-modele-2.jpg`, `coffret-toile-mug-modele-3.jpg`
- `v2/coffret-toile-mug/coffret-toile-mug-planche-3-modeles.jpg`
- `v2/coffret-toile-mug/coffret-toile-mug-avant-apres.jpg`
- `v2/coffret-toile-mug/coffret-toile-mug-comment-ca-marche.jpg`
- `v2/coffret-toile-mug/coffret-toile-mug-dimensions.jpg`

### affiche-portrait-animal-30x40 (4)
- `v3/affiche-portrait-animal-30x40/affiche-30x40-modele-1-arche.jpg`
- `v3/affiche-portrait-animal-30x40/affiche-30x40-modele-2-medaillon.jpg` ★
- `v3/affiche-portrait-animal-30x40/affiche-30x40-modele-3-geometrique.jpg`
- `v3/affiche-portrait-animal-30x40/affiche-30x40-comparaison-tailles.jpg`

### housse-coussin-portrait-animal (5)
- `v3/housse-coussin-portrait-animal/housse-modele-1-arche.jpg`
- `v3/housse-coussin-portrait-animal/housse-seule-coussin-non-fourni.jpg`
- `v3/housse-coussin-portrait-animal/housse-modele-2-medaillon.jpg` ★
- `v3/housse-coussin-portrait-animal/housse-modele-3-geometrique.jpg`
- `v3/housse-coussin-portrait-animal/housse-dimensions.jpg`

### tote-bag-brode-maman-de (5)
- `v3/tote-bag-brode-maman-de/tote-modele-1-chien.jpg`
- `v3/tote-bag-brode-maman-de/tote-modele-2-chat.jpg` ★
- `v3/tote-bag-brode-maman-de/tote-modele-3-pattes.jpg`
- `v3/tote-bag-brode-maman-de/tote-broderie-gros-plan.jpg`
- `v3/tote-bag-brode-maman-de/tote-dimensions.jpg`

### plaid-portrait-animal (4)
- `v3/plaid-portrait-animal/plaid-modele-1-arche.jpg`
- `v3/plaid-portrait-animal/plaid-modele-2-medaillon.jpg` ★
- `v3/plaid-portrait-animal/plaid-modele-3-geometrique.jpg`
- `v3/plaid-portrait-animal/plaid-dimensions.jpg`

### affiche-souvenir-animal (5)
- `v3/affiche-souvenir-animal/souvenir-modele-1-etoiles-30x40.jpg`
- `v3/affiche-souvenir-animal/souvenir-modele-2-arc-discret-21x30.jpg` ★
- `v3/affiche-souvenir-animal/souvenir-modele-1-etoiles-21x30.jpg`
- `v3/affiche-souvenir-animal/souvenir-modele-2-arc-discret-30x40.jpg` ★
- `v3/affiche-souvenir-animal/souvenir-comparaison-tailles.jpg`

**Total fiches : 71 images** (21 maquettes v1, 27 visuels v2, 23 visuels v3).

## 3. Autres images régénérées (pas forcément dans Shopify)

- **Aperçus de design** (`lancement/designs/`) : `affiche-portrait-animal/modele-{1-arche,2-medaillon,3-geometrique}/apercu.png` et `test-nom-long.png`, `mug-maman-de/modele-{1-classique,2-badge-pattes,3-etoiles}/apercu.png` et `test-nom-long.png` (12 fichiers), refaits avec les fichiers d'impression (§ 0). À ré-uploader seulement s'ils sont utilisés quelque part (le journal indique que les variantes utilisent les maquettes v1).
- **Exemples souvenir** (`lancement/designs/souvenir/`, 8 fichiers, Simba devenu Caramel) : `souvenir-modele-1-etoiles-affiche.png`, `-affiche-sans-dates.png`, `-toile.png`, `-toile-maquette-printful.jpg`, `souvenir-modele-2-arc-discret-affiche.png`, `-affiche-avec-dates.png`, `-toile.png`, `-toile-maquette-printful.jpg`. Les SVG vierges `souvenir-modele-*.svg` sont refaits en palette A (2e passe).
- **Pubs BIENVENUE10** (`lancement/pubs/visuels-bienvenue10/`, 10 fichiers, pour le brouillon Meta, pas pour Shopify) : `01-affiche-30x40`, `02-housse-coussin` (chat Caramel), `03-plaid`, `04-tote-brode`, `05-mug-maman-de`, chacun en `-1080x1350.jpg` et `-1080x1920.jpg`. Fond blanc, nouveau logo, titres bleu nuit, sous-titres gris, bandeau du code bleu nuit à texte blanc.

## 4. Scripts modifiés

**2e passe (designs imprimés) :** `designs/outils/petite_truffe_designs.py` (constantes `NUIT`, `ROSE`, `ROSE_S`, `ROSE_PALE`, `BLANC` ; affiche, housse, mugs, tote ; anciennes constantes gardées pour mémoire, plus utilisées), `plaid_designs.py`, `souvenir.py`, `illustrations_animaux.py`, `maquettes_printful.py` (agrandissement `k`, `en_diagonale`), `visuels_fiches_v2.py` (planches, `sur_creme` qui garde le blanc des produits), `maquettes_v3.py` (zone produit protégée, textes alternatifs, cadrage du tote), `gabarits.json` (fils du tote). `marque/gen_logo.py`, le logo, les favicons, l'icône et le bandana n'ont pas été touchés dans cette passe.

**1re passe (présentation) :** `marque/gen_logo.py` (nouvelle truffe, palette A), `marque/palettes/planche_truffes.py` (nouveau), `designs/outils/maquettes_printful.py` (v1), `designs/outils/visuels_fiches_v2.py` (v2), `designs/outils/maquettes_v3.py` (v3), `designs/outils/petite_truffe_designs.py` (fonction `apercu` seulement, constantes `PRES_*` ; les constantes des designs `TERRA`, `SAUGE`, `CREME`, `ENCRE` sont inchangées), `designs/outils/souvenir.py` (aperçus des exemples + prénom), `designs/outils/illustrations_animaux.py` (commentaires : Caramel), `pubs/outils/visuels_bienvenue10.py`. Textes mis à jour : `marque/kit-marque.md`, `marque/brand-profile.md` (§5), `designs/outils/LISEZ-MOI.md`, `designs/maquettes-printful/v2/INDEX.md`, `photos/licences.md`, `pubs/campagne-bienvenue10.md`, `contenu/calendrier-14-jours-lancement.md`.

Aucune ressource réseau n'a été nécessaire : les photos Printful des produits vierges étaient déjà téléchargées dans le dossier de travail.

## 5. Ce qui n'a pas été fait (à décider ou à faire à la main)

1. **Shopify non touché** : couleurs du thème (fond, boutons, texte, bandeau d'annonce), logo, favicon, images des 12 fiches, textes alternatifs ★, en-tête des e-mails. Couleurs à saisir dans le thème : fond `#FFFFFF`, texte `#1B2A4A`, boutons `#1B2A4A` texte `#FFFFFF`, fonds de section `#FCEFF3`, accents `#E8A0B4` (jamais pour du texte).
2. **Designs imprimés : faits** (2e passe, § 0). **Descriptions des fiches** : corrigées dans `boutique/fiches-optimisees/fiches-seo-22-12.json` (seulement les mots de couleur des modèles ; handles modifiés : `affiche-portrait-animal`, `mug-maman-de`, `toile-portrait-animal`, `mug-portrait-animal`, `duo-mugs-maman-papa`, `affiche-portrait-animal-30x40`, `housse-coussin-portrait-animal`, `plaid-portrait-animal` ; coffrets, tote et souvenir ne citaient pas de couleur). Dans le mug Classique et le mug Étoiles, « lettres noires » / « capitales noires » est aussi devenu « bleu nuit », sinon la phrase restait fausse. Aussi corrigés : `boutique/fiches-produits.md`, `produits-import.csv`, `gen_produits.py`, `optionnel/plaid-import.csv`, `maquette/produit.html`, `maquette/README.md`, `designs/README.md`, `designs/plaid-photo-personnalise/README.md`, `designs/outils/LISEZ-MOI.md`, `v2/INDEX.md`, `v3/INDEX.md`, `contenu/scripts/script-02.md`, `pubs/plan-pub.md`, `pubs/campagne-bienvenue10.md`. **Pas touchés exprès** : `boutique/fiches-en-ligne/` (copies de ce qui est en ligne dans Shopify, à refaire après la mise à jour de Shopify), `rapport/controle-conformite.md` et les journaux (historique).
3. **Non régénérés, ancienne palette encore présente :**
   - `designs/visuels-v2/` (`visuels_v2.py`, catalogue v2 et produits bien-être retirés) : a priori plus utilisé sur les fiches ; à vérifier.
   - `designs/cartes/` (`cartes_cadeaux.py`, carte cadeau et annonce A5) : c'est un document imprimé glissé dans le colis, donc un design ; à refaire en palette A si le fondateur le valide.
   - `designs/maquettes-printful/planche-modele-1.jpg` (aucun script du dépôt ne la produit).
   - Textes de marque hors modèles qui citent encore crème / terracotta / sauge : `boutique/GUIDE-IMPORT.md` (couleurs du thème), `boutique/page-accueil.md` (bannière crème), `boutique/fiche-produit-elements.md` (contour de focus terracotta), `photos/guide-prise-de-vue.md` (fond crème), `croissance/etude-niches-reseaux-2026.md`, `contenu/plan-30-jours.md` et `calendrier-14-jours-lancement.md` (fonds de stories crème) : à aligner sur le kit de marque.
   - `boutique/maquette/` (maquette HTML du site, `styles.css`) et `marque/canva.md` (couleurs Canva).
   - Les 2 photos d'ambiance de l'accueil (dans Shopify seulement) ont été placées dans un encart crème par le thème : à revoir dans l'éditeur.
4. **Textes alternatifs dans Shopify** : recopier ceux de `v2/INDEX.md` et `v3/INDEX.md` (« Simba » devenu « Caramel » et couleurs des modèles corrigées).
5. **Pubs BIENVENUE10** : relancées en dernier avec `pubs/outils/visuels_bienvenue10.py`, pour prendre le nouveau logo du fondateur et les nouveaux designs.
