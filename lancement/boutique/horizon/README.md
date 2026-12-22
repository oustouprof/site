# Adaptation au thème Horizon (21/12/2026)

Fichiers prêts pour un thème **Horizon** (thème Shopify par défaut) : à appliquer sur une copie non publiée.

- `blocks/personnalisation.liquid` : bloc de thème « Personnalisation (prénom) » (champ obligatoire, 14 caractères, propriété de ligne `Prénom de l'animal`, note photo si tag `photo-par-email`). Relié au formulaire `BuyButtons-ProductForm-<section.id>` de Horizon. Se place dans le bloc « Détails du produit », juste avant « Boutons d'achat ».
- Clés de langue : `products.product.personalization.*` dans `locales/fr.json` et `locales/en.default.json` ; `names.personalization` et `settings.personalization_max_length` dans `locales/fr.schema.json` et `locales/en.default.schema.json`.
- `templates/product.json` : ordre des blocs = titre/prix, séparateur, sélecteur Modèle, **personnalisation**, boutons d'achat, arguments de confiance, délai, proposition du coffret, description. « You may also like » → « Vous aimerez aussi ».
- `templates/product.coffret.json` : même chose sans la proposition du coffret (à affecter au produit coffret : modèle de thème « coffret »).
