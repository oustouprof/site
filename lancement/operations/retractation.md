# Demandes de rétractation : quoi faire

La page **Renoncer au contrat** (`/pages/renoncer-au-contrat`, lien dans le pied de page) fonctionne en deux étapes :
1. le client remplit le formulaire ;
2. il relit ses réponses, puis clique sur « Confirmer la rétractation ».

La demande arrive alors par e-mail à l'adresse de la boutique, avec l'objet « Demande de rétractation (Renoncer au contrat) ».

**Statut : brouillon à faire relire.** La page est publiée, mais elle n'est visible que derrière le mot de passe. Valide son texte avant d'ouvrir la boutique.

## À chaque demande reçue

1. **Le jour même**, réponds au client par e-mail pour accuser réception. La loi demande un accusé de réception « sur un support durable », et un e-mail convient. Modèle :

   > Bonjour [prénom],
   > Nous avons bien reçu le [date et heure] votre demande de rétractation pour la commande [numéro], concernant : [produits].
   > [Cas 1 : carte cadeau ou produit non personnalisé] Nous vous remboursons sous 14 jours au plus tard, avec le même moyen de paiement. [Pour un produit déjà expédié : merci de nous le renvoyer à l'adresse indiquée ci-dessous ; le remboursement peut attendre que nous l'ayons reçu.]
   > [Cas 2 : produit personnalisé] Ce produit a été fabriqué avec la photo et le prénom de votre animal. Comme indiqué avant la commande, le droit de rétractation ne s'applique pas à ce type de produit (article L221-28, 3° du Code de la consommation). S'il est défectueux, abîmé ou différent de votre commande, répondez-nous avec une photo : nous le remplaçons ou le remboursons.
   > Belle journée,
   > Petite Truffe

2. Note la demande dans `operations/suivi-commandes.csv`, colonne « problème ».
3. **Carte cadeau :** désactive la carte dans Shopify (Produits > Cartes cadeaux), puis rembourse la commande.
4. **Commande pas encore envoyée chez Printful :** annule-la, rembourse, et ne crée rien dans Printful.

## À faire relire

- Les cas où un produit personnalisé n'est pas encore fabriqué. La loi n'oblige pas à accepter la rétractation, mais accepter un geste commercial est une décision à prendre.
- Le délai de remboursement et la question du renvoi des produits non personnalisés.
