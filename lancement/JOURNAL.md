# Journal de la nuit (heure de Paris)

## 04:24 Phase 0 : état des lieux
- Dossier de travail : `lancement/`, dans le dépôt `oustouprof/site` (privé), sur la branche `claude/sleepy-johnson-154vq8`, pas sur `main`. Le site Cloudflare ne publie que `public/`, donc `lancement/` n'est jamais mis en ligne.
- **Shopify : inaccessible.** Le connecteur Shopify demande une nouvelle connexion (OAuth) que je ne peux pas faire à ta place. Décision : tout est préparé en fichiers (CSV d'import produits, textes des sections, traductions, guide pas à pas), plus une consigne prête à coller dans une session Claude une fois Shopify reconnecté. Aucun produit de rangement n'a été modifié.
- Canva : connecté, mais aucun kit de marque.
- vidIQ (génération vidéo / voix off) : pas utilisé, parce que ces outils consomment des crédits.
- Gmail : pas utilisé (règle : ne contacter personne).
- Local : Python, Pillow, openpyxl, cairosvg (installé), ImageMagick, polices Inter / DejaVu / Liberation.
- Il est 04:24 : il reste environ 2 h avant le rapport (6h30). Décision : faire travailler des agents en parallèle (recherche fournisseurs, concurrents, juridique, marque, contenus, e-mails), puis une 2e vague (marges, designs, boutique, pubs, plan 30 jours), puis un contrôle qualité.

## 04:30 Décisions de cadrage (réversibles)
- Nom de marque retenu : **Petite Truffe** (la « truffe » désigne le nez du chien comme celui du chat). Les autres propositions sont dans `marque/noms.md`. Disponibilité **non vérifiée** (INPI, domaine, réseaux).
- Palette : terracotta `#C8623E`, vert sauge `#7C9A82`, crème `#F7F1E8`, encre `#2B2622`.
- Piliers de contenu : P1 Transformation (photo → produit), P2 Vie d'animal et humour, P3 Coulisses et personnalisation, P4 Idées cadeaux et moments.

## 04:40 Lancement du travail en parallèle
- Message reçu : accord pour toutes les actions réversibles, sans confirmation. Les règles absolues restent valables.
- Shopify : nouvel essai de connexion à 04:38, refusé (il faut se reconnecter). Je réessaierai avant le rapport.
- Polices libres (licence OFL) téléchargées depuis npm : Fraunces (titres) et Caveat (manuscrite). Inter est déjà installée.
- Vague 1 lancée (8 agents) : Gelato, Printful, concurrents, juridique, marque, scripts 01-15, scripts 16-30 avec profils, créateurs et saisonnalité, e-mails.
- Vague 2 prévue après les relevés fournisseurs : marges et sélection, puis designs, boutique, pubs, Canva, plan 30 jours.
- Contrôle qualité en 2 passes (chiffres, puis conformité et langue).

## 04:40 Phases 1 et 2 : produits, marges et marque terminés
- **Blocage réseau** : les réglages réseau de cette session refusent gelato.com, printful.com, apps.shopify.com et shopify.com (refus du proxy, pas un CAPTCHA). Les relevés viennent donc des extraits de pages officielles donnés par le moteur de recherche, et ils sont marqués « à vérifier ». Beaucoup de prix Printful n'existent qu'en USD : ils sont comptés à parité (1 USD = 1 €) par prudence.
- **Décision (réversible)** : fournisseur unique **Printful** au lancement. C'est le seul dont toute la gamme visée est confirmée, l'app est sans abonnement et les colis peuvent être groupés. Gelato reste l'option de repli pour le mug et l'affiche (moins chers, avec un outil de personnalisation par photo).
- **Décision (réversible)** : avec les règles de marge (≥ 40 % et ≥ 10 €), TVA non récupérable et livraison incluse, **seuls passent** l'affiche portrait 21 x 30 (39,90 €), le mug « Maman de [prénom] » (32,90 €) et le coffret affiche + mug (70,90 €). Plaid, coussin, bandana, gamelle et tote bag sont écartés **provisoirement** : leurs coûts sont estimés et le classeur recalcule tout dès qu'on y saisit les vrais prix. Le plaid redevient viable à 59,90 € si son coût livré TTC est ≤ 27,06 €.
- Conséquence : l'affiche remplace le plaid comme produit d'appel. Un nouvel agent adapte les 30 scripts, les accroches, la saisonnalité et les e-mails à cette gamme.
- BIENVENUE10 : la marge reste ≥ 30 % après remise sur les 3 produits. Le code n'est pas créé (Shopify n'est pas connecté) ; à activer après la vérification des coûts réels.
- Marque : Petite Truffe ; logo, icône et favicons générés et contrôlés à l'œil. Profil de marque, noms et kit de marque rédigés.
- Concurrents (5), juridique (6 pages + vérifications), e-mails (8 fichiers), 30 scripts, accroches A/B, profils, programme créateurs et saisonnalité : rédigés.
- Vague 2 en cours : designs, boutique, pubs, Canva, plan 30 jours.

