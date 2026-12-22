# Rapport du matin : Petite Truffe

*Nuit du 20 au 21/12/2026. Tout est dans `lancement/`, sur la branche `claude/sleepy-johnson-154vq8` du dépôt `oustouprof/site` (privé, jamais mis en ligne).*

---

## 1. En 5 lignes

1. **La marque est prête** : Petite Truffe (logo, icône, palette, ton). Le nom reste à vérifier.
2. **La gamme est validée avec les vrais coûts Printful (21/12)** : affiche 39,90 € (marge 51,9 %), mug 32,90 € (51,5 %), coffret 70,90 € (53,3 %, port du coffret estimé). Détail : `produits/marges.xlsx`.
3. **La boutique est en ligne derrière le mot de passe (czitmg-q1)** : 3 produits actifs avec visuels de design, thème Petite Truffe publié, aucun crochet visible. Restent à faire à la main : pages légales, GPSR, paiements, SIRET, nom (voir `JOURNAL.md`, dernière entrée).
4. **Le marketing est prêt, rien n'est publié** : 30 scripts sans visage, plan sur 30 jours (à partir du 22/12), 10 accroches A/B, bios, programme créateurs, Saint-Valentin et Fête des mères, 7 e-mails, plan pub avec règles d'arrêt chiffrées.
5. **Les pages légales sont en brouillon** (mentions, CGV, retours, livraison, confidentialité, contact), **à faire relire**.

---

## 2. Ce que j'ai décidé seul (et comment revenir en arrière)

| Décision | Pourquoi | Pour revenir en arrière |
|---|---|---|
| Nom « Petite Truffe » | La truffe désigne le nez du chien comme du chat ; court, se dit bien | 4 autres noms dans `marque/noms.md` |
| **Affiche portrait à la place du plaid** comme produit d'appel | Avec la TVA non récupérable et le port, le plaid ne passe pas la règle des 40 % (marge estimée 9 %). Il redevient viable à 59,90 € si son coût livré est ≤ 27,36 € | Saisir le vrai coût dans `produits/marges.xlsx` ; kit prêt dans `boutique/optionnel/` (CSV + 3 designs) |
| Coussin, bandana, gamelle, tote bag écartés | Marge estimée de -8 € à 6 € | Même classeur : tout se recalcule |
| Fournisseur unique **Printful** | Seul à avoir toute la gamme confirmée, sans abonnement, colis groupables | Gelato : mug et affiche moins chers, outil photo payant (voir `produits/fournisseur-gelato.md`) |
| Livraison incluse dans le prix | Pas de surprise au panier, aucune perte sur 2 colis | Cellule B14 de l'onglet « Hypothèses » |
| Prénom saisi sur la fiche, photo envoyée par e-mail après la commande | Printful ne gère ni l'un ni l'autre sur Shopify ; les apps qui le font sont payantes | Installer plus tard une app de personnalisation (gfx, Zepto…) |
| Code BIENVENUE10 **créé le 21/12 après-midi**, non annoncé | Marge ≥ 47 % après remise avec les vrais coûts ; une utilisation par client, non cumulable | Le désactiver dans Shopify > Remises (sans le supprimer) |
| Plan de contenu à partir du 22/12, sans promesse pour Noël | Une livraison avant Noël est impossible | `contenu/plan-30-jours.md` |
| 3 modèles en brouillon dans ton Canva | Préparation | À supprimer dans Canva si inutiles |

Décisions détaillées et horodatées : `JOURNAL.md`.

---

## 3. Checklist humaine, dans l'ordre

Les liens Shopify pointent vers ta boutique czitmg-q1.

