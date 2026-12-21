> **21/12/2026 : la version en ligne fait foi.** Les fiches publiées dans Shopify (sans crochet) sont copiées dans `boutique/fiches-en-ligne/`. Ce fichier garde les notes de travail entre crochets.

# Fiches produits : Petite Truffe

*Généré le 21/12/2026 à partir du même script que `produits-import.csv` : le HTML ci-dessous est identique, caractère pour caractère, à la colonne « Body (HTML) » du CSV.*

> **Avant de passer un produit en « Actif »** : chercher `[À` dans sa description (Ctrl+F) et remplacer chaque marqueur `[À CONFIRMER]`, `[À COMPLÉTER]`, `[À VÉRIFIER]`, `[NOM]`, `[ADRESSE]`, `[EMAIL]`. Tant qu'il en reste un, le produit reste en brouillon.

Produits écartés par le tableau des marges (plaid, coussin, bandana, gamelle, tote bag) : **non importés**. Voir `/home/user/site/lancement/produits/selection.md`.

Réglages communs aux 3 produits : statut Brouillon ; non publié ; aucun prix barré ; option « Modèle » (Modèle 1, Modèle 2, Modèle 3) au même prix ; stock non suivi (impression à la demande, aucun stock affiché) ; « Taxable » = non (franchise en base de TVA, *Brouillon, à faire relire par un comptable*) ; poids 0 g en attendant la synchronisation Printful ; pas d'image (à ajouter après réception des échantillons, voir `GUIDE-IMPORT.md`).

---

## 1. Affiche portrait de votre animal 21 x 30 cm

