# Plan publicitaire Petite Truffe : préparé, JAMAIS lancé

> ### PÉRIMÉ en partie (21/12/2026)
> **Ne pas suivre ce fichier pour décider d'une publicité.** Il a été écrit avec les **anciennes marges** (51 à 53 %, 3 produits) et suppose un **échantillon** reçu et filmé, alors que le fondateur a décidé de ne pas en commander. La boutique compte aujourd'hui 10 produits, avec des marges nettes d'environ 13 € (mug « Maman de »), 14 € (affiche) et 26 € (toile).
> **À la place, lire `croissance/plan-acquisition.md`** : ordre de priorité des canaux, conditions avant tout premier euro (10 commandes, marges réelles, budget décidé par le fondateur), coût par achat maximal recalculé pour chaque produit, règles d'arrêt.
> Ce qui reste utilisable ici, en le relisant : les règles d'honnêteté (section 0), les angles et textes d'annonce (sections 2 et 3, sans échantillon ni promesse de date), les règles de conformité (section 8). Rien n'a été supprimé de ce fichier.

> **Mise à jour du 21/12/2026 au soir :** les prix, les textes d'annonce et les seuils (sections 0, 3, 4, 6, 7 et 9) suivent les nouveaux prix en ligne. Marge nette = prix × 0,861 − 0,25 € − coût livré (frais Shopify Payments et cotisations compris). Le plaid, la housse de coussin et le bandana ne sont plus en vente : ne plus utiliser les images `02-housse-coussin-*` et `03-plaid-*` de `pubs/visuels-bienvenue10/`. Le classeur `marges.xlsx` garde les anciens chiffres.

> Rédigé le 21/12/2026 vers 04h45. **Aucune campagne n'a été créée, aucun compte publicitaire ouvert, aucun euro dépensé.** Ce fichier sert de mode d'emploi pour le jour où les conditions de lancement (section 1) seront réunies.
>
> Gamme et chiffres repris de `/home/user/site/lancement/produits/selection.md` et `/home/user/site/lancement/produits/marges.xlsx` (colonnes AE à AI pour les seuils pub). **Mis à jour le 21/12/2026 avec les coûts réels** (relevé printful.com le 21/12/2026, TTC, livraison Europe ; frais Shopify Payments 1,5 % + 0,25 €). **Seule exception : la livraison du coffret (7,98 €) est une estimation, à vérifier.** Si un coût change, recalculer les seuils des sections 6 et 7 avec les nouvelles marges.

---

## 0. Ce qu'on vend en pub (et ce qu'on ne vend pas)

| Produit | Prix (livraison incluse) | Marge nette (coûts réels) | Rôle en pub |
|---|---|---|---|
| Affiche portrait de votre animal 21 x 30 cm | 34,90 € | **14,22 €** (40,7 %) | **Produit héros** : 1er test |
| Mug « Maman de [prénom] » 11 oz | 29,90 € | **12,84 €** (43,0 %) | 2e test, angle humour |
| Coffret affiche + mug | 61,90 € | **24,82 €** (40,1 %, livraison estimée) | Angle cadeau, surtout avant la Saint-Valentin |

Pas en vente : plaid et housse de coussin (en brouillon depuis le 21/12), gamelle. Le bandana est en vente depuis le 22/12 à 34,90 € (reste 13,01 €, ou 10,01 € avec BIENVENUE10). **Ne jamais les montrer en pub** tant qu'ils ne sont pas en vente. Le plaid pourra revenir comme héros si son coût livré réel est ≤ 27,36 € : refaire alors les sections 6 et 7.

Honnêteté obligatoire dans toutes les pubs :
- Le prénom se saisit sur la fiche produit ; la photo est envoyée **par e-mail après la commande** et le visuel est mis en page par nos soins. Le dire, ne pas laisser croire à un outil de personnalisation en ligne.
- Origine : affiche et mug **imprimés en Europe** (Espagne ou Lettonie) ; le mug vierge est fabriqué en Chine et le papier au Japon (à vérifier dans Printful, champ « Fulfilled in »). Écrire « imprimé en Europe », jamais « fabriqué en Europe » ni « fabriqué en France ».
- Délais : « production 2 à 5 jours ouvrés + livraison 4 à 10 jours ouvrés » pour l'affiche, **à vérifier** avant toute mention de date.
- Écrire « Livraison incluse », jamais « Livraison gratuite » ni « offerte ».
- Pas de prix barré, pas de compte à rebours, pas de « stock limité », pas de « déjà 1 000 clients », pas d'avis tant qu'il n'existe pas de vrais avis.
- Pas d'allégation santé ou bien-être animal (« apaisant », « anti-stress », « approuvé par les vétérinaires » : interdits).

