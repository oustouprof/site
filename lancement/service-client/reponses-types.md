# Réponses types du service client : Petite Truffe

> **Version 1 du 21/12/2026.** Brouillon à relire par le fondateur ; les passages juridiques (garanties, rétractation, données personnelles, factures) sont **à faire relire**.
> À utiliser depuis la boîte contact@atelierpetitetruffe.fr, en répondant **dans le fil** de l'e-mail du client.
> Politique de défauts et de casse détaillée (ce que Printful reprend, ce qu'on absorbe) : `service-client/politique-defauts-printful.md`.

## Les règles, avant chaque réponse

1. **Réponse sous 24 h**, week-end compris pendant les fêtes. Si la solution demande plus de temps (attente de Printful, vérification du transporteur), on répond quand même sous 24 h pour dire ce qu'on fait et quand on revient vers le client.
2. **Les prénoms** : celui du client et celui de son animal, dans chaque réponse. On les remplace dans les emplacements `{prénom client}`, `{prénom animal}`, `{numéro de commande}`, `{produit}`, `{prénom fondateur}`. Vérifier qu'il ne reste **aucune accolade** avant d'envoyer.
3. **Une solution concrète à chaque fois** : on dit ce qu'on fait, quand, et ce que le client doit faire (ou qu'il n'a rien à faire).
4. **Vouvoiement**, ton chaleureux, un peu d'humour quand la situation s'y prête. **Jamais d'humour** pour un animal disparu, un colis perdu d'un cadeau, un client en colère.
5. **Ne jamais promettre** : une livraison avant Noël, une date précise de livraison, le lave-vaisselle ou le micro-ondes pour les mugs, quoi que ce soit sur la santé des animaux.
6. **Ne jamais écrire** « fabriqué en Europe » (on dit « imprimé en Europe ») ni « BAT » au client (on dit « l'aperçu »).
7. Après chaque échange qui touche une commande : une ligne dans `operations/suivi-commandes.csv`, colonne « problème ».
8. Les délais Printful pour signaler un problème sont courts (**30 jours** après la livraison, ou après la date de livraison estimée pour un colis perdu) : dès qu'un client signale un défaut, on ouvre le signalement chez Printful **le jour même**.

## Signature (à coller à la fin de chaque réponse)

```
À très vite,
{prénom fondateur}, pour Petite Truffe
contact@atelierpetitetruffe.fr
```

## Sommaire

**Photo et personnalisation**
1. Photo floue
2. Photo trop petite ou mal cadrée
3. Deux animaux sur une même photo
4. Le client veut changer le prénom
5. Le client veut modifier l'aperçu
6. Faute dans le prénom découverte à la réception

**Annulation, rétractation**
7. Annuler avant impression
8. Annuler après impression
9. Demande de rétractation pour un produit personnalisé

**Livraison**
10. « Sera-t-il là pour Noël ? »
11. Colis en retard
12. Colis perdu
13. Colis marqué « livré » mais pas reçu
14. Adresse erronée ou colis retourné
15. Livraison hors de France métropolitaine

**Défauts**
16. Produit cassé à la réception
17. Impression défectueuse
18. Couleur différente de l'écran

**Questions diverses**
19. Le mug va-t-il au lave-vaisselle ?
20. Demande de facture
21. Devis pour plusieurs produits
22. Question sur la carte cadeau
23. Le code BIENVENUE10 ne fonctionne pas
24. Animal décédé (réponse très délicate)

**Situations particulières**
25. Influenceur qui demande un produit gratuit
26. Client mécontent sur un réseau social
27. Demande de suppression de données (RGPD)

---

## 1. Photo floue

**Objet :** La photo de {prénom animal} : on peut faire encore mieux

Bonjour {prénom client},

Merci pour la photo de {prénom animal} ! En l'agrandissant pour votre {produit}, on voit qu'elle est un peu floue, surtout au niveau des yeux. Imprimé en grand, ce flou se verrait, et on préfère vous prévenir maintenant plutôt que de vous livrer un portrait décevant.

Auriez-vous une autre photo ? Ce qui marche le mieux :
- la lumière du jour, près d'une fenêtre, sans flash ;
- les yeux bien nets (touchez l'écran sur ses yeux avant de prendre la photo) ;
- la photo originale de votre téléphone, pas une capture d'écran ni une photo reçue par messagerie.

Vous pouvez nous en envoyer plusieurs : on choisit avec vous la meilleure. Et si c'est la seule photo que vous avez de {prénom animal}, dites-le-nous : on regarde ce qu'on peut en tirer et on vous montre l'aperçu avant toute impression.

Le délai de fabrication démarre quand vous validez l'aperçu : rien n'est perdu.

**Que faire (interne)**
- Contrôle : `python3 petite_truffe_designs.py --controle-seul --photo …` (voir `designs/outils/LISEZ-MOI.md`).
- Si le client n'a pas d'autre photo (animal disparu, photo ancienne) : faire l'aperçu quand même, lui montrer honnêtement le rendu, et le laisser décider. Ne jamais imprimer une photo limite sans son accord écrit.
- Suivi : colonne « problème » = « photo floue, nouvelle photo demandée le … ».

---

## 2. Photo trop petite ou mal cadrée

**Objet :** Une photo un peu plus grande pour le portrait de {prénom animal} ?

Bonjour {prénom client},

Merci pour la photo de {prénom animal}. Elle est malheureusement un peu petite pour une impression de qualité : elle fait {largeur} × {hauteur} pixels, et il nous faut idéalement au moins 1 500 pixels de large. C'est souvent le cas des photos envoyées par messagerie (WhatsApp, Messenger), qui sont compressées en chemin.

Le plus simple : renvoyez-nous la même photo **en taille réelle**, directement depuis la galerie de votre téléphone (sur iPhone, choisissez « Taille réelle » si on vous le propose). Si elle est trop lourde pour un e-mail, un lien Google Photos, iCloud ou WeTransfer fonctionne très bien.

[Si le problème est le cadrage :] Sur cette photo, {prénom animal} a une oreille (ou le bout du museau) coupée par le bord. Pour un beau portrait, il nous faut sa tête entière, oreilles comprises. Auriez-vous une photo un peu plus large ?

Dans tous les cas, vous recevrez un aperçu avant l'impression.

**Que faire (interne)**
- Sous 900 px sur le grand côté : demander une autre photo, sans exception (sous le minimum de Printful).
- Entre 900 et 1 500 px : faire l'aperçu, prévenir le client que le rendu sera moins net, attendre son accord écrit.
- Mal cadré mais grande photo : recadrer soi-même avant le script, en gardant le maximum de pixels (`operations/traitement-commande.md`, étape 4).

---

## 3. Deux animaux sur une même photo

**Objet :** {prénom animal} et son acolyte sur le même portrait ?

Bonjour {prénom client},

Bonne nouvelle : c'est souvent possible, à deux conditions.
1. **Les deux sont sur la même photo**, proches l'un de l'autre, bien nets tous les deux. On ne peut pas assembler deux photos différentes : le résultat ne serait pas naturel.
2. **Les deux prénoms tiennent dans le champ prévu** (14 caractères au maximum, espaces compris), par exemple « Pilou et Moka ».

Le format qui s'y prête le mieux est l'affiche ou la toile. Sur le mug portrait, la zone imprimée est plus petite et deux têtes y deviennent vite minuscules.

Envoyez-nous la photo : on prépare l'aperçu et vous voyez le rendu avant toute impression. Si ça ne rend pas bien, on vous le dira franchement et on vous proposera une autre solution, par exemple un portrait chacun.

**Que faire (interne)**
- Avant de répondre « oui », lancer le contrôle de la photo et regarder si les deux têtes tiennent dans le cadre du gabarit (le script recadre au centre).
- Si les prénoms dépassent 14 caractères : proposer « Pilou & Moka », ou un portrait chacun. Ne jamais abréger sans l'accord du client.
- [À CONFIRMER techniquement] Rendu à deux animaux non testé sur les gabarits : faire un essai sur une photo libre de droits avant la première commande de ce type.

---

## 4. Le client veut changer le prénom

**Objet :** Prénom modifié pour votre commande {numéro de commande}

Bonjour {prénom client},

Aucun souci, c'est corrigé : ce sera **« {nouveau prénom} »**, écrit exactement comme ceci (majuscules et accents compris). Pouvez-vous simplement nous confirmer par retour d'e-mail que c'est bien la bonne orthographe ?

Vous verrez de toute façon le prénom sur l'aperçu, avant l'impression.

[Si l'impression est déjà lancée, utiliser plutôt le cas 6 ou le cas 8.]

**Que faire (interne)**
- Vérifier le statut : aperçu pas encore validé → on corrige, sans frais. Aperçu validé mais commande Printful pas encore créée → on corrige aussi.
- Commande Printful « Waiting for fulfillment » (en attente) : on peut encore changer le fichier (Printful > Orders > la commande > *Change order*). « Being fulfilled » (en cours) : trop tard, voir le cas 8.
- Noter le nouveau prénom dans Shopify (note interne de la commande) **et** dans le suivi. Recopier lettre par lettre ; ne jamais corriger l'orthographe de sa propre initiative.

---

## 5. Le client veut modifier l'aperçu

**Objet :** Nouvel aperçu pour le portrait de {prénom animal}

Bonjour {prénom client},

Merci pour votre retour, c'est exactement à ça que sert l'aperçu ! Voici la nouvelle version, avec {modification demandée}.

Si tout vous convient, répondez simplement « C'est parfait » et on lance l'impression. Sinon, dites-nous ce qui vous chiffonne encore : on ajuste jusqu'à ce que {prénom animal} soit à son avantage, dans la limite du modèle choisi (on peut changer le cadrage, la photo, l'orthographe du prénom ou le modèle ; on ne peut pas redessiner l'animal ni changer la mise en page du modèle).

**Que faire (interne)**
- Modifications acceptées sans frais : cadrage, autre photo, prénom, changement de modèle (1, 2 ou 3), couleur du mug portrait si le prix est le même.
- Changement de produit (mug vers toile, par exemple) : rembourser la différence ou envoyer un lien de paiement pour le complément (commande provisoire Shopify).
- Chaque nouvel aperçu relance le compteur de la règle des 3 jours ouvrés (`emails/bat-apercu.md`).

---

## 6. Faute dans le prénom découverte à la réception

**Objet :** Le prénom de {prénom animal} sur votre {produit}

Bonjour {prénom client},

Merci de nous l'avoir signalé, et désolé pour la déception au déballage.

[Variante A : l'erreur vient de nous (le prénom imprimé est différent de celui de la commande et de l'aperçu validé)]
C'est une erreur de notre part : le prénom imprimé ne correspond pas à celui de votre commande. On refait votre {produit} avec le bon prénom, à nos frais, et il part en fabrication dès aujourd'hui. Vous n'avez pas à nous renvoyer le premier. Comptez 2 à 5 jours ouvrés de fabrication, puis 4 à 10 jours ouvrés de livraison.

[Variante B : le prénom imprimé est bien celui saisi sur la commande et validé sur l'aperçu]
On a vérifié : le prénom imprimé est celui qui a été saisi lors de la commande et validé sur l'aperçu du {date de l'aperçu}. Ce n'est donc pas un défaut de fabrication. On comprend bien que ce soit frustrant, alors voici ce qu'on peut vous proposer : refaire votre {produit} avec la bonne orthographe pour {montant}, c'est-à-dire seulement ce que nous coûte la fabrication, livraison incluse.

**Que faire (interne)**
- Comparer trois choses : le prénom dans la commande Shopify, le prénom sur l'aperçu envoyé, le prénom dans le fichier Printful.
- Variante A : nouvelle commande Printful à nos frais. **Printful ne rembourse pas** une erreur dans notre fichier (ce n'est pas une erreur d'impression de leur part). Voir `politique-defauts-printful.md`.
- Variante B : geste commercial à prix coûtant (coût Printful du tableau du journal de bord, section 3). **Décision du fondateur** : il peut aussi offrir la refabrication, au cas par cas.

---

## 7. Annuler avant impression

**Objet :** Annulation de votre commande {numéro de commande}

Bonjour {prénom client},

C'est noté. Comme l'impression de votre {produit} n'a pas encore été lancée, nous annulons votre commande {numéro de commande} et nous vous remboursons **la totalité** de la somme payée, sur le moyen de paiement utilisé. Le remboursement apparaît en général sous quelques jours ouvrés, selon votre banque.

Vous n'avez rien d'autre à faire. Et si c'est seulement une question de photo ou de date, dites-le-nous : on peut aussi mettre la commande en pause, le temps qu'il faut.

[Décision du fondateur, à inscrire dans les CGV et à faire relire : la loi n'oblige pas à accepter l'annulation d'un produit personnalisé, mais tant que rien n'est fabriqué, l'accepter coûte très peu et évite un litige.]

**Que faire (interne)**
- Vérifier qu'aucune commande Printful n'a été confirmée. Si elle est encore « Waiting for fulfillment » : l'annuler dans Printful (remboursement sur le Printful Wallet). Si elle est « Being fulfilled » : voir le cas 8.
- Shopify : Commandes > la commande > Plus d'actions > Annuler la commande, motif « Client », rembourser, prévenir le client [intitulés à vérifier].
- Les frais de paiement de la transaction ne sont en principe pas rendus par Shopify ou PayPal : petite perte à accepter [à vérifier sur la première annulation].

---

## 8. Annuler après impression

**Objet :** Votre commande {numéro de commande} est déjà en fabrication

Bonjour {prénom client},

Merci de nous avoir écrit. Votre {produit} est malheureusement déjà en cours de fabrication chez notre partenaire d'impression : à ce stade, on ne peut plus l'arrêter.

Comme il est fabriqué avec la photo et le prénom de {prénom animal}, il ne peut pas être repris pour un simple changement d'avis (c'est la règle des produits personnalisés, article L221-28, 3° du Code de la consommation, rappelée avant la commande). En revanche, vos garanties restent entières : si l'objet arrive abîmé, défectueux ou différent de l'aperçu validé, on le remplace ou on vous rembourse.

Si votre demande vient d'un souci précis (prénom, photo, date de livraison), dites-le-nous : on cherchera la meilleure solution avec vous.

**Que faire (interne)**
- Vérifier le statut Printful. « Waiting for fulfillment » : on peut encore annuler gratuitement → utiliser le cas 7. « Being fulfilled » : plus d'annulation ni de remboursement possible chez Printful.
- Si le client insiste et que la demande est raisonnable (cadeau qui n'a plus de destinataire, par exemple) : geste commercial possible, **décision du fondateur**.

---

## 9. Demande de rétractation pour un produit personnalisé

**Objet :** Votre demande de rétractation pour la commande {numéro de commande}

Utiliser le modèle d'accusé de réception de `operations/retractation.md` (cas 2, produit personnalisé), **le jour même**, puis :

Bonjour {prénom client},

Nous avons bien reçu le {date et heure} votre demande de rétractation pour la commande {numéro de commande}.

Votre {produit} a été fabriqué avec la photo et le prénom de {prénom animal}. Comme indiqué sur la fiche produit et avant le paiement, le droit de rétractation ne s'applique pas aux produits personnalisés (article L221-28, 3° du Code de la consommation).

Cela ne change rien à vos garanties : si votre {produit} est défectueux, abîmé ou différent de ce que vous avez commandé, répondez-nous avec une photo et nous le remplaçons ou vous remboursons. Et si quelque chose vous déçoit, dites-nous quoi : on regarde ce qu'on peut faire.

**Que faire (interne)**
- Si l'impression n'est pas lancée : proposer plutôt l'annulation du cas 7 (décision du fondateur).
- Carte cadeau (non personnalisée) : la rétractation s'applique, 14 jours, voir `operations/retractation.md`, cas 1.

---

## 10. « Sera-t-il là pour Noël ? »

**Objet :** Votre cadeau et Noël : la réponse honnête

Bonjour {prénom client},

Merci pour votre message. On préfère vous répondre franchement : **non, une commande passée maintenant n'arrivera pas avant Noël.** Chaque objet est fabriqué à la demande (2 à 5 jours ouvrés après validation de l'aperçu), puis la livraison prend 4 à 10 jours ouvrés. Pour une commande de fin décembre, comptez sur début janvier.

Pour ne pas arriver les mains vides le jour J, voici ce que d'autres font :
- commander maintenant et glisser sous le sapin notre petite carte à imprimer « Votre cadeau est en préparation… il arrive début janvier » (on vous l'envoie en PDF si vous le souhaitez) ;
- [quand elle existera] offrir une carte cadeau, envoyée par e-mail juste après le paiement.

Si vous souhaitez commander, on s'occupe de {prénom animal} avec le même soin, simplement en janvier.

**Que faire (interne)**
- Joindre `designs/cartes/cadeau-annonce-a5.pdf` si le client le veut.
- Ne parler de la carte cadeau qu'au futur, tant qu'elle n'est pas en vente (voir le cas 22).

---

## 11. Colis en retard

**Objet :** Où en est le colis de {prénom animal} ?

Bonjour {prénom client},

Merci pour votre message, on comprend l'impatience. Voici où en est votre commande {numéro de commande} :

[Variante A : encore dans les délais]
Votre colis a été expédié le {date d'expédition}. Le délai de livraison est de 4 à 10 jours ouvrés (les week-ends et jours fériés ne comptent pas), soit une arrivée prévue au plus tard vers le {date limite}. Le suivi est ici : {lien de suivi}. Il reste parfois muet un ou deux jours, surtout pendant les fêtes : c'est normal.
Si rien n'a bougé d'ici le {date limite + 3 jours ouvrés}, écrivez-nous : on lance une enquête auprès du transporteur, et on vous propose une solution.

[Variante B : délai dépassé]
Votre colis aurait dû arriver vers le {date limite}, et ce n'est pas normal. On a ouvert une enquête auprès de notre partenaire d'impression et du transporteur aujourd'hui. On revient vers vous au plus tard le {date + 2 jours ouvrés} avec une réponse. Si le colis est considéré comme perdu, on refait votre {produit} et on vous le renvoie, sans frais pour vous.

**Que faire (interne)**
- Vérifier dans Printful : en production ou expédié ? Si encore en production au-delà de 5 jours ouvrés après la création : contacter le support Printful.
- Si expédié : suivre le numéro sur le site du transporteur, ou 17track / Parcelsapp.
- Plus de 3 jours ouvrés après la date de livraison estimée : signalement Printful « lost » (bouton *Report problem* de la commande). Délai Printful : **30 jours après la date de livraison estimée**, pas plus.
- Juridique, à faire relire : passé le délai annoncé, le client peut nous mettre en demeure puis annuler et être remboursé (art. L216-6 du Code de la consommation). Ne jamais faire attendre sans réponse.

---

## 12. Colis perdu

**Objet :** Le colis de {prénom animal} : on le refait

Bonjour {prénom client},

Le transporteur nous a confirmé que votre colis {numéro de commande} est perdu. On est vraiment désolés, surtout pour un objet qu'on attend avec impatience.

Bonne nouvelle quand même : on a gardé le fichier de votre {produit}. On le refait à l'identique et on vous le renvoie, **sans aucun frais pour vous**. Il part en fabrication {aujourd'hui / demain} : comptez 2 à 5 jours ouvrés de fabrication, puis 4 à 10 jours ouvrés de livraison. Vous recevrez le nouveau numéro de suivi par e-mail.

Vous préférez être remboursé plutôt que de recevoir un nouveau {produit} ? Dites-le-nous, c'est possible aussi.

Pouvez-vous juste nous confirmer votre adresse de livraison : {adresse} ?

**Que faire (interne)**
- Signalement Printful « package lost in transit » dans les 30 jours après la date de livraison estimée. Printful refait et renvoie gratuitement si le colis est considéré comme perdu par le transporteur.
- Printful peut demander de vérifier l'adresse et de contacter le bureau de poste local : le faire avant le signalement si possible, sans faire attendre le client plus de 48 h.
- Si Printful refuse : on refait quand même à nos frais (le client n'a pas reçu son bien ; voir `politique-defauts-printful.md`).

---

## 13. Colis marqué « livré » mais pas reçu

**Objet :** Votre colis {numéro de commande} : on vous aide à le retrouver

Bonjour {prénom client},

Le suivi indique que votre colis a été livré le {date}, mais vous ne l'avez pas reçu : on prend ça au sérieux. Avant tout, quelques vérifications qui règlent souvent le problème :
- jetez un œil autour de chez vous (boîte aux lettres, local à colis, gardien, voisins) : les livreurs déposent parfois le colis chez quelqu'un ;
- regardez si un avis de passage ou un point relais est indiqué dans le suivi : {lien de suivi} ;
- vous pouvez aussi contacter le transporteur avec le numéro de suivi, il a parfois une photo ou un lieu de dépôt précis.

Si le colis reste introuvable d'ici {date + 3 jours}, répondez-nous avec un petit mot qui confirme que vous ne l'avez pas reçu : on ouvre une réclamation auprès du transporteur et on vous propose une solution (nouvel envoi ou remboursement).

**Que faire (interne)**
- **Printful ne prend pas en charge** un colis marqué « livré » : la réclamation se fait auprès du transporteur, et un nouvel envoi se fait à nos frais (nouvelle commande Printful).
- Juridique, à faire relire : en France, le risque de perte reste au vendeur tant que le client n'a pas pris physiquement possession du bien (art. L216-4 du Code de la consommation). Dans le doute, on renvoie à nos frais après les vérifications. Voir `politique-defauts-printful.md`.
- Garder l'e-mail du client confirmant la non-réception (pièce pour la réclamation transporteur).

---

## 14. Adresse erronée ou colis retourné

**Objet :** Le colis de {prénom animal} nous revient : on corrige l'adresse

Bonjour {prénom client},

Le transporteur n'a pas pu livrer votre colis {numéro de commande} à l'adresse indiquée ({adresse}) : {motif du transporteur, par exemple « numéro de rue manquant » / « colis non retiré au point relais »}. Le colis est en route vers l'atelier d'impression.

Pouvez-vous nous confirmer l'adresse complète (numéro, rue, bâtiment, code postal, ville, et un numéro de téléphone pour le livreur si vous le souhaitez) ?

Ensuite, deux possibilités :
1. **On attend le retour du colis** à l'atelier puis on le renvoie à la bonne adresse. C'est la solution la plus simple, mais le retour peut prendre plusieurs semaines.
2. **On refait votre {produit} tout de suite** et on l'envoie à la bonne adresse : il arrive beaucoup plus vite.

[Proposition, décision du fondateur : les frais de réexpédition sont offerts la première fois ; pour une refabrication immédiate, participation de {montant}.]

**Que faire (interne)**
- Si le colis n'est pas encore parti : corriger l'adresse dans Printful (*Change address*, possible même pendant la fabrication).
- Retour à l'atelier : Printful prévient par e-mail ; on a **30 jours** pour réexpédier (Printful > Returns > la commande > *Change address*), sinon le colis est donné à une association. Les frais de réexpédition sont facturés par Printful quand l'adresse était fausse ou le colis non retiré. Délai de retour indiqué par Printful : en général 4 à 6 semaines.
- Si l'adresse de Shopify était juste et que l'erreur vient de nous (mauvaise recopie) : tout à nos frais, et on refait tout de suite.

---

## 15. Livraison hors de France métropolitaine

**Objet :** Livraison en {pays ou territoire}

Bonjour {prénom client},

Merci pour votre intérêt, ça nous fait très plaisir ! Pour l'instant, nous livrons uniquement en France métropolitaine : c'est là que nos délais et notre livraison incluse sont garantis.

Deux solutions en attendant :
- faire livrer chez un proche en France métropolitaine, qui vous le transmettra ou vous l'apportera ;
- nous laisser votre adresse e-mail : on vous écrira (une seule fois) le jour où la livraison vers {pays ou territoire} sera possible. Rien n'est prévu à une date précise pour le moment.

**Que faire (interne)**
- Noter la demande (pays, date) dans un onglet « demandes hors France » du suivi : utile pour décider d'ouvrir un marché.
- Ne pas promettre d'ouverture. Ne rien ajouter à une liste d'envoi sans l'accord écrit de la personne (sa réponse « oui » suffit, à garder).

---

## 16. Produit cassé à la réception

**Objet :** Votre {produit} est arrivé cassé : on le remplace

Bonjour {prénom client},

Oh non. Désolé que votre {produit} soit arrivé dans cet état, surtout après l'attente.

On le remplace, **sans frais pour vous**, et vous n'avez **pas besoin de nous le renvoyer**. Pour lancer la refabrication tout de suite, il nous faut juste quelques photos, prises à la lumière du jour :
1. le {produit} en entier, avec la partie cassée bien visible ;
2. un gros plan de la casse, avec une partie du dessin visible à côté ;
3. le carton du colis et, si possible, l'étiquette d'expédition.

Dès réception des photos, on lance la nouvelle fabrication : 2 à 5 jours ouvrés, puis 4 à 10 jours ouvrés de livraison. Vous préférez un remboursement ? C'est possible aussi, dites-le-nous.

Attention aux morceaux de céramique en jetant le mug.

**Que faire (interne)**
- Signalement Printful le jour même : commande > *Report problem* > type de problème, solution « reprint », photos (5 fichiers maximum, 15 Mo par image, une vidéo de 50 Mo maximum). **Délai Printful : 30 jours après la livraison.** La photo du produit **entier** est obligatoire, sinon Printful refuse.
- Passé 30 jours, Printful ne reprend plus : on refait à nos frais (garantie légale de 2 ans pour le client).
- Ne pas demander le renvoi d'un produit cassé : ni Printful ni nous n'en avons besoin.

---

## 17. Impression défectueuse

**Objet :** Le portrait de {prénom animal} n'est pas à la hauteur : on le refait

Bonjour {prénom client},

Merci de nous avoir écrit, et désolé : ce n'est pas le rendu qu'on vous avait montré sur l'aperçu. On refait votre {produit}, **à nos frais**, sans que vous ayez à nous le renvoyer.

Pour que notre partenaire d'impression le refasse au plus vite, pouvez-vous nous envoyer :
1. une photo du {produit} en entier, posé à plat ou bien de face, à la lumière du jour ;
2. un gros plan du défaut (trace, impression décalée, coulure, zone manquante…).

Dès qu'on les a, on lance la nouvelle fabrication et on vous tient au courant.

**Que faire (interne)**
- Comparer avec le fichier envoyé à Printful : si le défaut est dans **notre** fichier (photo floue acceptée, prénom mal placé), Printful ne prendra pas en charge → refabrication à nos frais (et revoir notre contrôle).
- Si le défaut vient de l'impression (placement, couleurs nettement fausses, mauvais produit) : signalement Printful *Report problem*, solution « reprint », photo du produit entier ; pour un problème de placement, Printful demande une photo à plat avec une règle ou un mètre à côté.
- Délai Printful : 30 jours après la livraison.

---

## 18. Couleur différente de l'écran

**Objet :** Les couleurs du portrait de {prénom animal}

Bonjour {prénom client},

Merci pour votre retour. Une petite différence entre l'écran et l'objet imprimé est normale : un écran est lumineux et chaque téléphone affiche les couleurs à sa façon, alors que l'encre sur le papier, la toile ou la céramique est forcément un peu plus douce. Sur le mug noir, en plus, les couleurs sont plus sombres, comme l'indique la fiche.

Pour qu'on puisse en juger, pouvez-vous nous envoyer une photo de votre {produit} à la lumière du jour, près d'une fenêtre, si possible à côté de l'écran qui affiche l'aperçu ?

- Si la différence est nette (une couleur franchement fausse, un portrait très terne ou très foncé par rapport à l'aperçu), c'est un défaut d'impression et on le refait à nos frais.
- Si c'est la petite différence habituelle, on vous le dira franchement, et on regardera quand même ce qu'on peut faire pour que vous soyez content.

**Que faire (interne)**
- Printful ne garantit pas une couleur exacte à 100 % : une légère variation n'est pas prise en charge. Une couleur franchement fausse (« wrong colors ») est un défaut d'impression couvert (signalement *Report problem*).
- Petite variation + client déçu : geste possible (par exemple 10 % remboursés), **décision du fondateur**. Ne jamais faire de prix barré ni de promotion pour compenser.

---

## 19. Le mug va-t-il au lave-vaisselle ?

**Objet :** Comment entretenir le mug de {prénom animal}

Bonjour {prénom client},

Bonne question ! Pour l'instant, nous vous conseillons **le lavage à la main**, à l'eau tiède avec une éponge douce (pas de grattoir ni de produit abrasif sur la zone imprimée). C'est le meilleur moyen de garder le portrait de {prénom animal} intact longtemps.

Nous ne donnons pas d'indication sur le lave-vaisselle ni sur le micro-ondes : nous préférons ne rien vous affirmer tant que nous n'avons pas la documentation écrite du fabricant.

**Que faire (interne)**
- **Ne jamais écrire** « va au lave-vaisselle » ou « va au micro-ondes », même si le client insiste, même si l'aide de Printful l'indique pour certains mugs : aucune déclaration de conformité contact alimentaire (règlement CE 1935/2004) n'a été reçue (journal de bord, section 7).
- Dès que Printful fournit la déclaration écrite, mettre à jour cette réponse, la FAQ et les fiches.

---

## 20. Demande de facture

**Objet :** Votre facture pour la commande {numéro de commande}

Bonjour {prénom client},

Avec plaisir : vous trouverez votre facture en pièce jointe (commande {numéro de commande} du {date}).

Petite précision : Petite Truffe est une micro-entreprise, la TVA n'est donc pas applicable (article 293 B du Code général des impôts). C'est pour cela que la facture n'indique pas de TVA.

Besoin d'une facture au nom d'une société, ou à une autre adresse ? Dites-nous simplement le nom et l'adresse à faire figurer.

**Que faire (interne)**
- Facture conforme (à faire relire) : nom et prénom suivis de « EI », adresse, **SIREN ou SIRET**, numéro de facture unique et chronologique, date, nom et adresse du client, désignation, quantité, prix unitaire et total, date de livraison, mention « TVA non applicable, art. 293 B du CGI ».
- Shopify ne produit pas cette facture tout seul : prévoir un modèle ou une application (journal de bord, section 7). **Tant que le SIRET n'est pas reçu**, demander conseil avant d'émettre une facture (mention provisoire « immatriculation en cours » à faire valider).
- Reporter la vente dans le livre des recettes.

---

## 21. Devis pour plusieurs produits

**Objet :** Votre sélection Petite Truffe pour {occasion}

Bonjour {prénom client},

Merci pour votre message, quelle belle idée ! Voici le détail de votre sélection, livraison incluse en France métropolitaine :

| Produit | Prénom | Prix |
|---|---|---|
| {produit 1} | {prénom animal 1} | {prix 1} |
| {produit 2} | {prénom animal 2} | {prix 2} |
| **Total** | | **{total}** |

[Si c'est sa première commande :] Votre code BIENVENUE10 (−10 %, une fois par client) s'applique sur l'ensemble de la commande : le total passe à {total remisé}.

Pour commander, deux options :
- ajouter chaque produit au panier sur le site, avec son prénom ;
- ou nous laisser faire : on prépare la commande pour vous et on vous envoie un lien de paiement sécurisé.

Bon à savoir : pour les produits avec photo, chaque portrait a son propre aperçu, que vous validez un par un. Les objets peuvent arriver dans des colis séparés.

**Que faire (interne)**
- Les prix sont ceux des fiches : **aucune remise inventée**. Une remise de quantité est une décision du fondateur (et doit respecter la marge de 40 % : journal de bord, section 3).
- Lien de paiement : Shopify > Commandes > Commandes provisoires > Créer une commande, ajouter les produits et le prénom de chaque article, puis « Envoyer la facture » [intitulés à vérifier].
- Tous les articles d'une même commande dans la même commande Printful.

---

## 22. Question sur la carte cadeau

**Objet :** La carte cadeau Petite Truffe

Bonjour {prénom client},

Merci de votre intérêt ! La carte cadeau Petite Truffe **n'est pas encore disponible**, mais elle est prévue : elle sera proposée en 35 €, 55 € ou 85 €, valable 12 mois, et envoyée par e-mail juste après le paiement. La personne qui la reçoit choisira elle-même son objet et nous enverra la photo de son compagnon.

En attendant, si votre souci est de ne pas avoir la photo de l'animal : vous pouvez commander dès maintenant et nous laisser l'adresse e-mail de la personne qui recevra le cadeau (avec son accord), ou nous transmettre la photo plus tard. On attend la photo le temps qu'il faut, et l'aperçu est validé avant toute impression.

Voulez-vous qu'on vous prévienne, une seule fois, le jour où la carte cadeau sera en ligne ?

**Que faire (interne)**
- Tant que la carte n'est pas créée (`operations/carte-cadeau.md`) : toujours au **futur**, sans date.
- Une fois en vente : remplacer ce texte par le mode d'emploi (code, carte A5 à imprimer, validité 12 mois, rétractation de 14 jours car la carte n'est pas personnalisée).

---

## 23. Le code BIENVENUE10 ne fonctionne pas

**Objet :** Votre code BIENVENUE10

Bonjour {prénom client},

Merci de nous avoir prévenus. Le code BIENVENUE10 donne −10 % sur la commande, **une fois par client**, et ne se cumule pas avec un autre code. S'il est refusé, c'est en général que :
- il a déjà été utilisé avec la même adresse e-mail ;
- un autre code est déjà saisi dans le panier ;
- il y a une faute de frappe (le code s'écrit en majuscules, sans espace : BIENVENUE10).

[Si le code n'a jamais été utilisé par ce client :] On a vérifié : vous ne l'avez jamais utilisé. Si votre commande est déjà passée, on vous rembourse la différence ({montant}) aujourd'hui. Sinon, réessayez ; si ça bloque encore, on vous envoie un lien de paiement avec la remise appliquée.

**Que faire (interne)**
- Shopify > Remises > BIENVENUE10 : vérifier le nombre d'utilisations et l'historique du client.
- Remboursement partiel de 10 % possible si le client avait droit au code et que la commande est passée.

---

## 24. Animal décédé (réponse très délicate)

> **Ton : sobre, doux, sans humour, sans exclamation, sans aucune incitation à l'achat.** Le client a écrit pour faire un portrait d'un animal qui est mort, ou nous apprend sa mort pendant la commande. On ne parle ni de prix ni de délai sauf s'il le demande, et on ne relance pas.

**Objet :** Le portrait de {prénom animal}

Bonjour {prénom client},

Merci de nous avoir écrit, et toutes nos pensées vous accompagnent. Perdre {prénom animal}, c'est perdre un membre de la famille.

Nous serons très heureux de préparer son portrait, avec tout le soin qu'il mérite. Il n'y a aucune urgence : prenez le temps de choisir la photo qui vous ressemble le plus, tous les deux.

Si les photos que vous avez sont anciennes, un peu floues ou mal éclairées, envoyez-les quand même. Nous les regardons une par une, nous vous disons honnêtement laquelle donnera le plus beau rendu, et vous voyez l'aperçu avant toute impression. Rien n'est imprimé sans votre accord.

Si vous préférez en parler avant, ou si vous avez la moindre question, nous sommes là.

Avec toute notre sympathie,
{prénom fondateur}, pour Petite Truffe

**Que faire (interne)**
- Étiquette de commande `souvenir` : priorité de traitement, contrôle de la photo par le fondateur lui-même, aperçu envoyé avec un mot personnel.
- Pas de relance automatique (désactiver les relances photo et aperçu pour cette commande : relances manuelles seulement, espacées, très douces).
- Photo et histoire **jamais** utilisées dans la communication, même avec un accord, sauf si le client le propose lui-même de façon explicite et écrite.
- Ne pas proposer d'autre produit, de code ou de coffret.

---

## 25. Influenceur qui demande un produit gratuit

**Objet :** Votre message à Petite Truffe

Bonjour {prénom ou pseudo},

Merci pour votre message et pour l'intérêt que vous portez à Petite Truffe ! {prénom animal} a une très belle bouille.

Nous sommes une toute petite marque qui démarre, et nous ne pouvons pas encore répondre favorablement à toutes les demandes de collaboration. Nous gardons précieusement votre message et votre compte, et nous reviendrons vers vous si un partenariat devient possible.

[Si le fondateur a décidé d'accepter :] Avec plaisir ! Nous vous offrons {produit} au portrait de {prénom animal}, sans aucune obligation de publication ni d'avis positif : vous publiez seulement si vous le souhaitez, et ce que vous en pensez vraiment. Si vous publiez, la mention « Collaboration commerciale » (ou « Produit offert ») est obligatoire. Pour la suite, il nous faut une photo de {prénom animal} et votre adresse de livraison en France métropolitaine.

**Que faire (interne)**
- **Tout produit offert est une dépense : décision du fondateur**, au cas par cas. Cadre et critères : `contenu/programme-createurs.md`.
- Jamais de produit offert en échange d'un avis positif ou d'une note. Jamais de demande de supprimer une mention de partenariat.
- Juridique, à faire relire : un produit offert est un avantage en nature ; la loi encadrant l'influence commerciale (loi n° 2023-451 du 9 juin 2023) impose une mention claire de la collaboration.

---

## 26. Client mécontent sur un réseau social

**Réponse publique (commentaire, courte) :**

> Bonjour {prénom client}, merci de nous l'avoir dit, et désolé pour cette déception. On veut vraiment arranger ça : nous vous écrivons en message privé (ou écrivez-nous à contact@atelierpetitetruffe.fr avec votre numéro de commande) et on trouve une solution ensemble aujourd'hui.

**Message privé :**

Bonjour {prénom client},

Merci d'avoir pris le temps d'écrire, même si c'est pour une mauvaise nouvelle : c'est comme ça qu'on s'améliore. On a lu votre commentaire et on veut régler le problème.

Pouvez-vous nous donner votre numéro de commande et, si c'est un souci sur l'objet, une photo à la lumière du jour ? On vous répond avec une solution concrète dans la journée.

**Que faire (interne)**
- Répondre publiquement **sous 24 h**, une seule fois, calmement ; puis tout régler en privé, avec le cas type qui correspond (16, 17, 11…).
- **Ne jamais supprimer** un avis ou un commentaire négatif parce qu'il est négatif. On peut masquer ou signaler seulement les insultes, les données personnelles ou les contenus illégaux.
- Une fois le problème réglé, on peut proposer au client de dire publiquement que c'est résolu, **sans contrepartie** et sans insister.
- Jamais de faux commentaire positif pour noyer le négatif.

---

## 27. Demande de suppression de données (RGPD)

**Objet :** Suppression de vos données personnelles

Bonjour {prénom client},

Nous avons bien reçu le {date} votre demande de suppression de vos données personnelles, et nous nous en occupons.

Voici ce que nous faisons, au plus tard le {date + 1 mois} :
- nous supprimons les photos de {prénom animal} que vous nous avez envoyées (boîte e-mail, ordinateur, fichiers d'impression) ;
- nous supprimons votre compte client et vous désinscrivons de tous nos e-mails ;
- nous demandons à notre partenaire d'impression de supprimer les fichiers liés à votre commande.

Une seule exception, prévue par la loi : nous devons garder les informations de facturation (nom, adresse, montant, date de la commande) pendant la durée légale de conservation des documents comptables. Elles ne servent à rien d'autre.

Nous vous confirmerons par e-mail quand tout sera fait.

**Que faire (interne)**
- Délai légal : **1 mois** pour répondre (RGPD, art. 12), à faire relire. Vérifier que la demande vient bien de l'adresse e-mail de la commande ; sinon, demander une confirmation depuis cette adresse (pas de pièce d'identité).
- Shopify : Clients > le client > Effacer les données personnelles [intitulé à vérifier ; Shopify peut retarder l'effacement si une commande est récente].
- Supprimer les e-mails et pièces jointes contenant les photos, le dossier `commandes/<n°>/` sur l'ordinateur, les fichiers dans la bibliothèque Printful ; écrire au support Printful pour les données de la commande.
- Garder une trace de la demande et de la réponse (date, ce qui a été supprimé), sans les données elles-mêmes.
- Conservation des pièces comptables : 10 ans (art. L123-22 du Code de commerce), à faire relire.
