# Guide d'import de la boutique : Petite Truffe

*21/12/2026. Pour toi, ce matin. **Temps estimé : 20 à 25 minutes** pour l'essentiel (étapes 1 à 9), plus 15 minutes de contrôles. Rien ici ne publie quoi que ce soit : les produits arrivent en brouillon et le thème modifié est une copie non publiée.*

Fichiers utilisés (tous dans `/home/user/site/lancement/boutique/`) : `produits-import.csv`, `fiches-produits.md`, `collections.md`, `page-accueil.md`, `fiche-produit-elements.md`, `personnalisation-snippet.liquid`, `traductions.md`.

Tu préfères laisser Claude faire ? Reconnecte Shopify, puis colle `APPLIQUER-AVEC-CLAUDE.md` dans une nouvelle session.

---

## Étape 1. Dupliquer le thème (1 min)

1. Admin Shopify > **Boutique en ligne > Thèmes**.
2. Sur le thème actuel « Stillwell House » : bouton **…** > **Dupliquer**.
3. Sur la copie : **…** > **Renommer** > `Petite Truffe - travail 21-12`.
4. Toutes les étapes de thème ci-dessous se font **sur cette copie**. Ne clique pas sur « Publier ».

## Étape 2. Passer les 4 produits de rangement en brouillon (1 min)

1. **Produits**. Vérifier la liste : sous-évier, cache-câbles, séparateurs bambou, kit (4 produits, sans photo). S'il y en a un autre, ne pas y toucher et le noter.
2. Cocher les 4 cases.
3. Barre d'actions groupées : **Définir comme brouillon** (« Set as draft »). Confirmer.
4. **Ne pas supprimer** : ils restent récupérables (Statut > Actif).

## Étape 3. Importer les produits (3 min)

1. **Produits > Importer** (bouton en haut à droite).
2. **Ajouter un fichier** > `produits-import.csv`.
3. Ne **pas** cocher « Remplacer les produits existants ayant le même handle » (aucun handle commun normalement).
4. **Importer les produits** (un aperçu du premier produit s'affiche : vérifier le titre et le prix 39,90 €).
5. Attendre l'e-mail ou le message de fin. Résultat attendu : **3 produits, 9 variantes**, statut **Brouillon**.
6. Si Shopify signale une erreur sur « Product Category » : ouvrir le CSV dans un éditeur de texte (pas Excel, qui casse les accents), vider cette colonne, réimporter, puis choisir la catégorie dans chaque fiche (Catégorie de produit : « Affiches » / « Mugs »).
7. Vérifier pour chaque produit : prix (39,90 / 32,90 / 70,90 €), **aucun prix barré** (« Prix avant réduction » vide), option « Modèle » avec 3 valeurs, inventaire **non suivi**, « Facturer les taxes » décoché (franchise en base de TVA, *Brouillon, à faire relire par un comptable*).

## Étape 4. Créer les 3 collections (6 min)

Suivre `collections.md`, section « Étapes de création » : **Produits > Collections > Créer une collection**, type **Intelligente**, condition **Balise du produit est égale à** `chien` / `chat` / `cadeau`. Coller descriptions et SEO.

## Étape 5. Nom de la boutique (1 min)

1. **Paramètres > Détails de la boutique** > Nom de la boutique : `Petite Truffe` (sert aux e-mails et au paiement).
2. Le nom affiché par le thème (`storefront_name`) se change à l'étape 6.

## Étape 6. Page d'accueil et réglages du thème (6 min)

1. **Boutique en ligne > Thèmes** > copie `Petite Truffe - travail 21-12` > **Personnaliser**.
2. **Paramètres du thème** (engrenage) : nom affiché → `Petite Truffe` ; logo et favicon (`marque/`) ; couleurs : terracotta `#C8623E`, sauge `#7C9A82`, crème `#F7F1E8`, texte `#2B2622` ; liens et petits boutons en terracotta foncé `#A84E2E`.
3. Page d'accueil : suivre `page-accueil.md` section par section (bannière, bandeau de confiance, Nos créations, Comment ça marche, FAQ, newsletter **version A** tant que BIENVENUE10 n'existe pas).
4. **Enregistrer** (en haut à droite). Ne pas publier.

## Étape 7. Ajouter le champ « Prénom de l'animal » (5 min)

