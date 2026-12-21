# Consigne à coller dans une nouvelle session Claude Code (une fois Shopify reconnecté)

*Préparée le 21/12/2026. Copier tout le bloc ci-dessous dans une nouvelle session ouverte sur le dépôt qui contient `lancement/`, après avoir reconnecté le connecteur Shopify.*

---

```text
Contexte : je lance la boutique Shopify « Petite Truffe » (accessoires personnalisés pour chiens et chats, impression à la demande Printful, France, EUR). Tout est préparé dans lancement/boutique/ (produits-import.csv, fiches-produits.md, collections.md, page-accueil.md, fiche-produit-elements.md, personnalisation-snippet.liquid, traductions.md, GUIDE-IMPORT.md). Applique-le via le connecteur Shopify, dans cet ordre, en t'arrêtant pour me demander avant toute action non listée ici.

Règles absolues :
- Ne publie RIEN : aucun thème publié, aucun produit en ACTIVE, aucune collection publiée sur la boutique en ligne si la boutique n'est pas protégée par mot de passe. Aucun paiement, aucun achat d'app, aucune remise créée, aucun e-mail envoyé.
- Ne supprime aucun produit. Ne modifie pas le thème publié : travaille uniquement sur une COPIE non publiée.
- Aucun prix barré (compareAtPrice vide), aucun faux stock, aucun faux avis, aucune urgence.
- Avant chaque appel GraphQL ou thème, charge la compétence Shopify adaptée (admin-graphql, editing-themes) et vérifie le schéma avant toute mutation. Ne devine aucun ID : lis-le d'abord.

Étapes :
1. Lis lancement/boutique/GUIDE-IMPORT.md et les fichiers cités pour connaître le résultat attendu.
2. Boutique : récupère le nom de la boutique et la langue par défaut. Note-les.
3. Thèmes : liste les thèmes. Repère le thème publié (« Stillwell House »). Fais-en une copie non publiée nommée « Petite Truffe - travail <date> » (si une copie de travail existe déjà, réutilise-la après me l'avoir signalée). Si la duplication n'est pas possible avec les outils, arrête la partie thème et dis-moi de dupliquer à la main (Boutique en ligne > Thèmes > … > Dupliquer).
4. Dans la copie, lis d'abord AGENTS.md à la racine du thème et respecte ses règles (blocs éditables, textes dans les fichiers de langue, pas de texte en dur). Identifie : le fichier de langue français, la section produit, la variable d'id du formulaire produit, les sections existantes de la page d'accueil (bandeau de confiance, grille produits, FAQ, newsletter) et le réglage storefront_name.
5. Produits de rangement : liste les produits actifs. Je m'attends à exactement 4 produits de rangement sans photo (sous-évier, cache-câbles, séparateurs bambou, kit). Montre-moi leurs titres, handles et ID. S'il y en a exactement 4 et qu'ils correspondent, passe-les en DRAFT (productUpdate status: DRAFT), un par un, puis relis leur statut. S'il y a un écart (nombre ou titres), n'en modifie aucun et demande-moi.
6. Produits Petite Truffe : à partir de produits-import.csv (lis-le avec le module csv de Python), crée les 3 produits en status DRAFT avec productSet (ou productCreate + productVariantsBulkCreate) : titre, descriptionHtml (colonne Body (HTML) à l'identique), vendor, productType, tags, option « Modèle » (Modèle 1/2/3), SKU, prix exacts (39.90, 32.90, 70.90), compareAtPrice vide, inventaire non suivi, taxable false, requiresShipping true, SEO (titre et description). Vérifie d'abord qu'aucun produit avec ces handles n'existe. Relis ensuite chaque produit et compare prix et statut au CSV ; signale tout écart. Catégorie de produit : utilise la taxonomie Shopify (affiche : Posters, Prints, & Visual Artwork ; mug : Mugs) seulement si tu trouves l'ID exact ; sinon laisse vide et signale-le.
7. Collections : crée les 3 collections intelligentes de collections.md (Pour mon chien = tag chien, Pour mon chat = tag chat, Idées cadeaux = tag cadeau ; handles pour-mon-chien, pour-mon-chat, idees-cadeaux ; descriptions et SEO du fichier). Ne les publie pas sur la boutique en ligne sauf si la boutique est protégée par mot de passe ; dis-moi ce que tu as fait.
8. Thème (copie uniquement) :
   a. Crée snippets/personnalisation.liquid avec le contenu de personnalisation-snippet.liquid, et ajoute le render dans la section produit juste avant le bouton d'achat (avec la bonne variable d'id de formulaire). Si le thème le permet, fais-en un bloc de section déplaçable, conformément à AGENTS.md.
   b. Ajoute les clés de langue de fiche-produit-elements.md dans le fichier de langue français ET dans le fichier de langue par défaut s'il est différent (pas de « translation missing »).
   c. Applique page-accueil.md : textes des sections existantes, dans l'ordre demandé, newsletter en version A (le code BIENVENUE10 n'existe pas encore). Origine : écris « Imprimé à la demande en Europe », jamais « fabriqué en Europe » (impression en Espagne ou en Lettonie ; mug vierge fabriqué en Chine, papier fabriqué au Japon ; à vérifier dans Printful, champ Fulfilled in).
   d. Fiche produit : arguments de confiance, délai et proposition du coffret (fiche-produit-elements.md).
   e. storefront_name = « Petite Truffe ». Retire toute trace visible de « Nid Rangé ».
   f. Valide le thème (fichiers JSON valides, Liquid sans erreur) et enregistre sur la copie. N'appelle jamais la publication du thème.
9. Navigation : propose-moi les menus de traductions.md (main-menu et footer). Applique-les seulement si les liens pointent vers des ressources existantes ; ne supprime pas les anciens liens sans me montrer la liste.
10. Captures : fais des captures de la copie du thème en mobile (390 px de large environ) ET en ordinateur pour : la page d'accueil, la fiche de l'affiche (aperçu du brouillon), le panier avec un article contenant « Prénom de l'animal : Zoé ». Vérifie qu'aucun texte anglais ni « Nid Rangé » n'apparaît, que le champ prénom est obligatoire et limité à 14 caractères, que le bouton reste visible sur mobile.
11. Rapport final : ce qui a été fait (avec ID), ce qui a échoué, captures, liste de ce qui reste à faire par moi (Printful, GPSR, photos, politiques, commande test, BIENVENUE10, publication du thème). Ne publie pas le thème : j'attends ta validation et la mienne.
```

---

## Notes pour la session

- Les marqueurs `[À CONFIRMER]`, `[À COMPLÉTER]`, `[NOM]`, `[ADRESSE]`, `[EMAIL]` des descriptions sont **voulus** : ils empêchent de publier un produit incomplet. La session ne doit pas les remplacer par des valeurs inventées.
- Si la boutique n'a pas Shopify Payments ou si la langue par défaut est l'anglais, la session doit le signaler (voir `traductions.md`, section 6), pas le corriger seule.
- L'app Printful n'est pas pilotable par le connecteur Shopify : la synchronisation des produits avec Printful reste une étape humaine.
