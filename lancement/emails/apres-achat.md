# Après achat : une photo de votre compagnon et votre avis sincère

> E-mail après livraison. Transactionnel / relation client. Brouillon, à faire relire (consentement image et avis en ligne).

| Élément | Valeur |
|---|---|
| Déclencheur | Commande marquée « livrée » (suivi du transporteur) ou, à défaut, expédition + [X] jours |
| Moment d'envoi | 5 jours après la livraison [À AJUSTER : 3 à 7 jours] |
| Condition d'envoi | Une fois par commande ; pas d'envoi si un ticket SAV est ouvert sur cette commande |
| Condition de sortie | Avis déposé ou photo reçue ; pas de relance automatique (au maximum un rappel manuel, à décider) |
| Objectif | Prendre des nouvelles, recueillir un avis authentique et, si la personne le veut, une photo réutilisable |

## Objet (2 variantes)

- A : Alors, le portrait de {{ animal }} a-t-il trouvé sa place ?
  (commande avec affiche ou coffret ; pour un mug seul : « Alors, ce mug “Maman de {{ animal }}”, il vous plaît ? » ; si le prénom de l'animal n'est pas disponible : « Alors, comment le trouvez-vous ? »)
  [VARIABLE {{ animal }} À VÉRIFIER : prénom saisi sur la fiche, propriété de ligne de commande]
- B : Votre avis compte, même s'il est mitigé

## Pré-en-tête

Deux minutes pour nous dire ce que vous en pensez (et une photo, si vous voulez).

## Corps

Bonjour {{ customer.first_name | default: "" }},

Votre commande Petite Truffe est arrivée il y a quelques jours. Nous espérons qu'elle vous plaît !

**Un souci ?** Impression, couleur, prénom mal orthographié, affiche pliée, mug ou colis abîmé : répondez à cet e-mail avec une photo du problème, nous trouvons une solution avec vous.

**Votre avis sincère**
Que vous soyez ravi(e) ou déçu(e), votre avis aide les prochains clients et nous aide à nous améliorer. Nous publions tous les avis, positifs comme négatifs, dans le respect de notre [politique de modération des avis]. [PAGE À RÉDIGER, Brouillon, à faire relire]

→ Bouton « Donner mon avis »

**Une photo de votre compagnon à côté de son portrait ou de votre mug ?**
Rien ne nous fait plus plaisir. Envoyez-la en réponse à cet e-mail.

Si vous êtes d'accord pour que nous la partagions, **écrivez dans votre réponse** la phrase suivante, ou cochez la case dans notre formulaire [LIEN FORMULAIRE] :

> « J'accepte que Petite Truffe publie cette photo sur son site et ses réseaux sociaux, avec le prénom de mon animal (sans mon nom). »

Sans cette phrase ou cette case cochée, votre photo reste entre nous : nous ne la publions jamais. Vous pouvez retirer votre accord à tout moment en écrivant à contact@atelierpetitetruffe.fr, et nous la retirerons.

Merci encore pour votre confiance,
[NOM], pour Petite Truffe

## Bouton principal

**Donner mon avis** → `[URL PAGE AVIS DE LA COMMANDE]` (application d'avis à choisir, par exemple Judge.me, offre gratuite [À VÉRIFIER])

## Pied de page

Petite Truffe · [ADRESSE] · contact@atelierpetitetruffe.fr
Vous recevez cet e-mail suite à votre commande n° {{ order.name }}.
[Se désinscrire des e-mails marketing] (si l'e-mail part par Shopify Email)

## Règles (à respecter)

- **Aucune contrepartie conditionnée à un avis positif.** Si un jour un geste est proposé (par exemple un code pour la prochaine commande), il est donné à toute personne qui laisse un avis, quelle que soit la note, et cela est indiqué sur la page des avis. Par défaut : aucune contrepartie.
- Ne jamais filtrer les avis négatifs ni réécrire un avis. Afficher si les avis sont contrôlés et comment (obligation d'information sur les avis en ligne, art. L111-7-2 du Code de la consommation [À FAIRE RELIRE]).
- Consentement image : la case du formulaire n'est **jamais pré-cochée** ; garder une trace (e-mail de réponse ou export du formulaire) avec la date. Ne pas publier de photo où apparaît un visage humain sans accord de cette personne.
- Ne pas présenter une photo client comme un témoignage écrit : si une phrase est citée, elle doit venir mot pour mot du client, avec son accord.
