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