## 04:47 Phases 3, 4, 6 et 8 : designs, boutique, contenus et pubs livrés
- Designs : 3 modèles pour l'affiche (arche, médaillon, géométrique) et 3 pour le mug (classique, badge et pattes, étoiles), en SVG modifiable, PNG d'impression (affiche 2480 x 3543 px, mug 2700 x 1050 px) et aperçus marqués « Visuel de design ». Contrôle à l'œil fait : rien ne déborde.
- Personnalisation : Printful ne gère sur Shopify ni la photo du client ni la saisie du prénom. Décision : champ « Prénom de l'animal » sur la fiche produit (snippet Liquid fourni) et photo envoyée par e-mail après la commande. Une app payante pourra automatiser plus tard (non installée : elle coûte de l'argent).
- Boutique : CSV d'import (3 produits en brouillon, sans prix barré), fiches, collections, page d'accueil section par section, traductions, guide d'import, consigne à coller dans une session Claude une fois Shopify reconnecté.
- Canva : 3 modèles en brouillon (couverture vidéo, « Comment ça marche », bannière). Le texte « fabriqué en Europe » y est à confirmer.
- Pubs : plan préparé, rien n'a été lancé.
- Extras lancés : une maquette HTML de l'accueil et de la fiche produit, avec captures mobile et ordinateur (le vrai thème ne peut pas être capturé cette nuit), et un kit plaid optionnel, à activer seulement si son coût réel le permet.
- Contrôle qualité n°1 (chiffres) en cours.

