# Après achat : le parcours complet, et la demande de photo de votre compagnon

> **Version 2 du 21/12/2026.** Ce fichier donne l'ordre de tous les e-mails après une commande, puis le texte du dernier : la demande de photo du client avec son objet. Brouillon, à faire relire (consentement à l'image).
> Mise en place : `emails/sequences-a-configurer.md`.

## Le parcours, dans l'ordre

| # | Moment | E-mail | Fichier | Envoi |
|---|---|---|---|---|
| 1 | Juste après le paiement | Confirmation de commande (prénom, demande de photo, guide photo, annonce de l'aperçu, délais) | `notifications/confirmation-commande.md` | Automatique (notification Shopify) |
| 2 | 48 h puis 5 jours sans photo | Relances photo | `notifications/relance-photo.md` | À la main |
| 3 | Photo reçue et fichier prêt | **L'aperçu**, puis relance à 48 h et message final si besoin | `bat-apercu.md` | À la main |
| 4 | Aperçu validé | « C'est parti » | `bat-apercu.md`, e-mail 4 | À la main |
| 5 | Colis expédié | « Votre colis est en route » (numéro de suivi) | `notifications/expedition.md` | Automatique quand la commande est marquée traitée avec le numéro de suivi |
| 6 | 3 jours après la livraison | Demande d'avis | `notifications/livraison-avis.md` | À la main au début, puis application d'avis |
| 7 | 10 jours après la livraison, si aucun problème signalé | **Une photo de votre compagnon avec son portrait ?** (ci-dessous) | ce fichier | À la main |

**Règles du parcours**
- Un e-mail transactionnel (1 à 5) ne contient **aucune promotion**, aucun code, aucun produit recommandé.
- Si le client a signalé un problème : on arrête les e-mails 6 et 7 tant qu'il n'est pas réglé.
- Commande « souvenir » (animal disparu) : pas d'e-mail 7, et l'e-mail 6 seulement si le fondateur le juge approprié.
- Vous préférez un seul e-mail après la livraison ? Ajoutez le paragraphe « photo » ci-dessous à la fin de l'e-mail d'avis, et supprimez l'e-mail 7.

---

## E-mail 7 : une photo de votre compagnon avec son portrait ?

| Élément | Valeur |
|---|---|
| Moment d'envoi | 10 jours après la livraison |
| Condition d'envoi | Aucun problème ouvert sur la commande ; pas une commande « souvenir » |
| Relance | Aucune |
| Objectif | Recevoir, si le client le veut bien, une vraie photo de l'objet chez lui, avec un accord clair pour la publier |

### Objet (2 variantes)

- A : {{ prénom de l'animal }} a-t-il pris la pose devant son portrait ?
- B : Une photo de famille, avec votre {{ produit }} ?

(Si le prénom de l'animal n'est pas disponible : « Votre compagnon a-t-il pris la pose ? »)

### Pré-en-tête

Rien ne nous fait plus plaisir que de voir nos portraits chez vous.

### Corps

Bonjour {{ customer.first_name }},

Votre commande Petite Truffe est chez vous depuis quelques jours. On espère que {{ prénom de l'animal }} a approuvé son portrait (ou au moins qu'il l'a reniflé).

Si vous avez une minute, on adorerait voir une photo de votre {{ produit }} à la maison, avec ou sans son modèle. Envoyez-la simplement en réponse à cet e-mail.

**Votre photo reste entre nous, sauf si vous nous dites le contraire.** Si vous êtes d'accord pour qu'on la partage, écrivez dans votre réponse la phrase suivante :

> « J'accepte que Petite Truffe publie cette photo sur son site et ses réseaux sociaux, avec le prénom de mon animal et sans mon nom. »

Sans cette phrase, nous ne publions jamais votre photo. Vous pouvez retirer votre accord à tout moment en écrivant à contact@atelierpetitetruffe.fr : nous la retirerons.

Et si quelque chose ne va pas avec votre objet, dites-le-nous aussi : on trouvera une solution.

Merci encore pour votre confiance,
[PRÉNOM DU FONDATEUR], pour Petite Truffe

### Pied de page

Petite Truffe · [ADRESSE PUBLIQUE DE LA BOUTIQUE] · contact@atelierpetitetruffe.fr
Vous recevez cet e-mail à la suite de votre commande {{ order.name }}.

### Règles

- **Aucune contrepartie** (code, réduction, cadeau) contre une photo ou un avis : par défaut, rien. Si un jour le fondateur décide d'un geste, il est le même pour tous, quelle que soit la photo ou la note, et il est annoncé clairement.
- Consentement : garder l'e-mail de réponse qui contient la phrase, avec sa date (dossier `commandes/<n°>/`). Publication en publicité payante = un deuxième accord, distinct.
- Pas de visage humain reconnaissable sans l'accord de la personne photographiée.
- Ne pas présenter une photo comme un témoignage : une citation doit être mot pour mot, avec l'accord du client.
- Les doubles accolades `{{ … }}` sont des emplacements : à remplacer à la main tant que l'envoi est manuel. Elles ne correspondent pas forcément à des variables Shopify.
