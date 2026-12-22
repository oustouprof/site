# Bienvenue 1 : merci, et votre code de bienvenue

> Séquence de bienvenue, e-mail 1 sur 3. Marketing (abonnés à la newsletter uniquement). **Version 2 du 21/12/2026** : 7 produits, aperçu avant impression, guide photo, délais de fin d'année, carte cadeau annoncée au futur.
> Mise en place dans Shopify : `emails/sequences-a-configurer.md`.

| Élément | Valeur |
|---|---|
| Déclencheur | Inscription à la newsletter (case non pré-cochée) |
| Moment d'envoi | Immédiatement après l'inscription (ou après la confirmation, si le double opt-in est activé) |
| Condition de sortie | Commande passée, désinscription |
| Objectif | Remercier, dire en trois lignes ce qu'on fait et comment, donner le code BIENVENUE10 |
| Statut | Prêt. Le code BIENVENUE10 existe dans Shopify (−10 %, une fois par client, non cumulable) |

## Objet (2 variantes)

- A : Bienvenue chez Petite Truffe (et −10 % pour commencer)
- B : Votre code de bienvenue est arrivé

## Pré-en-tête

Un petit cadeau pour votre première commande, et comment ça marche.

## Corps

Bonjour {{ customer.first_name }},

Merci de nous avoir rejoints ! Chez Petite Truffe, la photo de votre chien ou de votre chat devient un objet qu'on garde : une affiche, une toile, un mug à sa bouille ou à son prénom.

**Comment ça marche, en trois étapes :**
1. Vous choisissez votre objet et vous tapez le prénom de votre compagnon.
2. Vous nous envoyez sa plus belle photo, en répondant à l'e-mail de confirmation.
3. Vous recevez un **aperçu avant l'impression** : on n'imprime qu'une fois que tout vous plaît.

Chaque objet est imprimé à la demande en Europe par notre partenaire d'impression, et la **livraison est incluse** en France métropolitaine.

Pour vous souhaiter la bienvenue :

**BIENVENUE10**
**−10 % sur votre commande**

<small>Code valable une fois par client, sur toute la boutique, non cumulable avec un autre code.</small>

[Bloc de fin d'année : à garder du 10 au 31 décembre, à retirer ensuite]
**Une commande passée fin décembre arrivera début janvier**, pas avant Noël : on préfère vous le dire tout de suite. Une carte cadeau Petite Truffe est en préparation ; elle sera envoyée par e-mail, et la personne qui la recevra choisira elle-même son objet.

Dans deux jours, on vous explique comment choisir la photo qui fera le plus beau portrait. Promis, c'est court.

À très vite,
[PRÉNOM DU FONDATEUR], pour Petite Truffe

## Bouton

**Découvrir les créations** → `https://atelierpetitetruffe.fr/discount/BIENVENUE10?redirect=/collections/personnalise`

<small>Le lien `/discount/BIENVENUE10` applique le code au panier. À tester une fois, depuis un navigateur privé, avant d'activer la séquence.</small>

## Pied de page

Petite Truffe · [ADRESSE PUBLIQUE DE LA BOUTIQUE] · contact@atelierpetitetruffe.fr
Vous recevez cet e-mail car vous vous êtes inscrit(e) à notre lettre d'information sur atelierpetitetruffe.fr.
[Se désinscrire] (lien ajouté par Shopify, obligatoire, ne pas le retirer)

## Notes

- `{{ customer.first_name }}` : utiliser le bouton de personnalisation de l'éditeur Shopify (« Prénom du client »), avec une valeur de repli vide si le prénom est inconnu ; sinon l'e-mail commencera par « Bonjour , ». Vérifier l'aperçu.
- Ne pas écrire « première commande » : Shopify limite BIENVENUE10 à une utilisation par client, mais ne le réserve pas aux nouveaux clients (journal de bord, section 7).
- Marge après BIENVENUE10 : la toile et le coffret toile + mug passent sous 40 % (journal de bord, section 3, et question 6 au fondateur). Si le fondateur exclut ces deux produits du code, ajouter « hors toile et coffret toile + mug » dans la petite ligne du code.
- Carte cadeau : **au futur uniquement**, sans date, tant qu'elle n'est pas en vente. Le jour où elle l'est, remplacer la phrase par un lien vers la carte.
- Aucune fausse urgence : pas de date de fin pour le code, pas de compte à rebours.
- Origine : « imprimé à la demande en Europe », jamais « fabriqué en Europe ».
