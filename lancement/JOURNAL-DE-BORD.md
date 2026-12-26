# Journal de bord : Petite Truffe

> **Dernière mise à jour : 26/12/2026 (vidéo « Chez Biscuit » avec tous les prix, voir la dernière section). Avant : 22/12/2026, nuit (13 produits en vente, nouvelle identité bleu nuit et rose en ligne, corrections de l'audit appliquées).** Ce journal est mis à jour après chaque grosse action.
> Il est fait pour être lu seul, sans la conversation qui l'a produit. Il peut être transmis tel quel à une autre conversation Claude.
> **Source qui fait foi :** ce fichier, et la boutique Shopify en direct. Certains anciens fichiers du dépôt sont périmés (voir section 8).

---

## 0. À l'attention d'une autre conversation Claude

- **Qui écrit :** Claude Code. Il travaille dans le dépôt `oustouprof/site`, dossier `lancement/`, branche `claude/sleepy-johnson-154vq8`. Il a accès en écriture à la boutique Shopify (via l'API Admin GraphQL) et en lecture au catalogue public Printful.
- **Le fondateur** est seul, débutant et sans budget d'avance. Il veut **ouvrir la boutique le 22/12/2026** et faire ses **premières ventes le 23/12/2026**.
- **Ce qu'on attend de toi :** un prompt pour Claude Code qui fasse avancer le projet le plus loin possible, le plus vite possible. Le prompt doit tenir compte des limites de la section 9 : certaines actions ne peuvent être faites que par le fondateur.
- **Limites techniques connues de Claude Code :**
  - il ne peut pas modifier les politiques légales Shopify (droit `write_legal_policies` absent) ;
  - il ne peut pas lire l'état de Shopify Payments ;
  - il ne peut pas piloter l'app Printful ;
  - il ne peut pas modifier un tarif de livraison à conditions multiples ;
  - il ne peut pas retirer le mot de passe de la boutique.

---

## 1. En bref

| | |
|---|---|
| Marque | **Petite Truffe** : accessoires personnalisés pour chiens et chats (photo et prénom de l'animal) |
| Boutique | Shopify, forfait Basic, `czitmg-q1.myshopify.com`, domaine **atelierpetitetruffe.fr** (SSL actif) |
| Marché | France métropolitaine uniquement, en français, en EUR |
| Fournisseur | **Printful** (impression à la demande en Europe). App installée, commandes en confirmation manuelle |
| Statut juridique | Micro-entreprise **déclarée le 21/12/2026** sur le guichet unique : vente à distance, début d'activité le 21/12/2026, nom commercial « Petite Truffe ». **SIRET en attente** (1 à 4 semaines) |
| Modèle économique | Le client paie d'abord. Ensuite, le fondateur crée la commande dans Printful, qui débite sa carte. Pas de stock, pas d'échantillons (décision du fondateur) |
| Boutique en ligne ? | **Oui, ouverte par le fondateur le 22/12/2026** (mot de passe retiré, vérifié dans Shopify). 11 produits actifs, 2 en brouillon (plaid, housse). 0 commande ce jour-là |
| Commandes reçues | 0 (aucune commande test non plus) |

**Verdict honnête pour le 22/12.** Ouvrir demain n'est possible que si **deux conditions** sont remplies :
1. **Un moyen de paiement fonctionne vraiment.** Shopify Payments demande en principe le SIRET (voir 5.1).
2. **Les mentions légales sont complètes**, médiateur de la consommation compris (voir 5.2 et 5.3).

Si l'une des deux manque, il vaut mieux garder le mot de passe, tout préparer le 22, et ouvrir dès que c'est réglé.

**Attention Noël.** Une commande passée le 23/12 ne sera **pas livrée avant Noël** : 2 à 5 jours ouvrés de fabrication, puis 4 à 10 jours ouvrés de livraison. Rien sur le site, dans les pubs ou dans les vidéos ne doit laisser croire le contraire.

---

## 2. Ce qui a été fait (chronologie)

### Nuit du 20 au 21/12 (préparation, sans accès à Shopify)
- **Marque :** nom, palette (terracotta `#C8623E`, sauge `#7C9A82`, crème `#F7F1E8`, encre `#2B2622`), logo, icône, favicons, profil et kit de marque (`marque/`).
- **Fournisseur :** Printful retenu, Gelato en repli. Règle de prix : marge ≥ 40 % et ≥ 10 € par produit, livraison incluse.
- **Designs :** 3 modèles d'affiche (Arche, Médaillon, Géométrique) et 3 de mug (Classique, Badge et pattes, Étoiles), en SVG et en PNG d'impression (`designs/`). Script qui prépare les fichiers d'impression à partir de la photo et du prénom du client (`designs/outils/petite_truffe_designs.py`).
- **Contenus :** 30 scripts vidéo, plan sur 30 jours, accroches, bios, programme créateurs, saisonnalité (`contenu/`). Rien n'a été publié.
- **E-mails :** bienvenue (3), panier abandonné (2), après achat, demande de photo (`emails/`). Pas encore configurés dans Shopify.
- **Pubs :** plan préparé (`pubs/plan-pub.md`). Rien n'a été lancé.
- **Juridique :** 6 brouillons et un fichier de vérifications sourcées (`legal/`), à faire relire.

### 21/12, matin et après-midi : mise en place sur Shopify
- Connexion par erreur à une autre boutique d'essai (3ma60i-76) : 3 brouillons y ont été créés. Rien n'a été supprimé ; à archiver à la main si elle ne sert pas.
- Sur czitmg-q1 : produits, collections (pour-mon-chien, pour-mon-chat, idees-cadeaux), menus, logo et favicon.
- Thème Horizon traduit et personnalisé. Il comprend un **champ « Prénom de l'animal » obligatoire** (14 caractères maximum). Le thème est publié, derrière le mot de passe.
- Page Contact rédigée. Code **BIENVENUE10** créé : -10 %, une fois par client, non cumulable.
- « Fabriqué en Europe » remplacé partout par « imprimé en Europe ».
- **Fait par le fondateur :**
  - test du panier OK (le prénom apparaît) ;
  - format des prix « 32,90 € » ;
  - boutique renommée « Petite Truffe » ;
  - e-mail public contact@atelierpetitetruffe.fr ;
  - domaine atelierpetitetruffe.fr acheté chez IONOS, DNS vérifié et correct.
- Premières versions des politiques légales collées par le fondateur. Ce sont **encore des brouillons avec des crochets** (voir 5.2).
- **Micro-entreprise :** déclaration remplie et signée par le fondateur lui-même ; Claude a seulement expliqué les champs. Les données personnelles ne figurent pas dans le dépôt.

### 21/12, après-midi et soir : catalogue v2, prix, photos
- **Catalogue v2 :** 4 nouveaux produits Printful (toile, mug portrait, duo de mugs, coffret toile + mug) et 7 produits « Bien-être ». Collections « Personnalisé » et « Bien-être ».
- **Prix Printful revérifiés** dans le catalogue public et le barème d'expédition Europe. Le coffret toile + mug passe à 82,90 € pour rester à 40 % de marge. La gamelle surélevée est **archivée** (prix du marché trop bas).
- Printful réglé en **confirmation manuelle** des commandes.
- **Photos réelles des 7 produits Printful.** Ce sont les photos officielles Printful des produits vierges, avec notre design incrusté : 21 maquettes, 3 par produit.
  - Chaque image porte la mention « Maquette : photo du produit Printful + notre design (prénom d'exemple) ».
  - Chaque modèle est relié à sa photo.
  - Les anciens visuels de design sont détachés des fiches mais gardés dans Fichiers.
  - Outil : `designs/outils/maquettes_printful.py`.
- **Mug portrait :** la version blanche est maintenant « Blanc, intérieur rose ». La fiche précise honnêtement que le mug noir est imprimé sans encre blanche : la zone imprimée a un noir un peu différent et les couleurs sont plus sombres.

### 21/12, soir : audit complet et corrections
- Audit en direct de la boutique, de tout le dépôt et des obligations légales, avec contre-vérification. Les résultats sont dans les sections 5 à 8.
- **Corrections faites juste après l'audit :**
  - les **6 produits Bien-être repassent en BROUILLON** : ils n'ont pas de fournisseur, contiennent des crochets « [À COMPLÉTER] » visibles et n'ont pas d'informations de sécurité. Ils ne sont pas supprimés ;
  - « Bien-être » est **retiré du menu principal** ;
  - la **taille de la toile** est ajoutée : 8 x 10 pouces, environ 20 x 25 cm (fiche toile et coffret toile + mug) ;
  - la description Google du coffret toile + mug disait 79,90 € : **corrigée en 82,90 €**.
- **Tentative échouée :** désactiver le tarif de livraison « Standard » à 7,99 €. L'API Shopify le refuse (tarif à conditions multiples). C'est au fondateur de le faire (voir 5.4).

### 21/12, fin de soirée : « prompt maître » (livrables 17.1)
Un prompt écrit par une autre conversation Claude a été reçu. Il fixe la priorité suivante : la boutique en direct fait foi, puis ce journal, puis le prompt. Fait dans la foulée :
- **10 questions au fondateur** envoyées : `operations/questions-fondateur.md`. Les réponses aux questions 1, 3 et 4 (valeurs légales publiques, médiateur, données GPSR) débloquent les politiques et les fiches.
- **Page « Renoncer au contrat »** créée et publiée (derrière le mot de passe) : `/pages/renoncer-au-contrat`. Formulaire en deux étapes : saisie, récapitulatif, puis « Confirmer la rétractation ». Le message arrive sur la boîte contact. Modèle de thème `page.renoncer`. Procédure et accusé de réception : `operations/retractation.md`.
- **Pied de page** : nouveau menu « Infos pratiques » (Contact, Mentions légales, CGV, Livraison, Retours et remboursements, Renoncer au contrat, Politique de confidentialité, Rechercher).
- **Fiches produits** :
  - sous le champ prénom, une phrase indique que le produit fabriqué sur mesure n'est ni repris ni échangé, sauf défaut, et que les garanties légales restent entières ;
  - une autre phrase précise que les photos sont des maquettes Printful avec un prénom d'exemple.
- **Shop Pay et paiements rapides masqués** sur les fiches : ils pouvaient permettre de commander sans prénom.
- **Bandeau du haut** : « Livraison incluse en France · Commandes de fin d'année livrées début janvier ».
- **Fiche toile** : l'encart « Pour offrir » propose maintenant le coffret toile + mug (82,90 €), grâce au modèle de thème `product.toile`.
- **Carte cadeau : bloquée.** Shopify refuse de la créer tant que les cartes cadeaux ne sont pas activées (le fondateur doit le faire). Marche à suivre : `operations/carte-cadeau.md`.
- **Documents d'exploitation** (`operations/`) :
  - `paiement-checklist.md` : Shopify Payments, message au support, PayPal en repli ;
  - `mediateur.md` : comparatif de 3 médiateurs ;
  - `commande-test.md` : 35 points à vérifier ;
  - `traitement-commande.md` et `suivi-commandes.csv` : procédure pour chaque commande ;
  - `checklist-ouverture.md` : 65 points. **21 ont été vérifiés et cochés par l'API.**
- **Gabarits d'impression** : le script gère maintenant la toile (2400 × 3000 px, bords en miroir ou marge), le mug portrait et le coffret toile + mug. Il contrôle aussi la photo du client (netteté, taille, exposition), y compris seul avec `--controle-seul`. Voir `designs/outils/LISEZ-MOI.md` et `gabarits.json`. Les tailles en pixels restent **à vérifier dans l'éditeur Printful**.
- **E-mails de notification** (`emails/notifications/`) au vouvoiement, à coller dans Paramètres > Notifications :
  - confirmation de commande : demande de photo uniquement pour les produits avec photo (tag `photo-par-email`), délais honnêtes, mention « après Noël », lien de rétractation ;
  - expédition ;
  - carte cadeau ;
  - deux relances pour la photo (48 h et 5 jours).
- **Cartes imprimables A5** (`designs/cartes/`) : « Un bon pour un portrait » (pour la carte cadeau) et « Votre cadeau est en préparation… il arrive début janvier », à glisser sous le sapin. Script : `designs/outils/cartes_cadeaux.py`.
- **Ajout à la politique de confidentialité** sur les photos des clients (usage, Printful, durée) : `boutique/politiques-pretes/confidentialite-ajout-photos.md`, à coller par le fondateur. À faire relire.
- **Repérages (chiffres à vérifier)** :
  - frais Shopify Payments 1,5 % + 0,25 € ; PayPal 2,90 % + 0,35 €, plus 2 % prélevés par Shopify quand Shopify Payments n'est pas utilisé. Avec PayPal seul, la toile, le mug portrait et le coffret toile + mug passent **sous 40 % de marge** ;
  - médiateurs : CM2C 48 € pour 3 ans + 36 € par litige (SIRET sans doute exigé), NotreAccord 120 € HT, Médiation Solution 177 € HT.

### Nuit du 21 au 22/12 : livrables 17.2, nouveaux produits
- **Prix** : toile 54,90 → **59,90 €**, coffret toile + mug 82,90 → **87,90 €** (40 % de marge même avec PayPal seul ; le coffret reste 4,90 € moins cher que la toile et le mug achetés séparément). Réversible, à valider par le fondateur.
- **Aperçu avant impression (BAT)** pour tous les produits avec photo : écrit sur les 7 fiches, l'accueil, la FAQ, les e-mails (`emails/bat-apercu.md`) et la procédure (`operations/traitement-commande.md`). Règle « sans réponse 3 jours ouvrés après la relance, on imprime » : décision du fondateur, **à inscrire dans les CGV** (article 4.4 ajouté au brouillon `boutique/politiques-a-coller/conditions-generales-de-vente.txt`, à faire relire et à recoller).
- **« Livrées en janvier »** partout (au lieu de « début janvier ») : Printful annonce 5 à 20 jours ouvrés de transport en Europe.
- **Accueil refait** (titre, 4 étapes dont « Validez l'aperçu », « Nos coups de cœur », bloc « Pour qui ? ») ; **aperçu en direct du prénom** sur les fiches.
- **Collections** : « À offrir à moins de 40 € », « Pour les amoureux », « Pour la maison », « Pour toujours dans nos cœurs » (souvenir) ; textes d'introduction et SEO sur toutes. Pages **FAQ** et **Guide photo** publiées.
- **27 nouveaux visuels** mis en ligne sur les 7 fiches (planches, avant/après illustrés, « comment ça marche », dimensions), dans l'ordre conseillé, avec textes alternatifs.
- **5 nouveaux produits Printful créés en brouillon** (imprimés en Europe, marge ≥ 42 %) : grande affiche 30×40 (49,90 €), housse de coussin 45×45 (49,90 €), tote bag brodé « Maman de » (39,90 €), plaid 76×102 (82,90 €), affiche souvenir (39,90 / 49,90 €, avec champ « Ses années (facultatif) »). Ils passent en actif dès que leurs maquettes sont en ligne.
- **Colliers, laisses, pulls, tapis de repas pour animaux : écartés** (correction du 22/12 : un bandana Printful, n° 630, est bien fait en Lettonie). Chez Printful ils sont fabriqués en Chine ou aux États-Unis seulement (vérifié dans l'API le 22/12), il faudrait les vendre autour de 60 € et 3 à 5 semaines de délai, et un collier est un produit de sécurité. Piste : un second fournisseur européen (colliers, médailles gravées), compte à ouvrir par le fondateur.
- **Livrables écrits** : `produits/marges-reelles.md`, `produits/nouveaux-produits-etude.md`, `finances/` (livre des recettes, tableau de bord), `croissance/` (psychologie client, 48 premières heures, Pinterest, acquisition, calendrier 2027), `service-client/` (27 réponses types, défauts Printful), `photos/` (guide de prise de vue, licences), 30 scripts vidéo mis à jour. Fichiers périmés marqués « PÉRIMÉ en partie » : `pubs/plan-pub.md`, `contenu/plan-30-jours.md`, `saisonnalite.md`, `accroches-ab.md`, `programme-createurs.md`.
- **Politiques à recoller** : CGV (article 4.4 aperçu, liste des produits), politique d'expédition (7 produits, délai à partir de la validation de l'aperçu), politique de remboursement (liste des produits).

### 22/12, nuit (suite) : 12 produits en vente, accueil refait, photo sur le site
- **23 visuels v3** pour les 5 nouveaux produits (`designs/maquettes-printful/v3/`, maquettes sur photos officielles Printful, animal illustré, prénom d'exemple, mention « maquette » sur chaque image), mis en ligne avec textes alternatifs ; une image par modèle rattachée à chaque variante. Gabarits d'impression ajoutés au script (`designs/outils/`, section v3 du LISEZ-MOI).
- **Les 5 nouveaux produits sont actifs** : la boutique compte **12 produits en vente** (toujours derrière le mot de passe).
- **Tote : 39,90 → 49,90 €.** L'API Printful facture la broderie avant +2,95 $ ; à 39,90 € la marge tombait à 35 %. Retiré de « À offrir à moins de 40 € ». Réversible, à valider.
- **Accueil refait** : grande photo d'ambiance (chien sur un canapé) avec le titre dans un encart crème ; **bandeau BIENVENUE10** (« −10 % sur votre première commande », une fois par client, non cumulable : conforme au code réel) ; cartes illustrées « Pour mon chien » / « Pour mon chat » ; boutons d'occasions (moins de 40 €, amoureux, maison, souvenir) ; 8 coups de cœur au lieu de 4 ; textes des étapes et de la FAQ à jour pour les 12 produits. Les 2 photos d'ambiance sont générées par IA (Canva), **uniquement pour l'accueil**, sans personne, sans texte, sans marque, sans montrer nos produits ; elles sont dans Shopify > Contenu > Fichiers (`ambiance-accueil-chien-canape.jpg`, `ambiance-accueil-chat-roux.jpg`). Pas de copie dans le dépôt (le réseau de Claude Code n'atteint pas le CDN Shopify).
- **Vignettes plus jolies** : sur les 7 premiers produits, l'image principale est maintenant la planche des 3 modèles (animal illustré, fond crème) ou l'avant/après pour le mug portrait, au lieu de la maquette au motif abstrait.
- **Le client peut ajouter la photo de son animal directement sur la fiche produit** (bouton « Choisir sa photo », facultatif, 20 Mo maximum). Elle arrive dans la commande comme propriété de ligne « Photo » (lien vers le fichier). Sinon, l'envoi par e-mail reste possible. **À tester par le fondateur** (voir 5.7). Bloc de confirmation de commande passé en **version 3** : il ne redemande pas la photo si elle est déjà là. CGV, confidentialité (`legal/05-confidentialite.md`), procédure et relances mis à jour.
- **Affiche souvenir** : modèle de fiche dédié (`product.souvenir`) sans l'encart « Pour offrir : le coffret », déplacé sur un produit de deuil. CGV : l'affiche souvenir n'est **jamais** imprimée sans accord écrit (exception à la validation sans réponse).
- **Politiques à recoller (mise à jour)** : CGV, Expédition (tableau à 12 produits, origine des articles vierges) et Remboursement listent maintenant les 12 produits.

### 22/12 : nouvelle identité (palette A) et nouvelle truffe
- **Ancienne palette abandonnée** (crème, terracotta, sauge : trop proche de l'identité de Claude). **Palette A** : blanc `#FFFFFF`, bleu nuit `#1B2A4A`, rose poudré `#E8A0B4`, rose très pâle `#FCEFF3`, gris `#5B6475`. Jamais de texte rose sur blanc. Détail : `marque/kit-marque.md`, `marque/brand-profile.md` §5.
- **Truffe du logo redessinée** (premier essai « coussin à deux lobes » abandonné ; version finale : disque rose, truffe bleu nuit et sourire, planche `marque/palettes/museau-essais-2.png`, dessin 2) ; logo, logo blanc, logo sur fond blanc (remplace `logo-creme.png`, gardé en `logo-creme-ancien.png`), icône rose sur bleu nuit, favicons régénérés.
- **71 images de fiches, 12 aperçus de design, 8 exemples souvenir et 10 pubs BIENVENUE10 régénérés** sous les mêmes noms (1re passe : couleurs de présentation seulement ; designs imprimés refaits dans la 2e passe ci-dessous). Prénom d'exemple « Simba » remplacé par « Caramel ».
- Remarque de la 1re passe, dépassée : tout est maintenant dans Shopify (voir le bloc suivant). Liste exacte des fichiers à ré-uploader, produit par produit, et de ce qui reste à faire (couleurs du thème, textes alternatifs, cartes cadeaux, maquette HTML) dans `marque/palettes/REBRAND-22-12.md`. Pas de commit.
- **2e passe, designs imprimés recolorés aussi** (aucune commande n'existait) : Arche et Géométrique sur fond blanc, Médaillon sur fond bleu nuit, prénoms bleu nuit, petites phrases rose soutenu `#B84A70` (4,94:1 sur blanc), formes rose poudré ; mugs, housse, plaid et souvenir (sobre) dans la même logique ; tote brodé en fils Printful 1966 Navy + 1910 Flamingo ; animal illustré : collier bleu nuit, médaille rose. Fichiers d'impression (affiche, mug, plaid, souvenir), 71 images de fiches, aperçus et pubs refaits ensemble ; couleurs vérifiées entre maquette et fichier `build_final`. Planches des 3 modèles agrandies (moins de vide). Mots de couleur des modèles corrigés dans `fiches-seo-22-12.json` (8 handles) et les textes du dépôt. Détail : `marque/palettes/REBRAND-22-12.md`. Pas encore dans Shopify, pas de commit.

### 22/12, nuit (fin) : mise à jour totale du site
- **Palette et logo choisis par le fondateur**, en ligne sur le thème (fond blanc, boutons bleu nuit, bandeau BIENVENUE10 rose), favicon et logo pour e-mails envoyés dans Shopify > Fichiers (`petite-truffe-logo-emails.png`).
- **13e produit : bandana au prénom** (`bandana-personnalise`, 15665021288787), 3 tailles x 3 modèles, 39,90 €, Printful 630, fabriqué en Lettonie. Marge calculée 17,20 € (43 %), 13,76 € (38 %) après BIENVENUE10. À vérifier dans Printful : taille du fichier d'impression et port. Script : `designs/outils/bandana_designs.py`. Prix haut face au marché (5 à 25 € sans prénom).
- **Fiches réécrites pour Google** (titres, descriptions, SEO, tags) : `boutique/fiches-optimisees/`, avec sauvegarde de l'état d'avant.
- **71 images remplacées dans Shopify** par la nouvelle identité, toutes vérifiées « prêtes », ordre et liens avec les variantes inchangés (correspondance : `marque/palettes/correspondance-images.json`).
- **Audit conversion** (`BILAN/audit-conversion-22-12.md`) et corrections faites : FAQ en questions dépliantes, guide photo, Contact et 7 collections raccourcis et cohérents (« ajoutez la photo sur la fiche, ou envoyez-la après ») ; « Livraison incluse » sous le prix ; fiches allégées ; coffret proposé seulement sur l'affiche 21x30, le mug « Maman de » et la toile ; suggestions sans l'affiche de deuil ; mention « propulsé par Shopify » retirée ; duo de mugs « Maman de / Papa de ». Modèles de fiche : `product`, `product.cadeau`, `product.coffret`, `product.toile`, `product.souvenir`.
- **Mug portrait noir** : *corrigé le 22/12 en journée.* La zone d'impression du mug noir est blanche (Printful imprime le noir autour) : les couleurs claires ressortent bien. L'avertissement mis dans la fiche pendant la nuit était faux, il est retiré.
- **Couleurs des descriptions** : 8 fiches alignées sur les nouveaux designs, vérifiées en ligne.
- **Délais** : « 4 à 10 jours ouvrés le plus souvent, jusqu'à 20 en période chargée » (les deux chiffres viennent de Printful).
- **Prêts, non activés** : campagne BIENVENUE10 (`pubs/campagne-bienvenue10.md`), calendrier 14 jours (`contenu/calendrier-14-jours-lancement.md`), e-mails automatiques (`emails/automatisations-marketing.md`).
- **Études** : `croissance/etude-niches-reseaux-2026.md`, `produits/fournisseurs-accessoires-animaux-ue.md`. Bilan général : `BILAN-ET-AMELIORATIONS.md`.

### 22/12, journée : photos réalistes, plus aucun bandeau
- **Demande du fondateur** : plus aucune mention « maquette » ou « Printful » sur les images, et des photos ultra réalistes qui donnent envie. **Fait : 76 images remplacées, 6 ajoutées, sur les 13 produits.**
- **Comment** : les mises en situation (personnes, canapé, mur, bureau) viennent du **générateur officiel de Printful** (API, clé du fondateur, gratuit) avec nos fichiers d'impression : elles montrent le vrai produit livré. Les animaux d'exemple (`designs/photos-exemple/`) sont générés par IA : aucun animal réel, aucun accord à demander.
- **Bandana porté par le chien** : montage fait ici (`designs/outils/bandana_porte.py`), Printful n'a que des photos sur des humains. À remplacer par une vraie photo de client dès que possible.
- **Transparence** : une phrase en bas de chaque fiche dit toujours que l'animal et le prénom sont des exemples et que le rendu peut légèrement varier. À garder (information du client).
- **Tailles d'impression officielles relevées par l'API** (`designs/outils/gabarits.json`) : ce point n'est plus à vérifier à la main. Corrections du script : toile 3300 x 3900 px avec bord prolongé (avant, le texte se serait répété sur la tranche), plaid 4950 x 6450 px, bandana 4125 px, « PAPA DE » en capitales sur les mugs 2 et 3.
- **Fusion des deux conversations** (`PARALLELE.md`) : prix baissés et bandana, plaid et housse passés en **brouillon** par la deuxième conversation le 21/12 à 22 h 30 (prix jugés trop hauts). **10 produits en vente** à ce moment-là. Leurs photos réalistes sont prêtes si on les remet en vente. Tableau de la section 3 mis à jour ; détail dans `PARALLELE.md` et `produits/etude-prix-marche-2026-12.md`.
- **Bandana remis en vente à 34,90 €** (décision du fondateur, 22/12 après-midi) : **11 produits en vente**. Port Printful vers la France vérifié par l'API : 4,49 €. Il reste 13,01 € par vente, 10,01 € avec BIENVENUE10 : c'est sous la règle des 40 %. Le plaid et la housse restent en brouillon.
- **Orthographe** : « CŒUR » et « cœur » sur les modèles 2 et 3, en photo comme à l'impression.
- **Outils** : `visuels_v4.py`, `galeries_v4.py`, `bandana_porte.py`, `correspondance_v4.py` ; images dans `designs/maquettes-printful/v4/`.

---

## 3. Catalogue (11 produits actifs et 2 en brouillon, tous Printful)

Les coûts viennent du catalogue public Printful (1 $ ≈ 1,104 € TTC, TVA 19 %), avec le port Europe. Marge nette = prix − coût livré − frais de paiement (1,5 % + 0,25 €) − 12,4 % de cotisations URSSAF.

**Prix en ligne depuis le 25/12 (11 prix baissés à la demande du fondateur, objectif environ 20 % de marge)** (TVA 20 %, cotisations 12,4 % ; les deux brouillons gardent l'ancien calcul). Prix d'avant : `boutique/fiches-en-ligne/sauvegarde-avant-baisse-25-12.json`.

| Produit (handle) | Prix | Coût livré | Reste | Après BIENVENUE10 |
|---|---|---|---|---|
| Mug « Maman de » (`mug-maman-de`) | 20,90 € | 13,83 € | 3,91 € (19 %) | 2,12 € (11 %) |
| Mug photo (`mug-portrait-animal`) | 22,90 € | 15,13 € | 4,34 € (19 %) | 2,37 € (11 %) |
| Affiche 21×30 (`affiche-portrait-animal`) | 23,90 € | 15,81 € | 4,52 € (19 %) | 2,46 € (11 %) |
| Bandana (`bandana-personnalise`) | 24,90 € | 16,79 € | 4,40 € (18 %) | 2,26 € (10 %) |
| Affiche souvenir 21×30 / 30×40 (`affiche-souvenir-animal`) | 23,90 / 29,90 € | comme l'affiche | comme l'affiche | comme l'affiche |
| Affiche 30×40 (`affiche-portrait-animal-30x40`) | 29,90 € | 19,31 € | 6,18 € (21 %) | 3,61 € (13 %) |
| Tote brodé (`tote-bag-brode-maman-de`) | 29,90 € | 20,31 € | 5,18 € (17 %) | 2,61 € (10 %) |
| Duo de mugs (`duo-mugs-maman-papa`) | 36,90 € | 23,92 € | 7,60 € (21 %) | 4,42 € (13 %) |
| Toile 20×25 (`toile-portrait-animal`) | 38,90 € | 25,33 € | 7,91 € (20 %) | 4,56 € (13 %) |
| Coffret affiche + mug (`coffret-affiche-mug`) | 43,90 € | 29,64 € | 7,91 € (18 %) | 4,13 € (10 %) |
| Coffret toile + mug (`coffret-toile-mug`) | 58,90 € | 39,16 € | 11,30 € (19 %) | 6,23 € (12 %) |
| *Brouillon* : housse (`housse-coussin-portrait-animal`) | 49,90 € | 21,53 € | 21,19 € (42 %) | 16,89 € (38 %) |
| *Brouillon* : plaid (`plaid-portrait-animal`) | 82,90 € | 35,23 € | 35,90 € (43 %) | 28,76 € (38 %) |

**À savoir sur les marges :**
- Elles n'ont **jamais été vérifiées sur une vraie facture Printful** (TVA réellement facturée, devise, frais de change).
- Le calcul ne compte pas l'abonnement Shopify, ni les frais plus élevés de PayPal si PayPal sert de solution de repli.
- La toile et le coffret toile + mug ont été augmentés de 5 € le 21/12 au soir (59,90 € et 87,90 €) pour rester au-dessus de 40 %, même avec PayPal seul. Décision réversible, **à valider par le fondateur**.
- Les 5 produits ajoutés le 22/12 sont **actifs** depuis que leurs maquettes sont en ligne ; marges tirées de `produits/nouveaux-produits-etude.md` (prix Printful revérifiés le 21/12 au soir). **Tote : l'API Printful facture la broderie avant +2,95 $** ; à 39,90 € la marge tombait à 35,3 %, d'où le passage à **49,90 €** (réversible, à valider par le fondateur). Le tote a été retiré de la collection « À offrir à moins de 40 € ».

**Produits Bien-être (6, en BROUILLON) :** tapis de fouille 22,90 €, kit occupation chien 34,90 €, kit chat curieux 24,90 €, lit donut 60 cm 44,90 €, gants de toilettage 19,90 €, kit brossage 34,90 €.
- Aucun fournisseur n'est branché et leurs coûts sont inconnus.
- Coûts livrés maximum (plafonds) : voir `produits/catalogue-v2.md`.
- Pour les remettre en vente, il faut un compte CJ ou Syncee (entrepôt UE), créé par le fondateur, puis les vrais coûts, les photos du fournisseur, les délais et les informations de sécurité.

**Comment se passe une commande :**
1. Le client choisit le modèle et tape le prénom de son animal.
2. Il paie.
3. Pour les 9 produits avec photo, il l'ajoute sur la fiche avant l'achat, ou l'envoie ensuite en répondant à l'e-mail.
4. Le fondateur prépare le fichier d'impression avec le script.
5. Il crée la commande à la main dans Printful et la confirme. Printful débite sa carte.
6. Printful imprime et expédie.

---

## 4. Ce qui est prêt

- **Thème :** publié, en français. Accueil avec photo d'ambiance et bandeau BIENVENUE10, fiches, champ prénom obligatoire, **bouton « Choisir sa photo »** sur les 9 produits avec photo, aucun crochet visible sur les 13 produits en vente.
- **Domaine et marché :** domaine et SSL OK. Marché France actif, les autres marchés en brouillon. Devise EUR.
- **Navigation :** collections Personnalisé, Pour mon chien, Pour mon chat, Idées cadeaux, À offrir à moins de 40 €, Pour les amoureux, Pour la maison, Pour toujours dans nos cœurs. Menu principal : Personnalisé, Pour mon chien, Pour mon chat, Idées cadeaux (avec 3 sous-menus), Questions fréquentes, Contact. Pied de page : pages légales, FAQ, guide photo, collection souvenir.
- **Pages :** FAQ (`/pages/faq`) et guide photo (`/pages/guide-photo`).
- **Fiches :** 6 à 8 images par produit : maquettes Printful (modèles 1 à 3), planche des modèles, avant/après illustré, « comment ça marche », dimensions, comparaison noir/blanc pour le mug portrait. Textes alternatifs sur toutes les images. Aperçu en direct du prénom sous le champ de personnalisation.
- **Code promo :** BIENVENUE10 actif.
- **Pages :** page Contact propre ; politique de confidentialité propre (0 crochet).
- **Printful :** app installée, confirmation manuelle.
- **Rétractation :** page « Renoncer au contrat » publiée, lien dans le pied de page, phrase sous le champ prénom.
- **Paiement rapide :** Shop Pay et autres boutons masqués sur les fiches (pas de commande sans prénom).
- **Délais :** bandeau honnête « Commandes de fin d'année livrées en janvier ».
- **Exploitation :** procédures prêtes dans `operations/`, gabarits d'impression pour les 13 produits (tailles officielles Printful), e-mails de notification à coller, cartes A5 imprimables.

---

## 5. Ce qui bloque l'ouverture (à régler le 22/12)

| # | Point | Qui | Action |
|---|---|---|---|
| 5.1 | **Moyen de paiement** | Fondateur | Le bouton Shop Pay visible ne prouve pas que les paiements marchent. Shopify Payments, pour un micro-entrepreneur, demande : statut « Entreprise individuelle », SIRET à 14 chiffres, numéro fiscal, IBAN au même nom. Sans SIRET, demander par écrit au support Shopify si l'activation est possible avec le récépissé de dépôt. En parallèle, ouvrir PayPal Professionnel en solution de repli (demander à PayPal si une EI sans SIRET est acceptée). **Sans paiement, pas d'ouverture.** |
| 5.2 | **Politiques légales** | Fondateur et Claude | Les 5 politiques en ligne (Mentions légales, CGV, Remboursement, Expédition, Coordonnées) commencent par « Brouillon » et contiennent au total environ 96 crochets. Remboursement et Expédition contiennent en plus du HTML parasite. Les versions du dépôt (`boutique/politiques-a-coller/`) en ont encore 58. Le fondateur donne ses valeurs publiques (nom + « EI », adresse publique, téléphone, formule pour le SIRET) ; Claude remplit les textes ; **le fondateur les colle** (Claude n'a pas le droit). Formule provisoire possible, à faire relire : « Immatriculation au RNE en cours (déclaration déposée le 21/12/2026), SIRET communiqué dès réception ». |
| 5.3 | **Médiateur de la consommation** | Fondateur | Obligatoire dès la première vente (art. L612-1). Choisir un médiateur référencé par la CECMC (liste sur economie.gouv.fr/mediation-conso). Environ 25 à 85 € HT pour 3 ans selon l'organisme : c'est une dépense. Demander s'il accepte le récépissé sans SIRET. Donner ensuite à Claude le nom, l'adresse et le site. Le lien vers la plateforme européenne RLL/ODR ne doit plus être mis (règlement abrogé en 2025). |
| 5.4 | **Livraison** | Fondateur | La zone France a 3 tarifs actifs, dont « Standard » à 7,99 € et « Standard » gratuit dès 65 €, alors que le site annonce « livraison incluse ». Dans Paramètres > Expédition et livraison > Profil général > France : supprimer ou désactiver les tarifs « Standard ». Garder seulement « Livraison standard (incluse) » à 0 €. L'API refuse de le faire. |
| 5.5 | **Sécurité produit (GPSR, règlement UE 2023/988)** | Fondateur, puis Claude | Les 7 fiches disent « coordonnées du fabricant … sur simple demande », ce qui ne suffit pas. Il faut afficher le fabricant et la personne responsable dans l'UE (nom, adresse postale, e-mail) et les avertissements. Printful indique dans son aide une personne responsable UE (Sinden Ventures Limited, Chypre) et des données de sécurité. Le fondateur les relève dans l'app Printful (réglages GPSR), Claude les reporte sur les fiches. À faire relire : la boutique peut être elle-même considérée comme « fabricant ». |
| 5.6 | ~~« Renoncer au contrat ici »~~ **FAIT** | Claude | Page publiée et lien dans le pied de page (21/12). Reste au fondateur : coller le bloc de l'e-mail de confirmation (`emails/notifications/confirmation-commande.md`), qui contient le lien, puis faire relire. |
| 5.7 | **Commande test gratuite** | Fondateur | Le fondateur ne veut dépenser aucun argent en produits (21/12/2026). Utiliser le **mode test de Shopify** (« Bogus Gateway », fausse carte), sans SIRET ni vrai paiement : `operations/commande-test.md`. Point le plus important : ajouter une photo sur la fiche de l'affiche et vérifier que la ligne « Photo » arrive dans la commande et s'ouvre. Lire le vrai coût dans Printful en s'arrêtant avant la confirmation. **Désactiver « Bogus Gateway » avant d'ouvrir.** |
| 5.9 | **Notifications** | Fondateur | Coller les blocs de `emails/notifications/` dans Paramètres > Notifications (confirmation de commande **version 3** et expédition). Sans eux, le client qui n'a pas ajouté sa photo sur le site n'est pas invité à l'envoyer. |
| 5.10 | **Cartes cadeaux** (facultatif) | Fondateur, puis Claude | Activer les cartes cadeaux dans Shopify (`operations/carte-cadeau.md`) ; Claude crée ensuite le produit. |
| 5.8 | **Printful prêt à produire** | Fondateur | Enregistrer une carte dans Printful (Billing). Désinscrire les ateliers de secours hors UE (Settings > Orders > Order fulfillment centers), sinon « imprimé en Europe » n'est pas garanti. Vérifier que les produits ou modèles Printful correspondent aux 7 fiches. Aucune variante n'est rattachée au lieu Printful : chaque commande se crée **à la main** dans Printful (c'est normal ici, à cause de la photo et du prénom). |
| 5.11 | **Recoller 3 politiques mises à jour (+ confidentialité)** | Fondateur | CGV (article 4.4 « Aperçu avant impression » avec l'exception souvenir, liste des 13 produits, photo ajoutable sur la fiche), Expédition (tableau des 13 produits, délai à partir de la validation de l'aperçu, « livrées en janvier »), Remboursement (liste des produits). Politique de confidentialité : ajouter la ligne Shopify « stockage de la photo ajoutée sur la fiche produit » (`legal/05-confidentialite.md`). Fichiers : `boutique/politiques-a-coller/`. Toujours des brouillons à faire relire. |

---

## 6. Plan proposé pour le 22/12

| Heure | Fondateur | Claude |
|---|---|---|
| 08h-09h | Télécharger le récépissé de dépôt (guichet unique). Paramètres > Paiements : tenter Shopify Payments, contacter le support si le SIRET bloque, ouvrir PayPal Pro en repli. **Décision 1 : paiement OK ?** | Préparer les 5 politiques sans crochets avec les valeurs reçues (`boutique/politiques-pretes/A-COLLER.md`). |
| 09h-10h30 | Choisir et souscrire le médiateur. Envoyer à Claude : nom + « EI », adresse publique, téléphone, coordonnées du médiateur. **Décision 2 : médiateur OK ?** | Terminer les politiques. Ajouter « Gérer mes cookies » au pied de page une fois la bannière activée. |
| 10h30-11h | Coller les 5 politiques. Supprimer les tarifs « Standard ». Taxes : aucune TVA collectée (franchise art. 293 B). Activer la bannière cookies (Paramètres > Confidentialité des clients) avec « Tout refuser ». Vérifier l'adresse de la boutique (Paramètres > Général), qui apparaît dans les e-mails. | Relecture des politiques en ligne. |
| 11h-12h | Printful : carte, ateliers de secours, informations GPSR à relever. | Reporter les informations GPSR sur les 7 fiches. |
| 12h-13h | Coller les notifications (`emails/notifications/`) et l'ajout photos à la politique de confidentialité. Activer les cartes cadeaux si souhaité. | Créer la carte cadeau. Relecture des notifications. |
| 13h-14h30 | Commande test **gratuite** en suivant `operations/commande-test.md` ; lire le coût dans Printful sans confirmer. | Recalcul de la marge à partir du prix affiché par Printful. |
| 14h30-15h30 | | Relecture complète, ordinateur et mobile : aucun crochet, prix justes, liens légaux valides, aucune promesse pour Noël. |
| 15h30-16h | **Retirer le mot de passe EN DERNIER**, si les décisions 1 et 2 sont OK et le test réussi. | Mise à jour de ce journal. |
| Soir | Créer les comptes TikTok et Instagram, publier les scripts 01 à 03 (`contenu/scripts/`). | |

---

## 7. Points secondaires (après l'ouverture)

- **Factures :** facture conforme obligatoire en vente à distance (nom + EI, adresse, SIREN, numéro chronologique, mention 293 B). Shopify ne la produit pas nativement : prévoir une app ou un modèle. Tenir un livre des recettes dès la première vente.
- **Mugs :** demander à Printful la déclaration de conformité contact alimentaire (CE 1935/2004). En attendant, aucune affirmation sur le lave-vaisselle ou le micro-ondes.
- **Délais :** les confirmer sur les premières commandes.
- **E-mails automatiques :** bienvenue et panier abandonné à configurer. Authentifier le domaine d'envoi des e-mails. Vérifier que la boîte contact@ reçoit bien les pièces jointes (les photos des clients).
- **Duo de mugs :** vérifier comment le client saisit les deux textes (Maman de / Papa de).
- **Formalités :**
  - vérifier le nom « Petite Truffe » à l'INPI (classes 16 et 21) ;
  - compte bancaire séparé (recommandé, pas obligatoire au début) ;
  - première déclaration URSSAF probablement fin avril 2027 (à confirmer dans l'espace URSSAF).
- **Autres :**
  - produits Bien-être : fournisseur à choisir (CJ ou Syncee, compte à créer par le fondateur) ;
  - BIENVENUE10 n'est pas réservé aux nouveaux clients (limite de Shopify) ;
  - archiver la boutique d'essai 3ma60i-76.

---

## 8. Fichiers du dépôt (`lancement/`)

**Font foi :**
- `JOURNAL-DE-BORD.md` (ce fichier) ;
- `produits/catalogue-v2.md` (prix et coûts ; ses statuts « Brouillon » sont anciens) ;
- `boutique/politiques-a-coller/` (textes de base des politiques, encore avec crochets) ;
- `legal/00-verifications.md` (vérifications juridiques sourcées) ;
- `designs/outils/` (scripts d'impression et de maquettes) ;
- `designs/maquettes-printful/` (photos des fiches) ;
- `operations/` (procédures, checklist d'ouverture, questions au fondateur) ;
- `emails/notifications/` (blocs à coller dans Shopify) et `designs/cartes/` (cartes A5) ;
- `boutique/politiques-pretes/` (textes prêts à coller ; `A-COLLER.md` viendra avec les valeurs du fondateur) ;
- `contenu/`, `emails/`, `marque/`.

**Périmés, à ne pas suivre sans recouper :**
- `rapport/RAPPORT_MATIN.md` et `rapport/crochets-restants.md` (écrits avant le catalogue v2) ;
- `produits/marges.xlsx` (anciennes marges de 51 à 53 %, sans les 4 nouveaux produits) ;
- `pubs/plan-pub.md` (seuils de pub calculés sur les anciennes marges, échantillon prévu) ;
- les mentions d'échantillons dans le plan 30 jours et dans plusieurs scripts (le fondateur a décidé de ne pas en commander) ;
- `JOURNAL.md` (journal détaillé heure par heure, utile pour l'historique ; ce fichier-ci le résume et le corrige).

---

## 9. Règles de travail (toujours valables)

**Claude ne fait jamais :**
- payer quoi que ce soit ;
- saisir un mot de passe ou des données bancaires ;
- créer un compte au nom du fondateur ;
- publier en son nom sur les réseaux, ou lancer une publicité ;
- supprimer : il archive ou passe en brouillon ;
- retirer le mot de passe de la boutique : c'est le fondateur, en dernier ;
- publier un faux avis, un faux stock, un faux prix barré ou une fausse urgence ;
- utiliser une photo IA qui montre un autre produit que celui livré ;
- affirmer quelque chose de non vérifié sur la santé ou la sécurité des animaux ;
- reproduire une marque, un personnage ou une œuvre protégée.

**Pour le reste :**
- Tout texte juridique est un brouillon « à faire relire ».
- Aucune donnée personnelle du fondateur (pièce d'identité, famille, adresse personnelle) dans le dépôt ni dans ce journal.
- Le fondateur a donné son accord pour toutes les actions réversibles sur la boutique et les fichiers.

---

## 10. Repères techniques

- **Thème publié :** `gid://shopify/OnlineStoreTheme/215160553811`. Modèles `product`, `product.coffret`, `product.toile`, `product.bien-etre`, `page.renoncer`. Bloc du champ prénom : `blocks/personnalisation.liquid`.
- **Menu principal :** `gid://shopify/Menu/353627046227`. Publication « Boutique en ligne » : `gid://shopify/Publication/393297592659`.
- **Produits :**

| Produit | ID |
|---|---|
| Affiche | 15663690842451 |
| Mug « Maman de » | 15663691727187 |
| Coffret affiche + mug | 15663692415315 |
| Toile | 15664476094803 |
| Mug portrait | 15664478650707 |
| Duo de mugs | 15664481141075 |
| Coffret toile + mug | 15664483762515 |
| Bien-être, en brouillon | 15664485957971, 15664486023507, 15664486121811, 15664488874323, 15664489005395, 15664489103699 |
| Gamelle (archivée) | 15664489202003 |

- **Collections :** Personnalisé 713958097235, Bien-être 713958130003.
- **Pages :** Contact `gid://shopify/Page/189479878995`, Renoncer au contrat `gid://shopify/Page/189512679763`. Menu pied de page `gid://shopify/Menu/353627078995`.
- **Variantes Printful :**

| Produit Printful | Produit | Variante(s) |
|---|---|---|
| Affiche 21×30 | 268 | 8947 |
| Mug blanc 11 oz | 19 | 1320 |
| Mug noir | 300 | 9323 |
| Mug intérieur rose | 403 | 12578 |
| Toile 8×10 | 3 | 19293 |

- **Livraison :** profil général `gid://shopify/DeliveryProfile/232525758803`, zone France `gid://shopify/DeliveryZone/749427032403`.

---

## 11. Historique de ce journal

- **21/12/2026, soir :** création du journal de bord après l'audit complet (boutique en direct, dépôt, obligations légales, contre-vérification). Produits Bien-être en brouillon, menu, taille de la toile et description Google du coffret toile + mug corrigés.
- **21/12/2026, fin de soirée :** livrables du « prompt maître » : page de rétractation, pied de page, Shop Pay masqué, bandeau délais, encart toile, documents `operations/`, gabarits d'impression, e-mails de notification (vouvoiement), cartes A5, ajout confidentialité, 21 points de la checklist vérifiés. Carte cadeau bloquée (activation par le fondateur).
- **22/12/2026, nuit :** prix toile et coffret toile, aperçu avant impression partout, accueil refait, 4 collections, FAQ et guide photo, 27 visuels v2 en ligne, 5 nouveaux produits Printful en brouillon, colliers et laisses écartés (fabriqués hors UE), CGV/expédition/remboursement à recoller.
- **22/12/2026, nuit (suite) :** 5 nouveaux produits actifs (12 en vente), tote à 49,90 €, accueil avec photos d'ambiance et bandeau BIENVENUE10, vignettes plus jolies, photo ajoutable sur la fiche produit, modèle de fiche souvenir, politiques et e-mails mis à jour.
- **22/12/2026, nuit (fin) :** nouvelle identité et nouveau logo en ligne, bandana (13 produits), fiches SEO, 71 images remplacées, audit et corrections, campagne, contenu et e-mails prêts, études niches et fournisseurs, bilan.
- **22/12/2026, journée :** 82 images réalistes sans bandeau, bandana porté, tailles d'impression officielles, correction du mug noir.
- **22/12/2026, ouverture :** boutique ouverte par le fondateur. Contrôlé sur le site public : accueil, fiche, prénom, panier et livraison à 0 €. La page de paiement n'a pas pu être ouverte d'ici : à vérifier au téléphone. Reste ouvert dans les pages légales : médiateur non nommé, adresse incomplète et différente d'une page à l'autre, « [agent name] » dans les conditions de service. Ordre conseillé : proches, puis TikTok et Instagram, puis Meta Ads après les premières ventes.
- **22/12/2026, soir, réseaux :** le fondateur a créé les comptes TikTok et Instagram (@atelierpetitetruffe) et publié 2 vidéos. Quatre nouvelles vidéos sont prêtes, avec les photos réalistes du site à la place des animaux dessinés : bandana, chat qui dort, mug « Maman de », photo devenue affiche (`reseaux/videos/n1` à `n4`, calendrier et légendes dans `reseaux/videos/PROCHAINES-VIDEOS.md`). Prix contrôlés sur la boutique. Musique originale, voix déjà enregistrée. La clé ElevenLabs est refusée depuis cette session : pas de nouvelle voix possible tant qu'elle n'est pas remise dans l'environnement.

## 22/12/2026, soir : les 4 prochaines vidéos refaites, avec voix continue et beaucoup plus animées
- Demande du fondateur : **toujours une voix pendant toute la vidéo**, des vidéos qui donnent envie d'acheter, plus animées. À appliquer à toutes les prochaines.
- `n1-bandana` (26,9 s), `n2-chat` (25,7 s), `n3-maman` (26,2 s), `n4-photo` (23,6 s) remplacent la première version (mêmes noms). Légendes et couvertures à jour dans `reseaux/videos/PROCHAINES-VIDEOS.md`.
- Nouveau : `source/vivant.js` anime une seule photo (le chien penche la tête, cligne des yeux, secoue les oreilles ; le chat respire) ; `source/n.js` cale scènes, sous-titres et chocs sur les mots de la voix ; produits découpés de leurs propres photos (`n-photos/*-vide.jpg` et `*-objet.png`), donc sans produit inventé.
- Voix : synthèse libre et gratuite calculée ici (`source/son/voix_locale.py`), car la clé ElevenLabs n'est pas enregistrée dans l'environnement « site ». Si elle y est remise (Paramètres de l'environnement, secrets réseau, hôte `api.elevenlabs.io`, en-tête `xi-api-key`), on peut revenir à la voix de Chloé.
- Vérifié : son à −14 LUFS, voix environ 9,5 dB au-dessus de la musique, phrases reconnues par un logiciel de transcription. **Non vérifié :** personne n'a encore écouté ; l'intonation est à valider par le fondateur.
- Canva (vraies vidéos par IA) : limite mensuelle atteinte, retour le 01/01/2027. Rien n'a été généré ni payé.
- **22/12/2026, après-midi, prix :** à la demande du fondateur (« corrige les prix pour commencer à faire des ventes »), 6 prix baissés dans Shopify : mug photo 32,90 → 29,90 €, toile 59,90 → 54,90 €, bandana 34,90 → 29,90 €, tote 44,90 → 39,90 €, coffret affiche + mug 61,90 → 57,90 €, coffret toile + mug 82,90 → 77,90 €. Fiches, e-mails, légendes et vidéos mis en accord. Règle des 40 % de marge abandonnée pour ces produits ; anciennes fiches dans `boutique/fiches-en-ligne/fiches-avant-baisse-prix-22-12.json`. Détail : `PARALLELE.md`.
- **22/12/2026, après-midi, thème :** encarts des coffrets publiés avec les nouveaux prix, accord du fondateur. Plus aucun ancien prix sur les pages contrôlées du site.

## 22/12/2026, soir : nouvelle voix ElevenLabs et vidéo « On a changé nos prix »
- Le fondateur a trouvé la voix gratuite nulle : **elle est abandonnée**. Il veut ElevenLabs, avec une voix enthousiaste et une vraie dynamique. À appliquer à toutes les prochaines vidéos.
- **Nouveau :** `reseaux/videos/n5-tarifs.mp4` (30 s) annonce les nouveaux prix : bandana 29,90 €, mug photo 29,90 €, toile 54,90 €, coffret affiche + mug 57,90 €, relus dans Shopify le jour même. À publier en premier. Aucun prix barré ni « baisse » annoncée : une réduction affichée obligerait à montrer le prix le plus bas des 30 derniers jours, et les anciens prix n'ont été en ligne que quelques heures.
- **Refaites avec la même voix :** `n1-bandana`, `n2-chat`, `n3-maman`, `n4-photo` (21 à 23 s, plus rythmées). Calendrier et légendes : `reseaux/videos/PROCHAINES-VIDEOS.md`.
- **Comment refaire une voix :** la clé ElevenLabs est dans l'environnement « Default », pas dans « site ». Ouvrir une session dans « Default » et lancer `source/son/voix_eleven.py dire`, puis `monter` depuis n'importe où. Le jeu d'acteur s'écrit entre crochets dans le texte (`[excited]`, `[whispers]`…).
- Vérifié : son à −14 LUFS, voix nettement au-dessus de la musique, phrases reconnues par un logiciel de transcription. **À valider à l'oreille par le fondateur.**

## 22/12/2026, soir : Page Facebook
- Le fondateur crée une Page Facebook. Prêts : `reseaux/facebook/couverture-facebook.png` et `reseaux/facebook/CREER-LA-PAGE.md` (tous les champs, première publication, partage personnel).
- Deux comptes Instagram ont proposé de collaborer (une propriétaire de chiot, une photographe débutante). Aucun produit offert. Photos à utiliser seulement après leur accord écrit, et en les identifiant à chaque publication.
- **Première ambassadrice : accord reçu** pour les réseaux, avec identification à chaque fois. Code −20 % à usage unique créé dans Shopify, aperçus affiche et mug envoyés au fondateur. Photos et code gardés hors du dépôt, qui est public.

## 22/12/2026, soir : comparaison des fournisseurs
- Demande du fondateur. Seule piste sérieuse : **merchOne pour les affiches**, affiche 21×30 entre 10 et 12,40 € livrée au lieu de 15,81 € (deux ports différents trouvés), à confirmer dans un compte merchOne. Mugs : moins de 1,50 € d’écart. Toile, bandana, tote : rien de prouvé. Printful Growth : pas rentable avant une dizaine de ventes par mois, au mieux. **Rien n’est changé.** Détail : `produits/comparaison-fournisseurs-2026-12-22.md`.
- AliExpress depuis l’Europe : des entrepôts existent, mais aucune annonce personnalisée expédiée d’Europe n’a été trouvée (site bloqué d’ici, extraits seulement).

## 23/12/2026
- Publication de Lemon faite le 22/12 par le fondateur. Il préfère **2 Reels le 23/12** : bandana à 12 h, chat à 18 h 30. Suite avancée d’un cran (voir `reseaux/videos/PROCHAINES-VIDEOS.md`).
- **Reel n6 (Lemon) prêt** pour dimanche 27/12, 18 h 30 : 26 s, vraie photo du chien, voix de Chloé (environ 600 crédits ElevenLabs), affiche, cadre, mug, BIENVENUE10. Texte et prise de voix dans `reseaux/videos/source/son/` ; images et vidéo gardées hors du dépôt. À faire par le fondateur : écouter le prénom, envoyer la vidéo à la propriétaire, puis publier.

## 25/12/2026 : les 10 vidéos suivantes (n7 à n16), du 28/12 au 10/01

- **Demande du fondateur :** préparer les 10 prochaines vidéos et donner la description de chacune.
- **Fait :** 10 vidéos verticales 1080 × 1920, de 23 à 30 secondes, avec couvertures : tote brodé, mug « Maman de », toile, mug photo, bandanas, affiche chien et chat, duo de mugs, coffret, grande affiche, adoption. Voix ElevenLabs du début à la fin, une musique différente pour chacune.
- **Où :** `reseaux/videos/n7-tote.mp4` à `n16-adoption.mp4`. Dates, légendes à copier et commentaires à épingler dans `reseaux/videos/PROCHAINES-VIDEOS.md`.
- **Prix** relus dans Shopify le 25/12. Si un prix change, ne plus publier la vidéo concernée.
- **Contrôles :** volume (−14 LUFS), voix au moins 10 dB au-dessus de la musique, textes de la voix relus par reconnaissance vocale, images vérifiées. **Personne n'a encore jugé le ton de la voix à l'oreille :** le fondateur doit écouter avant de publier.
- **Crédits ElevenLabs :** environ 25 800 restants sur 40 000 au 25/12.
- **À penser après le 15/01/2027 :** retirer « Commandes de fin d'année livrées en janvier » des prochaines vidéos et légendes.
- **Rien n'a été publié ni dépensé.** La publication reste au fondateur.

## 25/12/2026, soir : tous les prix baissés, objectif 20 % de marge

- **Demandes du fondateur :** « diminue toute les marge […] a 20% par tout », « fait des prix ultra attractif », « prends les fournisseurs les moins cher du marché ».
- **En ligne et contrôlé sur le site public :** 11 produits, nouveaux prix dans le tableau de la section 3. Marge de 17 à 21 % par vente, avant abonnement Shopify (environ 36 €/mois) et sans publicité. Textes des coffrets, du duo et de la grande affiche, encarts « Pour offrir » et « Dès 20,90 € » de l'accueil mis à jour et publiés. Aucun prix barré.
- **Collection « À offrir à moins de 40 € »** : toile, duo de mugs, tote et grande affiche ajoutés (8 produits).
- **Vidéos n4 et n7 à n16 refaites** avec les nouveaux prix, voix et musique inchangées ; légendes corrigées. **Jeter les versions envoyées avant.** Les vidéos déjà publiées (n1, n2, n3, n5 et ouverture) montrent les anciens prix, plus élevés.
- **Limite :** il reste 4 à 11 € par vente, 2 à 6 € avec BIENVENUE10. **La publicité payante perdrait de l'argent**, et aucune autre remise n'est possible.
- **Le vrai frein mesuré :** 127 visites du 19 au 25/12, dont 5 seulement les 24 et 25. 2 paiements commencés, 0 terminé (peut-être nos propres essais).
- **Fournisseurs :** merchOne est moins cher pour l'affiche, la toile et les coffrets ; Printful reste bon pour les mugs, le bandana et le tote brodé. Détail et prix possibles : `produits/fournisseurs-moins-chers-2026-12-25.md`. **Bloqué par la création du compte merchOne, à faire par le fondateur.**
- **Revenir en arrière :** `boutique/fiches-en-ligne/sauvegarde-avant-baisse-25-12.json`.

## 25/12/2026, nuit : vidéo « Chez Biscuit », dix produits et leurs petits prix (n17)

- **Demande du fondateur :** « fait une vidéo pour annoncer nos produits et nos prix pas cher ».
- **Fait :** `reseaux/videos/n17-chez-biscuit.mp4` (30 s, 1080 × 1920) et sa couverture. Biscuit a ouvert une boutique et il y vend sa tête : mug photo, affiche, bandana, mug « Maman de », tote brodé, puis un mur avec les dix créations et leurs prix, de 20,90 € à 58,90 €. Voix ElevenLabs du début à la fin, musique électro-swing.
- **Date conseillée :** samedi 26/12, 11 h, avant n4 (18 h 30, inchangée). À épingler en haut du profil. Description et commentaire dans `reseaux/videos/PROCHAINES-VIDEOS.md`.
- **Choix :** ni ancien prix, ni prix barré, ni comparaison avec d'autres boutiques. L'affiche souvenir n'y est pas : le ton est trop joyeux pour elle.
- **Contrôles :** les dix prix comparés à Shopify le 25/12, volume −14 LUFS, voix 10 dB au-dessus du reste. La reconnaissance vocale retrouve tous les mots, prix et code compris.
- **Trois relectures indépendantes, puis corrections :** le prix du sac est affiché juste dès le début (un compteur montrait de faux montants), « Même pas trente euros » reste entier à l'écran, Biscuit et les croquettes ne cachent plus le mur de prix, et la fin dit « Ton animal partout » pour qu'on comprenne que c'est l'animal du client sur l'objet.
- **Le ton de la voix n'a pas été jugé à l'oreille :** à écouter avant de publier.
- **Rien n'a été publié.** Environ 800 crédits ElevenLabs utilisés (trois prises), 24 800 restants sur 40 000, aucun achat.

## 26/12/2026 : première demande sérieuse, 4 mugs sur mesure

- **D'où elle vient :** un commentaire sous la vidéo « Chez Biscuit » sur TikTok (242 vues, 8 j'aime en 12 heures), puis un message privé. La personne demande 4 mugs avec un sapin de Noël et le texte « Bonne et heureuse année 2027 ».
- **Préparé :** aperçu à lui envoyer et fichier d'impression dans `designs/mug-bonne-annee/` (script `designs/outils/mug_bonne_annee.py`). Rien n'est imprimé ni commandé.
- **Prix proposé :** 4 × 20,90 € = 83,60 €, livraison incluse. Coût livré estimé : environ 44 € (13,83 € le premier mug, environ 10,10 € chaque mug suivant). Reste environ 27 €, ou 20 € si BIENVENUE10 est utilisé. À vérifier dans Printful avant de confirmer.
- **Délai annoncé :** 6 à 15 jours ouvrés, donc une arrivée en janvier, après le jour de l'An.
- **Ensuite :** attendre son accord écrit sur l'aperçu, faire payer **sur le site uniquement**, et seulement après créer la commande dans Printful.
- **Modèle validé par la personne, qui veut les mugs avant le 5 janvier.** Printful ne peut pas le garantir (2 à 5 jours ouvrés de fabrication, puis jusqu'à 20 jours ouvrés de transport en Europe).
- **Imprimeur express trouvé en France : Mistertee, « MugExpress »** (https://mistertee.fr/mug-personnaliser-livraison-express). Commande validée avant 10 h, livrée par UPS le jour ouvré suivant en France continentale (hors Corse). 14,88 € pièce, port affiché 4,99 €, soit environ 64,50 € les 4. Lu dans des extraits de recherche, le site étant bloqué depuis cette session : prix du port express, date et fermeture de fin d'année à vérifier sur la page avant de promettre.
- **Prix conseillé avec l'express :** 93,60 € (83,60 € + 10 € de livraison express), reste environ 16 €. Sans supplément, il ne resterait qu'environ 7 €.
- **Écarté :** Mon Petit Mug (Lyon), annonce de fermeture du 24 décembre au 3 janvier. **Secours :** Monsieur TSHIRT (Bordeaux) et Cadeaux.com, livrés en 24 h mais plus chers.
- **Moins cher que Mistertee (extraits de recherche, à vérifier dans le panier) :** Tostadora, mug 10,95 € (-15 % annoncés dès 3 articles), express 9,95 € livré le lendemain si commande avant 16 h, mais leur page d'aide le dit temporairement indisponible : environ 47 à 54 € les 4. Leur livraison standard gratuite (3 à 6 jours ouvrables) est trop risquée pour le 5 janvier. Smartphoto : 11,99 € + Colissimo 8,99 €, environ 57 €, livraison annoncée à partir du 31 décembre. Écarté : Antistatik (18 € imprimé, une page annonce une fermeture jusqu'au 4 janvier).
- **Fin : demande abandonnée, très probablement une arnaque.** La personne a refusé la carte sur le site et le virement, a voulu que la commande soit lancée avant d'être payée, puis a insisté pour Lydia et pour obtenir un numéro de téléphone, sans donner d'adresse sur les captures vues. Rien n'a été commandé ni avancé. Conseil donné : signaler et bloquer.
- **Règle pour les prochaines demandes en message privé :** paiement sur le site, adresse de livraison en France demandée dès le début, aucun achat chez l'imprimeur avant que l'argent soit reçu, jamais de numéro, de code ni d'application à installer.
- **À réutiliser :** le dessin « Bonne et heureuse année 2027 » et la liste des imprimeurs express.