1. Thèmes > copie > **…** > **Modifier le code**. *Le thème contient un fichier `AGENTS.md` : le lire avant (règles du thème).*
2. Dossier **snippets** > **Ajouter un nouveau snippet** > nom `personnalisation` > coller tout `personnalisation-snippet.liquid` > Enregistrer.
3. Dossier **sections** > ouvrir la section produit (souvent `main-product.liquid`). Chercher le bouton d'ajout au panier (`add_to_cart` ou `product-form`). Juste **avant**, coller :
   `{%- render 'personnalisation', product: product, form_id: product_form_id, section_id: section.id -%}`
   et remplacer `product_form_id` par le nom de la variable du formulaire utilisée dans ce fichier (chercher `form 'product'` : l'`id:` qui suit). Si le `render` est dans le `{% form %}`, enlever simplement `form_id: product_form_id,`.
4. Dossier **locales** > fichier français (`fr.json` ou `fr.default.json`) : ajouter les clés de `fiche-produit-elements.md` sous `"products"` > `"product"`. Attention aux virgules (le fichier refuse d'enregistrer si le JSON est invalide : c'est une sécurité).
5. Si l'anglais est la langue par défaut, ajouter aussi les clés anglaises dans `en.default.json`.
6. Fiche produit (Personnaliser > modèle Produit) : ajouter sous le bouton les arguments de confiance, le délai, la proposition du coffret (`fiche-produit-elements.md`).

Pas à l'aise avec le code ? Saute cette étape et laisse Claude la faire (étape 6 de `APPLIQUER-AVEC-CLAUDE.md`). Sans ce champ, ne pas activer les produits.

## Étape 8. Menus et traductions (4 min)

1. **Boutique en ligne > Navigation** (ou **Contenu > Menus**) : menu principal et pied de page selon `traductions.md`.
2. **Boutique en ligne > Préférences** : titre et méta-description de la page d'accueil.
3. **Paramètres > Langues** : vérifier que le **Français** est la langue par défaut.

## Étape 9. Contrôle mobile (3 min)

1. Dans l'éditeur, icône **mobile** en haut : parcourir l'accueil, une fiche produit (prévisualiser un produit brouillon via Produits > le produit > **Aperçu**), le panier.
2. Sur ton téléphone : Thèmes > copie > **…** > **Aperçu** > **Partager l'aperçu** (lien d'aperçu) et l'ouvrir.
3. Vérifier : titre lisible sans coupure, bouton d'achat visible, champ prénom présent et obligatoire, « Prénom de l'animal » affiché dans le panier, aucun texte anglais, plus aucune trace de « Nid Rangé ».

---

## Avant de publier quoi que ce soit (plus tard, pas ce matin)

- [x] Coûts réels Printful de l'affiche et du mug relevés le 21/12/2026 et reportés dans `produits/marges.xlsx` ; prix confirmés à 39,90 €, 32,90 € et 70,90 € (voir `produits/selection.md`).
- [ ] Livraison du coffret vérifiée dans Printful (estimation actuelle : 7,98 €).
- [ ] Dans chaque fiche produit, plus aucun marqueur `[À CONFIRMER]`, `[À COMPLÉTER]`, `[À VÉRIFIER]`, `[NOM]`, `[ADRESSE]`, `[EMAIL]` (Ctrl+F sur `[À`).
- [ ] Champ « Fulfilled in » vérifié dans Printful : impression en Espagne ou en Lettonie (mug vierge fabriqué en Chine, papier fabriqué au Japon). L'accueil et les fiches disent « imprimé en Europe », jamais « fabriqué en Europe ».
- [ ] Bloc GPSR rempli (Printful > Store settings > GPSR).
- [ ] Échantillons reçus et **photos réelles** ajoutées (avec texte alternatif) ; la colonne Image du CSV est vide volontairement.
- [ ] Produits connectés à Printful (app Printful > Stores > synchroniser les produits existants, choisir le produit Printful et le fichier par modèle). Le CSV met le traitement en « manual » : l'app Printful le reprend lors de la synchronisation.
- [ ] Livraison : Paramètres > Expédition et livraison > tarif France métropolitaine à **0 €**, nommé « Livraison incluse ».
- [ ] Politiques collées depuis `legal/` (*Brouillon, à faire relire*).
- [ ] Commande test complète (mode test, sans paiement réel) et lecture de tous les e-mails.
- [ ] BIENVENUE10 créé dans Remises (une utilisation par client, non cumulable, sans date de fin) puis newsletter version B.
- [ ] Publication du thème : seulement après relecture complète, par toi.
