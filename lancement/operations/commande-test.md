# Commande test GRATUITE : checklist

> **0 € dépensé.** Le fondateur ne veut acheter aucun produit (décision du 21/12/2026). On utilise donc le **mode test de Shopify** : la commande est fausse, rien n'est débité et rien n'est fabriqué.
> **À faire dès maintenant :** pas besoin du SIRET ni d'un vrai moyen de paiement.
> **But :** vérifier tout le parcours client, et surtout que **la photo ajoutée sur la fiche arrive dans la commande**.

## 0. Activer le paiement de test

1. Shopify > **Paramètres > Paiements**.
2. Cherche le fournisseur de paiement de test, **« Bogus Gateway »**, dans la liste des fournisseurs tiers (l'intitulé exact en français est à vérifier à l'écran). Active-le.
3. Au paiement, tape ces fausses informations :
   - numéro de carte : **1** (paiement accepté) ;
   - nom : **Bogus Gateway** ;
   - date : n'importe quelle date future ;
   - code de sécurité : **111**.
4. **N'entre jamais ta vraie carte pendant ce test.**

> **TRÈS IMPORTANT : désactive « Bogus Gateway » après le test et avant de retirer le mot de passe.** Sinon, n'importe qui pourrait « payer » avec la fausse carte.

Si Shopify Payments est déjà activé, utilise plutôt son **mode test** : Paramètres > Paiements > Shopify Payments > Gérer > Activer le mode test, avec la carte 4242 4242 4242 4242, une date future et 3 chiffres au choix. Désactive-le ensuite.

## Ce que tu commandes (pour de faux)

- **1 mug « Maman de »** (`mug-maman-de`), modèle au choix.
- **1 affiche portrait 21×30** (`affiche-portrait-animal`), **avec une photo ajoutée par le bouton « Choisir sa photo »** (une photo que tu as le droit d'utiliser).
- Prénom : **« Câline »**, pour vérifier les accents.
- Code **BIENVENUE10**.
- Montant attendu : 34,90 + 29,90 = 64,80 € moins 10 % (6,48 €) = **58,32 €**, livraison 0 €.

La boutique est protégée : entre avec son mot de passe, de préférence **sur ton téléphone**.

---

## A. Avant de payer (fiche produit et panier)

- [ ] 1. Sur la fiche du mug, le champ **« Prénom de l'animal »** est visible et obligatoire : essaie d'ajouter au panier **sans prénom**, l'ajout doit être refusé.
- [ ] 2. Le champ refuse plus de **14 caractères** (essaie « Princesse Caramel », 17 caractères : il doit s'arrêter à 14).
- [ ] 3. Ajoute le mug avec « Câline », puis l'affiche avec « Câline ».
- [ ] 3 bis. **Photo** : « Photo choisie : … » s'affiche après ton choix, puis la photo apparaît dans le panier sous l'affiche.
- [ ] 4. **Panier sur mobile** : le prénom apparaît sous chaque produit, avec l'accent ; le modèle choisi est le bon ; les prix sont au format « 29,90 € » ; rien ne déborde de l'écran ; les boutons sont lisibles et cliquables.
- [ ] 5. **Boutons de paiement rapide** (Shop Pay, PayPal, Apple Pay, Google Pay, sur la fiche ou dans le panier) : essaie d'en utiliser un **depuis la fiche produit sans avoir tapé de prénom**. Si la commande peut partir sans prénom, **arrête-toi** et préviens Claude : il faudra masquer ces boutons avant d'ouvrir. Ne va pas jusqu'au paiement avec ce bouton.
- [ ] 6. Aucune phrase sur la fiche, dans le panier ou dans un bandeau ne promet une **livraison avant Noël**.

## B. Au paiement (checkout)

- [ ] 7. Entre ton adresse de livraison (en France métropolitaine).
- [ ] 8. **Livraison : un seul tarif proposé**, « Livraison standard (incluse) » à **0 €**. S'il y a un tarif à 7,99 € ou un deuxième choix « Standard », arrête-toi : les tarifs n'ont pas été supprimés.
- [ ] 9. **Aucune TVA facturée** : pas de ligne « TVA » ou « Taxes » avec un montant, pas de mention « dont TVA ». Le total est le prix affiché, sans rien ajouté.
- [ ] 10. Tape **BIENVENUE10** : la remise de 10 % apparaît **une seule fois**, sur le total des deux produits (−6,48 €). Essaie de le retaper ou d'ajouter un deuxième code : il ne doit pas se cumuler.
- [ ] 11. Les liens en bas de la page de paiement (CGV, remboursement, livraison, confidentialité, mentions légales) s'ouvrent et **ne contiennent aucun crochet** du type « [ADRESSE] ».
- [ ] 12. Paie avec la **fausse carte** du point 0. Tu arrives sur la page « Merci » avec un numéro de commande. Note-le.

## C. Après le paiement (administration Shopify et e-mails)

- [ ] 14. Dans **Commandes**, la commande existe, statut **« Payée »**, avec **le prénom « Câline » sous chaque article** (accents corrects) et le bon modèle. **La ligne « Photo » est là, et son lien ouvre ta photo en pleine taille.** C'est le point le plus important du test.
- [ ] 16. Tu reçois **l'e-mail de confirmation de commande** : bon numéro, bons produits, prénom visible, total 58,32 €, livraison 0 €, pas de TVA.
- [ ] 17. L'e-mail de confirmation contient **l'adresse de la boutique** (celle de Paramètres > Général) : c'est bien l'adresse publique que tu as choisie, pas une adresse privée que tu ne veux pas montrer.
- [ ] 18. L'e-mail de confirmation contient le **lien « Renoncer au contrat ici »** (fonction de rétractation obligatoire depuis le 19/06/2026) et ce lien ouvre la bonne page. Si la page n'existe pas encore, note-le : c'est bloquant pour l'ouverture (à faire relire).
- [ ] 19. Une fois le bloc « version 3 » collé (`emails/notifications/confirmation-commande.md`), l'e-mail dit « Bien reçu, merci pour la photo » et ne redemande pas la photo.
- [ ] 20. Réponds à cet e-mail avec **une photo d'animal** (une photo que tu as le droit d'utiliser) en pièce jointe : vérifie que la boîte **contact@atelierpetitetruffe.fr** la reçoit bien, avec la pièce jointe intacte.
- [ ] 21. L'e-mail arrive bien dans la **boîte de réception**, pas dans les indésirables (vérifie sur ton téléphone et sur un autre fournisseur d'e-mail si possible).
- [ ] 22. Essaie de repasser une petite commande avec **BIENVENUE10** et la même adresse e-mail, jusqu'à l'écran du code seulement : il doit être **refusé** (code limité à une fois par client). Ne paie pas cette deuxième commande.

