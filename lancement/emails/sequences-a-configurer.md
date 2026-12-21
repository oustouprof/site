# Mettre en place les e-mails automatiques, sans rien payer

> **Version 1 du 21/12/2026.** Pour le fondateur, pas à pas. Rien n'a été activé dans Shopify : tout se fait à la main, dans l'administration.
> Les intitulés de menus viennent de l'aide Shopify et peuvent avoir légèrement changé : **[à vérifier dans l'interface]** quand c'est signalé. Si un menu n'existe pas, chercher le mot dans la barre de recherche en haut de l'administration.
> Ce fichier remplace, pour la configuration, les anciens `emails/README.md` et `emails/photo-personnalisation.md` (écrits pour 3 produits, sans aperçu) : ne plus les suivre.

## 1. Les outils, et ce qui est gratuit

| Outil | À quoi il sert ici | Prix |
|---|---|---|
| **Notifications Shopify** (Paramètres > Notifications) | E-mails liés à une commande : confirmation, expédition, carte cadeau | Gratuit, inclus |
| **Shopify Messaging** (l'application anciennement appelée « Shopify Email ») | Séquence de bienvenue, relance des paniers abandonnés | Sur le forfait Basic : **10 000 e-mails gratuits par mois** ; au-delà, environ 1 $ les 1 000 e-mails. Les e-mails de paiement abandonné ne comptent pas dans les 10 000 (aide Shopify, « Shopify Messaging email pricing ») |
| **Shopify Flow** | Rappels internes (photo, aperçu, avis), étiquettes de commande | Application gratuite de Shopify [disponibilité sur le forfait Basic à vérifier dans Applications > Shopify App Store > « Flow »] |
| Boîte contact@atelierpetitetruffe.fr | Aperçus, relances photo et aperçu, demande d'avis et de photo : **à la main** | Gratuit |

**Payant = décision du fondateur, rien n'est installé ni souscrit :**
- dépasser 10 000 e-mails marketing par mois (à 0 abonné au départ, ce n'est pas pour tout de suite) ;
- une application d'avis en offre payante, une application d'envoi de photo sur la fiche produit, une application de facturation ;
- un outil d'e-mailing externe (Klaviyo, Brevo…) ou l'envoi de SMS ;
- tout forfait Shopify supérieur.

**Pourquoi les aperçus et les relances restent manuels :** ce sont des e-mails personnels (une image, une réponse attendue). Shopify Messaging n'envoie que des e-mails marketing, aux abonnés, et Flow ne peut pas écrire directement à un client un e-mail personnalisé. Flow sert donc à **vous rappeler** d'écrire, au bon moment.

## 2. Avant de commencer (30 minutes, une seule fois)

1. **Authentifier le domaine d'envoi** : `operations/authentification-domaine-ionos.md`. Sans cela, les e-mails partent avec une adresse Shopify et finissent plus souvent en courrier indésirable.
2. **Adresse d'expéditeur** : Paramètres > Notifications > **E-mail de l'expéditeur** [intitulé à vérifier] = contact@atelierpetitetruffe.fr.
3. **Adresse de la boutique** : Paramètres > Général > Adresse de la boutique. Elle apparaît en pied de page des e-mails marketing (obligatoire). Utiliser l'adresse **publique** choisie pour les mentions légales (question 1 au fondateur).
4. **Case d'inscription non pré-cochée** : Paramètres > Paiement > section Marketing (« Afficher une case à cocher pour l'abonnement aux e-mails ») : activer l'affichage, **ne pas** pré-cocher [intitulés à vérifier]. Même règle pour le formulaire du pied de page.
5. **Double confirmation (double opt-in)** : Paramètres > Notifications > Notifications client > **Confirmation de l'abonnement au marketing** [intitulé à vérifier] : l'activer. Elle prouve le consentement.
6. Le code **BIENVENUE10** existe déjà (Remises). Ne pas en créer d'autre.

## 3. Séquence de bienvenue (3 e-mails)

Textes : `bienvenue-1.md`, `bienvenue-2.md`, `bienvenue-3.md`.

1. Administration Shopify > **Marketing > Automatisations** > **Créer une automatisation** (ou « Voir les modèles »).
2. Choisir le modèle **« Accueillir les nouveaux abonnés »** (en anglais « Welcome new subscribers ») [intitulé à vérifier]. Si Shopify demande d'installer Shopify Messaging, accepter : l'application est gratuite.
3. Déclencheur : **le client s'abonne au marketing par e-mail** (déjà réglé dans le modèle).
4. Premier e-mail : **Modifier l'e-mail**, coller l'objet, le pré-en-tête et le corps de `bienvenue-1.md`. Pour le prénom : bouton de personnalisation « Prénom du client », valeur de repli vide. Bouton : texte et lien du fichier.
5. Ajouter une étape **« Attendre »** : 2 jours. Puis une **condition** : « Le client a passé 0 commande » [libellé à vérifier] ; si oui → e-mail 2 (`bienvenue-2.md`).
6. Encore **« Attendre »** : 3 jours, même condition → e-mail 3 (`bienvenue-3.md`).
7. Vérifier en pied de chaque e-mail : adresse de la boutique et **lien de désinscription** (ajouté par Shopify, ne pas le retirer).
8. **Envoyer un test** à contact@atelierpetitetruffe.fr, l'ouvrir sur téléphone, cliquer sur chaque lien (le lien `/discount/BIENVENUE10` doit appliquer le code au panier, la page `/pages/guide-photo` doit exister).
9. **Activer** l'automatisation.

## 4. Relance des paniers abandonnés (2 e-mails)

Textes : `panier-abandonne-1.md`, `panier-abandonne-2.md`.

1. **Marketing > Automatisations** > modèle **« Récupérer les paiements abandonnés »** (en anglais « Abandoned checkout ») [intitulé à vérifier].
2. Premier e-mail **1 heure** après l'abandon, avec le texte de `panier-abandonne-1.md`. Garder le bloc produits et le bouton fournis par le modèle (ils contiennent le panier du client).
3. Étape « Attendre » **23 heures**, condition « n'a pas commandé », puis e-mail 2 (`panier-abandonne-2.md`). Pas de troisième e-mail.
4. **Destinataires : abonnés au marketing uniquement.** C'est le choix prudent en France : la CNIL considère qu'une relance commerciale par e-mail est de la prospection, qui demande en principe le consentement (https://www.cnil.fr/fr/la-prospection-commerciale-par-courrier-electronique). [À faire relire.]
5. **Éviter les doublons** : Shopify a aussi un e-mail de paiement abandonné « système » (Paramètres > Paiement > **E-mails de paiement abandonné** et Paramètres > Notifications > **Paiement abandonné**) [intitulés à vérifier]. N'en garder qu'un : soit l'automatisation ci-dessus, soit l'e-mail système, pas les deux.
6. Test, puis activation.

## 5. Après l'achat

Parcours complet : `apres-achat.md`. Ce qui est automatique et ce qui est manuel :

| E-mail | Comment | Où |
|---|---|---|
| Confirmation de commande | Automatique | Coller le bloc de `notifications/confirmation-commande.md` dans Paramètres > Notifications > Notifications client > **Confirmation de commande** |
| Relances photo (48 h, 5 jours) | Manuel, rappel par Flow (flux 1 ci-dessous) | `notifications/relance-photo.md` |
| Aperçu, relance 48 h, message final | Manuel, rappel par Flow (flux 2) | `bat-apercu.md` |
| Expédition | Automatique quand la commande est marquée traitée avec le suivi | Bloc de `notifications/expedition.md` dans **Confirmation d'expédition** |
| Avis à J+3 | Manuel, rappel par Flow (flux 3) ; plus tard une application d'avis | `notifications/livraison-avis.md` |
| Photo du client à J+10 | Manuel | `apres-achat.md`, e-mail 7 |

### Shopify Flow : trois rappels internes

Installer **Shopify Flow** (Applications > Shopify App Store > « Flow », gratuit), puis **Flow > Créer un flux de travail**. Les noms des déclencheurs et des actions ci-dessous sont ceux connus de Flow [à vérifier dans l'interface]. L'action **« Envoyer un e-mail interne »** (Send internal email) écrit à une adresse de la boutique, pas au client : c'est exactement ce qu'on veut.

**Flux 1 : photo attendue**
1. Déclencheur : **Commande créée**.
2. Condition : un des articles de la commande a un produit qui porte l'étiquette `photo-par-email`.
3. Action : **Ajouter des étiquettes à la commande** : `photo-attendue`.
4. **Attendre** 2 jours.
5. Condition : la commande porte toujours l'étiquette `photo-attendue`.
6. Action : **Envoyer un e-mail interne** à contact@atelierpetitetruffe.fr, objet « Relance photo 1 : commande {{order.name}} », texte « Envoyer la relance 1 (relance-photo.md). Chercher d'abord la photo dans les spams. »
7. **Attendre** 3 jours, même condition, e-mail interne « Relance photo 2 ».
Quand la photo arrive : retirer `photo-attendue` à la main et ajouter `photo-recue`. Le flux s'arrête alors de lui-même.

**Flux 2 : aperçu sans réponse**
1. Déclencheur : **Étiquettes ajoutées à la commande** [nom à vérifier], condition : l'étiquette ajoutée est `apercu-envoye`.
2. **Attendre** 2 jours, condition : la commande **n'a pas** l'étiquette `apercu-valide` → e-mail interne « Relance aperçu : commande {{order.name}} (bat-apercu.md, e-mail 2) ».
3. **Attendre** 3 jours, même condition → e-mail interne « Vérifier les jours ouvrés, puis message final (bat-apercu.md, e-mail 3) ».
Attention : Flow compte des jours **calendaires**, la règle parle de jours **ouvrés**. Le rappel arrive parfois en avance : toujours recompter avant d'envoyer le message final (exemple dans `bat-apercu.md`).

**Flux 3 : demande d'avis**
1. Déclencheur : **Événement d'expédition créé** (Fulfillment event created) [nom à vérifier], condition : statut = livré.
2. **Attendre** 3 jours.
3. Condition : la commande n'a pas l'étiquette `probleme` ni `souvenir`.
4. E-mail interne « Demander l'avis : commande {{order.name}} (notifications/livraison-avis.md) ».
Si le statut « livré » ne remonte pas (le numéro de suivi est collé à la main), ce flux ne se déclenchera pas : faire alors le suivi dans `operations/suivi-commandes.csv`.

Tester chaque flux avec la commande test (`operations/commande-test.md`) avant de compter dessus. Un flux qui ne se déclenche pas ne prévient pas : vérifier une fois par semaine **Flow > Activité récente**.

## 6. Calendrier : ce qu'il faudra changer plus tard

| Quand | Quoi |
|---|---|
| **1er janvier 2027** | Retirer les blocs « fin d'année » de `bienvenue-1`, `bienvenue-3`, `panier-abandonne-1`, `panier-abandonne-2` dans les automatisations (l'e-mail de confirmation, lui, gère les dates tout seul) |
| Le jour où la carte cadeau est en vente | Remplacer les phrases « en préparation » par un lien vers la carte cadeau |
| Quand la règle de l'aperçu est dans les CGV | Retirer l'avertissement de `bat-apercu.md` |
| Quand une application d'avis est installée | Remplacer le flux 3 par l'envoi automatique de l'application |
| Si Printful fournit la déclaration de contact alimentaire | Mettre à jour la FAQ et la réponse type n° 19 (entretien des mugs) |

## 7. Ce qu'on mesure (sans objectif inventé)

Une fois par semaine, dans Marketing : taux d'ouverture et de clic de chaque e-mail, désinscriptions, paniers récupérés. Dans le suivi des commandes : délai moyen entre commande et photo, entre aperçu et validation, part des impressions lancées sans réponse. Si plus d'une commande sur cinq attend sa photo plus de 5 jours, étudier une application d'envoi de photo sur la fiche (payante ou non : décision du fondateur).
