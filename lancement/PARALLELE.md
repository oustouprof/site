# Note de passage entre les deux conversations

Deux conversations Claude travaillent sur Petite Truffe. Ce fichier dit ce que la **deuxième** (branche `claude/practical-ritchie-3l620e`) a fait, pour que la première puisse le reprendre. `JOURNAL-DE-BORD.md` reste tenu par la première.

**Partage :** la première garde le thème, le logo, les couleurs, les images, les fiches en ligne et le journal. La deuxième s'occupe de l'outil de commande, des prix du marché, du test de demande et du calendrier.

**Règle du fondateur (21/12/2026) :** aucune dépense pour acheter des produits. Ni échantillon, ni commande test payée : mode test de Shopify, sans confirmer dans Printful.

## Note de la première conversation, 22/12/2026, après-midi
- Branche `claude/practical-ritchie-3l620e` fusionnée dans `claude/sleepy-johnson-154vq8`. **Merci de repartir de cette version** (scripts d'impression modifiés des deux côtés).
- 82 images des fiches refaites en photos réalistes, sans bandeau « maquette » ni « Printful » (demande du fondateur). Prix et statuts non touchés à ce moment-là.
- **Ensuite, décision du fondateur : bandana remis en vente à 34,90 €** (11 produits actifs). Ne pas le repasser en brouillon. Plaid et housse restent en brouillon.
- Tailles d'impression officielles dans `designs/outils/gabarits.json` : toile 3300 x 3900, plaid 4950 x 6450, bandana 4125 px.

## 25/12/2026 : vidéos n7 à n16
- 10 vidéos prêtes, à publier du 28/12 au 10/01, avec légendes dans `reseaux/videos/PROCHAINES-VIDEOS.md`. **Ne pas changer ces prix sans prévenir**, ils sont dits ou affichés dans les vidéos.

## 22/12/2026, soir : Page Facebook
- Couverture et textes prêts dans `reseaux/facebook/`. Deux collaborations Instagram en discussion, la première a dit oui le 22/12 pour les réseaux, avec identification. Son code −20 % est créé dans Shopify (une seule utilisation, non cumulable) : ne pas l'écrire dans ce dépôt public. Ses aperçus sont envoyés au fondateur, ses photos restent hors du dépôt.

## 21/12/2026, soir : outil de commande
- Nouveau : `designs/outils/preparer_commande.py`, `rendu_svg.py`, `requirements.txt`, `test_preparer_commande.py`.
- Corrigé dans `petite_truffe_designs.py` et `plaid_designs.py` :
  - les polices étaient cherchées dans un dossier temporaire de l'autre session, et cairosvg pouvait imprimer le prénom dans une mauvaise police en affichant « OK ». Le rendu passe maintenant par resvg avec les polices du dépôt. **À installer : `pip install -r designs/outils/requirements.txt`** ;
  - « COEUR » et « coeur » deviennent « CŒUR » et « cœur » sur les designs imprimés ;
  - photos HEIC, couleurs iPhone converties, images transparentes sur fond blanc.

## À reprendre par la première conversation
- **Images des fiches :** les modèles 2 et 3 (affiches, toile, mug portrait, housse, plaid, coffrets) montrent encore « COEUR » / « coeur ». Les régénérer pour qu'elles correspondent à ce qui est imprimé.
- **Politique en ligne « Conditions de service »** (modèle Shopify, vue le 21/12) : générique, elle peut faire doublon avec les CGV ou les contredire. À comparer, puis au fondateur de décider.
- **Commande test :** l'étape 5.7 du journal demande de payer avec sa propre carte. À remplacer par la version gratuite ci-dessous.

## Commande test sans rien payer (vérifié dans les pages d'aide le 21/12/2026)
1. Shopify > Paramètres > Paiements : activer la passerelle de paiement test (« Bogus Gateway »). Elle demande un forfait payant et qu'aucun autre fournisseur de paiement par carte ne soit actif. Boutique fermée par mot de passe pendant le test.
2. Passer la commande sur la boutique avec BIENVENUE10 et une photo. Numéro de carte : 1 (paiement accepté), 2 (refusé), 3 (panne). Rien n'est débité.
3. Dans la commande : vérifier le prénom, le lien « Photo », la livraison à 0 €, la remise et l'e-mail.
4. Lancer `preparer_commande.py`, puis créer la commande dans Printful et cliquer sur **Save** (elle reste « On hold »), **jamais sur Submit order**. Printful ne débite que les commandes envoyées en production. Vérifier la taille du fichier et, s'il s'affiche, le coût. Annuler ensuite.
5. **Désactiver la passerelle test** avant d'ouvrir.

Limite : ce test ne prouve ni que le vrai paiement marche, ni la qualité d'impression. Personne n'aura vu le produit avant le premier client.

Sources : https://help.shopify.com/en/manual/checkout-settings/test-orders · https://support.printful.com/hc/en-us/articles/41396588859281 · https://support.printful.com/hc/en-us/articles/41396667239057

## 21/12/2026, 22 h 30 (heure de Paris) : prix, thème et images mis en ligne

Le fondateur a demandé une boutique prête et tout le nécessaire pour TikTok et Instagram. **À lire avant de modifier la boutique : les valeurs ci-dessous sont en ligne.**

**Prix** (étude et sources : `produits/etude-prix-marche-2026-12.md`)
- Affiche 34,90 · affiche 30×40 44,90 · souvenir 34,90 / 44,90 · mug « Maman de » 29,90 · mug photo 32,90 · duo 54,90 · toile 59,90 · tote 44,90 · coffret affiche + mug 61,90 · coffret toile + mug 82,90.
- Plaid, housse et bandana : passés en **brouillon** (prix trop hauts pour le marché). Il reste 10 produits actifs.
- Sauvegarde avant / après des fiches : `boutique/fiches-en-ligne/fiches-apres-baisse-prix-21-12.json`.

**Fiches**
- Modèles nommés dans le choix (« 1 · Arche »…) ; taxes décochées sur toutes les variantes.
- Descriptions : « cœur », lien CGV corrigé, délai « jusqu'à 20 jours ouvrés en période chargée », relance de l'aperçu identique à la FAQ, prix cités à jour.
- 62 images remplacées : « CŒUR » sur les modèles, mug portrait montré en blanc intérieur rose.

**Pages et collections** : FAQ et Contact mises à jour (produits retirés enlevés, e-mail cliquable) ; descriptions de 5 collections et 3 titres Google.

**Thème publié** : nouvel ordre de l'accueil (produits juste après la bannière), « Dès 29,90 € », texte de la page d'attente (usage de l'e-mail), mentions du panier (« Livraison incluse… TVA non applicable »), ajout rapide coupé, bouton d'achat fixe qui vérifie le prénom, « Vous aimerez aussi » sans le produit affiché.

**Pas possible depuis l'outil** : masquer les collections « Bien-être » et « Page d'accueil » (dépublication bloquée) ; supprimer le tarif « Standard » à 7,99 €. À faire à la main.

**Documents** : e-mails, pubs, calendrier et procédures repassés aux nouveaux prix. Commande test : total attendu **58,32 €**.

## 21/12/2026, 22 h 45 (heure de Paris) : kit TikTok et Instagram

Rien n'est créé ni publié sur les réseaux : le fondateur crée les comptes.

- **Tout est dans `reseaux/`.** Commencer par `reseaux/LISEZ-MOI.md` (quoi publier, jour par jour, avec les légendes) et `reseaux/textes/PROFILS.md` (pseudo, bios, création des comptes, réponses types).
- Pseudo conseillé : `atelierpetitetruffe` (disponibilité à vérifier dans les applications). Nom affiché : « Petite Truffe · chien & chat ».
- Contenu : 2 photos de profil, 5 couvertures « à la une », 8 vidéos sonorisées de 8 à 13 s, 3 carrousels, 6 posts, 12 stories. Tout est dessiné et marqué « maquette » ou « exemple illustré ».
- Page privée pour téléphone : construite par `reseaux/page/construire.py` à partir de `modele.html` et `kit.json`.
- **Tant que le mot de passe est actif** : bios « ouverture bientôt », pas de lien, pas de code, pas de carrousel 02, pas de stories 01 et 05.
- **Ouverture aux ventes** : pas possible le 22/12. Il manque le paiement (donc en pratique le SIRET), le médiateur, les pages légales complétées, le tarif « Standard » à supprimer et la commande test. La page d'attente recueille déjà les e-mails.
- Visuels à ne plus utiliser : `pubs/visuels-bienvenue10/02-housse-*` et `03-plaid-*` (produits en brouillon).

## 22/12/2026 : ouvrir avant le SIRET, à confirmer
- L'aide de Shopify pour la France (extraits de recherche, page non ouverte) dit de choisir le type « Particulier » quand on n'a pas de SIRET. Le point est donc « à confirmer par écrit auprès du support », pas « impossible ».
- Les trois messages à envoyer (Shopify, PayPal, médiateur CM2C) sont dans la page privée, avec un bouton Copier (`reseaux/page/construire.py`).
- Rappel : le début d'activité et la mention provisoire à la place du SIRET sur les factures et les pages légales restent à faire confirmer.

## 22/12/2026 : du son dans les 8 vidéos
- Chaque vidéo a maintenant sa musique et ses bruitages, calés sur les gestes à l'écran. L'image n'a pas changé, la durée non plus, et la musique boucle.
- **Deuxième version le même jour, à la demande du fondateur : musiques plus rythmées et plus actuelles** (batterie électronique, basse, montée puis reprise du beat sur le moment fort de l'image). La première version, plus douce, reste dans l'historique du dépôt (commit « musique et bruitages originaux »).
- Chansons connues : non. Les licences de TikTok ne couvrent pas l'usage commercial ; seuls les « Sons commerciaux » de l'application sont autorisés pour la boutique.
- Tout est original : notes écrites pour la boutique, bruitages calculés. Instruments : banque FluidR3 GM (licence MIT). Aucun achat, aucun crédit utilisé, aucun morceau existant.
- Recette : `reseaux/videos/source/son/` (`morceaux.py` pour les musiques, `prod.py` pour la batterie et les synthés, `sonoriser.py` pour refaire le son, `controle.py` pour les mesures).
- Relu par quatre relecteurs automatiques (harmonie, qualité du son, ressemblances, calage) ; deux passages qui rappelaient des thèmes connus ont été réécrits.
- Contrôlé par mesures seulement (volume -14 LUFS, crêtes sous -2 dB, calage sur l'image). **Personne n'a encore écouté : le fondateur doit le faire avant de publier.**
- À la publication : garder le son de la vidéo, ne pas ajouter de chanson.

## 22/12/2026 : fin de vente dans les 8 vidéos (demande du fondateur)
- Chaque vidéo finit par 4 à 5 secondes de vente : titre, produit, prix, « livraison incluse en France », « Commande sur atelierpetitetruffe.fr », « En ce moment : −10 % pour les nouveaux clients », code BIENVENUE10. L'adresse du site est aussi affichée pendant toute la vidéo.
- Vérifié dans Shopify le 22/12 : code actif, −10 %, une fois par client, sans date de fin ; mug « Maman de » 29,90 €, affiche 21 × 30 cm 34,90 €. **Si un prix ou le code change, il faut refaire les vidéos** : `reseaux/videos/source/fin.js`, puis `rendu.cjs video <page>.html#vente`, puis `son/sonoriser.py`.
- **À publier seulement quand la boutique est ouverte et peut encaisser.** Avant : dossier `reseaux/videos/sans-offre/` (mêmes vidéos, sans prix, site ni code). Exception : `v5-bientot.mp4`, qui dit « bientôt » et « dès l'ouverture ».
- « Livraison incluse » suppose que le tarif « Standard » à 7,99 € est supprimé avant l'ouverture (toujours à faire à la main).
- La phrase « Commandes de fin d'année livrées en janvier » est écrite dans les vidéos : à retirer après le 15/01/2027.
- Légendes : la phrase d'achat avec le code est ajoutée aux vidéos ; une légende sans offre existe pour la période fermée.

## 22/12/2026 : une voix dit l'offre à la fin des 8 vidéos (demande du fondateur)
- Voix « Chloé » d'ElevenLabs, forfait Starter du fondateur (usage commercial autorisé). Phrase : « Commande le sien / son affiche / ta préférée sur atelierpetitetruffe.fr ! En ce moment, moins 10 % pour les nouveaux clients, avec le code BIENVENUE10. » `v5-bientot` dit « Bientôt sur… Dès l'ouverture… ».
- La page de vente dure maintenant 8 à 9 secondes : l'adresse et le code arrivent quand la voix les dit, et la musique baisse sous la voix. Vidéos de 16,6 à 21,7 secondes.
- Technique : `reseaux/videos/source/son/voix.py` (recréer une phrase), `son/voix/` (fichiers), `voix.js` (instants). La clé n'est ni dans le dépôt ni dans le code : elle est enregistrée dans l'environnement « Default » de Claude Code, et `.env` est ignoré par Git.
- Les versions sans offre n'ont pas de voix. Si le code, l'adresse ou les conditions changent, il faut recréer la voix.

## 22/12/2026, nuit : reel Instagram du matin de l'ouverture
- Nouveau : `reseaux/videos/reel-ouverture.mp4` (22,4 s, voix de Chloé du début à la fin), sa couverture et `reel-ouverture-legende.txt`. Source : `reseaux/videos/source/reel-ouverture.html`, musique `reel_ouverture()` dans `son/morceaux.py`, voix `son/voix/reel.mp3`.
- Message : « 1 000 photos de lui, 0 au mur ? », puis affiche 34,90 €, mug photo 32,90 €, toile 59,90 €, aperçu à valider, « On ouvre aujourd'hui, cet après-midi », adresse, BIENVENUE10, « Enregistre ce reel ».
- **À publier seulement si la boutique ouvre l'après-midi même avec un paiement qui marche.** Relevé cette nuit dans Shopify : mot de passe actif, paiement pas encore opérationnel, 5 politiques encore en « Brouillon » avec environ 89 crochets, tarif de livraison « Standard » à 7,99 € encore actif alors que tout annonce « livraison incluse ».
- Erreur vue sur la fiche « Grande affiche 30 × 40 » : elle dit que l'affiche 21 × 30 est à 39,90 €, alors qu'elle est à 34,90 €. Pas corrigé d'ici.
- Règle Instagram (décembre 2026) : une voix artificielle réaliste doit porter l'étiquette IA, sinon le reel est moins recommandé. Valable pour toutes les vidéos avec la voix.

## 22/12/2026, nuit : relier les produits à Printful (demande du fondateur)
- **Pas encore relié : il manque la clé du compte Printful**, que seul le fondateur peut créer. Tout est prêt dans `printful/` (script, 25 fichiers provisoires, essai 10/10 contre un faux Printful). Mode d'emploi : `printful/LISEZ-MOI.md`.
- 25 variantes de 7 produits seront reliées. Les 2 coffrets et le duo (15 variantes) resteront à la main : deux articles dans un seul produit.
- **Correction sur la livraison :** la caisse utilise les tarifs du marché France, où il n'y a que « Livraison standard (incluse) » à 0 € (Express est inactif). Le « Standard » à 7,99 € est dans l'ancien profil de livraison, que Shopify dit ne plus utiliser à la caisse. Ce n'est donc plus un point bloquant ; à confirmer pendant la commande test.
- Modifié dans Shopify : ce tarif à 0 € couvre maintenant aussi le lieu « Printful ».
- Paiement : Shop Pay, Apple Pay et Google Pay apparaissent maintenant comme actifs. État du compte de paiement non visible d'ici.

## 22/12/2026, midi : pages légales remplies (demande du fondateur)
- **Nouveau dossier `boutique/politiques-pretes/`** (voir son `LISEZ-MOI.md` : valeurs, sources, points à trancher). Il remplace `politiques-a-coller/`. Plus aucun crochet : seules restent les valeurs que le fondateur est seul à connaître (nom, adresse, téléphone, SIRET, greffe, médiateur).
- **Page privée « Pages légales Petite Truffe »** : il tape ses informations une fois, puis copie chaque page. Rien n'arrive dans le dépôt ni chez Claude. **Rien n'est encore collé dans Shopify.**
- Corrigé au passage : adresse de Shopify périmée, article L216-2 au lieu de L216-4, mention de TVA valable aussi en 2027, produits retirés de la vente enlevés des textes.
- Choix faits, à faire relire : livraison au plus tard 25 jours ouvrés, photos gardées 6 mois au plus, réexpédition payante seulement avec l'accord du client.
- **À trancher par le fondateur :** la règle « sans réponse à l'aperçu, on imprime » (CGV 4.4, fiches, FAQ) peut être jugée abusive. Plus sûr : annuler et rembourser.
- **Reste à faire :** médiateur, bannière cookies, notice européenne « Garantie légale » à afficher (règlement (UE) 2025/1960), fiches produit à compléter avec le fabricant une fois l'adresse publique en ligne.
- **Suite, 12 h 30 :** le fondateur a reçu un numéro SIREN (validé par l'INSEE le 21/12/2026). Le greffe doit encore valider, et le SIRET reste à relever. La page accepte maintenant un SIREN seul, avec « inscription au RCS et au RNE en cours ». Les valeurs ne sont pas dans le dépôt (public).
- **À vérifier par le fondateur :** l'adresse de la boutique dans Shopify (Paramètres > Général) est différente de l'adresse déclarée de l'entreprise. Elle doit correspondre pour le paiement.

## 22/12/2026, après-midi : marges recalculées, livraison offerte
Prix Printful et port relus en direct ; 1 € = 1,0707 $ (BCE, 21/12) ; TVA à 20 % ; Shopify 1,5 % + 0,25 € ; cotisations 12,4 %. Hors abonnement, publicité et impôt. Toujours pas confirmé par une vraie facture.

| Produit | Prix | Coût livré | Reste | Reste avec BIENVENUE10 |
|---|---|---|---|---|
| Mug « Maman de » | 29,90 € | 13,83 € | 11,66 € (39 %) | 9,09 € (34 %) |
| Mug photo | 32,90 € | 15,13 € | 12,95 € (39 %) | 10,11 € (34 %) |
| Affiche 21×30 | 34,90 € | 15,81 € | 13,98 € (40 %) | 10,98 € (35 %) |
| Affiche 30×40 | 44,90 € | 19,31 € | 19,10 € (43 %) | 15,23 € (38 %) |
| Tote brodé | 44,90 € | 20,31 € | 18,10 € (40 %) | 14,23 € (35 %) |
| Duo de mugs | 54,90 € | 23,92 € | 23,10 € (42 %) | 18,37 € (37 %) |
| Toile 20×25 | 59,90 € | 25,33 € | 25,99 € (43 %) | 20,84 € (39 %) |
| Coffret affiche + mug | 61,90 € | 29,64 € | 23,40 € (38 %) | 18,07 € (32 %) |
| Coffret toile + mug | 82,90 € | 39,16 € | 31,97 € (39 %) | 24,83 € (33 %) |

- Le mug blanc coûte maintenant 6,95 $ (6,07 $ dans les anciens tableaux). Quatre produits passent juste sous la règle des 40 %.
- État de la boutique relevé ce midi : mot de passe actif, 0 commande, paiement qui semble activé (à confirmer à l'écran), tarif « Standard » à 7,99 € encore affiché à côté de la livraison gratuite.
- Politiques collées par le fondateur, à compléter : code postal et ville, SIREN, médiateur, mentions légales (version de Shopify en ligne), ajout photos à la confidentialité.

## 22/12/2026, après-midi : tarif de livraison à 7,99 € supprimé (accord du fondateur)
- Supprimé du « Profil général » : « Standard » à 7,99 €, avec sa variante gratuite dès 65 €. Il reste « Livraison standard (incluse) » à 0 € (active) et « Express » à 10,99 € (inactif). Pour le recréer : zone France, 7,99 €, gratuit dès 65 €.
- **Correction de la note précédente :** ce tarif n'était sans doute pas montré aux clients. La boutique utilise la livraison par **marché**. Le marché France n'a qu'une option active : « Livraison standard (incluse) » à 0 €. **Pour changer la livraison au paiement, modifier le marché France (`marketUpdate`), pas le profil.**
- À confirmer à l'écran pendant la commande test.

## 22/12/2026, après-midi : rattacher les articles à Printful (demande du fondateur, PAS ENCORE FAIT)
- **Constat :** l'application Printful est installée et son lieu d'expédition existe dans Shopify, mais aucune variante n'y est rattachée. La carte bancaire est enregistrée dans Printful.
- **Prêt :** `designs/outils/relier_printful.py` (mode essai par défaut, testé seulement sur un faux serveur) et 5 images « À REMPLACER » dans `designs/printful-a-remplacer/`. 7 articles, 25 variantes.
- **Pas rattachables ainsi :** les 2 coffrets et le duo de mugs (deux objets pour un seul article). Leurs commandes restent à créer à la main.
- **Il manque :** une clé Printful « A single store », droit `sync_products` seulement (aucun droit sur les commandes), enregistrée en secret réseau pour `api.printful.com`.
- **Avant de rattacher :** validation des commandes sur « Manual » dans Printful, confirmée par le fondateur. Sinon l'image « À REMPLACER » pourrait partir à l'impression.
- **Ordre prévu :** un seul article d'abord (`PT-MUG-11-M1`), contrôle du stock et de la livraison dans Shopify, puis les autres.
- Effet attendu : la commande arrive toute seule dans Printful en brouillon (client, adresse, bon produit). Il reste à remplacer l'image et à cliquer sur « Submit order ».

### Suite du 22/12 : clé Printful enregistrée, mais la boutique Shopify n'est pas dans ce compte Printful
- La clé fonctionne. Le compte Printful qu'elle ouvre contient une seule boutique, de type « native » (commande manuelle), 0 article, 0 commande. Aucune boutique Shopify.
- Côté Shopify, l'application Printful et son lieu d'expédition existent depuis le 21/12. Deux explications possibles : connexion pas terminée, ou boutique reliée à un autre compte Printful. À vérifier par le fondateur (la carte bancaire est peut-être aussi sur l'autre compte).
- La clé a plus de droits que demandé (commandes comprises, accès au compte entier). Ne l'utiliser que pour les produits : ne jamais créer ni confirmer de commande avec.
- `relier_printful.py` cherche maintenant tout seul la boutique Shopify du compte et s'arrête s'il n'y en a pas. Rien n'a été modifié dans Printful ni dans Shopify.

### 22/12, début d'après-midi : le fondateur veut ouvrir avec des commandes faites à la main
- C'est possible : la boutique manuelle « Boutique de Amine » de Printful sert exactement à ça. Le rattachement automatique peut attendre.
- L'application Printful a créé aujourd'hui l'article « White glossy mug » (en anglais, 6,16 à 10,65 €, donc au prix coûtant). **Mis en brouillon**, pas supprimé. Il était actif et publié.
- Les 10 articles vendus sont disponibles et leurs produits Printful sont en stock en Europe. Outil `preparer_commande.py` revérifié (mug, affiche, tote).
- Restent au fondateur avant de retirer le mot de passe : mentions légales (encore l'adresse de Senlis, sans SIREN), code postal et ville dans l'adresse des politiques, médiateur (CGV vides à cet endroit), adresse dans Paramètres > Général, paiement hors mode test, puis une commande test.

## 22/12/2026, après-midi : vidéo « C'est ouvert ! » (demande du fondateur)
- `reseaux/videos/annonce-ouverture.mp4` (30 s, voix Chloé, musique originale), avec couverture et légende TikTok/Instagram. Contenu : produits et prix, étapes, livraison gratuite en France métropolitaine, BIENVENUE10, adresse. Sources : `videos/source/annonce-ouverture.html`, `personnages.js` (Biscuit et Caramel animés), `carte-france.js`.
- À publier seulement quand le mot de passe est retiré et le paiement testé. Valable jusqu'à la mi-janvier (« commandes de fin d'année livrées en janvier »).
- Prix, code et marché revérifiés dans Shopify le 22/12.
- **Erreur corrigée :** les images `pieces/affiche-*.png` (personne qui tient l'affiche) montrent la **30 × 40 cm** (44,90 €). Avec le prix 34,90 €, utiliser `pieces/affiche21-*.png`. Corrigé dans `reel-ouverture.mp4`. Corrigé aussi le même jour dans `v2-photo-affiche-chien`, `v2-photo-affiche-chat` et `v6-etapes` (versions avec et sans offre) : image refaite, son inchangé. Pièces : `videos/source/affiche21-pieces.py`.
- Voix enregistrée depuis l'environnement « Default » (la clé ElevenLabs y est) : environ 480 crédits.

## 22/12/2026, soir : 4 vidéos avec les photos réalistes
- Comptes créés, 2 vidéos déjà publiées par le fondateur : ne pas refaire les anciennes.
- Nouveau : `reseaux/videos/n1-bandana`, `n2-chat`, `n3-maman`, `n4-photo` (.mp4 et couverture), plan et légendes dans `PROCHAINES-VIDEOS.md`.
- Recette : `source/n.js` (moteur), `source/n*.html` (scènes), `source/n-photos/`, `source/son/morceaux_n.py` (musique).
- Le mug « Papa de » se vend seulement en duo (54,90 €) : ne pas l'annoncer seul.
- La clé ElevenLabs répond « Invalid API key » depuis cette session.
- **Refaites le soir même** (mêmes noms) : voix continue (`source/son/voix_locale.py`, voix libre), animaux animés (`source/vivant.js`), instants de la voix dans `source/voix-n.js`. Le fondateur veut une voix pendant toute la vidéo, toujours.

## 22/12/2026, après-midi : 6 prix baissés (demande du fondateur)
| Article | Avant | Maintenant | Il reste | Avec BIENVENUE10 |
|---|---|---|---|---|
| Mug portrait (`mug-portrait-animal`) | 32,90 € | **29,90 €** | 10,36 € | 7,79 € |
| Bandana (`bandana-personnalise`) | 34,90 € | **29,90 €** | 8,70 € | 6,13 € |
| Tote (`tote-bag-brode-maman-de`) | 44,90 € | **39,90 €** | 13,79 € | 10,36 € |
| Toile (`toile-portrait-animal`) | 59,90 € | **54,90 €** | 21,69 € | 16,96 € |
| Coffret affiche + mug (`coffret-affiche-mug`) | 61,90 € | **57,90 €** | 19,96 € | 14,98 € |
| Coffret toile + mug (`coffret-toile-mug`) | 82,90 € | **77,90 €** | 27,66 € | 20,95 € |
- Inchangés : mug « Maman de » 29,90 €, affiches 34,90 / 44,90 €, duo 54,90 €. Aucun prix barré.
- **En ligne et contrôlé sur le site public :** prix des 6 articles, textes des 2 coffrets (économie de 6,90 €), et l'affiche 30 × 40 qui annonçait encore la petite à 39,90 € (34,90 €).
- **Encart « Pour offrir » en ligne** (accord du fondateur le 22/12) : 57,90 € au lieu de 64,80 € ; 77,90 € au lieu de 84,80 € (modèles `product.cadeau` et `product.toile`). La publication a d'abord été refusée car `templates/index.json` avait changé côté Shopify : `rebase` du thème, contrôle que l'accueil était identique à celui en ligne, puis publication. Ne pas utiliser `force`.
- Vidéos `n1-bandana`, `annonce-ouverture` et `reel-ouverture` : image refaite avec les nouveaux prix, son identique. Légendes, kit, e-mails et documents mis en accord.
- **Attention :** bandana et mug photo laissent 6 à 8 € avec le code : pas de publicité payante dessus, pas d'autre remise.
- Revenir en arrière : colonne « Avant » et `boutique/fiches-en-ligne/fiches-avant-baisse-prix-22-12.json`.

## 22/12/2026, soir : voix ElevenLabs enthousiaste pour n1 à n5
- `source/son/voix_eleven.py` remplace `voix_locale.py` (voix gratuite refusée par le fondateur). Prises brutes dans `source/son/voix/brut/` (graines 7 et 21), prise retenue dans `PRISE`.
- `n5-tarifs` : prix écrits dans `source/n5-tarifs.html` et dans le texte de la voix. Si un prix change, refaire les deux.
- `n.js` accepte maintenant des instants calculés sur la voix (`t:()=>…`, `couv:()=>…`) et cache le sous-titre quand un prix géant s'affiche.

## 25/12/2026, soir : prix baissés partout (objectif 20 % de marge)
- **Tous les prix plus haut dans ce fichier sont dépassés.** En ligne : mug « Maman de » 20,90 · mug photo 22,90 · affiche 23,90 · affiche 30×40 29,90 · souvenir 23,90 / 29,90 · bandana 24,90 · tote 29,90 · duo 36,90 · toile 38,90 · coffret affiche + mug 43,90 · coffret toile + mug 58,90.
- Pas d'autre remise ni de publicité payante à ces prix. Suite : `produits/fournisseurs-moins-chers-2026-12-25.md`.
