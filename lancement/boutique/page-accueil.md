# Page d'accueil : contenu section par section

*21/12/2026. À appliquer sur une **copie** du thème « Stillwell House » (Boutique en ligne > Thèmes > … > Dupliquer), jamais directement sur le thème publié.*

**Règle du thème** (à relire dans son `AGENTS.md` avant toute modification de code) : chaque texte est soit un **réglage de bloc éditable** dans l'éditeur de thème, soit une **clé du fichier de langue**. On ne code pas de texte en dur dans un fichier `.liquid`. Dans le tableau de chaque section :
- « Éditeur » = texte à saisir dans Boutique en ligne > Thèmes > Personnaliser (réglage de section ou de bloc) ;
- « Clé » = texte qui vient du fichier de langue (`locales/fr.json` ou `fr.default.json`) : Boutique en ligne > Thèmes > … > **Modifier le contenu par défaut** (ou Modifier le code > `locales/`).

Les noms de sections (« Bannière image », « Multicolonne »…) sont ceux des thèmes Shopify 2.0 courants ; le thème actuel a déjà un bandeau de confiance, une grille produits, une FAQ et une newsletter : **réutiliser ces sections existantes** et ne remplacer que leurs textes. Les noms exacts de réglages et de clés sont **à confirmer** dans le thème (Shopify n'était pas accessible cette nuit). Les clés proposées ci-dessous (`sections.*`) sont à créer seulement si la section affiche un texte qui ne vient pas d'un réglage.

Ordre final de la page : 1 Haut de page · 2 Bandeau de confiance · 3 Nos créations · 4 Comment ça marche · 5 FAQ · 6 Newsletter. Supprimer ou masquer (icône œil) toute section restante de l'ancienne boutique de rangement « Nid Rangé ».

---

## 1. Haut de page (bannière)

Section : bannière image ou « Hero » existante.

| Élément | Texte | Où le modifier |
|---|---|---|
| Titre (h1) | Son prénom, sa photo, son style | Éditeur : réglage « Titre » de la bannière |
| Sous-titre | Une affiche portrait et un mug à son prénom, fabriqués à la demande pour votre chien ou votre chat. Livraison incluse en France métropolitaine. | Éditeur : « Texte » / « Sous-titre » |
| Bouton | Créer son affiche | Éditeur : « Libellé du bouton » |
| Lien du bouton | `/products/affiche-portrait-animal` (produit héros) | Éditeur : « Lien du bouton » > choisir le produit |
| Bouton secondaire (facultatif) | Idées cadeaux → `/collections/idees-cadeaux` | Éditeur : 2e bouton si la section le permet |
| Image | Photo réelle de l'affiche (échantillon) avec un chien ou un chat à côté. **Pas d'image tant qu'il n'y a pas d'échantillon** : garder une bannière couleur crème `#F7F1E8` sans photo, ou une maquette clairement présentée comme une maquette. Pas de visage du fondateur. | Éditeur : « Image » |
| Texte alternatif | Affiche portrait d'un chien posée contre un mur, à côté de son chien | Médias : Contenu > Fichiers, ou champ alt de l'image |

Clés de secours (si la section lit ses textes dans le fichier de langue) : `sections.hero.heading`, `sections.hero.subheading`, `sections.hero.button_label`.

---

## 2. Bandeau de confiance

Section existante « bandeau de confiance » (souvent « Multicolonne » ou « Icônes avec texte »), 4 blocs.

| Bloc | Titre | Texte court | Condition avant publication |
|---|---|---|---|
| 1 | Fabriqué à la demande en Europe | Chaque pièce est imprimée après votre commande, par notre partenaire dans l'Union européenne. | **À CONFIRMER** : n'afficher « en Europe » qu'après vérification du champ « Fulfilled in » de chaque produit dans Printful. En attendant : titre « Fabriqué à la demande », texte « Chaque pièce est imprimée après votre commande, rien que pour vous. » |
| 2 | Livraison suivie, incluse | Livraison incluse en France métropolitaine, avec un numéro de suivi par colis. | **À CONFIRMER** : suivi fourni par Printful pour chaque envoi vers la France (à vérifier sur la commande échantillon). |
| 3 | Paiement sécurisé | Carte bancaire et moyens de paiement gérés par Shopify Payments. | Shopify Payments activé (Paramètres > Paiements). |
| 4 | Service client en français | Une question avant ou après la commande ? Écrivez-nous : [EMAIL]. | Adresse e-mail réelle et délai de réponse réaliste (pas de « réponse en 1 h »). |

Où : Éditeur > section du bandeau > chaque bloc (« Titre », « Texte », icône). Clés de secours : `sections.trust_bar.item_1_title` à `item_4_text`.

Interdit : « Livraison gratuite » (la livraison est incluse dans le prix : écrire « incluse »), « Satisfait ou remboursé », « +1 000 clients », toute note ou étoile.

---

## 3. Nos créations (grille produits)

Section existante « grille produits » / « Collection en vedette ».

| Élément | Texte | Où |
|---|---|---|
| Titre | Nos créations | Éditeur : « Titre » de la section |
| Sous-titre (si disponible) | Choisissez un modèle, donnez-nous son prénom : on s'occupe du reste. | Éditeur |
| Collection | « Nos créations » (intelligente, balise `accueil`) ou « Idées cadeaux » | Éditeur : « Collection » |
| Nombre de produits | 3 | Éditeur |
| Bouton « Tout voir » | Voir toutes les idées cadeaux → `/collections/idees-cadeaux` | Éditeur |

**Pourquoi pas « Best-sellers »** : la boutique n'a encore aucune vente. Un titre « Best-sellers » ou « Les plus vendus » serait une allégation fausse. Le renommer seulement quand les ventes réelles le justifient.

Les produits sont en brouillon : la grille sera **vide sur le site** tant qu'ils ne sont pas passés en « Actif ». C'est attendu.

---

## 4. Comment ça marche (3 étapes)

Section « Multicolonne » / « Étapes » (ajouter si absente), 3 blocs.

| Étape | Titre | Texte |
|---|---|---|
| 1 | Choisissez | L'affiche, le mug ou le coffret, puis l'un des 3 modèles. |
| 2 | Personnalisez | Indiquez le prénom de votre animal. Pour l'affiche et le coffret, vous nous envoyez sa photo par e-mail juste après la commande (le mug n'en demande pas) : nous préparons le fichier et nous vous prévenons si la photo risque de donner un résultat flou. |
| 3 | Recevez | Votre objet est fabriqué à la demande, puis livré chez vous : environ 6 à 15 jours ouvrés après réception de la photo (ou après la commande pour le mug). |

