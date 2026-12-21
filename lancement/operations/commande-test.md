# Commande test réelle : checklist

> À faire le 22/12/2026, **après** : activation d'un moyen de paiement (`paiement-checklist.md`), suppression des tarifs de livraison « Standard », réglage des taxes et collage des politiques.
> **But :** vérifier tout le parcours comme un vrai client, avec un vrai paiement, jusqu'à l'écran de confirmation de Printful.
> **Règle : pas d'ouverture sans un paiement réel réussi à cette étape.**

## Ce que tu commandes

- **1 mug « Maman de »** (`mug-maman-de`), modèle au choix.
- **1 affiche portrait 21×30** (`affiche-portrait-animal`), modèle au choix.
- Prénom à taper : un prénom **avec un accent**, par exemple **« Câline »** (pour vérifier que les accents passent partout). Utilise le même prénom sur les deux produits.
- Paiement avec **ta propre carte** (ou ton compte PayPal si PayPal est le seul moyen activé), et le code **BIENVENUE10**.
- Montant attendu : 39,90 € + 32,90 € = 72,80 €, moins 10 % (7,28 €) = **65,52 €**, livraison 0 €. Si Shopify affiche un autre total, note-le.

La boutique est encore protégée par mot de passe : ouvre-la avec le mot de passe de la boutique, comme un client, de préférence **sur ton téléphone** (c'est là que la plupart des clients achèteront).

---

## A. Avant de payer (fiche produit et panier)

- [ ] 1. Sur la fiche du mug, le champ **« Prénom de l'animal »** est visible et obligatoire : essaie d'ajouter au panier **sans prénom**, l'ajout doit être refusé.
- [ ] 2. Le champ refuse plus de **14 caractères** (essaie « Princesse Caramel », 17 caractères : il doit s'arrêter à 14).
- [ ] 3. Ajoute le mug avec « Câline », puis l'affiche avec « Câline ».
- [ ] 4. **Panier sur mobile** : le prénom apparaît sous chaque produit, avec l'accent ; le modèle choisi est le bon ; les prix sont au format « 32,90 € » ; rien ne déborde de l'écran ; les boutons sont lisibles et cliquables.
- [ ] 5. **Boutons de paiement rapide** (Shop Pay, PayPal, Apple Pay, Google Pay, sur la fiche ou dans le panier) : essaie d'en utiliser un **depuis la fiche produit sans avoir tapé de prénom**. Si la commande peut partir sans prénom, **arrête-toi** et préviens Claude : il faudra masquer ces boutons avant d'ouvrir. Ne va pas jusqu'au paiement avec ce bouton.
- [ ] 6. Aucune phrase sur la fiche, dans le panier ou dans un bandeau ne promet une **livraison avant Noël**.

## B. Au paiement (checkout)

- [ ] 7. Entre ton adresse de livraison (en France métropolitaine).
- [ ] 8. **Livraison : un seul tarif proposé**, « Livraison standard (incluse) » à **0 €**. S'il y a un tarif à 7,99 € ou un deuxième choix « Standard », arrête-toi : les tarifs n'ont pas été supprimés.
- [ ] 9. **Aucune TVA facturée** : pas de ligne « TVA » ou « Taxes » avec un montant, pas de mention « dont TVA ». Le total est le prix affiché, sans rien ajouté.
- [ ] 10. Tape **BIENVENUE10** : la remise de 10 % apparaît **une seule fois**, sur le total des deux produits (−7,28 €). Essaie de le retaper ou d'ajouter un deuxième code : il ne doit pas se cumuler.
- [ ] 11. Les liens en bas de la page de paiement (CGV, remboursement, livraison, confidentialité, mentions légales) s'ouvrent et **ne contiennent aucun crochet** du type « [ADRESSE] ».
- [ ] 12. Paie avec ta propre carte. **Le paiement est accepté** et tu arrives sur la page « Merci » avec un numéro de commande (#1001 en principe). Note-le.
- [ ] 13. Ta banque affiche bien un paiement de 65,52 € au nom de **PETITE TRUFFE** (ou du libellé choisi), pas « Shopify » seul.

## C. Après le paiement (administration Shopify et e-mails)

- [ ] 14. Dans **Commandes**, la commande existe, statut **« Payée »**, avec **le prénom « Câline » sous chaque article** (accents corrects) et le bon modèle.
- [ ] 15. Le paiement apparaît dans **Finances > Virements** (Shopify Payments) ou dans l'**Activité** de ton compte PayPal, même si le virement vers ta banque est encore en attente.
- [ ] 16. Tu reçois **l'e-mail de confirmation de commande** : bon numéro, bons produits, prénom visible, total 65,52 €, livraison 0 €, pas de TVA.
- [ ] 17. L'e-mail de confirmation contient **l'adresse de la boutique** (celle de Paramètres > Général) : c'est bien l'adresse publique que tu as choisie, pas une adresse privée que tu ne veux pas montrer.
- [ ] 18. L'e-mail de confirmation contient le **lien « Renoncer au contrat ici »** (fonction de rétractation obligatoire depuis le 19/06/2026) et ce lien ouvre la bonne page. Si la page n'existe pas encore, note-le : c'est bloquant pour l'ouverture (à faire relire).
- [ ] 19. L'e-mail contient la **demande de photo** pour l'affiche (envoyer la photo à contact@atelierpetitetruffe.fr avec le numéro de commande), dans l'e-mail de confirmation ou dans un e-mail séparé.
- [ ] 20. Réponds à cet e-mail avec **une photo d'animal** (une photo que tu as le droit d'utiliser) en pièce jointe : vérifie que la boîte **contact@atelierpetitetruffe.fr** la reçoit bien, avec la pièce jointe intacte.
- [ ] 21. L'e-mail arrive bien dans la **boîte de réception**, pas dans les indésirables (vérifie sur ton téléphone et sur un autre fournisseur d'e-mail si possible).
- [ ] 22. Essaie de repasser une petite commande avec **BIENVENUE10** et la même adresse e-mail, jusqu'à l'écran du code seulement : il doit être **refusé** (code limité à une fois par client). Ne paie pas cette deuxième commande.

## D. Printful (jusqu'à l'écran de confirmation)

Suis `traitement-commande.md` pour préparer les fichiers avec le script, puis :

- [ ] 23. Dans Printful : **Orders** > **New order** (commande manuelle). Ajoute l'**affiche 21×30** (produit 268, variante 8947) avec le fichier de l'affiche, et le **mug blanc 11 oz** (produit 19, variante 1320) avec le fichier du mug.
- [ ] 24. Adresse de livraison : la tienne (comme un client). Expédition : **standard**.
- [ ] 25. Avance **jusqu'à l'écran de récapitulatif / confirmation**, sans encore cliquer sur le bouton final.
- [ ] 26. **Relève le coût réel** affiché par Printful, ligne par ligne : prix de l'affiche, prix du mug, frais de port, **TVA** (montant et taux), **total**, et **la devise** (EUR ou USD). Fais une capture d'écran.
- [ ] 27. Note le **délai** annoncé par Printful (fabrication + livraison) et le pays de l'atelier s'il est indiqué.
- [ ] 28. Compare avec le coût prévu dans le journal : affiche 15,58 €, mug 12,65 €, soit **28,23 €** pour les deux. Note l'écart.

## E. Décision : rembourser ou garder comme échantillon

C'est **ta décision** (question 7 de `questions-fondateur.md`).

- **Option 1 : garder comme échantillon** (environ 28 € pour les deux, à confirmer avec le relevé du point 26). Tu confirmes la commande dans Printful : ta carte est débitée, tu reçois les produits et tu peux faire de vraies photos. Ne rembourse pas la commande Shopify.
- **Option 2 : rembourser.** Dans Printful, **n'envoie pas** la commande (laisse-la en brouillon puis supprime le brouillon). Dans Shopify : **Commandes** > la commande > **Rembourser**. Vérifie que le remboursement apparaît sur ton compte bancaire sous quelques jours. Les frais de paiement de la commande test ne sont peut-être pas rendus en cas de remboursement (à vérifier).

- [ ] 29. Décision prise et notée : option 1 ou option 2.

## F. Ce que tu m'envoies après le test

- [ ] le **numéro de la commande** Shopify ;
- [ ] les **captures d'écran** : panier sur mobile, page de paiement (livraison, remise, total), page « Merci », e-mail de confirmation, e-mail de demande de photo ;
- [ ] le **relevé Printful** du point 26 (produits, port, TVA, total, devise) et le délai du point 27 ;
- [ ] le **montant exact débité** par ta banque et les **frais de paiement** affichés par Shopify ou PayPal pour cette commande ;
- [ ] ce qui **n'a pas marché** (numéro du point de cette liste et ce que tu as vu) ;
- [ ] ta décision du point 29.

Ne m'envoie pas tes numéros de carte, ton IBAN ni ton adresse personnelle : masque-les sur les captures.
