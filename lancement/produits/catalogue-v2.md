# Catalogue v2 : Personnalisé + Bien-être (21/12/2026)

Tout ce qui est nouveau est en **BROUILLON** dans Shopify : rien n'est visible des clients tant que le fondateur ne le passe pas en « Actif ».
Données brutes de la recherche (5 axes, plan, vérification adverse) : `recherche-catalogue-v2.json`.

Formule de marge (avant publicité) : prix − coût livré TTC − (1,5 % × prix + 0,25 €) − 12,4 % × prix (cotisations micro).
Règle de la boutique : marge nette ≥ 40 % **et** ≥ 10 €.

## 1. Collection « Personnalisé » (fournisseur : Printful)

Règle : produits tagués `personnalisable`. Elle compte 7 produits, dont 3 déjà en ligne.

Coûts vérifiés le 21/12/2026 dans le catalogue public Printful (API `api.printful.com/products`) et sur son barème d'expédition (`printful.com/shipping`, tarif « Europe »). Ces sources donnent les prix en USD. Conversion en euros TTC avec le rapport constaté sur les prix en euros publiés par Printful : 1 $ ≈ 1,104 € TTC (par exemple, toile 8×10 : 15,81 $, soit 17,45 € TTC publié).

| Produit | Statut | Prix | Coût livré vérifié | Marge nette | Ancienne hypothèse |
|---|---|---|---|---|---|
| Affiche portrait 21×30 | Actif | 39,90 € | 9,19 + port 6,39 = 15,58 € | 18,52 € (46 %) | 13,40 € (52 %) |
| Mug « Maman de » (blanc 11 oz) | Actif | 32,90 € | 6,70 + port 5,95 = 12,65 € | 15,43 € (47 %) | 11,13 € (52 %) |
| Coffret affiche + mug | Actif | 70,90 € | 28,23 € (2 ports pleins) | 32,56 € (46 %) | 24,53 € (51 %) |
| Toile portrait 8×10 in, environ 20×25 cm (`toile-portrait-animal`) | Brouillon | 54,90 € | 17,45 + port 7,50 = 24,95 € | 22,07 € (40,2 %) | 21,23 € : c'était le prix de la toile 6×6, pas de la 8×10 |
| Mug portrait noir ou blanc à intérieur rose (`mug-portrait-animal`) | Brouillon | 34,90 € | 8,95 + port 5,95 = 14,90 € | 14,90 € (43 %) | 13,78 € |
| Duo de mugs (`duo-mugs-maman-papa`) | Brouillon | 54,90 € | 2 × 6,70 + 5,95 + 2,26 (2e mug) = 21,61 € | 25,41 € (46 %) | 22,26 € |
| Coffret toile + mug « Maman de » (`coffret-toile-mug`) | Brouillon | **82,90 €** (avant : 79,90 €) | 37,60 € (2 ports pleins) | 33,53 € (40,4 %) | 32,36 € |

Barème Printful Europe en USD, 1er article + article supplémentaire :
- mugs 11 oz blanc ou noir : 5,39 $ + 2,05 $ ;
- affiches 21×30 : 5,79 $ + 0,30 $ ;
- petites toiles (6×6 à 10×10) : 6,79 $ + 6,49 $.

Le mug à intérieur coloré n'a pas de ligne à lui dans le barème : je lui ai appliqué le tarif des mugs 11 oz. Des articles de catégories différentes paient chacun un port plein.

Conséquences :
- À 79,90 €, le coffret toile + mug tombait à 38,7 %, sous la règle des 40 %. Son prix est passé à 82,90 €, et sa fiche dit maintenant « Le coffret est à 82,90 € », toujours moins cher que 87,80 € séparément.
- La toile est juste au-dessus de la règle (40,2 %). Si le prix Printful est facturé avec la TVA française à 20 % plutôt qu'à 19 %, la marge baisse d'environ 0,15 €. À surveiller.
- Le port réel des mugs (environ 5,95 € TTC) est plus élevé que les 4,49 € supposés : les marges des produits déjà en ligne baissent d'environ 5 points, mais restent au-dessus de 40 %.
- `marges.xlsx` contient encore les anciennes hypothèses pour les 3 produits actifs : c'est le tableau ci-dessus qui fait foi.
- Le chiffre exact reste celui du calculateur du tableau de bord Printful (région France), à relever lors de la première commande d'échantillons.
- Printful ne permet pas de choisir l'atelier : le routage est automatique. On peut seulement se désinscrire des ateliers de secours (Dashboard → Settings → Store settings → Orders → Order fulfillment centers). Les mugs et toiles utilisés sont en stock en Lettonie et en Espagne. Sans cette désinscription, la mention « imprimé en Europe » n'est pas garantie à 100 %.