| Champ | Valeur |
|---|---|
| Handle (URL) | `/products/affiche-portrait-animal` |
| Prix | 39,90 € (livraison incluse, identique au tableau des marges) |
| Variantes | Modèle 1, Modèle 2, Modèle 3 (SKU `PT-AFF-2130-M1` à `-M3`) |
| Type / catégorie | Affiche / Home & Garden > Decor > Artwork > Posters, Prints, & Visual Artwork |
| Tags | chien, chat, cadeau, affiche, portrait, personnalisable, accueil, photo-par-email |
| Fournisseur | Printful, Enhanced Matte Paper Poster (cm), 21 x 30 cm |
| Matière et dimensions (fiche fournisseur) | Papier mat, 21 x 30 cm, livrée sans cadre. Grammage et finition exacts : à vérifier dans la fiche Printful. |
| Entretien | Conseil générique (à l'abri de l'humidité et du soleil direct) ; consignes officielles Printful à vérifier. |
| Délai | Production 2-5 j ouvrés + livraison UE 4-10 j ouvrés (centre d'aide Printful), **à confirmer** |
| Fichier d'impression | PNG/JPEG sRGB, 150 dpi minimum ; 2480 x 3543 px à 300 dpi (calculé, à confirmer avec le gabarit « File guidelines »). |
| Champ de personnalisation | « Prénom de l'animal », obligatoire, 14 caractères max. (snippet `personnalisation-snippet.liquid`) ; photo envoyée par e-mail après la commande |
| SEO, titre (69 car.) | Affiche portrait personnalisée de votre chien ou chat | Petite Truffe |
| SEO, méta-description (145 car.) | Votre chien ou votre chat en affiche 21 x 30 cm, avec sa photo et son prénom. Fabriquée à la demande, livraison incluse en France métropolitaine. |

### Bloc GPSR (à compléter)

- Fabricant : [À COMPLÉTER depuis l'app Printful], réglages GPSR de la boutique (Printful indique qu'un vendeur établi dans l'UE utilise ses propres coordonnées comme personne responsable).
- Personne responsable dans l'UE : Petite Truffe, [NOM], [ADRESSE], contact@atelierpetitetruffe.fr.
- Origine : imprimée en Europe (Espagne ou Lettonie), papier fabriqué au Japon (à vérifier dans Printful, champ « Fulfilled in »). Écrire « imprimé en Europe », jamais « fabriqué en Europe ».
- Source : https://support.printful.com/hc/en-us/articles/41396590225297-How-do-I-make-my-products-compliant-with-the-GPSR-requirements (non consultable cette nuit, réseau bloqué ; repris de `produits/fournisseur-printful.md`).

### Description (HTML, identique au CSV)

```html
<p><strong>Votre chien ou votre chat, en portrait, au mur.</strong> Vous choisissez le modèle, vous nous donnez son prénom et votre photo préférée : nous composons l'affiche, puis elle est imprimée à la demande, rien que pour vous.</p>
<h3>Ce que vous recevez</h3>
<ul>
<li>Une affiche 21 x 30 cm sur papier mat.</li>
<li>La photo de votre animal et son prénom, dans le modèle choisi.</li>
<li>Livrée sans cadre.</li>
</ul>
<h3>Les 3 modèles</h3>
<ul>
<li><strong>Modèle 1 : Arche</strong> : photo dans une arche, prénom en grandes lettres à empattements, petite phrase en lettres de style manuscrit (« notre petite truffe adorée »), fond blanc.</li>
<li><strong>Modèle 2 : Médaillon</strong> : photo dans un médaillon rond, prénom sur un ruban blanc aux pointes rose poudré, petite phrase en capitales (« petit coeur à quatre pattes »), fond bleu nuit.</li>
<li><strong>Modèle 3 : Géométrique</strong> : photo dans un cadre carré, prénom en capitales, formes bleu nuit et rose poudré, petits motifs et petite phrase en lettres de style manuscrit (« petit nom, grand coeur »), fond blanc.</li>
</ul>
<h3>Comment se passe la personnalisation</h3>
<ol>
<li>Choisissez le modèle et indiquez le prénom de votre animal (14 caractères maximum, espaces compris).</li>
<li>Après la commande, envoyez-nous votre photo en répondant à l'e-mail que nous vous adressons.</li>
<li>Nous préparons le fichier d'impression. Si la photo risque de donner un résultat flou, nous vous prévenons avant impression.</li>
</ol>
<h3>Conseils pour la photo</h3>
<ul>
<li>Lumière du jour, sans flash.</li>
<li>Photo nette, mise au point sur les yeux.</li>
<li>Au moins 1 500 pixels de côté : l'original de votre téléphone est idéal (évitez les captures d'écran et les photos reçues par messagerie, souvent compressées).</li>
<li>Votre animal bien cadré, sans oreilles coupées.</li>
</ul>
<h3>Délais</h3>
<p>Fabrication à la demande : comptez 2 à 5 jours ouvrés de fabrication à partir de la réception de votre photo (ou de la commande pour un modèle sans photo), puis 4 à 10 jours ouvrés de livraison, soit environ 6 à 15 jours ouvrés au total [À CONFIRMER avant publication]. Les délais peuvent être plus longs en période de fêtes.</p>
<h3>Entretien</h3>
<p>À conserver à l'abri de l'humidité et de la lumière directe du soleil. [À CONFIRMER avec la fiche Printful]</p>
<h3>Livraison et retours</h3>
<p>Livraison incluse en France métropolitaine. Ce produit est fabriqué spécialement pour vous, avec le prénom et, selon le modèle, la photo que vous nous donnez : le droit de rétractation ne s'applique donc pas pour un simple changement d'avis (article L221-28, 3° du Code de la consommation). Vos garanties légales restent entières : un produit défectueux, abîmé ou différent de votre commande est remplacé ou remboursé. <a href="/policies/refund-policy">Voir la politique de retours</a>.</p>
<h3>Informations sur la sécurité du produit</h3>
<p>Fabricant : [À COMPLÉTER depuis l'app Printful : réglages GPSR de la boutique]<br>
Personne responsable dans l'UE : Petite Truffe, [NOM], [ADRESSE], contact@atelierpetitetruffe.fr<br>
Origine : imprimée en Europe (Espagne ou Lettonie), papier fabriqué au Japon</p>
```

---

## 2. Mug « Maman de [prénom] » 11 oz

| Champ | Valeur |
|---|---|
| Handle (URL) | `/products/mug-maman-de` |
| Prix | 32,90 € (livraison incluse, identique au tableau des marges) |
| Variantes | Modèle 1, Modèle 2, Modèle 3 (SKU `PT-MUG-11-M1` à `-M3`) |
| Type / catégorie | Mug / Home & Garden > Kitchen & Dining > Tableware > Drinkware > Mugs |
| Tags | chien, chat, cadeau, mug, maman-de, personnalisable, accueil |
| Fournisseur | Printful, White Glossy Mug 11 oz |
| Matière et dimensions (fiche fournisseur) | Céramique blanc brillant, 11 oz (environ 33 cl). Hauteur et diamètre : à vérifier dans la fiche Printful. |
| Entretien | À vérifier (lave-vaisselle, micro-ondes) dans la fiche Printful avant publication. |
| Délai | Production 2-5 j ouvrés + livraison UE 4-10 j ouvrés (centre d'aide Printful), **à confirmer** |
| Fichier d'impression | Un fichier par taille de mug, gabarit « File guidelines » ; dimensions en pixels à vérifier. |
| Champ de personnalisation | « Prénom de l'animal », obligatoire, 14 caractères max. (snippet `personnalisation-snippet.liquid`) ; aucune photo (le mug porte uniquement du texte) |
| SEO, titre (65 car.) | Mug « Maman de » au prénom de votre chien ou chat | Petite Truffe |
| SEO, méta-description (148 car.) | Mug en céramique 11 oz « Maman de » suivi du prénom de votre chien ou de votre chat, 3 modèles au choix. Livraison incluse en France métropolitaine. |

### Bloc GPSR (à compléter)

- Fabricant : [À COMPLÉTER depuis l'app Printful], réglages GPSR de la boutique (Printful indique qu'un vendeur établi dans l'UE utilise ses propres coordonnées comme personne responsable).
- Personne responsable dans l'UE : Petite Truffe, [NOM], [ADRESSE], contact@atelierpetitetruffe.fr.
- Origine : imprimé en Europe (Espagne ou Lettonie), mug vierge fabriqué en Chine (à vérifier dans Printful, champ « Fulfilled in »). Écrire « imprimé en Europe », jamais « fabriqué en Europe ».
- Source : https://support.printful.com/hc/en-us/articles/41396590225297-How-do-I-make-my-products-compliant-with-the-GPSR-requirements (non consultable cette nuit, réseau bloqué ; repris de `produits/fournisseur-printful.md`).

### Description (HTML, identique au CSV)

```html
<p><strong>Pour le café du matin, avec le prénom de celui qui vous réveille.</strong> Un mug « Maman de [prénom] » pour vous ou pour une personne qui ne parle que de son chien ou de son chat. Fabriqué à la demande, à son prénom.</p>
<h3>Ce que vous recevez</h3>
<ul>
<li>Un mug en céramique blanc brillant, 11 oz (environ 33 cl).</li>
<li>Le texte « Maman de » suivi du prénom de votre animal, dans le modèle choisi.</li>
</ul>
<h3>Les 3 modèles</h3>
<ul>
<li><strong>Modèle 1 : Classique</strong> : « Maman de » en lettres de style manuscrit rose soutenu, prénom en grandes lettres bleu nuit à empattements, petites pattes et un coeur.</li>
<li><strong>Modèle 2 : Badge et pattes</strong> : « MAMAN DE » et le prénom dans un grand badge rond bleu nuit, petites empreintes de pattes sur le reste du tour du mug.</li>
<li><strong>Modèle 3 : Étoiles</strong> : « MAMAN DE » en capitales et prénom en bleu nuit, petites étoiles, coeurs, os et poissons.</li>
</ul>
<p>Le mug porte uniquement du texte : aucune photo à envoyer. Modèles 1 et 3 : le motif est imprimé deux fois, de chaque côté du mug. Modèle 2 : un seul badge.</p>
<h3>Comment se passe la personnalisation</h3>
<ol>
<li>Choisissez le modèle et indiquez le prénom de votre animal (14 caractères maximum, espaces compris).</li>
<li>Aucune photo à envoyer pour le mug : le prénom saisi sur cette page suffit.</li>
<li>Nous préparons le fichier d'impression. Si la photo risque de donner un résultat flou, nous vous prévenons avant impression.</li>
</ol>
<h3>Délais</h3>
<p>Fabrication à la demande : comptez 2 à 5 jours ouvrés de fabrication à partir de la réception de votre photo (ou de la commande pour un modèle sans photo), puis 4 à 10 jours ouvrés de livraison, soit environ 6 à 15 jours ouvrés au total [À CONFIRMER avant publication]. Les délais peuvent être plus longs en période de fêtes.</p>
<h3>Entretien</h3>
<p>[À CONFIRMER avec la fiche Printful : passage au lave-vaisselle et au micro-ondes]</p>
<h3>Livraison et retours</h3>
<p>Livraison incluse en France métropolitaine. Ce produit est fabriqué spécialement pour vous, avec le prénom et, selon le modèle, la photo que vous nous donnez : le droit de rétractation ne s'applique donc pas pour un simple changement d'avis (article L221-28, 3° du Code de la consommation). Vos garanties légales restent entières : un produit défectueux, abîmé ou différent de votre commande est remplacé ou remboursé. <a href="/policies/refund-policy">Voir la politique de retours</a>.</p>
<h3>Informations sur la sécurité du produit</h3>
<p>Fabricant : [À COMPLÉTER depuis l'app Printful : réglages GPSR de la boutique]<br>
Personne responsable dans l'UE : Petite Truffe, [NOM], [ADRESSE], contact@atelierpetitetruffe.fr<br>
Origine : imprimé en Europe (Espagne ou Lettonie), mug vierge fabriqué en Chine<br>
Matériau au contact des aliments : céramique. Conformité : [À VÉRIFIER auprès de Printful]</p>
```

---

## 3. Coffret cadeau affiche portrait + mug « Maman de [prénom] »

| Champ | Valeur |
|---|---|
| Handle (URL) | `/products/coffret-affiche-mug` |
| Prix | 70,90 € (livraison incluse, identique au tableau des marges) |
| Variantes | Modèle 1, Modèle 2, Modèle 3 (SKU `PT-COF-AFFMUG-M1` à `-M3`) |
| Type / catégorie | Coffret cadeau / vide (catégorie à choisir dans l’admin) |
| Tags | chien, chat, cadeau, coffret, personnalisable, accueil, photo-par-email |
| Fournisseur | Printful, Enhanced Matte Paper Poster (cm) + White Glossy Mug 11 oz |
| Matière et dimensions (fiche fournisseur) | Affiche 21 x 30 cm papier mat + mug céramique 11 oz. Deux colis possibles, pas de boîte cadeau. |
| Entretien | Voir affiche et mug. |
| Délai | Production 2-5 j ouvrés + livraison UE 4-10 j ouvrés (centre d'aide Printful), **à confirmer** |
| Fichier d'impression | Les deux fichiers ci-dessus, même numéro de modèle (paire assortie) et même prénom. |
| Champ de personnalisation | « Prénom de l'animal », obligatoire, 14 caractères max. (snippet `personnalisation-snippet.liquid`) ; photo envoyée par e-mail après la commande |
| SEO, titre (65 car.) | Coffret affiche + mug personnalisés chien ou chat | Petite Truffe |
| SEO, méta-description (153 car.) | L'affiche portrait 21 x 30 cm et le mug « Maman de » au prénom de son animal, modèles assortis. 70,90 € au lieu de 72,80 € séparément. Livraison incluse. |

### Bloc GPSR (à compléter)

- Fabricant : [À COMPLÉTER depuis l'app Printful], réglages GPSR de la boutique (Printful indique qu'un vendeur établi dans l'UE utilise ses propres coordonnées comme personne responsable).
- Personne responsable dans l'UE : Petite Truffe, [NOM], [ADRESSE], contact@atelierpetitetruffe.fr.
- Origine : affiche et mug imprimés en Europe (Espagne ou Lettonie) ; papier de l'affiche fabriqué au Japon, mug vierge fabriqué en Chine (à vérifier dans Printful, champ « Fulfilled in »). Écrire « imprimé en Europe », jamais « fabriqué en Europe ».
- Source : https://support.printful.com/hc/en-us/articles/41396590225297-How-do-I-make-my-products-compliant-with-the-GPSR-requirements (non consultable cette nuit, réseau bloqué ; repris de `produits/fournisseur-printful.md`).

### Description (HTML, identique au CSV)

```html
<p><strong>Le cadeau complet pour quelqu'un qui aime son animal plus que tout.</strong> L'affiche portrait de son chien ou de son chat et le mug « Maman de [prénom] », avec le même prénom, dans deux modèles assortis.</p>
<h3>Ce que contient le coffret</h3>
<ul>
<li>Une affiche 21 x 30 cm sur papier mat, livrée sans cadre.</li>
<li>Un mug en céramique blanc brillant, 11 oz (environ 33 cl).</li>
</ul>
<p>Achetés séparément, l'affiche (39,90 €) et le mug (32,90 €) coûtent 72,80 €. Le coffret est à 70,90 €.</p>
<p><strong>Bon à savoir</strong> : les deux objets sont fabriqués dans des ateliers qui peuvent être différents. Ils peuvent donc arriver en deux colis, à des dates différentes, dans les emballages d'expédition du fabricant (pas de boîte cadeau).</p>
<h3>Les 3 modèles (paires assorties)</h3>
<ul>
<li><strong>Modèle 1</strong> : affiche Arche + mug Classique.</li>
<li><strong>Modèle 2</strong> : affiche Médaillon + mug Badge et pattes.</li>
<li><strong>Modèle 3</strong> : affiche Géométrique + mug Étoiles.</li>
</ul>
<h3>Comment se passe la personnalisation</h3>
<ol>
<li>Choisissez le modèle et indiquez le prénom de votre animal (14 caractères maximum, espaces compris).</li>
<li>Après la commande, envoyez-nous la photo (elle sert pour l'affiche ; le mug porte uniquement le prénom) en répondant à l'e-mail que nous vous adressons. Pour garder la surprise, la personne qui offre peut nous l'envoyer elle-même.</li>
<li>Nous préparons le fichier d'impression. Si la photo risque de donner un résultat flou, nous vous prévenons avant impression.</li>
</ol>
<h3>Conseils pour la photo</h3>
<ul>
<li>Lumière du jour, sans flash.</li>
<li>Photo nette, mise au point sur les yeux.</li>
<li>Au moins 1 500 pixels de côté : l'original de votre téléphone est idéal (évitez les captures d'écran et les photos reçues par messagerie, souvent compressées).</li>
<li>Votre animal bien cadré, sans oreilles coupées.</li>
</ul>
<h3>Délais</h3>
<p>Fabrication à la demande : comptez 2 à 5 jours ouvrés de fabrication à partir de la réception de votre photo (ou de la commande pour un modèle sans photo), puis 4 à 10 jours ouvrés de livraison, soit environ 6 à 15 jours ouvrés au total [À CONFIRMER avant publication]. Les délais peuvent être plus longs en période de fêtes.</p>
<h3>Entretien</h3>
<p>Affiche : à l'abri de l'humidité et de la lumière directe du soleil. Mug : [À CONFIRMER avec la fiche Printful : lave-vaisselle et micro-ondes]</p>
<h3>Livraison et retours</h3>
<p>Livraison incluse en France métropolitaine. Ce produit est fabriqué spécialement pour vous, avec le prénom et, selon le modèle, la photo que vous nous donnez : le droit de rétractation ne s'applique donc pas pour un simple changement d'avis (article L221-28, 3° du Code de la consommation). Vos garanties légales restent entières : un produit défectueux, abîmé ou différent de votre commande est remplacé ou remboursé. <a href="/policies/refund-policy">Voir la politique de retours</a>.</p>
<h3>Informations sur la sécurité du produit</h3>
<p>Fabricant : [À COMPLÉTER depuis l'app Printful : réglages GPSR de la boutique]<br>
Personne responsable dans l'UE : Petite Truffe, [NOM], [ADRESSE], contact@atelierpetitetruffe.fr<br>
Origine : affiche et mug imprimés en Europe (Espagne ou Lettonie) ; papier de l'affiche fabriqué au Japon, mug vierge fabriqué en Chine<br>
Mug, matériau au contact des aliments : céramique. Conformité : [À VÉRIFIER auprès de Printful]</p>
```

---

Sources des données produit : `/home/user/site/lancement/produits/fournisseur-printful.md` (centre d'aide Printful : délais « How long does fulfillment take? », livraison UE « What are the delivery details on my Etsy store? », entretien https://help.printful.com/hc/en-us/articles/360014066579-Care-Instructions) et `/home/user/site/lancement/produits/selection.md` (prix). Retours : `/home/user/site/lancement/legal/03-retours-retractation.md` (*Brouillon, à faire relire*).
