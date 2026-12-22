# Panier abandonné 1 : un petit rappel, sans pression

> Relance de paiement abandonné, e-mail 1 sur 2. **Version 2 du 21/12/2026.**

| Élément | Valeur |
|---|---|
| Déclencheur | Paiement commencé avec une adresse e-mail, non terminé |
| Moment d'envoi | 1 heure après l'abandon |
| Condition d'envoi | Personnes abonnées au marketing par e-mail uniquement [à faire relire : base légale, voir `sequences-a-configurer.md`] |
| Condition de sortie | Commande passée, désinscription |
| Objectif | Répondre aux questions qui font hésiter, pas forcer l'achat |

## Objet (2 variantes)

- A : Votre création vous attend
- B : Une question avant de valider ?

## Pré-en-tête

Votre panier est gardé. Voici les réponses aux questions qu'on nous pose le plus.

## Corps

Bonjour {{ customer.first_name }},

Vous avez commencé à commander chez Petite Truffe. Votre panier est enregistré : vous pouvez le reprendre quand vous voulez.

[BLOC PANIER : image, produit, prénom saisi, prix ; ajouté automatiquement par Shopify]

Si vous hésitiez, voici ce qu'on nous demande souvent :

**Comment envoyer la photo ?** Après la commande, vous répondez simplement à l'e-mail de confirmation avec la photo en pièce jointe. Vous voulez être sûr(e) avant ? Envoyez-la dès maintenant en réponse à cet e-mail : on vous dit si elle convient.

**Et si le rendu ne me plaît pas ?** Avant chaque impression, vous recevez un aperçu par e-mail. On n'imprime qu'une fois que vous l'avez validé, et on ajuste le cadrage, la photo ou le prénom si besoin.

**Quand vais-je le recevoir ?** 2 à 5 jours ouvrés de fabrication après votre validation de l'aperçu (après la commande pour le mug « Maman de » et le duo de mugs), puis 4 à 10 jours ouvrés de livraison. La livraison est incluse en France métropolitaine.

**Et s'il arrive abîmé ?** On le refait ou on vous rembourse, sur simple photo, sans que vous ayez à le renvoyer. Vos garanties légales s'appliquent toujours.

[Bloc de fin d'année : à garder du 10 au 31 décembre, à retirer ensuite]
**Pour Noël**, soyons francs : une commande passée maintenant arrivera début janvier.

Une autre question ? Répondez à cet e-mail : une vraie personne vous lit.

[PRÉNOM DU FONDATEUR], pour Petite Truffe

## Bouton

**Reprendre ma commande** → lien du panier fourni par Shopify (bouton du modèle d'automatisation, à laisser tel quel)

## Pied de page

Petite Truffe · [ADRESSE PUBLIQUE DE LA BOUTIQUE] · contact@atelierpetitetruffe.fr
[Se désinscrire]

## À ne pas faire

- Pas de « dernières pièces », « stock limité », « votre panier expire », « plus que quelques heures » : tout est fabriqué à la demande, rien ne s'épuise.
- Pas de code promo automatique dans la relance (ne pas habituer les clients à abandonner leur panier pour obtenir une remise).
- Pas d'aperçu « en direct sur le site » : l'aperçu est envoyé par e-mail après la commande.
- « Imprimé en Europe », jamais « fabriqué en Europe ».