Titre de section : « Comment ça marche ». Ancre conseillée pour le menu : `#comment-ca-marche` (si le thème permet un identifiant de section ; sinon créer une page `/pages/comment-ca-marche` avec le même texte).

Où : Éditeur (titre de section + 3 blocs). Clés de secours : `sections.how_it_works.title`, `step_1_title`… `step_3_text`.

Délai : **à confirmer** avec la commande échantillon ; le même chiffre doit apparaître sur les fiches produits, dans la FAQ et dans la politique de livraison.

---

## 5. FAQ

Section FAQ existante (« Contenu réductible »), un bloc par question. Titre : « Vos questions ».

**Quel est le délai de livraison ?**
Chaque objet est fabriqué à la demande, après réception de votre photo (ou dès la commande pour le mug, qui n'en demande pas) : comptez 2 à 5 jours ouvrés de fabrication, puis 4 à 10 jours ouvrés de livraison, soit environ 6 à 15 jours ouvrés. Les délais peuvent être plus longs en période de fêtes. Si vous commandez plusieurs objets, ils peuvent arriver en plusieurs colis.

**Comment se passe la personnalisation ?**
Sur la fiche du produit, vous choisissez le modèle et vous indiquez le prénom de votre animal (14 caractères maximum). Juste après la commande, nous vous écrivons pour vous demander sa photo : il suffit de répondre à l'e-mail. Nous préparons le fichier d'impression ; si la photo risque de donner un résultat flou, nous vous prévenons avant d'imprimer.

**Puis-je retourner un produit personnalisé ?**
Nos produits sont fabriqués spécialement pour vous, avec le prénom et, selon le modèle, la photo que vous nous donnez. Le droit de rétractation ne s'applique donc pas pour un simple changement d'avis (article L221-28, 3° du Code de la consommation). En revanche, vous gardez toujours vos garanties légales : si votre produit arrive abîmé, défectueux ou différent de ce que vous avez commandé, écrivez-nous dans les meilleurs délais avec une photo, et nous le remplaçons ou, à défaut, nous vous remboursons. Les détails sont dans notre [politique de retours](/policies/refund-policy). *(Brouillon, à faire relire.)*

**Comment entretenir mon affiche et mon mug ?**
L'affiche se conserve à l'abri de l'humidité et de la lumière directe du soleil. Pour le mug : [À CONFIRMER avec la fiche Printful : lave-vaisselle et micro-ondes].

**Quelle photo choisir ?**
Une photo prise à la lumière du jour, sans flash, nette, avec la mise au point sur les yeux. L'idéal est l'original de votre téléphone, d'au moins 1 500 pixels de côté. Évitez les captures d'écran et les photos reçues par messagerie, souvent compressées. Votre animal doit être bien cadré, sans oreilles coupées.

**Je veux offrir le cadeau en surprise. Comment faire pour la photo ?**
Vous pouvez nous envoyer vous-même une photo de l'animal : une photo que vous avez déjà prise, ou une photo demandée discrètement à un proche. Le coffret et les objets sont expédiés dans les emballages d'envoi du fabricant, sans boîte cadeau.

Où : Éditeur > section FAQ > un bloc par question (« Titre » = question, « Contenu » = réponse ; le lien vers la politique se fait avec l'outil lien du champ texte). Clés de secours : `sections.faq.title`, `sections.faq.q1`… `a6`.

---

## 6. Newsletter

Section newsletter existante. **Deux versions** selon la décision BIENVENUE10 :

Le code BIENVENUE10 est validé sur le papier (marge ≥ 30 % après remise sur les 3 produits), mais il **n'est pas encore créé** et doit être activé **après vérification des coûts réels** (le mug est juste au seuil). Donc :

**Version A, à publier tant que le code n'existe pas dans Remises :**

| Élément | Texte |
|---|---|
| Titre | Des nouvelles de Petite Truffe |
| Texte | Nouveaux modèles, idées cadeaux et dates conseillées pour commander avant les fêtes. Un e-mail de temps en temps, pas plus. |
| Bouton | Je m'inscris |
| Mention sous le champ | En vous inscrivant, vous acceptez de recevoir nos e-mails. Désinscription en un clic à tout moment. [Politique de confidentialité](/policies/privacy-policy) |

**Version B, à activer le jour où le code BIENVENUE10 est créé (Remises > Créer une remise) :**

| Élément | Texte |
|---|---|
| Titre | -10 % sur votre première commande |
| Texte | Inscrivez-vous : vous recevez par e-mail le code BIENVENUE10, valable une fois sur votre première commande, non cumulable avec une autre offre. |
| Bouton | Recevoir mon code |
| Mention | Identique à la version A |

Réglages du code (à créer dans Remises, rappel de `produits/selection.md`) : 10 % sur la commande ; **une utilisation par client** ; non cumulable ; **sans date de fin ni compte à rebours** ; envoi du code par l'e-mail de bienvenue (`emails/bienvenue-1.md`, qui contient déjà le code : ne pas activer ce flux avant que le code existe).

Où : Éditeur > section newsletter (« Titre », « Texte », « Libellé du bouton »). Les messages techniques (« Merci de votre inscription », « Cet e-mail est déjà inscrit ») viennent du fichier de langue : clés habituelles `newsletter.success`, `newsletter.label`, `newsletter.button_label` (nom exact à vérifier dans le thème). Texte de confirmation conseillé : « Merci, c'est noté. Vous recevrez bientôt un premier e-mail de notre part. »

---

## Contrôle final de la page

- [ ] Plus aucune trace de « Nid Rangé » ni de rangement (titres, images, textes alternatifs, FAQ).
- [ ] Aucun texte anglais visible (voir `traductions.md`, liste des zones à contrôler).
- [ ] Aucun « best-seller », « stock limité », « gratuit », étoile ou avis.
- [ ] Les marqueurs `[À CONFIRMER]` et `[EMAIL]` sont tous remplacés.
- [ ] Contrôle sur mobile (aperçu mobile de l'éditeur + vrai téléphone) : titre lisible sans coupure, bouton visible sans défiler, bandeau de confiance sur 2 colonnes maximum.
