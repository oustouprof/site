# Changement d'identité du 22/12/2026 : palette A et nouvelle truffe

**Pourquoi :** l'ancienne identité (fond crème `#F7F1E8`, terracotta `#C8623E` / `#A84E2E`, vert sauge) était trop proche de celle de Claude. Le fondateur a choisi la **palette A** : blanc `#FFFFFF`, bleu nuit `#1B2A4A`, rose poudré `#E8A0B4`, rose très pâle `#FCEFF3`, gris texte `#5B6475`. Règle : jamais de texte rose sur blanc ; texte bleu nuit sur blanc ou rose pâle, ou blanc sur bleu nuit.

**Rien n'a été envoyé dans Shopify et rien n'a été commité.** Tous les fichiers ci-dessous ont été régénérés **sous le même nom** (sauf le logo sur fond blanc, nouveau nom). Il faut les ré-uploader à la main.

**Règle respectée :** seules les couleurs de **présentation** ont changé (fond de la vignette, cartes, titres, pastilles, bandeau « Maquette », pictos, cotes, flèches). Les **designs imprimés** (Arche, Médaillon, Géométrique, mugs, housse, plaid, tote, souvenir) et l'illustration de l'animal sont **inchangés**, avec leurs fonds crème et sauge et leurs accents terracotta : l'image montre exactement ce qui sera livré. Les fichiers d'impression (`impression-*.png`, `*.svg` des modèles) n'ont pas été touchés. La mention « Maquette » est présente sur toutes les images comme avant.

**Prénom d'exemple :** « Simba » (nom d'un personnage connu) est remplacé par **« Caramel »** dans tous les visuels régénérés, les scripts et les textes alternatifs (`v2/INDEX.md`, `v3/INDEX.md`). Il ne reste aucun « Simba » incrusté dans une image du dépôt.

---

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

Chemins relatifs à `lancement/designs/maquettes-printful/`. Même ordre et mêmes textes alternatifs que dans `v2/INDEX.md` et `v3/INDEX.md`, **sauf les textes alternatifs où « Simba » devient « Caramel »** (signalés ★ : recopier le nouveau texte depuis l'INDEX).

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

- **Aperçus de design** (`lancement/designs/`) : `affiche-portrait-animal/modele-{1-arche,2-medaillon,3-geometrique}/apercu.png` et `test-nom-long.png`, `mug-maman-de/modele-{1-classique,2-badge-pattes,3-etoiles}/apercu.png` et `test-nom-long.png` (12 fichiers). À ré-uploader seulement s'ils sont utilisés quelque part (le journal indique que les variantes utilisent les maquettes v1).
- **Exemples souvenir** (`lancement/designs/souvenir/`, 8 fichiers, Simba devenu Caramel) : `souvenir-modele-1-etoiles-affiche.png`, `-affiche-sans-dates.png`, `-toile.png`, `-toile-maquette-printful.jpg`, `souvenir-modele-2-arc-discret-affiche.png`, `-affiche-avec-dates.png`, `-toile.png`, `-toile-maquette-printful.jpg`. Les SVG vierges `souvenir-modele-*.svg` sont inchangés.
- **Pubs BIENVENUE10** (`lancement/pubs/visuels-bienvenue10/`, 10 fichiers, pour le brouillon Meta, pas pour Shopify) : `01-affiche-30x40`, `02-housse-coussin` (chat Caramel), `03-plaid`, `04-tote-brode`, `05-mug-maman-de`, chacun en `-1080x1350.jpg` et `-1080x1920.jpg`. Fond blanc, nouveau logo, titres bleu nuit, sous-titres gris, bandeau du code bleu nuit à texte blanc.

## 4. Scripts modifiés (couleurs de présentation seulement)

`marque/gen_logo.py` (nouvelle truffe, palette A), `marque/palettes/planche_truffes.py` (nouveau), `designs/outils/maquettes_printful.py` (v1), `designs/outils/visuels_fiches_v2.py` (v2), `designs/outils/maquettes_v3.py` (v3), `designs/outils/petite_truffe_designs.py` (fonction `apercu` seulement, constantes `PRES_*` ; les constantes des designs `TERRA`, `SAUGE`, `CREME`, `ENCRE` sont inchangées), `designs/outils/souvenir.py` (aperçus des exemples + prénom), `designs/outils/illustrations_animaux.py` (commentaires : Caramel), `pubs/outils/visuels_bienvenue10.py`. Textes mis à jour : `marque/kit-marque.md`, `marque/brand-profile.md` (§5), `designs/outils/LISEZ-MOI.md`, `designs/maquettes-printful/v2/INDEX.md`, `photos/licences.md`, `pubs/campagne-bienvenue10.md`, `contenu/calendrier-14-jours-lancement.md`.

Aucune ressource réseau n'a été nécessaire : les photos Printful des produits vierges étaient déjà téléchargées dans le dossier de travail.

## 5. Ce qui n'a pas été fait (à décider ou à faire à la main)

1. **Shopify non touché** : couleurs du thème (fond, boutons, texte, bandeau d'annonce), logo, favicon, images des 12 fiches, textes alternatifs ★, en-tête des e-mails. Couleurs à saisir dans le thème : fond `#FFFFFF`, texte `#1B2A4A`, boutons `#1B2A4A` texte `#FFFFFF`, fonds de section `#FCEFF3`, accents `#E8A0B4` (jamais pour du texte).
2. **Designs imprimés non recolorés** (volontairement) : ils restent crème, sauge et terracotta. Si le fondateur veut aussi des designs en palette A, c'est une décision produit : nouveaux fichiers d'impression, nouvelles maquettes, nouvelles descriptions de modèles (« fond vert sauge » est cité dans les textes alternatifs).
3. **Non régénérés, ancienne palette encore présente :**
   - `designs/visuels-v2/` (`visuels_v2.py`, catalogue v2 et produits bien-être retirés) : a priori plus utilisé sur les fiches ; à vérifier.
   - `designs/cartes/` (`cartes_cadeaux.py`, carte cadeau et annonce A5) : c'est un document imprimé glissé dans le colis, donc un design ; à refaire en palette A si le fondateur le valide.
   - `designs/plaid-photo-personnalise/` (`plaid_designs.py`) et `designs/maquettes-printful/planche-modele-1.jpg` (aucun script du dépôt ne la produit).
   - `boutique/maquette/` (maquette HTML du site, `styles.css`) et `marque/canva.md` (couleurs Canva).
   - Les 2 photos d'ambiance de l'accueil (dans Shopify seulement) ont été placées dans un encart crème par le thème : à revoir dans l'éditeur.
4. **Textes alternatifs dans Shopify** : les 7 images ★ ci-dessus ont un texte alternatif où « Simba » devient « Caramel » (copier depuis `v2/INDEX.md` et `v3/INDEX.md`).
