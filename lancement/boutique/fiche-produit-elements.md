# Éléments de la fiche produit : Petite Truffe

*21/12/2026. À appliquer sur une COPIE du thème « Stillwell House » (jamais sur le thème publié). Lire d'abord le fichier `AGENTS.md` du thème : il fixe la règle « blocs éditables + textes dans les fichiers de langue ». Les noms exacts des sections et blocs ci-dessous sont ceux d'un thème Shopify 2.0 courant : **à confirmer dans l'éditeur**, car je n'ai pas pu ouvrir le thème cette nuit (Shopify non connecté).*

Ordre conseillé dans le bloc d'informations produit, de haut en bas :

1. Titre
2. Prix (le prix seul : **aucun prix barré**, aucun badge « promo »)
3. Ligne « Livraison incluse en France métropolitaine »
4. Sélecteur de variante « Modèle » (boutons, pas liste déroulante)
5. **Champ de personnalisation** (snippet)
6. Bouton « Ajouter au panier »
7. Arguments de confiance (sous le bouton)
8. Délai affiché
9. Proposition du coffret (sauf sur la fiche du coffret)
10. Description (elle contient déjà Délais, Entretien, Livraison et retours et le bloc de sécurité du produit : pas d'accordéons qui les répètent, voir section 5)

## 1. Champ de personnalisation (snippet)

- Fichier fourni : `/home/user/site/lancement/boutique/personnalisation-snippet.liquid`.
- Dans le code du thème : créer `snippets/personnalisation.liquid` et y coller le fichier.
- Dans la section produit (souvent `sections/main-product.liquid`), juste avant le bouton d'achat, ajouter :
  ```liquid
  {%- render 'personnalisation', product: product, form_id: product_form_id, section_id: section.id -%}
  ```
  Remplacer `product_form_id` par la variable du thème qui porte l'`id` du formulaire produit. Si le snippet est placé **à l'intérieur** de `{% form 'product' %}`, `form_id` peut être omis.
- **Option plus propre (règle « blocs éditables »)** : si le thème accepte les blocs personnalisés dans la section produit, ajouter dans le schéma de la section un bloc `{"type": "personnalisation", "name": "t:sections.main-product.blocks.personalization.name"}` qui fait ce `render`. Le marchand peut alors le déplacer dans l'éditeur. Clé de nom de bloc à ajouter dans le fichier de langue du schéma (`locales/fr.schema.json` ou équivalent) : `"personalization": { "name": "Personnalisation (prénom)" }`.
- Champ : `name="properties[Prénom de l'animal]"`, obligatoire (`required`), `maxlength="14"` (les affiches tiennent jusqu'à 17-18 caractères, mais 14 est gardé par prudence pour le mug : voir `designs/README.md`), `<label for>` relié au champ, aide reliée par `aria-describedby`, cible tactile de 44 px, contour de focus visible terracotta foncé `#A84E2E` (contraste 4,93:1 sur crème, d'après `marque/brand-profile.md`).
- Le champ ne s'affiche que sur les produits qui ont le tag `personnalisable` (les 3 produits du CSV l'ont). La note sur la photo (`photo_note`) ne s'affiche que sur ceux qui ont aussi le tag `photo-par-email` (affiche et coffret, pas le mug).
- Pas de téléversement de photo sur le site au lancement : Printful ne gère pas la personnalisation photo sur Shopify, et les envois de fichier ne fonctionnent pas avec les paniers en JavaScript de nombreux thèmes. La photo est demandée par e-mail après la commande (e-mail `emails/photo-personnalisation.md`).
- **Test obligatoire** : essayer d'ajouter au panier sans prénom (doit être bloqué), avec 15 caractères (le 15e ne doit pas s'écrire), avec « Zoé » (accent conservé dans le panier et la commande).

### Clés de langue à ajouter

Dans le fichier de langue français du thème (`locales/fr.json`, ou `locales/fr.default.json` si le français est la langue par défaut), sous `products.product` :

```json
"personalization": {
  "name_label": "Prénom de votre animal",
  "name_help": "{{ max }} caractères maximum, espaces compris. Vérifiez l'orthographe : nous imprimons le prénom tel que vous l'écrivez.",
  "photo_note": "Votre photo : nous vous la demandons par e-mail juste après la commande."
}
```

