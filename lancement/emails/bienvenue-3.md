# Bienvenue 3 : idées cadeaux et coffret

> Séquence de bienvenue, e-mail 3 sur 3. Marketing.

| Élément | Valeur |
|---|---|
| Moment d'envoi | J+5 après l'e-mail 1 (J+3 après l'e-mail 2) |
| Condition d'envoi | Abonné(e) toujours inscrit(e), aucune commande passée |
| Condition de sortie | Fin de séquence après cet e-mail ; sortie anticipée si commande ou désinscription. Ensuite : newsletter normale |
| Objectif | Montrer les occasions d'offrir et le coffret affiche + mug |
| **Statut** | **Ne pas activer** tant que la remise BIENVENUE10 n'est pas créée dans Shopify (validée avec les coûts réels du 21/12/2026) : cet e-mail rappelle le code. Sinon, retirer la ligne de rappel du code avant activation. |

## Objet (2 variantes)

- A : Une idée cadeau qui a une truffe
- B : Pour qui sera votre prochain Petite Truffe ?

## Pré-en-tête

Anniversaire, adoption, Saint-Valentin… et notre coffret affiche + mug.

## Corps

Bonjour {{ customer.first_name | default: "" }},

Un objet avec la bouille d'un animal aimé, c'est un cadeau qu'on garde. Quelques idées :

**Pour l'anniversaire de votre animal** : son portrait en affiche, avec son prénom.

**Pour une adoption** : l'affiche portrait faite à partir de sa première photo à la maison.

**Pour la Saint-Valentin ou la Fête des mères** : le mug « Maman de [prénom] », au prénom de votre compagnon.

**Pour un proche qui a perdu son compagnon** : l'affiche portrait, tout en douceur. [Ton à valider par le fondateur avant usage.]

**Le coffret affiche + mug : 70,90 €**
L'affiche portrait de l'animal et le mug « Maman de [prénom] », pour offrir les deux. C'est 1,90 € de moins que les deux achetés séparément (39,90 € + 32,90 € = 72,80 €), livraison incluse.
Bon à savoir : l'affiche et le mug sont produits à la demande et peuvent arriver dans deux colis séparés, sans emballage cadeau [À CONFIRMER : envoi groupé].

[AVIS CLIENT RÉEL À AJOUTER QUAND IL EXISTE, mot pour mot et avec l'accord écrit du client ; sinon, supprimer cette ligne avant activation]

Pour offrir à temps, pensez au délai : environ 6 à 15 jours ouvrés après réception de la photo (ou après la commande pour le mug), un peu plus en période de fêtes [À CONFIRMER avant activation].

C'était le dernier e-mail de bienvenue. Ensuite, vous recevrez seulement nos nouveautés et nos idées de saison, [FRÉQUENCE À DÉFINIR, par exemple 2 fois par mois].

Merci de faire partie de l'aventure,
[NOM], pour Petite Truffe

<small>Votre code BIENVENUE10 : -10 %, une fois par client, sur la première commande (coffret compris), valable sans date de fin, non cumulable avec d'autres codes.</small>

## Bouton

**Voir les idées cadeaux** → `[URL BOUTIQUE]/collections/idees-cadeaux` [HANDLE DE COLLECTION À VÉRIFIER] ; lien direct possible vers le coffret : `[URL BOUTIQUE]/products/coffret-affiche-mug`

## Pied de page

Petite Truffe · [ADRESSE] · contact@atelierpetitetruffe.fr
[Se désinscrire]

## Notes

- La différence de 1,90 € est une remise réelle et permanente (prix du coffret fixé ainsi dès le départ) : ne pas l'afficher sous forme de prix barré.
- Prix validés avec les coûts réels du 21/12/2026 (39,90 + 32,90 = 72,80 € contre 70,90 € pour le coffret). Si un prix change un jour, recalculer la phrase « 1,90 € de moins » (voir `lancement/produits/selection.md`).
- Si Printful confirme un envoi groupé, remplacer la phrase sur les deux colis par l'information exacte.
