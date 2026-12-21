# Catalogue v2 : Personnalisé + Bien-être (21/12/2026)

Tout ce qui est nouveau est en **BROUILLON** dans Shopify : rien n'est visible des clients tant que le fondateur ne le passe pas en « Actif ».
Données brutes de la recherche (5 axes, plan, vérification adverse) : `recherche-catalogue-v2.json`.

Formule de marge (avant publicité) : prix − coût livré TTC − (1,5 % × prix + 0,25 €) − 12,4 % × prix (cotisations micro).
Règle de la boutique : marge nette ≥ 40 % **et** ≥ 10 €.

## 1. Collection « Personnalisé » (fournisseur : Printful)

Règle : produits tagués `personnalisable`. Elle compte 7 produits, dont 3 déjà en ligne.

| Produit | Statut | Prix | Coût livré (pire cas) | Marge nette |
|---|---|---|---|---|
| Affiche portrait | Actif | 39,90 € | (déjà calculé, voir `marges.xlsx`) | – |
| Mug « Maman de » | Actif | 32,90 € | (idem) | – |
| Coffret affiche + mug | Actif | 70,90 € | (idem) | – |
| Toile portrait (`toile-portrait-animal`) | Brouillon | 54,90 € | 21,23 € | 25,79 € (47 %) |
| Mug portrait (`mug-portrait-animal`), noir ou intérieur coloré | Brouillon | 34,90 € | 13,78 € | 16,02 € (46 %) |
| Duo de mugs Maman/Papa (`duo-mugs-maman-papa`) | Brouillon | 54,90 € | 22,26 € | 24,76 € (45 %) |
| Coffret toile + mug (`coffret-toile-mug`) | Brouillon | 79,90 € | 35,01 € (2 ports pleins) | 33,53 € (42 %) |

Les coûts de la toile et du mug portrait viennent de pages Printful pour l'Allemagne ou les Pays-Bas, à une date inconnue : **à revérifier dans le tableau de bord Printful (région France)** avant publication.
Le duo n'affiche aucun « au lieu de » : un mug « Papa de » n'est pas vendu seul.

## 2. Collection « Bien-être » (fournisseur : à choisir, Syncee ou CJ, entrepôt UE)

Règle : produits tagués `bien-etre`. Elle compte 7 produits, tous en brouillon, avec les tags `a-verifier` et `fournisseur-a-choisir`. Ils ont un modèle de fiche dédié (`product.bien-etre`) : pas de délai d'impression, pas d'offre de coffret, et un renvoi vers le vétérinaire.
**Aucun coût réel n'a été relevé** : les prix d'achat ne s'affichent qu'une fois connecté. Le plafond ci-dessous est le coût livré maximal qui respecte la règle 40 % / 10 €.

| Produit | Prix de vente | Plafond de coût livré |
|---|---|---|
| Tapis de fouille (`tapis-de-fouille`) | 22,90 € | 9,46 € |
| Kit occupation chien (`kit-occupation-chien`) | 34,90 € | 15,83 € |
| Kit chat curieux (`kit-chat-curieux`) | 24,90 € | 11,18 € |
| Lit rond à bords relevés, Ø 60 cm env. (`lit-donut-60`) | 44,90 € | 20,44 € |
| Gants de toilettage en silicone (`gants-toilettage-silicone`) | 19,90 € | 6,88 € |
| Kit brossage de saison (`kit-brossage-saison`) | 34,90 € | 15,83 € |
| Gamelle surélevée chat (`gamelle-surelevee-chat`) | 29,90 € | 13,53 € |

Un produit n'est publié que si ces trois conditions sont remplies :
1. le coût livré réel est **au plus égal au plafond** (sinon : écarter le produit ou revoir son prix) ;
2. le fournisseur a donné **par écrit** les informations GPSR : fabricant et personne responsable UE (adresse postale et e-mail), composition, avertissements en français ;
3. un **échantillon** a été reçu et validé, et des vraies photos ont été prises.

Ensuite : remplacer les mentions [À COMPLÉTER] et [À VÉRIFIER] des fiches et du modèle (délai), retirer les tags `a-verifier` et `fournisseur-a-choisir`, puis ajouter « Bien-être » au menu principal dès que 3 produits sont validés.
Le lien n'est pas dans le menu aujourd'hui, pour ne pas montrer une collection vide.

## 3. Écartés (raison courte)

Plaid, coussin, bandana, collier, laisse, médaille gravée, toile encadrée : prix minimum au-dessus du marché.
Puzzle : directive jouets. Harnais : retours de taille et attente de sécurité.
Fontaine, brosse vapeur, laser : produits électriques (DEEE).
Shampoings, soins, friandises : réglementation cosmétique ou vétérinaire.
Marques (KONG, LickiMat, Trixie…) : réseau de revendeurs agréés.
Abonnements payants (Spocket, BigBuy…) : règle « sans abonnement ».
Le détail est dans `recherche-catalogue-v2.json` > `plan.rejected`.

## 4. À faire par le fondateur (comptes à son nom : je ne peux pas les créer)

**Printful** (gratuit) :
1. Région France, EUR : relever le prix et le port France de la toile 8x10 et 12x16, du mug noir brillant et du mug à intérieur coloré.
2. Commande brouillon de 2 mugs, puis « Calculate shipping » : relever le port du 2e mug. Faire de même pour toile + mug.
3. Settings > Fulfillment : **limiter le routage aux sites UE**. Sans cela, la mention « Imprimé à la demande en Europe », déjà présente sur les fiches, n'est pas garantie.
4. Demander par écrit la déclaration de conformité contact alimentaire des mugs et les coordonnées GPSR.
5. Synchroniser les 4 nouveaux brouillons (toile, mug portrait, duo, coffret toile + mug) avec leurs fichiers, puis commander les échantillons (environ 35 €).

**Syncee** (offre gratuite, 25 produits) ou **CJ Dropshipping** (gratuit) :
1. Installer l'application Shopify.
2. Filtrer sur Pet Supplies, avec un **entrepôt dans l'UE uniquement** : depuis la Chine, il faut compter environ 3 € de douane par article et 15 à 45 jours.
3. Comparer le coût de chaque produit à son plafond.
4. Exiger les informations GPSR par écrit.
5. Connecter le produit fournisseur au brouillon existant, puis commander 3 échantillons (environ 43 €).

## 5. Points de vigilance

- **Budget** : échantillons (environ 78 €) et forfait Citeo emballages éventuel (environ 80 € HT par an, à confirmer) dépassent le budget de 150 €. Commencer par les échantillons Printful.
- **Saint-Valentin** : n'afficher une date limite de commande qu'une fois le délai Printful France confirmé. La commande d'échantillons doit partir **vers le 18/01**.
- **GPSR** : les coordonnées affichées sur les fiches rendront l'adresse professionnelle publique.
- **Allégations** : ne jamais écrire « anti-stress », « apaisant », « orthopédique », « sans BPA » ou « qualité alimentaire » sans certificat archivé.
- **Rien n'est publié** tant qu'une mention [À COMPLÉTER] reste sur la fiche concernée.