## 05:10 Phases 5, 7 et 9 : juridique, e-mails et contrôle qualité
- Juridique (phase 5) : 6 pages en brouillon, plus un fichier de vérifications sourcées. Points importants trouvés : l'exception de rétractation (L221-28 3°) s'interprète strictement ; un **lien « Renoncer au contrat ici » est obligatoire depuis le 19/06/2026** ; un **médiateur de la consommation** est obligatoire (adhésion payante, non souscrite) ; la franchise de TVA est à 85 000 € pour la vente de biens (la réforme à 25 000 € a été abandonnée). Le texte officiel exact est à recopier depuis Légifrance (le site était bloqué cette nuit).
- E-mails (phase 7) : bienvenue (3), panier abandonné (2), après achat (1), demande de photo (1), plus le README de configuration. BIENVENUE10 n'est **pas créé** (Shopify n'est pas connecté) ; la règle des 30 % après remise est respectée sur les 3 produits.
- Contrôle qualité (phase 9) en 3 passes :
  1. **Chiffres** : 5 incohérences corrigées. Exemples : le coffret passe sous les 40 % avec des frais de paiement à 2,9 %, et le budget des créateurs n'était pas compté hors des 150 €.
  2. **Conformité et langue** : 9 règles sur 10 respectées, la 10e (les chiffres) est à surveiller.
  3. **Vérification finale** : descriptions des modèles alignées sur les vrais designs, prénom limité à 14 caractères partout, plan 30 jours recalé sur les scripts adaptés, légendes du mug corrigées (le mug n'a pas de photo).
- Corrections faites ensuite par moi :
  - phrase « 70,90 € toute l'année » retirée (elle aurait empêché une offre saisonnière ou un changement de prix) ;
  - captures de la maquette régénérées ;
  - modèles Canva corrigés (ordre des étapes, mention « fabriqué en Europe » non vérifiée retirée).
- Shopify : dernier essai de connexion vers 05h10, toujours refusé.
- Rapport du matin écrit : `rapport/RAPPORT_MATIN.md`.

## 21/12 10:40 Reconnexion de Shopify
- Shopify a été reconnecté, mais à la boutique « Ma boutique » (3ma60i-76) : en essai, 0 produit, thème Horizon. Elle ne contient ni « Nid Rangé », ni le thème Stillwell House, ni les produits de rangement. Rien n'y a été modifié (lecture seulement).
- Sur décision du propriétaire : cette boutique a été déconnectée de Claude pour se connecter à celle de « Nid Rangé ». J'attends la nouvelle autorisation pour appliquer `boutique/APPLIQUER-AVEC-CLAUDE.md`.

## 21/12/2026, après le réveil : application sur Shopify

- Boutique connectée : « Ma boutique » (3ma60i-76.myshopify.com, vide, thème Horizon, protégée par mot de passe), et non « Nid Rangé » introuvable.
- Créé sur « Ma boutique » : 3 produits en BROUILLON (affiche 16391874052430, mug 16391873888590, coffret 16391874216270 ; prix 39,90 / 32,90 / 70,90, sans prix barré, stock non suivi, catégories affiche et mug renseignées) ; 3 collections intelligentes (pour-mon-chien, pour-mon-chat, idees-cadeaux) publiées sur la boutique en ligne (boutique sous mot de passe) ; copie de thème non publiée « Petite Truffe - travail 21/12/2026 » (213123989838) avec modifications EN ATTENTE, non enregistrées.
- Puis demande : « fait tout sur la boutique czitmg-q1.myshopify.com ». Connexion Shopify basculée : il faut autoriser czitmg-q1. Rien n'a été supprimé sur « Ma boutique » (à archiver à la main si inutile).
- Adaptation Horizon enregistrée dans boutique/horizon/.

## 21/12/2026, suite : application sur czitmg-q1.myshopify.com
- Boutique connectée : czitmg-q1 (« Ma boutique », Basic, EUR, français, protégée par mot de passe, thème Horizon en ligne).
- **Produits en BROUILLON** (non visibles en boutique) : affiche-portrait-animal (15663690842451, 39,90 €), mug-maman-de (15663691727187, 32,90 €), coffret-affiche-mug (15663692415315, 70,90 €, modèle « coffret »). Pas de prix barré, stock non suivi, livraison requise.
- **Collections** intelligentes par étiquette, publiées : pour-mon-chien, pour-mon-chat, idees-cadeaux (ordre manuel : coffret, affiche, mug).
- **Fichiers** : petite-truffe-logo.png et petite-truffe-favicon.png.
- **Menus** : principal = Pour mon chien, Pour mon chat, Idées cadeaux, Contact ; pied de page = Contact, Politique de confidentialité, Rechercher.
- **Copie de thème NON publiée** « Petite Truffe - travail 21/12/2026 » (215160553811) : logo, favicon, couleurs, police Fraunces, nom affiché « Petite Truffe » (réglage du thème, car le nom de la boutique ne se change pas par l'API), bandeau d'annonce, accueil (bannière sans illustration, 4 engagements, nos créations, comment ça marche, FAQ), pied de page et newsletter en français, fiche produit avec bloc « Prénom de l'animal » obligatoire (14 caractères max), engagements, délai, lien vers le coffret ; pages 404, panier, collections, contact et mot de passe traduites.
- **Pages légales : NON importées.** La connexion Shopify n'a pas le droit `write_legal_policies` : l'appel a été refusé, rien n'a été écrit. La politique de confidentialité générée par Shopify est conservée telle quelle. Les textes HTML prêts à coller sont dans `boutique/politiques-html/`.
- Contrôles : captures ordinateur et mobile de l'accueil correctes ; la fiche produit renvoie « page introuvable » tant que les produits sont en brouillon (normal) ; le test du panier avec « Zoé » sera à faire après activation.
- Rien n'a été supprimé, aucun produit activé, aucun thème publié.

## 21/12/2026, après-midi : vrais coûts, origine, mise en ligne derrière le mot de passe

**Résumé**
- **Vrais coûts Printful** (relevés le 21/12, TTC, livraison Europe) saisis dans `produits/marges.xlsx`, avec Shopify Payments à 1,5 % + 0,25 €. Recalcul vérifié deux fois (LibreOffice + calcul indépendant). Les 3 produits passent largement les règles :

  | | Affiche 39,90 € | Mug 32,90 € | Coffret 70,90 € |
  |---|---|---|---|
  | Coût livré TTC | 13,40 € | 11,13 € | 23,03 € (port 7,98 € **estimé**) |
  | Marge nette | 20,70 € (51,9 %) | 16,95 € (51,5 %) | 37,76 € (53,3 %) |
  | CPA max | 20,70 € | 16,95 € | 37,76 € |
  | Coupure pub sans vente (1,5x) | 31,06 € | 25,42 € | 56,65 € |
  | Marge après BIENVENUE10 | 17,27 € (48,1 %) | 14,11 € (47,7 %) | 31,66 € (49,6 %) |

  Répercuté dans `produits/selection.md`, `pubs/plan-pub.md`, les e-mails, le guide d'import, le programme créateurs et le plan 30 jours. Prix de repli 33,90 € et 71,90 € supprimés partout (hors historique). BIENVENUE10 reste **non créé**.
- **Origine** : « fabriqué en Europe » remplacé par « imprimé en Europe » dans tous les fichiers de travail (avec la réserve « à vérifier dans Printful » dans les notes internes et les brouillons juridiques), sur Shopify (fiches, thème) et dans 2 modèles Canva (étape 3 « Nous l'imprimons à la demande, en Europe », surtitre « … · IMPRIMÉS EN EUROPE ») ; le 3e modèle n'avait pas de mention d'origine. Mug vierge : Chine ; papier : Japon ; impression : Espagne ou Lettonie.
- **Contrôle croisé** : 5 corrections en plus (classeur sans valeurs calculées, port des produits écartés, « marge la plus forte » attribuée à tort à l'affiche, annonce Meta qui disait que le prénom s'envoie après la commande, phrase ambiguë sur Canva).

**Shopify (czitmg-q1)**
- Fiches : tous les crochets retirés. Délais présentés comme **indicatifs** ; entretien de l'affiche gardé (conseil général) ; mug : « nous conseillons le lavage à la main » (aucune affirmation lave-vaisselle / micro-ondes) ; mention de conformité alimentaire retirée ; bloc sécurité : lieu d'impression et origine, coordonnées du fabricant et de la personne responsable UE « sur simple demande via la page Contact » (**provisoire**, voir à faire). Titres sans « [prénom] », avec espaces insécables dans les guillemets.
- Images : les 6 aperçus de design (marqués « Visuel de design, ce n'est pas une photo du produit », prénom d'exemple Biscuit) ajoutés aux fiches et liés à chaque modèle (le coffret montre les 6).
- Les 3 produits passés en **ACTIF** et publiés sur la boutique en ligne.
- Thème « Petite Truffe - travail 21/12/2026 » (215160553811) : textes « Imprimé à la demande en Europe » (bandeau, engagements, accueil, étapes, FAQ, fiches), puis **publié comme thème principal**. L'ancien thème Horizon reste dans la boutique, non publié.
- **Mot de passe de la boutique : toujours actif** (vérifié).
- Captures ordinateur et mobile faites : accueil, affiche, mug, coffret. Rien d'anglais, aucun crochet.
- **Test du panier avec « Zoé » : pas faisable d'ici.** L'outil de capture n'ajoute pas au panier, et la boutique est derrière le mot de passe, que je ne saisis pas (et l'adresse de la boutique est bloquée par le réseau de la session). Vérifié dans le code à la place : le champ `properties[Prénom de l'animal]` est obligatoire, limité à 14 caractères et rattaché au formulaire « Ajouter au panier » de la même façon que le bloc natif du thème ; le panier (`snippets/cart-products.liquid`) affiche les propriétés de chaque article. À tester à la main (voir ci-dessous).
- Copie des fiches en ligne : `boutique/fiches-en-ligne/`.

**Crochets restants** : aucun sur Shopify. Dans les fichiers de travail : liste complète, fichier par fichier, dans `rapport/crochets-restants.md`. Principaux : SIRET, nom, adresse, e-mail, téléphone, médiateur (pages légales, e-mails, mentions GPSR), « Fulfilled in » à vérifier, délais à vérifier, port du coffret, réglages GPSR de Printful.

**À faire à la main, dans l'ordre**
1. **Tester le panier** (2 min) : ouvrir la boutique avec le mot de passe, fiche affiche, Modèle 1, prénom « Zoé », Ajouter au panier ; vérifier « Prénom de l'animal : Zoé » dans le panier. Essayer aussi sans prénom : l'ajout doit être bloqué.
2. **Renommer la boutique** « Ma boutique » en « Petite Truffe » (Paramètres > Détails de la boutique).
3. **Format des prix** : la boutique affiche « €39,90 ». Paramètres > Général > Devise de la boutique > Modifier la mise en forme : `{{amount_with_comma_separator}} €`.
4. **Pages légales** : coller les 4 textes de `boutique/politiques-html/` (Paramètres > Politiques), remplir les crochets, faire relire ; médiateur de la consommation.
5. **GPSR** : remplacer sur les 3 fiches « coordonnées … sur simple demande » par le fabricant (réglages GPSR de l'app Printful) et la personne responsable UE (nom, adresse, e-mail). Obligatoire avant d'ouvrir.
6. **Vérifier dans Printful** : champ « Fulfilled in » (Espagne / Lettonie), délais (2-5 j + 4-10 j), port réel du coffret (7,98 € estimé), entretien du mug si tu veux parler du lave-vaisselle.
7. Micro-entreprise et SIRET, Shopify Payments, livraison France à 0 €.
8. App Printful : lier les 3 produits, remplacer les visuels de design par les maquettes officielles, commander l'échantillon (affiche 13,40 € livré).
9. Créer BIENVENUE10 (validé par les marges, pas créé).
10. Retirer le mot de passe seulement quand 1 à 9 sont faits.
11. Optionnel : archiver les objets créés par erreur sur l'autre boutique (3ma60i-76).
- Rien n'a été payé, aucun compte créé, rien supprimé.

## 21/12/2026, fin d'après-midi : suite après le test du panier
- **Test du panier fait par le propriétaire : OK** (le prénom apparaît dans le panier).
- **Livraison** : la boutique facturait 7,99 € la livraison standard en France (gratuite seulement dès 65 €) et proposait un Express à 10,99 €, en contradiction avec « livraison incluse ». La boutique utilise la livraison par marché : sur le marché France, l'option standard s'appelle maintenant « Livraison standard (incluse) » et coûte 0 €, et Express est **désactivée** (Printful ne garantit pas d'express ; rien supprimé). Une méthode gratuite a aussi été ajoutée au profil de livraison général, sans effet tant que la livraison par marché est active.
- **Page Contact** : texte ajouté, sans crochet ni promesse de délai de réponse : formulaire, infos utiles à donner, questions fréquentes, demande des informations de sécurité produit (GPSR), lien vers la politique de confidentialité.
- **BIENVENUE10 créé** (gid://shopify/DiscountCodeNode/1880334074195) : -10 % sur toute la commande, une utilisation par client, non cumulable, sans date de fin, actif depuis le 21/12/2026. Limite : Shopify ne réserve pas le code aux clients sans commande ; un client qui a déjà commandé peut l'utiliser une fois. La newsletter reste en **version A** (elle ne promet pas de code) tant que l'e-mail de bienvenue n'est pas configuré.
- **Format des prix** (« €39,90 ») : impossible à changer par l'API, reste à faire à la main.
- **Contrôle de la boutique en ligne** (relecture seule, captures ordinateur et mobile) : accueil, 3 fiches, panier, collection, page Contact conformes au brief (prix 39,90 / 32,90 / 70,90 €, champ prénom obligatoire, visuels étiquetés « Visuel de design », aucun crochet visible, aucune fausse urgence ni prix barré).
- **Corrigé après le contrôle** :
  - FAQ de l'accueil : la réponse sur l'entretien du mug dit maintenant « nous vous conseillons de le laver à la main » (plus d'affirmation lave-vaisselle) ;
  - pied de page : liens réseaux sociaux génériques (shopify.com) vidés ;
  - titre interne de BIENVENUE10 corrigé (« une fois par client », il n'était pas réservé à la première commande) ;
  - descriptions des collections « Pour mon chien » et « Idées cadeaux » : « avec sa photo pour l'affiche, son prénom pour le mug » ;
  - titres du mug et du coffret : espaces insécables dans « Maman de » pour éviter un retour à la ligne sur mobile ;
  - thème republié (toujours le thème « Petite Truffe - travail 21/12/2026 », mot de passe toujours actif).
- **Reste visible sur la boutique, à faire à la main** :
  - liens `/policies/refund-policy` (3 fiches et FAQ q3) en 404 tant que les politiques ne sont pas collées ;
  - la politique de confidentialité générée par Shopify affiche « Ma boutique » et l'e-mail personnel : renommer la boutique, changer l'e-mail de contact public, puis régénérer ;
  - le pied de page affiche « Conditions générales et politiques » mais pas le menu « footer » : à choisir dans l'éditeur de thème ;
  - bouton Shop Pay affiché sur les fiches (désactivable dans Paramètres > Paiements une fois les paiements configurés) ;
  - bloc « Vous aimerez aussi » vide tant qu'il n'y a que 3 produits ;
  - lieux de fabrication écrits comme des faits sur les fiches (Espagne ou Lettonie, Japon, Chine) : à confirmer dans Printful avant l'ouverture.
- **Format des prix corrigé par le propriétaire** (21/12) : « 32,90 € » au lieu de « €32,90 », vérifié par l'API et sur la fiche du mug. Le nom de la boutique (« Ma boutique ») et l'e-mail de contact public n'avaient pas encore changé au moment de la vérification.
- **Boutique renommée « Petite Truffe » par le propriétaire** (21/12), vérifié par l'API. La politique de confidentialité générée par Shopify dit maintenant « Petite Truffe ». Elle donne toujours l'e-mail de contact de la boutique (adresse personnelle) et renvoie à une « politique relative aux coordonnées » qui n'est pas encore remplie.
- **Nouveau domaine atelierpetitetruffe.fr** (domaine principal dans Shopify, acheté chez IONOS). Le site ne s'affichait plus : DNS relevé le 21/12, `www` pointe bien vers Shopify (CNAME shops.myshopify.com), mais la racine `@` pointe encore vers IONOS (A 217.160.0.72, AAAA 2001:8d8:100f:f000::200). À corriger chez IONOS : A @ = 23.227.38.65, AAAA @ = 2620:127:f00f:5:: (valeurs de la documentation Shopify), CNAME www inchangé. Solution immédiate possible : mettre www.atelierpetitetruffe.fr en domaine principal dans Shopify.
- **Politiques collées par le propriétaire** (21/12, 11h17-11h23) : retour, expédition, CGV, mentions légales, coordonnées. Vérification par l'API : ce sont les premières versions. Retour et expédition contiennent encore l'en-tête HTML et, pour le retour, la note interne « à ne pas publier ». Les versions définitives, corrigées après relecture, sont dans `boutique/politiques-a-coller/` : elles restent à recoller (la boutique est encore privée).
- **DNS vérifié à 12h57** (21/12) : atelierpetitetruffe.fr pointe vers Shopify (A 23.227.38.65), plus d'adresse IPv6 IONOS ; www pointe vers shops.myshopify.com. Le domaine est réglé, rien à changer chez IONOS. (Ajouter une ligne AAAA chez IONOS aurait désactivé les lignes Shopify : ne pas le faire.)
- **Déclaration de micro-entreprise déposée et signée par le fondateur** (21/12) sur le guichet unique (formalites.entreprises.gouv.fr). Il l'a remplie et signée lui-même ; l'assistant a seulement expliqué les champs et mis en forme les pièces à sa demande (rien n'a été saisi ni signé à sa place). Activité commerciale « vente à distance », début d'activité au 21/12/2026, régime micro-social trimestriel, sans versement libératoire, nom commercial « Petite Truffe ». En attente : SIRET (une à quatre semaines). Point de vigilance : le justificatif de domicile déposé peut dater de plus de trois mois ; si le greffe demande une régularisation, envoyer un justificatif récent. Les données personnelles ne sont pas consignées dans le dépôt.
- 21/12 : catalogue v2. 4 produits personnalisés Printful (toile, mug portrait, duo de mugs, coffret toile + mug) et 7 produits Bien-être, tous en BROUILLON. Collections « Personnalisé » et « Bien-être » créées, menu mis à jour (sans Bien-être pour l'instant). Modèle de fiche `product.bien-etre` ajouté au thème : enregistré, à publier. Détails et étapes du fondateur dans `produits/catalogue-v2.md`.
- 21/12 : prix Printful vérifiés (catalogue public et barème d'expédition Europe). Toile : 17,45 € (et non 15,14 €, qui était le prix du 6×6). Port des mugs : environ 5,95 € TTC. Coffret toile + mug passé de 79,90 € à 82,90 € pour rester à 40 % de marge. Bien-être : coûts UE impossibles à lire sans compte fournisseur ; gamelle surélevée à 29,90 € au-dessus du marché pour un modèle simple. Détails dans `produits/catalogue-v2.md`.
- 21/12 : gamelle surélevée chat archivée (prix marché trop bas pour un modèle simple) ; le produit n'est pas supprimé.
- 21/12 : Printful réglé en confirmation manuelle des commandes. Décision du fondateur : pas d'échantillons. Les photos des fiches utiliseront les maquettes (mockups) Printful, présentées comme telles ; délais à confirmer sur les premières commandes.
- 21/12 (après-midi) : visuels du catalogue v2 créés avec `designs/outils/visuels_v2.py` (dossier `designs/visuels-v2/`) : toile, mug portrait, duo de mugs, coffret toile + mug (3 modèles chacun, « Visuel de design ») et 6 illustrations bien-être (« Illustration, ce n'est pas une photo du produit »). Aucune image IA. Ajoutés aux fiches Shopify.
- 21/12 : les 10 produits en brouillon passent en ACTIF et sont publiés sur la boutique en ligne (boutique toujours protégée par mot de passe). « Bien-être » ajouté au menu principal.
- À faire avant d'ouvrir la boutique : brancher un fournisseur pour les 6 produits bien-être (sinon commandes impossibles à livrer), remplacer leurs illustrations par les photos du fournisseur et compléter le délai « [À COMPLÉTER] » de leur modèle de fiche ; lier les 4 nouveaux produits personnalisés dans l'app Printful.
- 21/12 (soir) : photos réelles pour les 7 produits Printful. Les photos officielles des produits vierges Printful (affiche 21×30, mug blanc 11 oz, mug noir, mug intérieur rose, toile 8×10) ont été téléchargées et notre design y a été incrusté avec `designs/outils/maquettes_printful.py` (21 maquettes dans `designs/maquettes-printful/`). Chaque image porte la mention « Maquette : photo du produit Printful + notre design (prénom d'exemple) ». Chaque variante est reliée à la maquette de son modèle. Les anciens visuels de design sont détachés des fiches mais restent dans Fichiers (rien de supprimé). Mug portrait : la version « Blanc, intérieur coloré » devient « Blanc, intérieur rose » (variante Printful 12578) ; la fiche précise que le mug noir est imprimé sans encre blanche (zone imprimée d'un noir légèrement différent, couleurs un peu plus sombres). Bien-être : pas de photo réelle possible sans fournisseur choisi.
- 21/12 (soir) : audit complet (boutique en direct, dépôt, obligations légales). Corrections : 6 produits Bien-être repassés en BROUILLON (rien supprimé), « Bien-être » retiré du menu, taille de la toile ajoutée (8 x 10 po, environ 20 x 25 cm), description Google du coffret toile + mug corrigée (82,90 €). Le tarif « Standard » à 7,99 € (zone France) n'a pas pu être désactivé par l'API : à faire à la main. Synthèse et plan du 22/12 dans `JOURNAL-DE-BORD.md`, qui devient le journal de référence.