En secours, la même structure dans `locales/en.default.json` (si l'anglais reste la langue par défaut) :

```json
"personalization": {
  "name_label": "Your pet's name",
  "name_help": "{{ max }} characters maximum, including spaces. We print the name exactly as written.",
  "photo_note": "We will ask you for your photo by email right after your order."
}
```

## 2. Arguments de confiance (sous le bouton d'achat)

Bloc conseillé : « Icône avec texte » / « Liste » de la section produit, sinon un bloc « Texte ». Quatre lignes courtes, chacune vérifiable :

| Picto | Texte affiché | Clé de langue proposée | Condition avant publication |
|---|---|---|---|
| Colis | Livraison incluse en France métropolitaine | `products.product.trust.shipping` | Tarif d'expédition à 0 € réglé dans Paramètres > Expédition et livraison |
| Pinceau | Fichier mis en page par nos soins, avec votre photo | `products.product.trust.handmade_file` | Vrai au lancement (préparation manuelle). Ne pas promettre d'aperçu systématique : on prévient seulement si la photo risque de donner un résultat flou |
| Cadenas | Paiement sécurisé | `products.product.trust.payment` | Shopify Payments activé |
| Bulle | Une question ? Réponse en français, par e-mail : contact@atelierpetitetruffe.fr | `products.product.trust.support` | Adresse e-mail réelle renseignée |

Ligne « Imprimé à la demande en Europe » (clé `products.product.trust.made_to_order`) : impression en Espagne ou en Lettonie ; mug vierge fabriqué en Chine, papier fabriqué au Japon ; à vérifier dans Printful, champ « Fulfilled in ». Ne jamais écrire « fabriqué en Europe ».

Interdits sur ce bloc : « Stock limité », compteur de visiteurs, « X personnes regardent ce produit », avis ou étoiles tant qu'il n'existe aucun avis réel, « Satisfait ou remboursé » (faux pour un produit personnalisé : la rétractation ne s'applique pas).

## 3. Délai affiché

Juste sous les arguments de confiance (bloc « Texte ») :

> **Fabriqué à la demande.** Environ 6 à 15 jours ouvrés entre la réception de votre photo (ou la commande, pour un modèle sans photo) et la livraison. Plus long en période de fêtes.

- Clé : `products.product.delivery_estimate` (texte unique, pas de date calculée en JavaScript : une date précise affichée serait une promesse qu'on ne peut pas garantir sans relevé réel).
- Source : centre d'aide Printful (production 2-5 jours ouvrés, livraison UE 4-10 jours ouvrés), repris dans `produits/fournisseur-printful.md`. **À confirmer** avec la première commande échantillon.
- Le même délai doit figurer dans la politique de livraison (`legal/04-livraison.md`, mise à jour avec la gamme retenue lors du contrôle conformité ; les délais y restent « à confirmer »).

## 4. Proposition du coffret

Sur les fiches **affiche** et **mug** seulement, sous le délai (bloc « Texte » avec lien, ou bloc « Produits complémentaires » si le thème l'a) :

> **Pour offrir : le coffret affiche + mug**, même prénom, modèles assortis. 70,90 € au lieu de 72,80 € achetés séparément. [Voir le coffret](/products/coffret-affiche-mug)

- Clé : `products.product.bundle_offer` (avec le lien dans le texte HTML de la traduction : nom de clé terminé par `_html`, soit `products.product.bundle_offer_html`).
- La différence de 1,90 € est réelle et permanente (prix des deux fiches), donc ce n'est pas un faux prix barré. Ne pas l'afficher en « -3 % » ni en rouge.
- Si les prix de l'affiche ou du mug changent, mettre à jour ce texte et la description du coffret (le chiffre 72,80 € y figure aussi).
- Option avec l'app gratuite « Shopify Search & Discovery » : produits complémentaires de l'affiche = coffret + mug ; du mug = coffret + affiche.

## 5. Pas d'accordéons en double

« Livraison et retours » et « Informations sur la sécurité du produit » (bloc GPSR) figurent déjà dans la description de chaque produit (colonne « Body (HTML) » du CSV). **Ne pas ajouter de blocs « Contenu réductible » qui les répètent** : le client lirait deux fois le même texte, et deux versions finiraient par diverger. Si l'on préfère un jour les accordéons, retirer d'abord ces deux paragraphes de `gen_produits.py` et régénérer le CSV.

*Mentions juridiques : Brouillon, à faire relire.*

## Clés de langue récapitulatives (français)

```json
"trust": {
  "shipping": "Livraison incluse en France métropolitaine",
  "made_to_order": "Imprimé à la demande en Europe",
  "handmade_file": "Fichier mis en page par nos soins, avec votre photo",
  "payment": "Paiement sécurisé",
  "support": "Une question ? Réponse en français par e-mail"
},
"delivery_estimate": "Fabriqué à la demande. Environ 6 à 15 jours ouvrés entre la réception de votre photo (ou la commande, pour un modèle sans photo) et la livraison. Plus long en période de fêtes.",
"bundle_offer_html": "<strong>Pour offrir : le coffret affiche + mug</strong>, même prénom, modèles assortis. 70,90 € au lieu de 72,80 € achetés séparément. <a href=\"/products/coffret-affiche-mug\">Voir le coffret</a>"
```

(À placer sous `products.product`, à côté de `personalization`. Si le thème a déjà une clé du même nom, garder la sienne et adapter le `render`.)
