# Bienvenue 1 : le code de bienvenue

> Séquence de bienvenue, e-mail 1 sur 3. Marketing (abonnés newsletter uniquement).

| Élément | Valeur |
|---|---|
| Déclencheur | Inscription à la newsletter (case non pré-cochée, voir README.md) |
| Moment d'envoi | Immédiatement après l'inscription (ou après confirmation si double opt-in activé) |
| Condition de sortie | Fin de séquence si la personne passe une commande, se désinscrit ou se plaint de spam |
| Objectif | Remercier, présenter la marque et la gamme en quelques lignes, donner le code BIENVENUE10 |
| **Statut** | **Ne pas activer** tant que la remise BIENVENUE10 n'est pas créée (voir Notes de configuration) |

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

Chaque pièce est **personnalisée pour vous** (le prénom se saisit sur la fiche produit, la photo s'envoie par e-mail juste après la commande), puis imprimée à la demande en Europe par notre partenaire d'impression.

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

Petite Truffe · [ADRESSE] · contact@atelierpetitetruffe.fr
Vous recevez cet e-mail car vous vous êtes inscrit(e) à notre lettre d'information sur [URL BOUTIQUE].
[Se désinscrire] (lien de désinscription Shopify, obligatoire)

## Notes de configuration

- **BIENVENUE10 est validé par le tableau des marges** avec les coûts réels relevés sur printful.com le 21/12/2026 et les frais Shopify Payments (1,5 % + 0,25 €) : marge après remise affiche 48,1 %, mug 47,7 %, coffret 49,6 %, toutes au-dessus du seuil de 30 % (voir `lancement/produits/selection.md`, section 6). La livraison du coffret reste une estimation, à vérifier.
- Les prix de ce texte doivent rester identiques à ceux des fiches produit (39,90 €, 32,90 €, 70,90 €).
- Créer ensuite la remise dans **Remises > Créer une remise > Montant de la commande** : code `BIENVENUE10`, 10 %, « Limiter à une utilisation par client », éligibilité « Clients sans commande » si l'option est disponible [À VÉRIFIER], non cumulable, **sans date de fin** (pas de date limite artificielle, décision de `produits/selection.md`).
- Ne pas afficher de compte à rebours ni de « dernières heures » : aucune fausse urgence n'est autorisée.
- Origine : le texte dit « imprimée à la demande en Europe » (impression en Espagne ou en Lettonie ; mug vierge fabriqué en Chine, papier fabriqué au Japon (à vérifier dans Printful, champ « Fulfilled in », avant activation)). Si la vérification contredit ce point, retirer « en Europe ». Ne jamais écrire « fabriqué en Europe ».
