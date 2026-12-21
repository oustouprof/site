# Collections : Petite Truffe

*21/12/2026. Trois collections automatiques (« intelligentes ») fondées sur les tags du CSV `produits-import.csv`. Une collection automatique se remplit seule : tout nouveau produit qui reçoit le bon tag y entre.*

> **À savoir** : au lancement, les 3 produits (affiche, mug, coffret) conviennent au chien **et** au chat, et ce sont tous des idées cadeaux. Les 3 collections contiennent donc les mêmes 3 produits. C'est normal ; elles se différencieront quand de nouveaux produits arriveront (ou quand des visuels « chien » et « chat » distincts seront créés : on pourra alors faire des produits séparés).

## 1. Pour mon chien

| Champ | Valeur |
|---|---|
| Titre | Pour mon chien |
| Handle (URL) | `pour-mon-chien` → `/collections/pour-mon-chien` |
| Type | Intelligente (automatisée) |
| Condition | Balise du produit **est égale à** `chien` |
| Tri | Manuel ou « Plus récent » (pas « Meilleures ventes » au lancement : aucune vente encore) |
| Description (visible) | Son prénom sur votre mug, sa bouille au mur : des objets personnalisés avec la photo de votre chien, fabriqués à la demande. Livraison incluse en France métropolitaine. |
| Titre SEO (≤ 70 car.) | Cadeaux personnalisés avec la photo de votre chien \| Petite Truffe |
| Méta-description (≤ 160 car.) | Affiche portrait, mug « Maman de » et coffret au prénom de votre chien. Fabriqués à la demande, livraison incluse en France métropolitaine. |
| Image | À ajouter après réception des échantillons (photo réelle). Texte alternatif : « Affiche portrait d'un chien et mug à son prénom ». |

## 2. Pour mon chat

| Champ | Valeur |
|---|---|
| Titre | Pour mon chat |
| Handle (URL) | `pour-mon-chat` → `/collections/pour-mon-chat` |
| Type | Intelligente (automatisée) |
| Condition | Balise du produit **est égale à** `chat` |
| Tri | Manuel ou « Plus récent » |
| Description (visible) | Parce que le chat mérite autant d'attention que le chien : son portrait, son prénom, sur des objets fabriqués à la demande. Livraison incluse en France métropolitaine. |
| Titre SEO | Cadeaux personnalisés avec la photo de votre chat \| Petite Truffe |
| Méta-description | Affiche portrait, mug « Maman de » et coffret au prénom de votre chat. Fabriqués à la demande, livraison incluse en France métropolitaine. |
| Image | À ajouter après réception des échantillons. Texte alternatif : « Affiche portrait d'un chat et mug à son prénom ». |

## 3. Idées cadeaux

| Champ | Valeur |
|---|---|
| Titre | Idées cadeaux |
| Handle (URL) | `idees-cadeaux` → `/collections/idees-cadeaux` |
| Type | Intelligente (automatisée) |
| Condition | Balise du produit **est égale à** `cadeau` |
| Tri | Manuel : coffret en premier, puis affiche, puis mug |
| Description (visible) | Pour une amie qui vient d'adopter, pour l'anniversaire d'un chien ou d'un chat, pour la Fête des mères : des cadeaux à son prénom, avec sa photo. Délais de fabrication indiqués sur chaque fiche. |
| Titre SEO | Idées cadeaux pour amoureux des chiens et des chats \| Petite Truffe |
| Méta-description | Coffret affiche + mug, affiche portrait, mug « Maman de » : des cadeaux personnalisés au prénom de son animal. Livraison incluse en France métropolitaine. |
| Image | À ajouter après réception des échantillons. |

Longueurs vérifiées : titres SEO 65 à 67 caractères ; méta-descriptions 138 à 154 caractères.

Ne pas écrire dans ces descriptions : « best-seller », « les plus vendus », dates limites de livraison non confirmées (« reçu avant Noël »), « fabriqué en Europe » (seule l'impression est faite en Europe, en Espagne ou en Lettonie ; à vérifier dans Printful). « Imprimé en Europe » est possible.

## Étapes de création (admin Shopify, environ 6 minutes)

1. **Produits > Collections > Créer une collection**.
2. Titre : `Pour mon chien`. Description : coller le texte du tableau.
3. **Type de collection** : choisir **Intelligente** (ou « Automatisée » selon la version de l'admin).
4. Conditions : « Les produits doivent correspondre à : **toutes les conditions** » ; **Balise du produit** · **est égale à** · `chien`.
5. Encadré **Aperçu du référencement sur les moteurs de recherche** > Modifier : coller le titre SEO et la méta-description ; vérifier que l'URL est `pour-mon-chien`.
6. Encadré **Publication / Canaux de vente** : laisser **Boutique en ligne** coché seulement si la boutique est encore protégée par mot de passe ; sinon décocher jusqu'au lancement (les produits sont en brouillon, la collection serait vide).
7. **Enregistrer**. Vérifier que les 3 produits apparaissent (les brouillons apparaissent dans l'admin, pas sur le site).
8. Recommencer pour `Pour mon chat` (balise `chat`) et `Idées cadeaux` (balise `cadeau`).
9. Ajouter les 3 collections au menu principal (voir `traductions.md`).
10. Optionnel : une 4e collection **manuelle** ou intelligente sur la balise `accueil`, nommée « Nos créations », pour la grille de la page d'accueil (voir `page-accueil.md`, section 3).

Attention aux tags : la condition est sensible à l'orthographe exacte. Les tags du CSV sont en minuscules, sans accent : `chien`, `chat`, `cadeau`, `coffret`, `affiche`, `mug`, `portrait`, `maman-de`, `personnalisable`, `accueil`, `photo-par-email` (affiche et coffret : déclenche le bloc « envoyez-nous la photo » de `emails/README.md`).
