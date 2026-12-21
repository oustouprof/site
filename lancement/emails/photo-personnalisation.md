# Envoi de la photo de personnalisation

> E-mail transactionnel (lié à la commande, pas de marketing). **Mise à jour du 22/12/2026 : le client peut maintenant ajouter sa photo sur la fiche produit (facultatif) ; ce fichier reste valable pour ceux qui ne l'ont pas fait, et le bloc de `notifications/confirmation-commande.md` (version 3) ne redemande pas la photo si elle est déjà là. Liste des produits avec photo à jour : voir ce bloc.** À l'origine, cet e-mail part **après chaque commande contenant un produit avec photo**, c'est-à-dire l'affiche portrait (`affiche-portrait-animal`) et le coffret affiche + mug (`coffret-affiche-mug`). Une commande qui ne contient qu'un mug « Maman de [prénom] » (`mug-maman-de`) n'en a pas besoin : le prénom est saisi sur la fiche produit.

| Élément | Valeur |
|---|---|
| Déclencheur | Commande créée, avec au moins un produit portant l'étiquette `photo-par-email` (affiche, coffret) |
| Moment d'envoi | Juste après la commande (dans les minutes qui suivent) |
| Délai pour envoyer la photo | [X] jours ouvrés après la commande [À DÉFINIR, suggestion : 3 jours ouvrés] |
| Condition de sortie | Photo reçue et validée ; ou commande annulée/remboursée |
| Relance | Une relance manuelle ou automatique à la moitié du délai si rien n'est reçu [À DÉCIDER] |
| Objectif | Récupérer une photo exploitable et confirmer le prénom, sans bloquer la commande |

## Objet (2 variantes)

- A : Envoyez-nous la photo pour votre commande {{ order.name }}
- B : Il ne manque plus que la photo de votre compagnon

## Pré-en-tête

Répondez à cet e-mail avec la photo : nous lançons ensuite la fabrication.

## Corps

Bonjour {{ customer.first_name | default: "" }},

Merci pour votre commande **{{ order.name }}** !

Pour préparer l'affiche portrait de votre animal, il nous faut maintenant sa photo.

**Comment nous l'envoyer**
Répondez simplement à cet e-mail avec :
1. **La photo** en pièce jointe (format JPG ou PNG, idéalement l'original de votre téléphone) ;
2. **Votre numéro de commande** : {{ order.name }} ;
3. Si vous avez commandé plusieurs affiches : quelle photo va sur quelle affiche ;
4. Si le prénom saisi sur la fiche comporte une faute : la bonne orthographe.

**Pour un beau résultat**
- **Lumière du jour**, sans flash ;
- **Photo nette**, mise au point sur les yeux ;
- **Au moins 1 800 px sur le grand côté** pour une affiche 21 x 30 cm (évitez les captures d'écran et les photos reçues par messagerie, souvent compressées) ;
- L'animal **en entier ou bien cadré**, sans oreilles coupées.

**Délai**
Merci de nous l'envoyer **sous [X] jours ouvrés** [À DÉFINIR]. Le délai de fabrication et de livraison (environ 6 à 15 jours ouvrés [À CONFIRMER]) démarre à la réception de la photo.

Sans nouvelles de votre part passé ce délai, nous vous recontacterons avant toute décision sur la commande. [PROCÉDURE À DÉFINIR : relance, annulation et remboursement ? Brouillon, à faire relire, à aligner avec les CGV]

Si la photo reçue n'est pas assez nette pour l'impression, nous vous prévenons avant de lancer la fabrication.

Merci, et à très vite,
[NOM], pour Petite Truffe
contact@atelierpetitetruffe.fr · [TÉLÉPHONE si affiché]

## Bouton

**Répondre avec ma photo** → `mailto:contact@atelierpetitetruffe.fr?subject=Photo%20commande%20{{ order.name }}`
(Alternative : lien vers un formulaire de dépôt [LIEN FORMULAIRE À CRÉER].)

## Notes

- Transactionnel : pas de promotion, pas de code, pas de produits recommandés dans cet e-mail.
- Coffret : le mug part avec le prénom saisi sur la fiche ; seule l'affiche attend la photo. Les deux sont validés ensemble dans Printful une fois le fichier de l'affiche prêt (pour ne pas envoyer le mug seul) [À DÉCIDER].
- Fichier d'impression : PNG ou JPEG sRGB, 150 dpi minimum (Printful) ; à 300 dpi, 21 x 30 cm donne 2480 x 3543 px (à confirmer avec le gabarit).
- Données : les photos reçues servent uniquement à fabriquer la commande et sont transmises au partenaire d'impression (Printful, fournisseur retenu). Durée de conservation : [À DÉFINIR dans la politique de confidentialité, Brouillon, à faire relire].
