# Maquette de la page d'accueil et de la fiche produit

*Préparée dans la nuit du 21/12/2026. Ouvrir `index.html` ou `produit.html` dans un navigateur (double-clic) : tout fonctionne hors ligne.*

## À quoi elle sert

Montrer le **rendu visé** avant de toucher au thème Shopify : l'ordre des sections, la hiérarchie des titres, les couleurs et les polices de la marque, la place des arguments de confiance, du délai, du coffret et du bloc GPSR, sur téléphone et sur ordinateur. Elle permet de valider (ou corriger) les textes et la mise en page en quelques minutes, puis d'appliquer les choix dans l'éditeur de thème avec `page-accueil.md` et `fiche-produit-elements.md`.

Les textes sont **repris tels quels** de `page-accueil.md`, `fiche-produit-elements.md` et `fiches-produits.md` ; les prix sont ceux de `produits/selection.md` (affiche 39,90 €, mug 32,90 €, coffret 70,90 €). Seuls ajouts : le bandeau « Maquette de travail, pas le thème réel », le menu (titres des sections), le fil d'Ariane, et des **notes de maquette** (petit texte gris avec un trait vert pointillé) qui signalent un point à décider. Les marqueurs `[EMAIL]`, `[NOM]`, `[À CONFIRMER…]`, `[À COMPLÉTER…]` sont **surlignés en jaune** : ce sont des emplacements à remplir avant publication.

## Ce qu'elle n'est pas

- **Pas le thème réel** (« Stillwell House ») : c'est du HTML/CSS écrit à la main. Aucune capture du vrai thème n'a pu être faite cette nuit (Shopify non connecté).
- **Pas une boutique** : liens, panier, formulaire produit et newsletter sont inactifs. Seuls le choix du modèle (change l'image) et la limite de 14 caractères du prénom fonctionnent.
- **Pas des photos de produit** : les images sont les visuels de design (`designs/*/modele-*/apercu.png`), marqués « Visuel de design ». Le visuel du coffret (`img/coffret-affiche-mug.png`) est un montage de ces deux aperçus, fait cette nuit avec Pillow. Aucune image générée par IA, aucune photo de personne. Sur le site, ne publier que des photos des échantillons réels.
- **Pas une validation juridique** : retours, GPSR et mentions restent des brouillons à faire relire.

## Écarts possibles avec le thème réel

1. **Mise en page** : marges, largeur maximale, forme des boutons (arrondis ici), cartes produits, icônes, accordéons et pied de page dépendront du thème et de ses réglages. Reproduire surtout l'ordre, les couleurs et la hiérarchie.
2. **Polices** : la maquette embarque Fraunces, Inter (et Caveat, non utilisée sur ces pages) dans `fonts/`. Dans Shopify, Fraunces n'est peut-être pas dans la bibliothèque de polices (à vérifier ; sinon Lora ou Playfair Display, ou import `@font-face`). L'affichage de « 21 x 30 » est forcé en « x » (Inter le remplace sinon par « × »).
3. **Sélecteur de modèle** : boutons « Modèle 1 / 2 / 3 » comme dans `fiches-produits.md`. Le thème peut afficher une liste déroulante (régler le type « Boutons » dans l'éditeur). Le README des designs propose des libellés plus parlants (« Modèle 1 : Arche »…), à trancher.
4. **Galerie** : sur ordinateur, la galerie reste fixe pendant le défilement (comme dans beaucoup de thèmes) ; la capture pleine page montre donc une grande zone vide à gauche sous les vignettes. C'est normal.
5. **Grille produits** : sur le vrai site, elle reste **vide** tant que les produits sont en brouillon.
6. **Espaces insécables** : la maquette met des espaces insécables avant « : ? ; » » et après « « » pour éviter les signes isolés en début de ligne. Le thème ne le fait pas tout seul ; on peut taper ces espaces dans l'éditeur (Alt+0160 sous Windows, Option+Espace sous macOS).
7. **La note photo** (clé `photo_note`) ne parle plus du mug : « Votre photo : nous vous la demandons par e-mail juste après la commande. » Le snippet ne l'affiche que sur les produits qui portent le tag `photo-par-email` (affiche et coffret).

## Points relevés en construisant la maquette (à décider ce matin)

- **Description des modèles** : réglé. Les descriptions de l'affiche, du mug et du coffret (CSV, `fiches-produits.md`, `gen_produits.py`, cette maquette) correspondent aux aperçus de `designs/` (affiche : 1 Arche fond blanc, 2 Médaillon fond bleu nuit, 3 Géométrique fond blanc, palette du 22/12/2026 ; mug : 1 Classique, 2 Badge et pattes, 3 Étoiles ; coffret : 3 paires assorties, même numéro de modèle).
- **Longueur du prénom** : réglé, 14 caractères partout (snippet, fiches, FAQ, `designs/README.md`, maquette). Les affiches tiennent jusqu'à 17-18 ; 14 est gardé par prudence pour le mug (voir `designs/README.md`).
- **Doublon description / accordéons** : réglé. « Livraison et retours » et le bloc sécurité restent dans la description ; les accordéons proposés ont été retirés de la maquette et de `fiche-produit-elements.md`.
- **« Nos créations » et non « Best-sellers »** : la boutique n'a aucune vente, le titre « Best-sellers » serait faux (`page-accueil.md`).
- **« Imprimé à la demande en Europe »** : la maquette affiche cette ligne et, dans le bloc sécurité, « Origine : imprimée en Europe (Espagne ou Lettonie), papier fabriqué au Japon » (impression en Espagne ou en Lettonie ; mug vierge fabriqué en Chine, papier fabriqué au Japon ; à vérifier dans Printful, champ « Fulfilled in »). Jamais « fabriqué en Europe ».
- **Newsletter** : version A (sans code). La version B (-10 %) ne s'affiche que le jour où BIENVENUE10 existe dans Remises.

## Fichiers

- `index.html` : accueil (haut de page, bandeau de confiance, Nos créations, Comment ça marche, FAQ, newsletter).
- `produit.html` : fiche de l'affiche portrait.
- `styles.css` : styles communs ; `fonts/` : polices (licences OFL : `OFL-Fraunces.txt`, `LICENCE-Inter.txt`) ; `img/` : logo, favicon, aperçus des designs, montage du coffret.
- `captures/` : `accueil-mobile.png`, `accueil-ordinateur.png`, `produit-mobile.png`, `produit-ordinateur.png` (390 et 1440 px de large, pleine page).
- `captures.js` : régénère les captures et signale les débordements horizontaux (`node captures.js`, Playwright requis).
