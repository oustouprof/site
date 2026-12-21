# Traiter une commande, pas à pas

> Objectif : **15 minutes par commande**, sans compter le temps où l'on attend le client (photo, validation de l'aperçu).
> À chaque étape, remplis la ligne de la commande dans `suivi-commandes.csv` (ouvre-le avec Google Sheets ou LibreOffice ; dans Excel : Données > À partir d'un fichier texte/CSV, séparateur « virgule », encodage UTF-8).
> Rappel : il n'y a **aucun lien automatique** entre les produits Shopify et Printful. Chaque commande se crée **à la main** dans Printful, et c'est **ta carte** qui est débitée quand tu confirmes.

---

## Étape 1. Réception de la commande (2 min)

1. Shopify t'envoie un e-mail « Nouvelle commande ». Ouvre **Commandes** > la commande.
2. Vérifie qu'elle est **« Payée »**. Si elle est « En attente » ou « Paiement refusé » : ne fais rien dans Printful.
3. Ajoute une ligne dans `suivi-commandes.csv` : n° de commande, date, produit, modèle, prénom, prix payé, remise.

## Étape 2. Vérifier la commande (2 min)

Pour **chaque article** de la commande :
- [ ] **Produit** : lequel des 7 (affiche, mug « Maman de », coffret affiche + mug, toile, mug portrait, duo de mugs, coffret toile + mug).
- [ ] **Modèle** : 1, 2 ou 3 (affiche, mug, coffrets) ; couleur pour le mug portrait (noir, ou blanc intérieur rose).
- [ ] **Prénom** : recopie-le **lettre par lettre** depuis la commande, avec ses **accents** (é, è, ë, ï, ç…), ses majuscules et ses espaces. Ne corrige jamais l'orthographe toi-même.
- [ ] **Duo de mugs** : vérifie les deux textes (« Maman de » et « Papa de ») et les prénoms saisis.
- [ ] **Adresse de livraison** : nom, numéro, rue, code postal, ville, en France métropolitaine. Si elle semble incomplète (pas de numéro, code postal qui ne correspond pas à la ville), écris au client avant d'aller plus loin.

Si un doute existe sur le prénom (faute probable, emoji, caractère bizarre) : écris au client et attends sa réponse écrite.

## Étape 3. Attendre la photo (temps d'attente, non compté)

Produits **avec photo** : affiches (21×30, 30×40, souvenir), toile, mug portrait, housse de coussin (en brouillon depuis le 21/12), plaid (en brouillon depuis le 21/12), coffret affiche + mug, coffret toile + mug. Le mug « Maman de », le duo de mugs, le tote brodé et le bandana (en brouillon depuis le 21/12) n'en ont pas besoin.

**Depuis le 22/12 : le client peut ajouter sa photo sur la fiche produit** (champ facultatif « Choisir sa photo »). Ouvre la commande dans Shopify : si la ligne du produit affiche une propriété **« Photo »** avec un lien, la photo est déjà là. Clique sur le lien, télécharge le fichier original et passe directement à l'étape 4 (pas de relance). Sans propriété « Photo », la demande par e-mail ci-dessous s'applique. **À tester une fois** avant l'ouverture : commande test avec une photo, vérifier que le lien apparaît dans la commande et que le fichier téléchargé est en pleine résolution.

- **À la commande** : la demande de photo part avec l'e-mail de confirmation (voir `emails/photo-personnalisation.md`).
- **Relance 1, à 48 h** sans photo : réponds au fil de l'e-mail du client :
  > Bonjour, petit rappel : pour lancer la fabrication de votre commande [n°], il nous manque la photo de votre compagnon. Il suffit de répondre à cet e-mail avec la photo en pièce jointe (de préférence l'original de votre téléphone). Merci !
- **Relance 2, à 5 jours** sans photo :
  > Bonjour, nous n'avons toujours pas reçu la photo pour votre commande [n°]. Sans photo, nous ne pouvons pas la fabriquer. Pouvez-vous nous l'envoyer en répondant à cet e-mail ? Si vous préférez annuler, dites-le-nous et nous vous rembourserons.
- **Après la relance 2** : ce qu'on fait (attente, annulation, remboursement) doit suivre ce que disent les CGV. Procédure à écrire et à faire relire.
- Note les dates des relances dans la colonne « problème » du suivi.

## Étape 4. Contrôler la photo (2 min)

- [ ] **Taille** : au moins **1 800 px** sur le grand côté pour un bon résultat. **En dessous de 900 px**, demande une autre photo (c'est sous le minimum de Printful). Le script affiche aussi un avertissement.
- [ ] **Netteté** : zoome sur les yeux de l'animal. Flou, bougé ou très sombre : demande une autre photo.
- [ ] **Pas une capture d'écran** ni une photo reçue par messagerie (souvent trop compressée).
- [ ] **Cadrage** : le script recadre **au centre**. Si la tête de l'animal n'est pas au centre, recadre la photo avant (avec l'outil photo de l'ordinateur) en gardant le maximum de pixels.
- [ ] **Contenu** : c'est bien un animal ; pas de marque, de personnage ou d'œuvre connue au premier plan ; pas de visage de personne en gros plan si le client ne l'a pas demandé.
- [ ] Enregistre la photo dans un dossier `commandes/<n°>/photo.jpg` sur ton ordinateur. Coche « photo reçue » dans le suivi.

## Étape 5. Préparer le fichier d'impression avec le script (3 min)

> **Méthode conseillée depuis le 21/12 au soir : `preparer_commande.py`.** Une seule commande fabrique le fichier d'impression, l'aperçu « APERÇU » à envoyer au client et la fiche à relire, pour tous les produits. Il range tout hors du dépôt. Mode d'emploi : début de `designs/outils/LISEZ-MOI.md`. La suite de cette étape décrit l'ancienne méthode, qui marche toujours.

Le script est `lancement/designs/outils/petite_truffe_designs.py`. Il a besoin de Python 3, de Pillow et de cairosvg. Sur Windows, remplace `python3` par `py`, et écris chaque commande **sur une seule ligne** (sans le `\` de fin de ligne).

Va dans le dossier du script :
```bash
cd lancement/designs/outils
```

**Avant chaque nouvelle série de commandes, regarde l'aide**, car la liste des produits évolue :
```bash
python3 petite_truffe_designs.py --help
```
Le 21/12/2026 au soir, l’aide propose `--produit` avec `affiche-portrait-animal`, `mug-maman-de`, `toile-portrait-animal`, `mug-portrait-animal` et `coffret-toile-mug` (les 5 codes sont en place ; le coffret affiche + mug et le duo se font avec deux fichiers, voir plus bas), ainsi que `--modele 1|2|3`, `--prenom`, `--prefixe` (texte avant le prénom), `--photo`, `--sortie`, et pour la toile `--bord-toile aucun|miroir` et `--marge-toile` (réglages à confirmer chez Printful). L'option `--controle-seul` contrôle la photo sans fabriquer de fichier : pratique à l'étape 4.

### Produits déjà gérés par le script

Affiche (avec photo) :
```bash
python3 petite_truffe_designs.py --produit affiche-portrait-animal --modele 2 \
    --prenom "Câline" --photo commandes/1001/photo.jpg --sortie commandes/1001/affiche-1001.png
```

Mug « Maman de » (sans photo) :
```bash
python3 petite_truffe_designs.py --produit mug-maman-de --modele 1 \
    --prenom "Câline" --sortie commandes/1001/mug-1001.png
```

Coffret affiche + mug : **deux fichiers, avec le même numéro de modèle et le même prénom** (modèle 1 = Arche + Classique, 2 = Médaillon + Badge et pattes, 3 = Géométrique + Étoiles) :
```bash
python3 petite_truffe_designs.py --produit affiche-portrait-animal --modele 3 \
    --prenom "Câline" --photo commandes/1002/photo.jpg --sortie commandes/1002/affiche-1002.png
python3 petite_truffe_designs.py --produit mug-maman-de --modele 3 \
    --prenom "Câline" --sortie commandes/1002/mug-1002.png
```

Duo de mugs Maman/Papa : **deux fichiers de mug**, le second avec `--prefixe "Papa de"` (modèle et prénoms selon la commande) :
```bash
python3 petite_truffe_designs.py --produit mug-maman-de --modele 1 \
    --prenom "Câline" --sortie commandes/1003/mug-maman-1003.png
python3 petite_truffe_designs.py --produit mug-maman-de --modele 1 --prefixe "Papa de" \
    --prenom "Câline" --sortie commandes/1003/mug-papa-1003.png
```

### Toile, mug portrait, coffret toile + mug

Ces trois codes sont dans l’aide depuis le 21/12 au soir. Si un jour l’aide affiche autre chose que ce document, suis l’aide.

Toile 8×10 po (avec photo) :
```bash
python3 petite_truffe_designs.py --produit toile-portrait-animal --modele 1 \
    --prenom "Câline" --photo commandes/1004/photo.jpg --sortie commandes/1004/toile-1004.png
```

Mug portrait (avec photo) :
```bash
python3 petite_truffe_designs.py --produit mug-portrait-animal --modele 1 \
    --prenom "Câline" --photo commandes/1005/photo.jpg --sortie commandes/1005/mug-portrait-1005.png
```

Coffret toile + mug :
```bash
python3 petite_truffe_designs.py --produit coffret-toile-mug --modele 1 \
    --prenom "Câline" --photo commandes/1006/photo.jpg --sortie commandes/1006/coffret-1006.png
```
Vérifie avec `--help` si ce code produit fabrique **deux fichiers** (toile + mug) ou un seul. S'il n'existe pas, prépare la toile avec `toile-portrait-animal` et le mug avec `mug-maman-de`.

### Ce que fait le script, et quoi vérifier

- Il écrit le PNG d'impression (300 dpi, fond transparent pour le mug) et un SVG à côté.
- Si le prénom est trop long, il affiche **« À REFAIRE (prénom trop long) »** et s'arrête. Propose alors au client un autre modèle (le modèle 2 du mug est le plus étroit) ou un prénom plus court. N'abrège jamais toi-même.
- **Ouvre le PNG** et vérifie : prénom lettre par lettre (accents compris), photo nette et bien cadrée, rien de coupé.

### Aperçu au client (bon à tirer), obligatoire pour les produits avec photo

La fabrication ne commence qu’**après la validation de l’aperçu** : c’est ce que disent les fiches produits (« 2 à 5 jours ouvrés de fabrication à partir de votre validation de l’aperçu »). Les e-mails prêts à l’emploi sont dans `emails/bat-apercu.md`.

1. **E-mail 1** : envoie l’aperçu (le PNG, ou une capture) et demande un « OK ». Coche « aperçu envoyé ».
2. **E-mail 2, 48 h après** sans réponse : relance douce.
3. **E-mail 3, 3 jours ouvrés après la relance** sans réponse : message final le matin, impression le soir.
4. Réponse « OK » à n’importe quel moment : coche « aperçu validé » et passe à l’étape 6.

**Attention** : la règle « sans réponse, on imprime » (points 3 et 4) n’est valable qu’une fois la clause ajoutée aux CGV en ligne (proposition de clause en bas de `emails/bat-apercu.md`, à faire relire). Tant qu’elle n’y est pas, **pas d’impression sans « OK » écrit**. Commande « souvenir » (animal disparu) : jamais d’impression sans accord écrit.

Mug « Maman de » et duo de mugs (sans photo) : pas d’aperçu obligatoire, la fabrication part à la commande, sauf doute sur le prénom (étape 2).

Attendre la réponse du client n’est pas compté dans les 15 minutes.

## Étape 6. Créer la commande dans Printful (4 min)

Dans le tableau de bord Printful : **Orders** > **New order** (commande manuelle). Intitulés exacts à vérifier dans l'interface.

1. **Bon produit et bonne variante** (une variante est la version précise d'un produit chez Printful : taille, couleur). Tableau du journal de bord, section 10 :

| Produit de la boutique | Produit Printful | N° produit | N° variante |
|---|---|---|---|
| Affiche portrait 21×30 | Affiche 21×30 | 268 | 8947 |
| Mug « Maman de » | Mug blanc 11 oz | 19 | 1320 |
| Mug portrait noir | Mug noir | 300 | 9323 |
| Mug portrait blanc intérieur rose | Mug intérieur rose | 403 | 12578 |
| Toile 8×10 po | Toile 8×10 | 3 | 19293 |
| Coffret affiche + mug | Affiche + mug blanc | 268 + 19 | 8947 + 1320 |
| Duo de mugs | 2 mugs blancs 11 oz | 19 (×2) | 1320 (×2) |
| Coffret toile + mug | Toile + mug blanc « Maman de » | 3 + 19 | 19293 + 1320 (mug à vérifier) |
| Grande affiche 30×40 (ajoutée le 22/12) | Affiche 30×40 cm | 268 | 8948 |
| Housse de coussin 45×45 (ajoutée le 22/12, **en brouillon depuis le 21/12**) | All-Over Print Basic Pillow Case 18″×18″ | 89 | 4568 |
| Tote bag brodé « Maman de » (ajouté le 22/12) | Westford Mill W101, naturel, **broderie** | 1553 | 49323 |
| Bandana au prénom (ajouté le 22/12, **en brouillon depuis le 21/12**) | All-Over Print Bandana (Lettonie), prénom + modèle composés avec `designs/outils/bandana_designs.py` | 630 | S 16031, M 16032, L 16033 |
| Plaid 76×102 (ajouté le 22/12, **en brouillon depuis le 21/12**) | Throw Blanket 30″×40″ | 395 | 22609 |
| Affiche souvenir 21×30 / 30×40 (ajoutée le 22/12) | Affiche 21×30 ou 30×40 cm | 268 | 8947 / 8948 |

Pour les 5 produits du 22/12 : codes du script et tailles de fichier dans `designs/outils/LISEZ-MOI.md` (gabarits **à vérifier dans l'éditeur Printful** avant la première commande). Le tote est **brodé** : pas de photo, seulement « Maman de » + prénom + motif ; vérifie dans l'éditeur Printful que le prénom tient et que le prix de l'emplacement avant est bien compris. Affiche souvenir : propriété « Dates (facultatif) » dans la commande ; **jamais d'impression sans accord écrit** sur l'aperçu.

2. **Bon fichier** : téléverse le PNG de **cette** commande (vérifie le numéro dans le nom du fichier). Pour le mug, vérifie l'aperçu Printful : le motif doit être placé sur toute la largeur, l'anse sur les bords.
3. **Adresse du client** : copie-la depuis Shopify, champ par champ. Mets son e-mail seulement si Printful en a besoin pour le transporteur.
4. **Expédition : standard** (pas d'express : c'est toi qui paierais la différence).
5. Coffrets et duo : **tous les articles dans la même commande Printful**, pour ne pas envoyer un article seul.

## Étape 7. Double vérification écrite avant de confirmer (1 min)

Avant de cliquer sur le bouton final, écris dans la colonne « problème » du suivi (ou sur un papier) puis compare :

- [ ] Prénom dans Shopify : `__________` / prénom dans le fichier Printful : `__________` → **identiques, accents compris ?**
- [ ] Variante prévue (tableau ci-dessus) : `______` / variante choisie dans Printful : `______` → **identiques ?**
- [ ] Modèle (1, 2 ou 3) et couleur → **identiques ?**
- [ ] Adresse → **identique ?**

Si une seule réponse est « non » : corrige avant de confirmer. Une fois confirmée, la commande part en fabrication et ta carte est débitée.

## Étape 8. Relever le coût réel (1 min)

Sur l'écran de confirmation ou la facture Printful, note dans le suivi :
- n° de commande Printful et date ;
- **coût réel** = produits + port + TVA, en précisant la **devise** (EUR ou USD) ;
- **frais de paiement** de la commande (affichés par Shopify Payments ou PayPal) ;
- **marge réelle** = prix payé − coût réel − frais de paiement − 12,3 % du prix payé (cotisations URSSAF ; taux 2026 trouvé dans des extraits de recherche, à vérifier sur autoentrepreneur.urssaf.fr).

Si la marge réelle est très différente du journal de bord (plus de 1 € d'écart), préviens Claude.

## Étape 9. Marquer la commande traitée dans Shopify (1 min)

Quand Printful envoie le **numéro de suivi** (e-mail « Shipped » ou page de la commande Printful) :
1. Shopify > **Commandes** > la commande > **Marquer comme traitée** (ou « Traiter les articles »).
2. Colle le **numéro de suivi** et choisis le **transporteur**.
3. Laisse cochée la case qui **prévient le client** par e-mail.
4. Coche « expédié » dans le suivi.

Comme la commande Printful est créée à la main, le numéro de suivi **ne remonte pas tout seul** dans Shopify : il faut le copier.

## Étape 10. Suivre la livraison, puis demander un avis

- Regarde le suivi du colis une fois tous les 2 ou 3 jours. Délai habituel : **2 à 5 jours ouvrés** de fabrication après la validation de l’aperçu, puis **4 à 10 jours ouvrés** de livraison. Printful annonce lui-même 5 à 20 jours ouvrés d’expédition en Europe : compte large et note les délais réels des premières commandes.
- Colis bloqué ou retour à l'expéditeur : contacte le support Printful avec le n° de commande Printful, et préviens le client.
- **Livré** : coche « livré » dans le suivi.
- **3 à 5 jours après la livraison**, envoie la demande d'avis (`emails/apres-achat.md`) :
  > Bonjour, votre [produit] est bien arrivé ? Nous espérons qu'il vous plaît. Si vous avez une minute, votre avis nous aiderait beaucoup. Et si vous voulez bien nous envoyer une photo de votre compagnon avec son [produit], nous serions ravis de la voir.
- Pour utiliser la photo du client sur le site ou les réseaux, il faut **son accord écrit** (une réponse par e-mail qui dit oui à cet usage). Coche « avis demandé », « avis reçu », « photo client ».
- Aucun faux avis, jamais.

---

## Erreurs fréquentes et comment les éviter

| Erreur | Conséquence | Comment l'éviter |
|---|---|---|
| Prénom mal recopié ou accent oublié (« Caline » au lieu de « Câline ») | Produit à refaire à tes frais | Copier-coller le prénom depuis Shopify, puis double vérification écrite (étape 7) |
| Mauvaise variante (mug noir au lieu de blanc intérieur rose, mauvaise taille de toile) | Produit non conforme, à refaire | Utiliser le tableau des variantes (étape 6) et comparer les numéros avant de confirmer |
| Fichier d'une autre commande téléversé | Mauvaise photo ou mauvais prénom chez le client | Un dossier par commande, n° de commande dans le nom du fichier |
| Photo trop petite ou floue imprimée quand même | Impression pixelisée, client déçu | Contrôle de l'étape 4 ; demander une autre photo sous 900 px |
| Tête de l'animal coupée | Rendu raté | Recadrer la photo avant le script si l'animal n'est pas au centre ; vérifier le PNG |
| Prénom trop long sur le mug modèle 2 | Le script s'arrête (« À REFAIRE ») | Proposer le modèle 1 ou 3 au client, ne jamais abréger soi-même |
| Coffret envoyé en deux commandes Printful | Deux colis, deux ports | Tous les articles dans la même commande Printful |
| Expédition express choisie par erreur | Port plus cher, marge perdue | Toujours « standard » |
| Commande Printful confirmée avant la validation de l'aperçu | Contestation possible du client | Attendre le « OK » écrit du client |
| Numéro de suivi oublié dans Shopify | Le client ne sait pas où est son colis | Étape 9 dès l'e-mail « Shipped » de Printful |
| Promesse de livraison pour Noël dans un e-mail | Promesse non tenue, litige | Toujours donner les délais réels (étape 10) |