| # | Action | Temps | Lien |
|---|---|---|---|
| 1 | **Renommer la boutique** « Ma boutique » en « Petite Truffe » (l'API ne le permet pas ; le thème affiche déjà « Petite Truffe ») | 2 min | https://admin.shopify.com/store/czitmg-q1/settings/general |
| 2 | **Relever les vrais coûts Printful** (région France, EUR) : affiche 21 x 30, mug 11 oz, plaid ; prix TTC, port 1er article et article suivant, champ « Fulfilled in » (lieu de fabrication). Les saisir dans `produits/marges.xlsx` et regarder la colonne Statut | 20 min | https://www.printful.com (compte gratuit) |
| 3 | Créer la micro-entreprise sur le guichet unique (activité : vente de marchandises en ligne), puis remplacer les `[SIRET]` | 30 min | https://formalites.entreprises.gouv.fr |
| 4 | **Déjà fait par Claude sur czitmg-q1** (voir l'encadré ci-dessous). À faire : coller les 4 pages légales de `boutique/politiques-html/` (Paramètres > Politiques), compléter les `[…]`, régler la livraison France à 0 € | 25 min | https://admin.shopify.com/store/czitmg-q1/settings/legal |
| 5 | Activer Shopify Payments (identité, IBAN) ; noter les vrais frais de paiement dans le classeur | 15 min | https://admin.shopify.com/store/czitmg-q1/settings/payments |
| 6 | Installer l'app Printful, lier les 3 produits, générer les maquettes officielles (mockups) et remplacer les visuels de design par ces maquettes | 30 min | https://apps.shopify.com/search?q=Printful |
| 7 | Commander **1 échantillon de l'affiche** avec la photo de ton animal (≈ 13,40 € livré, déduits des 150 €) ; le mug en option (≈ 11,13 € livré) | 10 min | Tableau de bord Printful > Échantillons |
| 8 | Vérifier le nom à l'INPI (classes 16, 21, 24 et celles de `marque/noms.md`), puis acheter le domaine | 20 min | https://data.inpi.fr puis https://admin.shopify.com/store/czitmg-q1/settings/domains |
| 9 | Créer les comptes TikTok et Instagram **professionnels** avec les bios de `contenu/bios-et-lien.md` et `marque/icone-1080.png` | 15 min | Dans les apps (Paramètres > Compte > Passer à un compte professionnel) |
| 10 | Tourner et publier les **scripts 01 à 03** (faisables sans échantillon), le 22, le 23 et le 24/12 | 1 h | `contenu/scripts/` |
| 11 | Faire relire les pages légales ; **choisir et payer un médiateur de la consommation** (obligatoire) ; prévoir le lien « Renoncer au contrat ici » (obligation en vigueur depuis le 19/06/2026, voir `legal/00-verifications.md`) | 1 à 2 h | https://www.economie.gouv.fr/mediation-conso |
| 12 | Quand tout est validé (coûts, lieu de fabrication, légal, échantillon reçu) : enlever tous les `[À CONFIRMER]`, passer les 3 produits en Actif, **tester le panier avec le prénom « Zoé »** sur la copie de thème, **publier la copie « Petite Truffe - travail 21/12/2026 »** (Boutique en ligne > Thèmes > Publier), créer BIENVENUE10, retirer le mot de passe | 20 min | https://admin.shopify.com/store/czitmg-q1/themes |
| 13 | Si elles ne servent pas : archiver les 3 produits et le thème de travail créés par erreur sur l'autre boutique « Ma boutique » (3ma60i-76) | 5 min | https://admin.shopify.com/store/3ma60i-76/products |

### Ce qui est déjà sur Shopify (czitmg-q1), à jour du 21/12/2026 fin d'après-midi

- 3 produits **actifs** et publiés (affiche 39,90 €, mug 32,90 €, coffret 70,90 €), avec les visuels de design marqués comme tels. Pas de prix barré, stock non suivi.
- Thème « Petite Truffe - travail 21/12/2026 » **publié**. **La boutique reste protégée par mot de passe.**
- **Fait** : test du panier (par toi, OK), livraison à 0 € sur le marché France (Express désactivée), page Contact, code BIENVENUE10 (créé, non annoncé).
- **Non fait** : pages légales (liens « retours » en 404 en attendant), GPSR (fabricant, personne responsable UE), paiements, SIRET. Faits par toi : format des prix (« 32,90 € ») et nom de la boutique (« Petite Truffe »).
- Liste de tout ce qui reste, dans l'ordre : dernière entrée de `JOURNAL.md`. Crochets restants dans les fichiers : `rapport/crochets-restants.md`.

**Ne rien publier tant qu'un crochet `[…]` reste visible** sur une fiche ou une page.

---

## 4. Les 3 indicateurs de la première semaine

| Indicateur | Continuer | Corriger | Changer |
|---|---|---|---|
| **Vues des vidéos** (et part de spectateurs encore là à 2 s) | Une vidéo dépasse 1 000 vues, ou plus de 60 % restent après 2 s | Moins de 300 vues par vidéo : tester les accroches de `contenu/accroches-ab.md` | Après 10 vidéos sous 300 vues : changer de pilier ou de format |
| **Taux d'ajout au panier** (ajouts / visites boutique) | ≥ 5 % | 2 à 5 % : retravailler la photo principale, le prix, les arguments de confiance | < 2 % après 100 visites : revoir l'offre (produit ou prix) |
| **Coût par vente** (pub seulement, à partir de J8) | ≤ marge nette : affiche 20,70 €, mug 16,95 €, coffret 37,76 € | Au-dessus : couper la pub et en tester une autre | Pub sans vente coupée à 1,5 fois la marge (affiche 31,06 €, mug 25,42 €, coffret 56,65 €) |

Ces seuils sont des repères de départ, pas des garanties ; détail dans `pubs/plan-pub.md`.

---

## 5. Risques et points incertains

- **Les coûts sont réels depuis le 21/12** (relevés sur printful.com, TTC), sauf la **livraison du coffret (7,98 €, estimée)**. Marges : 51,5 à 53,3 % ; encore au-dessus de 50 % avec une carte à 2,9 % et au-dessus de 47 % avec BIENVENUE10. Les prix de repli (33,90 et 71,90 €) sont abandonnés.
- **Origine** : la mention est maintenant « imprimé en Europe » partout (mug vierge de Chine, papier du Japon, impression en Espagne ou Lettonie). Les fiches Shopify l'écrivent comme un fait ; à confirmer dans Printful (« Fulfilled in ») avant l'ouverture.
- **La personnalisation est manuelle** : pour chaque commande, il faut préparer le fichier (prénom et photo) à la main dans Printful. C'est faisable pour quelques commandes, pas pour des dizaines par jour.
- **Exception de rétractation** (produits personnalisés, article L221-28 3°) : elle est formulée prudemment, mais elle reste à faire confirmer par un juriste. Le droit au remboursement pour défaut reste dû.
- **Le programme créateurs coûte de l'argent** : environ 290 à 350 € de produits offerts pour 20 créateurs, **en plus** des 150 €. Commence avec 3 à 5 créateurs.
- **Aucune vente n'est garantie.** Les premières ventes dépendront des vidéos publiées et de leur régularité.
- **Ce qui n'a pas pu être fait** : la vérification directe sur les sites des fournisseurs (bloqués par les réglages réseau de la session) et la visite de la boutique publique (protégée par mot de passe). La boutique a été modifiée par l'API et contrôlée par captures du thème.

### Les 10 règles absolues

Elles ont été respectées. Rien n'a été payé, aucun compte n'a été créé, rien n'a été publié ni envoyé, aucun avis ni prix barré n'a été inventé, aucune image IA n'a servi de produit, aucune marque n'a été reprise et rien n'a été supprimé. Les coûts réels ont été saisis le 21/12 ; seul le port du coffret reste estimé. Détail : `rapport/controle-conformite.md`, `rapport/controle-chiffres.md`, `rapport/verification-finale.md`.
