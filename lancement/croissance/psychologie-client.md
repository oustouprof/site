# Psychologie client : ce qui fait acheter (et fuir) chez Petite Truffe

> Version du 21/12/2026. Partie 4 du « prompt maître », rendue opérationnelle.
> **Aucun chiffre de marché ici** : les profils sont des hypothèses de travail, à confirmer avec les premières commandes réelles (questions à poser, section 7).
> **Règle d'adresse :** tutoiement sur les réseaux sociaux ; **vouvoiement sur le site et dans les e-mails**. Le prompt maître (4.4) proposait le tutoiement par défaut sur le site : la règle de la marque (`marque/brand-profile.md`, §4) et la consigne du 21/12 l'emportent. Chaque formulation ci-dessous existe donc en deux versions.

**Où l'appliquer** : chaque point indique une ou plusieurs colonnes.
- **Accueil** = page d'accueil, bandeau, collections.
- **Fiche** = fiches produits (description, encarts, FAQ produit).
- **E-mail** = notifications Shopify (`emails/notifications/`) et séquences (`emails/`).
- **Vidéo** = TikTok, Reels, Shorts, stories (`contenu/scripts/`).

---

## 0. Ce qui est vrai aujourd'hui (à ne jamais dépasser dans les textes)

| On peut dire | On ne peut pas (encore) dire |
|---|---|
| 10 produits, prix livraison incluse en France | « Best-seller », « le plus offert », « des centaines de clients » : 0 commande à ce jour |
| Imprimé à la demande en Europe par notre partenaire | « Fabriqué en Europe », « fait main », « Made in France » |
| Fabrication 2 à 5 jours ouvrés + livraison 4 à 10 jours ouvrés | Une date de réception garantie ; **toute livraison avant Noël 2026** |
| Photos = maquettes (photo du produit Printful + notre design, prénom d'exemple) | « Photo réelle », « voici ce que vous recevrez exactement » |
| Une vraie personne lit les e-mails | « Réponse en 1 heure », « service client 7 j/7 » |
| Carte imprimable « Votre cadeau est en préparation » (fichier prêt) | La carte cadeau Shopify : **pas encore créée** → « bientôt », « prochainement », au conditionnel |
| Aperçu envoyé avant impression **si** le fondateur l'envoie à chaque commande (`operations/traitement-commande.md`, étape prévue ; paragraphe facultatif A de la notification) | « Aperçu validé avant impression » tant que ce n'est pas fait systématiquement : **décision du fondateur à confirmer** |
| Garanties légales (conformité, vices cachés) | « Casse remplacée sans frais » tant que la politique de réimpression Printful n'est pas vérifiée et écrite |
| — | Lave-vaisselle, micro-ondes, contact alimentaire, santé ou bien-être de l'animal |

Toutes les formulations des sections suivantes respectent ce tableau. Celles marquées **[SI APERÇU]** ne s'utilisent que lorsque l'aperçu avant impression est envoyé à 100 % des commandes. Celles marquées **[SI CASSE]** attendent la politique de réimpression vérifiée.

---

## 1. Les 6 profils d'acheteurs

| # | Profil | Ce qu'il ressent | Déclencheur d'achat | Produit le plus adapté | Frein principal | Où le toucher |
|---|---|---|---|---|---|---|
| 1 | **La « maman de chien/chat »** (25-45 ans, surtout des femmes, hypothèse) | Fierté, tendresse, l'animal est de la famille | Se reconnaître : « Maman de Pilou » | Mug « Maman de » (29,90 €), affiche (34,90 €) | « Est-ce que ce sera beau avec MA photo ? » | Vidéo (humour, identification), accueil |
| 2 | **La personne qui offre** (conjoint, enfant adulte, amie) | Peur de rater le cadeau, manque d'idée | Originalité, simplicité, délai clair, coffret, carte cadeau (bientôt) | Coffret affiche + mug (57,90 €), duo de mugs, toile | Délai ; « je n'ai pas la photo » | Fiche, accueil (Idées cadeaux), e-mail |
| 3 | **Le couple** | « C'est notre bébé à tous les deux » | Le duo Maman/Papa | Duo de mugs (54,90 €) | Saisie des deux textes (à vérifier, journal 7) | Vidéo (Saint-Valentin), fiche duo |
| 4 | **Les grands-parents de l'animal** (parents du propriétaire) | Tendresse, envie d'afficher le « petit-fils à quatre pattes » | Fête des grands-mères (7 mars 2027), fête des grands-pères (3 octobre 2027) | Affiche, toile | Achat en ligne moins familier | E-mail, Pinterest, Facebook (enfants qui offrent) |
| 5 | **La personne qui vient d'adopter** | Euphorie, dizaines de photos par jour | « Son premier portrait », premier anniversaire d'adoption | Affiche, mug portrait | Photo de chiot qui bouge (floue) | Vidéo (adoption), guide photo |
| 6 | **La personne en deuil de son animal** | Chagrin, besoin de garder une trace | Un souvenir digne, fait avec soin | Toile, affiche | Photos anciennes, peur d'un rendu maladroit | **Uniquement** recherche, fiche, e-mail de réponse. **Jamais de pub ciblée, jamais d'urgence, jamais d'humour** |

### Règles spéciales pour le profil 6 (deuil)
- **Où :** pas de vidéo humoristique, pas de publicité ciblée, pas de relance commerciale. Une page ou une collection sobre (« Pour toujours dans nos cœurs », prompt maître 6.5) **plus tard**, quand le fondateur l'aura validée.
- **Ton :** sobre, doux, au vouvoiement, sans point d'exclamation, sans émoji, sans formule commerciale.
- **Réponse type (e-mail, à adapter) :** « Nous sommes désolés pour [prénom]. Prenez le temps qu'il faut. Si vous le souhaitez, envoyez-nous les photos que vous avez, même anciennes ou imparfaites : nous vous dirons honnêtement ce qu'elles permettent, avant toute commande. »
- **Interdits :** « Ne le laissez pas partir une seconde fois », « Offrez-lui l'éternité », toute date limite, tout code promo mis en avant.
- **Photo ancienne ou floue :** le dire franchement avant la commande (contrôle avec `designs/outils/petite_truffe_designs.py --controle-seul`).

---

## 2. Les déclencheurs : ce qui attire et rassure

| Déclencheur | Pourquoi ça marche | Ce qu'on montre / écrit | Accueil | Fiche | E-mail | Vidéo |
|---|---|---|---|---|---|---|
| **Voir avant d'acheter** | Peur n° 1 : le « raté » | Les 3 maquettes par produit, toujours légendées « maquette » ; [SI APERÇU] « Vous recevez un aperçu à valider avant l'impression » | x | x | x | x (script 02 : la création à l'écran) |
| **La simplicité** | Un produit personnalisé paraît compliqué | « Choisissez un modèle, tapez son prénom, envoyez sa photo. C'est tout. » | x | x | x | x |
| **Le délai écrit noir sur blanc** | Le flou fait fuir ; un délai clair rassure même s'il est long | « Fabrication 2 à 5 jours ouvrés, puis livraison 4 à 10 jours ouvrés. » ; jusqu'au 31/12 : « Une commande passée maintenant arrive en janvier. » | x (bandeau) | x | x | x |
| **Livraison incluse** | Pas de surprise au panier | « Livraison incluse en France » (jamais « gratuite » ni « offerte ») | x | x | x | x |
| **Un humain derrière** | Une jeune marque inquiète ; une personne rassure | « C'est une vraie personne qui lit vos e-mails. » Mains, écran, animal à l'image, **jamais le visage du fondateur** | x (Notre histoire) | | x | x (coulisses) |
| **La qualité expliquée** | On ne peut pas toucher l'objet | Les caractéristiques **reprises de la fiche Printful** (format, matière, taille) ; « imprimé en Europe » | | x | | x |
| **L'émotion du déballage** | On vend le moment, pas un mug | Le prénom de l'animal partout ; la carte « Votre cadeau est en préparation » pour le 24/12 | x | x | x | x |
| **La preuve réelle** | Le meilleur argument, mais il n'existe pas encore | Photos et vidéos de vrais clients **avec accord écrit**, dès qu'elles arrivent ; section avis **masquée** tant qu'il n'y en a pas | (plus tard) | (plus tard) | x (demande de photo après livraison) | (plus tard) |

---

## 3. Les objections et la réponse à donner

Chaque réponse existe au vouvoiement (site, e-mail, FAQ) et au tutoiement (commentaires, vidéos).

| Objection | Réponse site / e-mail (vous) | Réponse réseaux (tu) | Où |
|---|---|---|---|
| « Et si ma photo n'est pas assez bonne ? » | « Nous regardons chaque photo avant l'impression. Si elle risque de mal rendre, nous vous écrivons avant de lancer quoi que ce soit. Le guide photo en 5 points est dans votre e-mail de confirmation. » | « On regarde chaque photo avant d'imprimer. Si elle risque de mal rendre, on t'écrit avant. » | Fiche (FAQ), e-mail de confirmation (déjà dans le bloc), vidéo (scripts 06, 14) |
| « Et si le rendu ne me plaît pas ? » | [SI APERÇU] « Vous recevez un aperçu par e-mail. L'impression ne démarre qu'après votre accord. » Sinon : « Vous voyez les 3 modèles en maquette avant de choisir ; nous vous écrivons si la photo pose problème. » | [SI APERÇU] « Tu valides l'aperçu avant l'impression. » | Fiche, e-mail, vidéo (script 14) |
| « C'est cher pour un mug. » | « Ce n'est pas un mug de rayon : il porte le prénom de votre compagnon, il est imprimé rien que pour vous, et la livraison est incluse. » | « C'est pas un mug, c'est SON mug. Imprimé rien que pour toi, livraison incluse. » | Fiche, vidéo |
| « Ça arrivera quand ? » | « Fabrication 2 à 5 jours ouvrés (à partir de la réception de votre photo pour les produits avec photo), puis livraison 4 à 10 jours ouvrés. Vous recevez le suivi par e-mail. Une commande passée fin décembre arrive en janvier. » | « 2 à 5 jours ouvrés de fabrication, puis 4 à 10 de livraison. Commandé maintenant = reçu en janvier, pas avant Noël. » | Bandeau, fiche, e-mail, réponses aux commentaires |
| « Ça arrivera avant Noël ? » | « Non, et nous préférons vous le dire. Pour avoir quelque chose à offrir le 24, imprimez notre carte « Votre cadeau est en préparation ». » | « Non, désolé, pas avant Noël. Mais on a une carte à imprimer pour l'annoncer sous le sapin. » | Partout, jusqu'au 31/12 |
| « Et si ça arrive cassé ? » | « Les garanties légales s'appliquent : envoyez-nous une photo du problème en réponse à l'e-mail, nous nous en occupons. » [SI CASSE] : préciser le remplacement selon la politique de réimpression vérifiée. | « Envoie-nous une photo, on s'en occupe. » | Fiche, e-mail (déjà dans le bloc de confirmation) |
| « Je ne connais pas la marque. » | Mentions légales complètes, contact réel, médiateur, paiement sécurisé par Shopify ; avis réels plus tard | « Petite boutique qui démarre, je te montre tout en coulisses. » | Pied de page, page Contact, vidéo (coulisses) |
| « Je veux l'offrir mais je n'ai pas sa photo. » | Aujourd'hui : « Commandez, puis la photo peut être envoyée plus tard par e-mail (par vous ou en transférant notre e-mail). » Bientôt : « La carte cadeau (prochainement) : la personne choisit et envoie sa photo elle-même. » | « Bientôt : une carte cadeau, pour que la personne envoie elle-même la photo. » | Fiche, accueil, vidéo — **au conditionnel tant que la carte n'existe pas** |
| « Mon chat est noir, ça rend bien ? » | « Les pelages noirs sont plus difficiles à imprimer : envoyez une photo bien éclairée, nous vous dirons honnêtement ce qu'elle donne. Sur le mug noir, les couleurs sont plus sombres (pas d'encre blanche). » | Même idée, au tutoiement | Fiche mug portrait (déjà honnête), FAQ |
| « Je peux mettre deux animaux ? » | Ne rien promettre : à vérifier par le fondateur (format, rendu). Réponse d'attente : « Écrivez-nous avec la photo, nous vous répondons avant toute commande. » | « Envoie-moi la photo en message, je te dis si c'est faisable. » | Réponses types |

---

## 4. Banque de formulations

Les formulations du prompt maître ont été **vérifiées une par une** : deux sont modifiées parce qu'elles promettaient plus que ce qui est vrai.

| Formulation (réseaux, tu) | Version site / e-mail (vous) | Statut | Où |
|---|---|---|---|
| « Ton compagnon, enfin sur ton mug préféré. » | « Votre compagnon, enfin sur votre mug du matin. » | OK | Vidéo, fiche mug |
| ~~« Son petit museau, imprimé pour toujours. »~~ → « Son petit museau, enfin sorti de ton téléphone. » | « Sa bouille, enfin sortie de votre téléphone. » | **Modifiée** : « pour toujours » est une promesse de durée non vérifiée | Accueil, vidéo |
| « Pour la maman de chat la plus fière du monde. » | « Pour la maman de chat la plus fière du monde. » | OK (exagération évidente, pas une donnée) | Fiche mug « Maman de », vidéo |
| ~~« Le cadeau qui fait pleurer (de joie) au déballage. »~~ → « Le cadeau qui parle de lui, pas d'un rayon de magasin. » | « Un cadeau qui parle de son compagnon. » | **Modifiée** : promet une réaction qu'aucun déballage réel ne montre encore. À reprendre quand une vraie vidéo de déballage existe (avec accord écrit) | Accueil, vidéo |
| « Un portrait unique, fait à partir de ta photo. » | « Un portrait unique, fait à partir de votre photo. » | OK | Fiche, accueil |
| « Aperçu validé avant impression. Zéro mauvaise surprise. » | « Aperçu à valider avant l'impression. » | **[SI APERÇU]** ; « zéro mauvaise surprise » retiré (impossible à garantir) | Fiche, accueil |
| « Imprimé en Europe, livré chez toi, livraison incluse. » | « Imprimé en Europe, livré chez vous, livraison incluse. » | OK | Partout |
| « Choisis un modèle, tape son prénom, envoie sa photo. C'est tout. » | « Choisissez un modèle, tapez son prénom, envoyez sa photo. C'est tout. » | OK (mug « Maman de » et duo : pas de photo, dire « tapez son prénom. C'est tout. ») | Accueil, fiche, vidéo |
| « Commandé maintenant, reçu en janvier. Pour le 24, imprime la carte. » | « Commandé maintenant, reçu en janvier. Pour le 24, imprimez la carte « Votre cadeau est en préparation ». » | OK jusqu'au 31/12 (si la carte est envoyée ou en lien) | Bandeau, vidéo, e-mail |
| « Bientôt : la carte cadeau Petite Truffe. » | « Prochainement : la carte cadeau Petite Truffe (35, 55 ou 85 €). » | Conditionnel tant que la carte n'est pas créée | Vidéo, accueil |
| « Il ne sait pas lire. Mais son prénom est sur le mug. » | — | OK (humour) | Vidéo |
| « C'est une vraie personne qui lit tes messages. » | « C'est une vraie personne qui lit vos e-mails. » | OK | E-mail, page Contact, vidéo |
| — (deuil, pas sur les réseaux) | « Pour garder près de vous le regard de [prénom]. » | Sobre, à n'utiliser que sur demande du client ou sur la future page souvenir | E-mail, fiche souvenir (plus tard) |

**Vocabulaire maison** (rappel de `marque/brand-profile.md`, §9) : « truffe », « bouille », « à son prénom », « imprimé en Europe », « l'aperçu » (pas « BAT » ni « mockup » côté client), « Maman de Biscuit ». Prénoms d'exemple : Biscuit, Pistache, Moka, Pilou, Nala, Mochi.

---

## 5. Ce qui fait fuir (à supprimer partout)

| Ce qui fait fuir | Exemple à bannir | À la place | Où vérifier |
|---|---|---|---|
| Promesse de délai floue ou fausse | « Livraison rapide », « reçu pour Noël » | Délai en jours ouvrés, « en janvier » | Bandeau, fiches, e-mails, légendes vidéo |
| Faux chiffres, faux avis, fausse urgence | « Déjà 500 clients ravis », « Plus que 3 ! », compte à rebours | Rien, ou un fait vrai (« boutique ouverte le … ») | Accueil, pop-up, vidéos |
| Fautes, traduction mot à mot, anglicismes | « Customise », « mockup », « shop now » | Français simple, espaces avant : ; ! ?, guillemets « » | Thème Horizon, notifications |
| Photo trompeuse | Maquette présentée comme photo réelle ; image IA du produit | Mention « maquette » sur chaque visuel | Fiches, Pinterest, vidéos |
| Pages vides, liens morts, collection d'un seul produit | Collection « Bien-être » vide | Masquer ou ne pas lier | Menus, pied de page |
| Pop-up agressif | Pop-up BIENVENUE10 dès l'arrivée | Après 20 secondes ou à l'intention de sortie, une seule fois, ou dans le pied de page | Thème |
| Trop de choix | 3 modèles × 2 couleurs × options sur une seule fiche, sans vignette | Vignettes visuelles, choix par défaut | Fiches |
| Allégations interdites | « Lavable au lave-vaisselle », « apaisant pour votre chien », « écologique » | Rien tant que ce n'est pas vérifié par écrit | Fiches, FAQ, vidéos |
| Ton mièvre ou culpabilisant | « Prouvez-lui votre amour », « fur baby », « toutou à sa mémère » | Humour complice et tendre | Partout |
| Humour mal placé | Blague sur un animal âgé, malade, disparu | Sobriété | Vidéos, réponses aux commentaires |
| Code promo trop visible | Bannière « -10 % ! » en haut de chaque page | BIENVENUE10 discret (newsletter, première commande) | Accueil |

---

## 6. Plan d'application, endroit par endroit

### Accueil
1. Bandeau : « Livraison incluse en France · Commandes de fin d'année livrées en janvier » (le bandeau actuel dit « début janvier » : voir le point douteux en section 8).
2. Titre : « Son portrait, sur un objet unique » ; sous-titre : « Imprimé en Europe · Livraison incluse » (+ « Aperçu avant impression » [SI APERÇU]).
3. « Comment ça marche » en 3 ou 4 étapes (modèle, prénom, photo, réception).
4. Idées cadeaux, avec jusqu'au 31/12 l'encart « Pour le 24 : la carte à imprimer » ; « Carte cadeau : bientôt ».
5. Notre histoire : 4-5 lignes **vraies, écrites ou validées par le fondateur** (aucun texte inventé).
6. Avis clients : **masqués** tant qu'il n'y a pas de vrais avis.

### Fiche produit
1. Première ligne de description : l'émotion (« Le prénom de votre compagnon, sur votre mug du matin. »).
2. Puis le produit, en faits repris de Printful (format, matière).
3. Puis le processus en une phrase (« Vous tapez son prénom, vous nous envoyez sa photo par e-mail après la commande. »).
4. Délai précis + mention janvier jusqu'au 31/12.
5. FAQ produit : reprendre les objections de la section 3 au vouvoiement.
6. Légende « maquette » sous les photos (déjà en place).

### E-mails
- Confirmation : prénom + photo + délai + « après Noël » (déjà dans `emails/notifications/confirmation-commande.md`). Ajouter le paragraphe B (carte à imprimer) une fois le PDF en ligne.
- Séquences bienvenue et panier abandonné (`emails/`) : relire avec le tableau de la section 5 (pas d'urgence, délai clair, « en janvier » jusqu'au 31/12).
- Deuil : réponse personnelle, jamais un modèle envoyé tel quel.

### Vidéos
- Accroche = situation reconnaissable (profil 1 ou 5) ; démonstration avant 4 secondes ; maquette signalée « maquette » à l'écran.
- Jusqu'au 31/12 : chaque vidéo qui mène à la boutique dit « livré en janvier » (texte à l'écran ou légende).
- Aucune vidéo pour le profil 6.

---

## 7. À apprendre des 10 premières commandes

Poser ces questions par e-mail **après la livraison** (une seule fois, sans relance insistante) :
1. Pour qui était-ce ? (vous-même / un cadeau ; pour qui ?)
2. Qu'est-ce qui vous a décidé ?
3. Qu'est-ce qui a failli vous faire renoncer ?
4. Comment nous avez-vous connus ?

Reporter les réponses dans ce fichier (section 1) pour remplacer les hypothèses par des faits.

---

## 8. Points douteux à trancher par le fondateur
- **Aperçu avant impression :** le prévoir systématiquement (argument n° 1, mais une étape de plus par commande) ? Tant que ce n'est pas décidé, aucune formulation [SI APERÇU] n'est publiée.
- **« Début janvier »** sur le bandeau et sur la carte imprimable : une commande passée le 31/12 peut arriver jusqu'au 22/01/2027 environ (6 à 15 jours ouvrés). Je recommande « en janvier ».
- **Politique casse/défaut :** vérifier la politique de réimpression Printful et l'écrire telle quelle.
