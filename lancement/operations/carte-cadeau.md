# Carte cadeau Petite Truffe : mise en place

**Pourquoi :** une commande passée fin décembre est livrée début janvier. La carte cadeau est le seul cadeau qu'on peut offrir à Noël en étant honnête sur les délais : elle est envoyée par e-mail juste après le paiement.

**État au 21/12, soir :** j'ai voulu créer la carte cadeau en brouillon par l'API, mais Shopify a refusé : les cartes cadeaux ne sont pas encore activées sur la boutique. Cette activation, toi seul peux la faire.

## À faire par toi (5 minutes)

1. Dans Shopify, ouvre **Produits > Cartes cadeaux**. Si Shopify te le demande, active les cartes cadeaux. Il faut parfois que les paiements soient configurés avant.
2. Clique sur **Ajouter un produit carte cadeau** (ou préviens-moi, et je le crée par l'API une fois l'activation faite).
3. Remplis la fiche :
   - **Titre :** Carte cadeau Petite Truffe
   - **Valeurs nominales :** 35 €, 55 € et 85 €. Ces montants sont à valider par toi (question 5).
   - **Description :** colle le texte ci-dessous.
   - **Statut :** Brouillon tant que tu n'as pas décidé.
4. Ouvre **Paramètres > Cartes cadeaux** et règle la **date d'expiration** : je propose 12 mois, à valider. Attention, ce réglage vaut pour toutes les cartes cadeaux.
5. Une fois la carte en ligne, je l'ajoute à la collection « Idées cadeaux », au menu et à l'accueil, et j'ajuste le bandeau.

## Texte de la fiche (à coller dans la description)

> **Le cadeau de dernière minute qui arrive à l'heure.** Vous voulez offrir un portrait de son animal, mais vous n'avez pas sa photo, ou plus le temps avant la fête ? Offrez la carte cadeau : la personne choisit elle-même son objet et nous envoie la plus belle photo de son compagnon.
>
> **Comment ça marche**
> 1. Choisissez le montant : 35 € (un mug), 55 € (une toile ou un duo de mugs), 85 € (un coffret).
> 2. Vous recevez la carte cadeau par e-mail juste après le paiement, avec un code à utiliser sur la boutique.
> 3. Imprimez notre jolie carte à offrir, recopiez le code dessus, et glissez-la sous le sapin.
> 4. La personne choisit son objet, indique le prénom de son animal et nous envoie sa photo. Nous nous occupons du reste.
>
> **Bon à savoir**
> - Utilisable sur tous les produits de la boutique, en une ou plusieurs fois.
> - Livraison toujours incluse en France métropolitaine pour l'objet choisi.
> - Pas de frais d'envoi pour la carte cadeau : elle est envoyée par e-mail.
> - La carte cadeau n'est pas un produit personnalisé : vous disposez de 14 jours pour vous rétracter après l'achat.

## Points à faire relire

- **Rétractation :** la carte cadeau ouvre droit à la rétractation de 14 jours. Il faut le dire dans les CGV.
- **Durée de validité :** elle doit apparaître sur la carte et dans les CGV.
- **Comptabilité en micro-entreprise :** le montant est-il une recette au moment où il est encaissé, ou au moment où la carte est utilisée ? À vérifier avec l'URSSAF ou un comptable.
- **Carte à imprimer :** le PDF est en préparation dans `designs/cartes/`. Il faudra l'envoyer dans **Contenu > Fichiers** de Shopify pour obtenir son lien, puis mettre ce lien dans l'e-mail de la carte cadeau.
