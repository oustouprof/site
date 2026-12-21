# Panier abandonné 2 : dernier rappel, tout en douceur

> Relance de paiement abandonné, e-mail 2 sur 2 (le dernier : pas d'e-mail 3).

| Élément | Valeur |
|---|---|
| Moment d'envoi | 24 h après l'abandon (23 h après l'e-mail 1) |
| Condition d'envoi | Commande toujours non passée ; abonné(e) marketing [À FAIRE RELIRE] |
| Condition de sortie | Commande passée, désinscription. Fin de la relance après cet e-mail dans tous les cas |
| Objectif | Proposer de l'aide (photo, choix du produit), puis laisser la personne tranquille |

## Objet (2 variantes)

- A : On vous aide à choisir la photo ?
- B : Besoin d'un coup de main pour votre création ?

## Pré-en-tête

Notre service client regarde votre photo avec vous, si vous le souhaitez.

## Corps

Bonjour {{ customer.first_name | default: "" }},

Choisir la bonne photo, le bon produit : ce n'est pas toujours évident, surtout pour un cadeau.

Si cela peut aider :

- **Envoyez-nous votre photo** en réponse à cet e-mail : nous vous disons si elle est assez nette pour une affiche 21 x 30 cm.
- **Hésitation entre l'affiche, le mug ou le coffret des deux ?** Dites-nous à qui c'est destiné, nous vous conseillons.
- **Suivi et délais** : environ 6 à 15 jours ouvrés après réception de la photo (ou après la commande pour le mug) [À CONFIRMER avant activation], livraison incluse, numéro de suivi envoyé à l'expédition.

Votre panier reste disponible :

[BLOC PANIER généré par Shopify]

Ce sera notre dernier rappel pour ce panier. Merci d'avoir pensé à Petite Truffe.

[NOM], pour Petite Truffe
Service client : contact@atelierpetitetruffe.fr · réponse sous [DÉLAI DE RÉPONSE À DÉFINIR, par exemple 48 h ouvrées]

## Bouton

**Revoir mon panier** → lien du panier Shopify [VARIABLE À VÉRIFIER]

## Pied de page

Petite Truffe · [ADRESSE] · contact@atelierpetitetruffe.fr
[Se désinscrire]

## Option (à décider par le fondateur, pas activée par défaut)

Si la personne est abonnée et n'a jamais commandé, on peut rappeler le code de bienvenue existant (« Pour rappel, votre code BIENVENUE10 reste valable une fois sur votre première commande »), **seulement une fois BIENVENUE10 activé** après la vérification des coûts réels. Ne pas créer de nouveau code « spécial panier », pour ne pas habituer les clients à abandonner leur panier.
