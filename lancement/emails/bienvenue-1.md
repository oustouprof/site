# Bienvenue 1 : le code de bienvenue

> Séquence de bienvenue, e-mail 1 sur 3. Marketing (abonnés newsletter uniquement).

| Élément | Valeur |
|---|---|
| Déclencheur | Inscription à la newsletter (case non pré-cochée, voir README.md) |
| Moment d'envoi | Immédiatement après l'inscription (ou après confirmation si double opt-in activé) |
| Condition de sortie | Fin de séquence si la personne passe une commande, se désinscrit ou se plaint de spam |
| Objectif | Remercier, présenter la marque et la gamme en quelques lignes, donner le code BIENVENUE10 |
| **Statut** | **Ne pas activer** tant que les coûts réels ne sont pas vérifiés et que la remise BIENVENUE10 n'est pas créée (voir Notes de configuration) |

## Objet (2 variantes)

- A : Bienvenue chez Petite Truffe, voici vos -10 %
- B : Votre code de bienvenue est arrivé

## Pré-en-tête

Un petit cadeau pour votre première commande, et ce qui vous attend ici.

## Corps

Bonjour {{ customer.first_name | default: "" }},

Merci de nous avoir rejoints ! Chez Petite Truffe, la photo de votre chien ou de votre chat devient un objet à garder :

- **L'affiche portrait de votre animal**, 21 x 30 cm, papier mat : **39,90 €**
- **Le mug « Maman de [prénom] »**, au prénom de votre compagnon : **32,90 €**
- **Le coffret affiche + mug**, pour offrir les deux : **70,90 €**

Livraison incluse en France métropolitaine.

Chaque pièce est **personnalisée pour vous** (le prénom se saisit sur la fiche produit, la photo s'envoie par e-mail juste après la commande), puis produite à la demande par notre partenaire d'impression, en Europe pour les commandes françaises [À CONFIRMER avant activation : lieu de fabrication].

Pour vous souhaiter la bienvenue, voici votre code :

**BIENVENUE10**
**-10 % sur votre première commande**

<small>Code valable une fois par client, sur la première commande, pour toute la gamme (coffret compris). Non cumulable avec d'autres codes. Sans date de fin.</small>

Dans les prochains jours, nous vous enverrons deux courts e-mails : comment ça marche (et comment choisir la bonne photo), puis quelques idées cadeaux.

À très vite,
[NOM], pour Petite Truffe

## Bouton

**Découvrir la boutique** → `[URL BOUTIQUE]/discount/BIENVENUE10?redirect=/collections/all`

<small>Le lien `/discount/BIENVENUE10` de Shopify applique le code automatiquement au panier : [À VÉRIFIER une fois la réduction créée dans Remises].</small>

## Pied de page

Petite Truffe · [ADRESSE] · [EMAIL]
Vous recevez cet e-mail car vous vous êtes inscrit(e) à notre lettre d'information sur [URL BOUTIQUE].
[Se désinscrire] (lien de désinscription Shopify, obligatoire)

## Notes de configuration

- **BIENVENUE10 est validé par le tableau des marges** (marge après remise : affiche 36,8 %, mug 35,5 %, coffret 35,2 %, toutes au-dessus du seuil de 30 %), **mais à activer seulement après la vérification des coûts réels** dans le tableau de bord Printful (prix et port France) et des frais Shopify Payments. Le mug est juste au seuil : si les frais de paiement réels sont de 2,9 % au lieu de 2 %, il faut d'abord le passer à 33,90 € et le coffret à 71,90 € (voir `lancement/produits/selection.md`, section 6).
- Prix à recontrôler dans ce texte après la vérification des coûts (ils doivent être identiques à ceux des fiches produit).
- Créer ensuite la remise dans **Remises > Créer une remise > Montant de la commande** : code `BIENVENUE10`, 10 %, « Limiter à une utilisation par client », éligibilité « Clients sans commande » si l'option est disponible [À VÉRIFIER], non cumulable, **sans date de fin** (pas de date limite artificielle, décision de `produits/selection.md`).
- Ne pas afficher de compte à rebours ni de « dernières heures » : aucune fausse urgence n'est autorisée.
- Supprimer la mention [À CONFIRMER : lieu de fabrication] avant activation : soit en la remplaçant par le lieu vérifié (champ « Fulfilled in » de Printful), soit en retirant « en Europe pour les commandes françaises » si ce n'est pas vrai pour les deux produits.