Le duo n'affiche aucun « au lieu de » : un mug « Papa de » n'est pas vendu seul.

## 2. Collection « Bien-être » (fournisseur : à choisir, Syncee ou CJ, entrepôt UE)

Règle : produits tagués `bien-etre`. Elle comptait 7 produits, tous en brouillon (6 depuis l'archivage de la gamelle), avec les tags `a-verifier` et `fournisseur-a-choisir`. Ils ont un modèle de fiche dédié (`product.bien-etre`) : pas de délai d'impression, pas d'offre de coffret, et un renvoi vers le vétérinaire.
**Aucun coût réel n'a été relevé** : les prix d'achat ne s'affichent qu'une fois connecté. Le plafond ci-dessous est le coût livré maximal qui respecte la règle 40 % / 10 €.

| Produit | Prix de vente | Plafond de coût livré |
|---|---|---|
| Tapis de fouille (`tapis-de-fouille`) | 22,90 € | 9,46 € |
| Kit occupation chien (`kit-occupation-chien`) | 34,90 € | 15,83 € |
| Kit chat curieux (`kit-chat-curieux`) | 24,90 € | 11,18 € |
| Lit rond à bords relevés, Ø 60 cm env. (`lit-donut-60`) | 44,90 € | 20,44 € |
| Gants de toilettage en silicone (`gants-toilettage-silicone`) | 19,90 € | 6,88 € |
| Kit brossage de saison (`kit-brossage-saison`) | 34,90 € | 15,83 € |
| ~~Gamelle surélevée chat (`gamelle-surelevee-chat`)~~ : **archivée le 21/12** (tag `ecarte-prix-marche`), récupérable à tout moment | 29,90 € | 13,53 € |

Vérification du 21/12/2026 :
- **Coûts fournisseurs :** aucun coût livré en France depuis un entrepôt UE n'est visible sans compte, ni chez CJ, ni chez Syncee, ni chez BigBuy. Les seuls coûts publics viennent de CJ, en USD hors taxes, sans entrepôt confirmé : lick mat 5,42 à 8,76 $, gamelle anti-glouton 1,29 à 2,11 $, brosse autonettoyante 6,42 $ (depuis la Chine), gant 0,66 à 6,96 $ (lots de 1 à 6), lit rond en peluche 10,91 à 34,77 $. Ces prix sont compatibles avec les plafonds avant port, mais le port depuis l'UE reste à relever une fois connecté.
- **Prix du marché en France (zooplus, Kaufland, ManoMano) :**
  - tapis de fouille : Trixie à 22,49 €, Sunnyflower à 11,99 € ;
  - gants silicone par 2 : 18,59 à 20,49 € ;
  - brosse autonettoyante : 12,99 à 25,69 € ;
  - lit donut 60 cm : 37,95 à 54 € ;
  - gamelle surélevée en céramique : Trixie à **7,99 €**, modèles design de 30,59 à 39,99 €.
- **Conclusion :** nos prix sont crédibles, sauf la **gamelle surélevée à 29,90 €**. Elle n'est défendable que pour un modèle design. Pour un modèle simple, il faut baisser le prix (le plafond de coût devient alors très bas) ou retirer le produit.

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
1. Application Printful installée sur Shopify le 21/12 (fait). Prix et barème vérifiés le 21/12 (section 1) : il reste à confirmer le port France exact dans le calculateur, lors de la commande d'échantillons.
2. Settings > Stores > Petite Truffe > Orders : **validation manuelle des commandes** (les produits sont personnalisés, rien ne doit partir en impression automatiquement).
3. Settings > Store settings > Orders > Order fulfillment centers : **décocher les ateliers de secours**. Sans cela, la mention « Imprimé à la demande en Europe », déjà présente sur les fiches, n'est pas garantie.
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
