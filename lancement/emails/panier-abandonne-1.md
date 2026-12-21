# Panier abandonné 1 : un petit rappel, sans pression

> Relance de paiement abandonné, e-mail 1 sur 2.

| Élément | Valeur |
|---|---|
| Déclencheur | Paiement (checkout) commencé avec une adresse e-mail, non finalisé |
| Moment d'envoi | 1 h après l'abandon |
| Condition d'envoi | Uniquement les personnes ayant accepté de recevoir des e-mails marketing [À FAIRE RELIRE : base légale RGPD, voir README.md] |
| Condition de sortie | Commande passée, panier vidé, désinscription |
| Objectif | Rassurer et répondre aux questions, pas forcer l'achat |

## Objet (2 variantes)

- A : Votre création vous attend
- B : Une question avant de valider ?

## Pré-en-tête

Votre panier est enregistré. Voici les réponses aux questions fréquentes.

## Corps

Bonjour {{ customer.first_name | default: "" }},

Vous avez commencé à commander un objet Petite Truffe. Votre panier est enregistré : vous pouvez le reprendre quand vous voulez.

[BLOC PANIER : image, nom du produit, prénom saisi, prix ; généré automatiquement par Shopify]

Si vous hésitiez, voici ce qu'on nous demande souvent :

**Comment envoyer la photo ?** Après la commande, nous vous écrivons pour vous la demander : vous répondez simplement avec la photo en pièce jointe. Vous préférez être sûr(e) avant ? Envoyez-la dès maintenant en réponse à cet e-mail : nous vous disons si elle est assez nette pour l'impression.

**Quand vais-je le recevoir ?** Comptez environ 6 à 15 jours ouvrés après réception de la photo, ou après la commande pour le mug [À CONFIRMER avant activation]. Chaque objet est imprimé à la demande en Europe par notre partenaire d'impression. La livraison est incluse dans le prix, en France métropolitaine.

**Et s'il y a un problème ?** Un objet abîmé ou mal imprimé est remplacé ou remboursé. Les détails sont dans notre [politique de retour]. [CONDITIONS À VÉRIFIER, Brouillon, à faire relire]

Une autre question ? Répondez simplement à cet e-mail, une vraie personne vous lit.

[NOM], pour Petite Truffe

## Bouton

**Reprendre ma commande** → `{{ checkout_url }}` (lien du panier fourni par Shopify) [NOM DE LA VARIABLE À VÉRIFIER dans le modèle]

## Pied de page

Petite Truffe · [ADRESSE] · contact@atelierpetitetruffe.fr
[Se désinscrire]

## À ne pas faire

Pas de « dernières pièces », « stock limité », « votre panier expire » ni de code promo automatique dans cet e-mail : les produits sont fabriqués à la demande, il n'y a pas de rupture. Ne pas parler d'aperçu sur la page produit : il n'y a pas d'outil de personnalisation photo en direct sur le site. Pour l'origine, écrire « imprimé en Europe », jamais « fabriqué en Europe » (impression en Espagne ou en Lettonie ; mug vierge fabriqué en Chine, papier fabriqué au Japon (à vérifier dans Printful, champ « Fulfilled in », avant activation)).