---

## 1. Conditions AVANT de lancer la moindre pub (checklist bloquante)

- [ ] **Au moins 2 ou 3 vidéos organiques qui ont « marché »** sur TikTok ou Instagram (repère indicatif : nettement au-dessus de la moyenne du compte en vues, en partages et en enregistrements). La pub amplifie un contenu qui plaît déjà ; elle ne remplace pas ce test gratuit. Les meilleures vidéos organiques deviennent les pubs (même montage, mention publicitaire ajoutée par la plateforme).
- [ ] **Échantillon reçu** de l'affiche (produit héros), photographié et filmé : les pubs montrent le vrai produit, pas seulement une maquette. Toute maquette restante porte la mention « Visuel d'illustration ».
- [ ] **Pixel Meta + API de conversion** installés via l'app **Facebook & Instagram** (Meta) de Shopify, partage des données réglé au niveau « Maximum » (pixel + API de conversion). Vérifier dans le Gestionnaire d'événements que *ViewContent*, *AddToCart*, *InitiateCheckout* et *Purchase* remontent (commande test sur un produit à 0 € ou avec la passerelle de test Shopify, puis remboursement : aucun vrai paiement).
- [ ] **Pixel TikTok + Events API** installés via l'app **TikTok** de Shopify (connexion « Standard » ou « Maximum ») ; mêmes événements vérifiés dans le Gestionnaire d'événements TikTok.
- [ ] **Bandeau cookies conforme** (Shopify « Confidentialité des clients » activé pour la France) : sans consentement, les pixels ne doivent pas se déclencher. Les chiffres remontés seront donc partiels : c'est normal.
- [ ] Domaine de la boutique **vérifié** dans le Business Manager Meta.
- [ ] Pages légales en ligne (mentions légales, CGV, politique de confidentialité, droit de rétractation et son exception pour les produits personnalisés), relues : voir `/home/user/site/lancement/legal/` (brouillons, à faire relire).
- [x] Coûts réels de l'affiche et du mug relevés (printful.com, 21/12/2026) et reportés dans `marges.xlsx` ; seuils des sections 6-7 recalculés.
- [ ] Livraison du coffret vérifiée dans Printful (estimation actuelle : 7,98 €) ; seuils du coffret recalculés si elle change.
- [ ] Moyen de paiement publicitaire ajouté **par vous** (je n'ajoute aucune carte, je ne crée aucun compte).
- [ ] Photos d'animaux utilisées en pub : vos propres animaux, ou accord **écrit** du propriétaire (clients compris). Musique : uniquement la bibliothèque commerciale de chaque plateforme (pas de son tendance sous droits).

Tant qu'une case n'est pas cochée : **ne pas lancer**.

---

## 2. Les 3 angles publicitaires

| Angle | Idée | Pilier | Produit | Émotion visée |
|---|---|---|---|---|
| **A. La transformation** | « Sa photo devient une vraie affiche. » On voit la photo de téléphone, puis le visuel préparé, puis l'affiche au mur. | P1 + P3 | Affiche | Attendrissement, fierté |
| **B. Le parent d'animal assumé** | Humour sur la vie avec un chien ou un chat : « Officiellement, je suis la maman de Biscuit. » | P2 | Mug « Maman de [prénom] » | Complicité, sourire |
| **C. Le cadeau qui parle de lui** | Le cadeau pour quelqu'un qui aime son animal plus que tout : anniversaire, Saint-Valentin, adoption, Fête des mères. | P4 | Coffret, affiche | Envie de faire plaisir |

Ordre de test : **A d'abord** (produit héros, plus forte marge en euros des deux produits du premier test ; le coffret a une marge plus forte mais se teste à part, voir section 6), puis B, puis C à l'approche d'un vrai moment cadeau (Saint-Valentin le 14/02/2027 : calculer la date limite de commande d'après les délais réels vérifiés, et ne l'annoncer que si elle est exacte).

---

## 3. Cinq textes d'annonce

Règles communes : tutoiement (réseaux sociaux). Meta : titre ≈ 40 caractères, texte principal dont les 125 premiers caractères portent le message, description ≈ 30 caractères. TikTok : texte d'annonce de 100 caractères maximum, nom affiché « Petite Truffe ». Les longueurs maximales sont à vérifier dans l'interface au moment de la création.

### Texte 1 : Angle A, affiche (le principal)

**Meta Ads**
- **Titre :** Sa bouille, en affiche
- **Texte principal :**
  Une photo de ton chien ou de ton chat sur ton téléphone, et c'est tout.
  On en fait un portrait imprimé en 21 x 30 cm, papier mat, prêt à encadrer.
  Après ta commande, tu nous envoies la photo par e-mail et on met en page le visuel nous-mêmes.
  34,90 €, livraison incluse en France métropolitaine. Imprimé en Europe.
- **Description :** Portrait 21 x 30 cm, 34,90 €
- **CTA (bouton) :** Acheter

**TikTok Ads**
- **Texte d'annonce (≤ 100 car.) :** Ta photo de chien ou de chat devient une affiche 21 x 30. 34,90 €, livraison incluse.
- **CTA :** Acheter maintenant

### Texte 2 : Angle A, version « comment ça marche » (coulisses)

**Meta Ads**
- **Titre :** De ta galerie photo à ton mur
- **Texte principal :**
  1. Tu choisis l'affiche et tu passes commande.
  2. Tu nous envoies ta plus belle photo de ton animal par e-mail.
  3. On met en page le portrait nous-mêmes, puis il est imprimé à la demande.
  Pas de stock, pas de gaspillage : chaque affiche est faite pour un seul animal, le tien.
  34,90 €, livraison incluse.
- **Description :** Mise en page par nos soins, imprimée à la demande
- **CTA (bouton) :** En savoir plus

**TikTok Ads**
- **Texte d'annonce :** Commande, envoie la photo, on prépare son portrait. Imprimé à la demande. 34,90 €.
- **CTA :** En savoir plus

### Texte 3 : Angle B, mug « Maman de »

**Meta Ads**
- **Titre :** Maman de Biscuit, officiellement
- **Texte principal :**
  Tu parles de ton chat comme de ton enfant ? Ton chien a plus de photos que toi dans ton téléphone ?
  Assume-le dès le café du matin : un mug « Maman de [son prénom] », écrit à son nom.
  Existe aussi en « Papa de ». Tu indiques son prénom en commandant.
  29,90 €, livraison incluse.
- **Description :** Mug 11 oz au prénom de ton animal
- **CTA (bouton) :** Acheter

**TikTok Ads**
- **Texte d'annonce :** Pour celles et ceux qui disent « mon bébé » en parlant du chat. Mug à son prénom, 29,90 €.
- **CTA :** Acheter maintenant

> « Papa de » : à proposer seulement si la variante est créée dans la boutique.

### Texte 4 : Angle C, coffret cadeau

**Meta Ads**
- **Titre :** Le cadeau pour qui aime son animal
- **Texte principal :**
  Tu cherches un cadeau pour quelqu'un dont le chien ou le chat est toute la vie ?
  Le coffret réunit son portrait en affiche 21 x 30 cm et un mug « Maman de [prénom] ».
  61,90 €, livraison incluse, soit 2,90 € de moins que les deux achetés séparément.
  Bon à savoir : il peut arriver en deux colis.
- **Description :** Affiche + mug personnalisés
- **CTA (bouton) :** Acheter

**TikTok Ads**
- **Texte d'annonce :** Son portrait en affiche + un mug à son prénom. Le coffret cadeau, 61,90 € livraison incluse.
- **CTA :** Acheter maintenant

> « 2,90 € de moins que séparément » est exact (34,90 + 29,90 = 64,80 € contre 61,90 €) et permanent : ce n'est pas un prix barré. À retirer si un des prix change.

### Texte 5 : Angle C, moment de vie (adoption, anniversaire de l'animal)

**Meta Ads**
- **Titre :** Un an avec lui, ça se fête
- **Texte principal :**
  Le jour de l'adoption, son premier anniversaire, le jour où il a enfin accepté le canapé…
  Garde une trace de ce moment avec son portrait imprimé, à offrir ou à s'offrir.
  Tu envoies ta photo après la commande, on s'occupe du reste.
  34,90 €, livraison incluse.
- **Description :** Portrait de ton animal, 21 x 30 cm
- **CTA (bouton) :** Acheter

**TikTok Ads**
- **Texte d'annonce :** Adoption, anniversaire, premier Noël ensemble : garde son portrait au mur. 34,90 €.
- **CTA :** Acheter maintenant

Variantes de test sur la première ligne (texte 1 uniquement, une seule variable à la fois) : voir aussi `/home/user/site/lancement/contenu/accroches-ab.md`.

---

## 4. Cinq scripts vidéo publicitaires courts

Format 9:16, 15 à 25 s, sous-titres incrustés (beaucoup regardent sans le son), **aucun visage du fondateur** (mains, animal, écran, produit uniquement), musique de la bibliothèque commerciale de la plateforme. Aucun faux avis, aucun faux client, aucune fausse urgence. Ces vidéos doivent d'abord être publiées **en organique** ; on ne paie que pour celles qui ont déjà bien marché.

### Script P1 : « De la galerie au mur » (angle A, affiche) : 20 s

| Temps | Image | Texte à l'écran | Voix off (facultative) |
|---|---|---|---|
| 0-2 s | Pouce qui fait défiler une galerie remplie de photos du même chien | « 2 437 photos de lui dans mon téléphone » *(remplacer par le vrai nombre de votre galerie)* | « Toutes ces photos… » |
| 2-5 s | Le pouce s'arrête sur LA photo | « Et une seule au mur » | « …et aucune au mur. » |
| 5-10 s | Enregistrement d'écran : la photo recadrée, fond blanc, prénom bleu nuit en Fraunces | « On met en page son portrait nous-mêmes » | « Alors on en a fait un portrait. » |
| 10-16 s | Mains qui sortent l'affiche (échantillon réel) et la posent dans un cadre | « Affiche 21 x 30, papier mat » | — |
| 16-20 s | Plan large : l'affiche au mur, le chien passe devant | « Petite Truffe · 34,90 €, livraison incluse » | « Le sien, maintenant. » |

### Script P2 : « Comment ça marche » (angle A, coulisses) : 18 s

| Temps | Image | Texte à l'écran |
|---|---|---|
| 0-2 s | Gros plan sur la truffe d'un chat | « On te montre comment on fait ? » |
| 2-6 s | Écran de commande sur la boutique (vraie boutique, pas de chiffre de ventes visible) | « 1. Tu commandes » |
| 6-10 s | Écran d'e-mail flouté avec une photo jointe | « 2. Tu envoies sa photo par e-mail » |
| 10-14 s | Enregistrement d'écran de la mise en page | « 3. On met en page son portrait nous-mêmes » |
| 14-18 s | Affiche reçue, déballée par des mains | « 4. Imprimé à la demande, livré chez toi · 34,90 € » |

Pour parler du lieu, écrire « imprimé en Europe », jamais « fabriqué en Europe » (seule l'impression y est faite ; à vérifier dans Printful).

### Script P3 : « Maman de » (angle B, mug) : 15 s

| Temps | Image | Texte à l'écran |
|---|---|---|
| 0-3 s | Chien qui attend devant la porte de la salle de bains | « Moi : je vais aux toilettes. Lui : » |
| 3-7 s | Chien qui suit partout, plans courts | « Je ne suis jamais seule. Jamais. » |
| 7-11 s | Mains qui tiennent le mug « Maman de [prénom] », café qui fume | « Autant l'assumer » |
| 11-15 s | Le mug posé, le chien en arrière-plan | « Mug à son prénom · 29,90 € · Petite Truffe » |

Version chat : le chat assis sur le clavier de l'ordinateur, « Réunion importante. Lui : ».

### Script P4 : « Le cadeau qui fait pleurer (de joie) » (angle C, coffret) : 22 s

> Attention : ne jamais filmer une fausse réaction de client. On filme seulement des mains et le produit, ou la vraie réaction d'un proche **qui a donné son accord écrit**, sans le présenter comme un client.

| Temps | Image | Texte à l'écran |
|---|---|---|
| 0-3 s | Mains qui emballent un paquet kraft | « Le cadeau pour ma soeur, qui préfère son chat à moi » |
| 3-9 s | Ouverture : l'affiche du chat apparaît | « Son portrait en affiche… » |
| 9-14 s | Le mug « Maman de Pacha » sort du papier | « …et un mug à son prénom » |
| 14-19 s | Les deux objets posés côte à côte, le chat qui renifle | « Le coffret : 61,90 €, livraison incluse » |
| 19-22 s | Logo Petite Truffe sur fond blanc | « Il peut arriver en deux colis » (petite ligne honnête) |

### Script P5 : « Son premier anniversaire » (angle C, moment de vie) : 16 s

| Temps | Image | Texte à l'écran |
|---|---|---|
| 0-3 s | Chiot sur une photo de téléphone (date visible) | « Le jour où il est arrivé » |
| 3-7 s | Même chien aujourd'hui, adulte, qui dort sur le canapé | « Un an plus tard » |
| 7-12 s | Mains qui accrochent l'affiche de la photo du premier jour | « Ce jour-là mérite d'être au mur » |
| 12-16 s | Plan fixe, l'affiche et le chien | « Portrait 21 x 30 · 34,90 € · Petite Truffe » |

Pour chaque script : utiliser **uniquement** de vrais animaux (les vôtres ou avec accord écrit) et l'échantillon réel. Les prénoms (Biscuit, Pacha) sont des exemples : prendre le vrai prénom de l'animal filmé.

---

## 5. Ciblage de départ

### Meta (Facebook + Instagram)

- **Objectif de campagne :** Ventes. Événement d'optimisation : *Purchase* (achat).
  - Avec ce budget, la phase d'apprentissage ne sera pas terminée (Meta demande environ 50 événements d'optimisation par semaine et par ensemble de publicités ; source ci-dessous). C'est attendu : on juge sur les règles chiffrées de la section 7, pas sur le statut « Apprentissage ».
  - Si, après 3 jours, aucun achat n'a été enregistré mais que les ajouts au panier existent, on peut basculer l'optimisation sur *AddToCart* pour donner des signaux à l'algorithme (à décider à la main, une seule fois).
- **Lieu :** France (métropolitaine de préférence, la livraison incluse ne couvre que la métropole : exclure les DROM dans le ciblage si l'option est disponible, sinon le préciser sur la fiche produit).
- **Langue :** français.
- **Placements :** Advantage+ (automatiques), en vérifiant que les visuels 9:16 sont bien utilisés dans Reels et Stories.
- **Audience : on recommande le ciblage large « Advantage+ audience ».**
  - Pourquoi : Meta choisit lui-même à qui montrer la pub selon les réactions observées. Le centre d'intérêt « animaux de compagnie » est très vaste en France et peu discriminant ; c'est la **vidéo** qui fait le tri (une vidéo de chat attire des propriétaires de chats). Avec un petit budget, découper l'audience en plusieurs ensembles disperserait l'argent.
  - Suggestions d'audience à donner à Advantage+ (ce sont des indications, Meta peut aller au-delà) : âge 25-55 ans ; centres d'intérêt « Chiens », « Chats », « Animaux de compagnie », « Adoption d'animaux » (intitulés exacts à vérifier dans l'interface).
  - Âge minimum fixe : 18 ans (paiement en ligne).
  - Option manuelle si vous préférez garder le contrôle : 25-55 ans, France, centres d'intérêt ci-dessus, Advantage+ audience désactivé. Ne pas lancer les deux en même temps avec 10 € par jour.
- **Exclusions :** les acheteurs (audience personnalisée des 180 derniers jours, dès qu'il y en a).

### TikTok Ads

- **Objectif :** Ventes sur le site (conversions), événement *Complete Payment* ; si TikTok propose « Smart+ » (campagne automatisée), c'est l'équivalent d'Advantage+ : acceptable pour un petit budget.
- **Lieu :** France. **Langue :** français. **Âge :** 25-54 ans (TikTok raisonne par tranches : 25-34, 35-44, 45-54).
- **Ciblage :** large, avec éventuellement les centres d'intérêt « Animaux de compagnie » (intitulé à vérifier). Laisser TikTok optimiser.
- **Créations :** de préférence les vidéos organiques déjà publiées sur le compte @petitetruffe, utilisées comme « Spark Ads » (la pub garde les vues et commentaires réels de la vidéo ; aucun commentaire ajouté ou acheté).
- À ne lancer **que si** le compte TikTok a déjà eu des vidéos organiques qui marchent ; sinon, budget TikTok reporté sur Meta.

---

## 6. Budget de test : 150 € au total, échantillon compris

### Calcul

| Poste | Montant | Source |
|---|---|---|
| Plafond total du test | 150,00 € | consigne |
| Échantillon du produit héros (affiche 21 x 30) | **13,40 €** | coût réel 8,41 € + port 4,99 € TTC (relevé printful.com le 21/12/2026) ; Printful peut appliquer un tarif échantillon différent |
| **Budget publicitaire disponible** | **150,00 - 13,40 = 136,60 €** | calcul |

Option : commander aussi un échantillon de mug (11,13 € : 6,64 € + port 4,49 €, coût réel) pour filmer le script P3. Le budget pub tombe alors à 150,00 - 13,40 - 11,13 = **125,47 €** ; réduire la phase 3 (ci-dessous) de 11,13 € (elle passe à 15,47 €, soit environ 5,16 € par jour sur 3 jours) ou la supprimer.

### Répartition par jour et par plateforme (version avec un seul échantillon)

| Phase | Jours | Plateforme | Budget / jour | Total phase | Contenu |
|---|---|---|---|---|---|
| 1. Test des créations | J1 à J7 | Meta | 10,00 € | 70,00 € | 1 campagne Ventes, 1 ensemble de publicités (Advantage+), 3 pubs : P1 (texte 1), P2 (texte 2), P3 (texte 3) |
| 2. Test TikTok | J8 à J9 | TikTok | 20,00 € | 40,00 € | 1 groupe d'annonces, 2 Spark Ads (les 2 meilleures vidéos organiques) |
| 3. Relance de la gagnante | J10 à J12 | Meta | environ 8,87 € (budget total de 26,60 €) | 26,60 € | Uniquement la ou les pubs encore en vie après les règles d'arrêt |
| **Total** | 12 jours | | | **136,60 €** | |

Vérification : 70,00 + 40,00 + 26,60 = 136,60 € ; 136,60 + 13,40 = 150,00 €.

Remarques :
- **Minimum TikTok** : le budget quotidien minimal d'un groupe d'annonces serait d'environ 20 € par jour (et un minimum par campagne existe aussi) : **à vérifier** dans l'interface TikTok Ads au moment de créer. Si le minimum est plus élevé que prévu, ou si le compte TikTok n'a pas encore de vidéo organique qui marche, **transférer les 40 € sur Meta** (phase 3 portée à 66,60 €, soit 13,32 € par jour sur 5 jours, J8 à J12).
- Le coffret (angle C, texte 4, script P4) n'entre pas dans ce premier test : avec un coût par achat maximum de 24,82 € et une coupure à 37,22 €, il consommerait plus du quart du budget pour un seul test. On le teste à part, plus tard, à l'approche de la Saint-Valentin, si les phases 1 à 3 ont donné au moins une vente.
- Fixer une **limite de dépense du compte** (Meta : « Limite de dépenses du compte » ; TikTok : budget total de campagne) égale au budget de chaque phase : le plafond de 150 € ne peut pas être dépassé par erreur.
- Ce test est **petit** : quelques ventes au mieux, aucune certitude statistique. Il sert à repérer une vidéo qui accroche et à vérifier que le tunnel (fiche produit, paiement, e-mail de photo) fonctionne, pas à prouver la rentabilité.

---

## 7. Règles d'arrêt chiffrées

Principe : **coût par achat (CPA) maximum = marge nette du produit**. Au-delà, chaque vente fait perdre de l'argent (la marge est calculée avant publicité). Une pub **sans aucune vente** est coupée quand sa dépense atteint **1,5 fois** ce montant. Seuils calculés sur la marge exacte aux prix du 21/12/2026 au soir, puis arrondis au centime.

### Règles obligatoires (par pub)

| Produit | CPA maximum (= marge nette) | Couper la pub sans vente après une dépense de | Couper une pub qui vend si son CPA moyen dépasse, après 2 ventes ou plus |
|---|---|---|---|
| Affiche 21 x 30 | **14,22 €** | **21,33 €** (1,5 x 14,219) | 14,22 € |
| Mug « Maman de » | **12,84 €** | **19,27 €** (1,5 x 12,844) | 12,84 € |
| Coffret affiche + mug | **24,82 €** | **37,22 €** (1,5 x 24,816) | 24,82 € |

Coffret : coût livré à vérifier. Le coût retenu (28,23 €) est la somme de l'affiche (15,58 €) et du mug (12,65 €) envoyés séparément : le cas de deux colis est donc déjà compté.

- Une pub qui a **1 vente** mais dont la dépense dépasse 1,5 fois le CPA maximum (affiche : 21,33 € ; mug : 19,27 € ; coffret : 37,22 €) sans 2e vente est aussi coupée.
- Si le code **BIENVENUE10** est utilisé dans la vente, la marge baisse : le CPA maximum devient la marge après remise. Affiche **11,21 €** (35,7 %, coupure sans vente 16,82 €) ; mug **10,27 €** (38,2 %, coupure 15,40 €) ; coffret **19,49 €** (35,0 %, coupure 29,23 €). Tant que le code n'est pas actif, les seuils du tableau ci-dessus s'appliquent.
- Les ventes comptées sont celles que **Shopify** enregistre (attribuées à la pub par l'UTM ou le rapport « Marketing » de Shopify), recoupées avec le Gestionnaire de publicités. En cas de doute, c'est la marge réellement encaissée qui compte.
- On ne « laisse pas encore un jour pour voir » une fois un seuil atteint : on coupe, on note pourquoi dans le tableau (section 9), on passe à la suite.

### Seuils intermédiaires (INDICATIFS, pour décider plus tôt)

Ce sont des repères de départ, pas des vérités : ils dépendent du produit, de la saison et de la plateforme. Ils servent à couper ou corriger une pub **avant** d'atteindre le seuil obligatoire si les signaux sont clairement mauvais.

| Indicateur | Repère indicatif | Quand le regarder | Action si en dessous / au-dessus |
|---|---|---|---|
| Taux d'accroche (vues de 3 s / impressions) | < 25 % | après 1 000 impressions | Changer les 2 premières secondes (voir accroches-ab.md) |
| CTR sur le lien | < 0,8 % | après 1 000 impressions | Revoir l'accroche et le texte principal |
| CPC sur le lien | > 1,00 € | après 5 € dépensés | Pub suspecte, surveiller de près |
| Coût par ajout au panier, affiche | > 4,74 € (1/3 du CPA max) | après 10 € dépensés | Couper si aucun ajout au panier à 10 € dépensés |
| Coût par ajout au panier, mug | > 4,28 € (1/3 du CPA max) | après 8 € dépensés | Idem |
| Coût par ajout au panier, coffret | > 8,27 € (1/3 du CPA max) | après 15 € dépensés | Idem |
| Ajouts au panier sans aucun paiement initié | 3 ajouts ou plus, 0 paiement | à tout moment | Ce n'est pas la pub : vérifier la fiche produit, le prix final, la mention de l'e-mail photo, le paiement |

Le repère « coût par ajout au panier = 1/3 du CPA maximum » suppose qu'environ un ajout au panier sur trois devient un achat : hypothèse de départ, à remplacer par vos propres chiffres après les premières ventes.

---

## 8. Règles de conformité à respecter

1. **Mention publicitaire.** Toute publicité doit être identifiable comme telle (article 20 de la loi pour la confiance dans l'économie numérique). Meta et TikTok ajoutent automatiquement « Sponsorisé » : ne jamais déguiser une pub en contenu spontané. Si un créateur participe (voir `/home/user/site/lancement/contenu/programme-createurs.md`), il doit afficher « Publicité » ou « Collaboration commerciale » et utiliser l'étiquette « Partenariat rémunéré » / « Contenu de marque » de la plateforme (loi du 9 juin 2023 sur l'influence commerciale).
2. **Pas d'allégation de santé ni de sécurité animale.** Interdits : « apaisant », « anti-stress », « bon pour son bien-être », « approuvé par les vétérinaires », « sans danger pour les animaux », « matériaux non toxiques » (sauf preuve écrite du fournisseur, à citer).
3. **Pas de fausse preuve sociale.** Pas de faux avis, faux témoignages, faux commentaires, faux nombre de clients, faux « vu à la télé ». Les commentaires des Spark Ads sont ceux des vraies personnes ; on n'en achète pas, on n'en écrit pas soi-même.
4. **Pas de fausse urgence.** Pas de compte à rebours, de « plus que 3 en stock » (le produit est imprimé à la demande, il n'y a pas de stock), de « offre qui se termine ce soir » si ce n'est pas vrai. Une date limite de commande pour une fête est permise **seulement** si elle découle des délais réels vérifiés.
5. **Prix exacts.** Le prix affiché dans la pub = le prix payé sur la boutique, livraison incluse. Pas de prix barré.
6. **Droits.** Pas de marque, de personnage, de logo, de musique ou d'oeuvre protégés dans les pubs. Musique : bibliothèque commerciale de la plateforme uniquement. Photos d'animaux : les vôtres ou avec accord écrit.
7. **Données et cookies.** Pixels déclenchés seulement après consentement (bandeau cookies). Ne jamais importer de liste de clients dans Meta ou TikTok sans base légale et sans l'avoir prévu dans la politique de confidentialité (brouillon, à faire relire).
8. **Personnalisation honnête.** Dire que la photo est envoyée par e-mail après la commande ; ne pas montrer un outil de personnalisation en ligne qui n'existe pas.
9. **Pas de promesse de résultat.** Ce plan ne garantit aucune vente.

---

## 9. Tableau de suivi à remplir

Une ligne par pub et par jour. Copier ce tableau dans un tableur si plus pratique. Les colonnes calculées sont indiquées.

| Date | Plateforme | Pub (script + texte) | Produit | Dépense du jour (€) | Dépense cumulée (€) | Impressions | Vues 3 s | Taux d'accroche (calculé) | Clics sur le lien | CTR lien (calculé) | Ajouts au panier | Coût / ajout (calculé) | Paiements initiés | Achats (Shopify) | CPA (calculé) | Seuil de coupure sans vente | Décision (garder / corriger / couper) | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| J1 | Meta | P1 + texte 1 | Affiche | | | | | | | | | | | | | 21,33 € | | |
| J1 | Meta | P2 + texte 2 | Affiche | | | | | | | | | | | | | 21,33 € | | |
| J1 | Meta | P3 + texte 3 | Mug | | | | | | | | | | | | | 19,27 € | | |
| J2 | Meta | P1 + texte 1 | Affiche | | | | | | | | | | | | | 21,33 € | | |
| J2 | Meta | P2 + texte 2 | Affiche | | | | | | | | | | | | | 21,33 € | | |
| J2 | Meta | P3 + texte 3 | Mug | | | | | | | | | | | | | 19,27 € | | |
| … | | | | | | | | | | | | | | | | | | |
| J8 | TikTok | Spark Ad n° 1 | | | | | | | | | | | | | | selon produit | | |
| J8 | TikTok | Spark Ad n° 2 | | | | | | | | | | | | | | selon produit | | |
| … | | | | | | | | | | | | | | | | | | |

### Récapitulatif de fin de test (à remplir à J12)

| Indicateur | Meta | TikTok | Total |
|---|---|---|---|
| Dépense publicitaire (€) | | | (plafond 136,60 €) |
| Échantillon(s) (€) | — | — | 13,40 € (+ 11,13 € si mug) |
| Achats attribués (Shopify) | | | |
| Chiffre d'affaires attribué (€) | | | |
| Marge nette totale des ventes (€, marges de la section 7) | | | |
| Résultat = marge - dépense pub - échantillon(s) (€) | | | |
| Meilleure pub (taux d'accroche, CTR, CPA) | | | |
| Décision pour la suite | | | |

Lecture : un test qui se termine à perte mais qui a trouvé une vidéo avec un bon taux d'accroche et des ajouts au panier n'est pas un échec ; un test sans ajout au panier indique un problème de produit, de prix ou de fiche, pas seulement de pub.

---

## 10. Pas à pas le jour du lancement (rien n'a été fait cette nuit)

1. Cocher toute la checklist de la section 1.
2. Meta : Gestionnaire de publicités > Créer > Ventes > 1 campagne « PT-Test-Affiche-Mug » > 1 ensemble « FR-Large-Advantage » (10 €/jour, J1 à J7) > 3 pubs (P1+T1, P2+T2, P3+T3). Paramètres UTM : `utm_source=meta&utm_medium=paid&utm_campaign=test1&utm_content=p1` (adapter p1/p2/p3).
3. Relire chaque pub contre la section 8 avant de cliquer sur « Publier » : **c'est vous qui publiez**, pas moi.
4. Chaque soir : remplir le tableau (section 9), appliquer les règles de la section 7.
5. J8 : TikTok si les conditions sont réunies, sinon report sur Meta.
6. J12 : récapitulatif, décision, et mise à jour de `marges.xlsx` avec les vrais coûts constatés.

---

## Sources (non consultées en direct cette nuit à cause du blocage réseau de la session : à vérifier)

- Phase d'apprentissage Meta (environ 50 événements d'optimisation par semaine) : https://www.facebook.com/business/help/112167992830700
- Audience Advantage+ (Meta) : https://www.facebook.com/business/help/273363992030012
- App Facebook & Instagram pour Shopify (pixel et API de conversion) : https://help.shopify.com/fr/manual/online-sales-channels/facebook-instagram-by-meta
- App TikTok pour Shopify : https://apps.shopify.com/tiktok
- Budgets minimaux TikTok Ads : https://ads.tiktok.com/help/article/budget (montant exact à vérifier)
- Spark Ads TikTok : https://ads.tiktok.com/help/article/spark-ads
- Loi pour la confiance dans l'économie numérique (LCEN), article 20 (publicité identifiable) : https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000801164
- Loi n° 2023-451 du 9 juin 2023 sur l'influence commerciale : https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000047663185
- Pratiques commerciales trompeuses (Code de la consommation, art. L121-2 et suivants) : https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006069565/LEGISCTA000032227301/
- Gamme, prix et marges : `/home/user/site/lancement/produits/selection.md`, `/home/user/site/lancement/produits/marges.xlsx`

*Partie réglementaire : Brouillon, à faire relire.*