## D. Printful (jusqu'à l'écran de confirmation)

Suis `traitement-commande.md` pour préparer les fichiers avec le script, puis :

- [ ] 23. Dans Printful : **Orders** > **New order** (commande manuelle). Ajoute l'**affiche 21×30** (produit 268, variante 8947) avec le fichier de l'affiche, et le **mug blanc 11 oz** (produit 19, variante 1320) avec le fichier du mug.
- [ ] 24. Adresse de livraison : la tienne (comme un client). Expédition : **standard**.
- [ ] 25. Avance jusqu'au récapitulatif, puis **arrête-toi : ne confirme pas et ne paie pas**. Voir le prix est gratuit.
- [ ] 26. **Relève le coût réel** affiché par Printful, ligne par ligne : prix de l'affiche, prix du mug, frais de port, **TVA** (montant et taux), **total**, et **la devise** (EUR ou USD). Fais une capture d'écran.
- [ ] 27. Note le **délai** annoncé par Printful (fabrication + livraison) et le pays de l'atelier s'il est indiqué.
- [ ] 28. Compare avec le coût prévu dans le journal : affiche 15,58 €, mug 12,65 €, soit **28,23 €** pour les deux. Note l'écart.

## E. Remettre au propre

- [ ] 29. Printful : laisse la commande en brouillon, ou annule-la. **Ne la confirme pas.**
- [ ] 30. Shopify : archive la commande test.
- [ ] 31. **Désactive « Bogus Gateway »** (ou le mode test).

**Ce que ce test ne prouve pas :** que les vrais paiements marchent. La vérification se fera avec la première vraie vente : regarde aussitôt dans Shopify que la commande est « Payée » et que le virement est prévu dans Finances.

## F. Ce que tu m'envoies après le test

- [ ] le **numéro de la commande** Shopify ;
- [ ] les **captures d'écran** : panier sur mobile, page de paiement (livraison, remise, total), page « Merci », e-mail de confirmation, e-mail de demande de photo ;
- [ ] le **relevé Printful** du point 26 (produits, port, TVA, total, devise) et le délai du point 27 ;
- [ ] ce qui **n'a pas marché** (numéro du point de cette liste et ce que tu as vu).

Ne m'envoie pas tes numéros de carte, ton IBAN ni ton adresse personnelle : masque-les sur les captures.
