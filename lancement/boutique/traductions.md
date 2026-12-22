# Traductions, menus et SEO de la boutique : Petite Truffe

*21/12/2026. Shopify non connecté cette nuit : textes prêts à saisir. Les noms de clés de langue sont **à confirmer** dans le thème « Stillwell House » (lire son `AGENTS.md`).*

## 1. Nom de la boutique

Le nom apparaît à **deux endroits différents** : les changer tous les deux.

| Où | Valeur actuelle | Nouvelle valeur | Chemin |
|---|---|---|---|
| Réglage du thème `storefront_name` (en-tête, pied de page du site) | Nid Rangé | **Petite Truffe** | Boutique en ligne > Thèmes > Personnaliser > Paramètres du thème (icône engrenage) > réglage du nom affiché (nom exact à vérifier). Dans le code : `config/settings_data.json`, clé `storefront_name`, **sur la copie du thème**. |
| Nom de la boutique Shopify (`shop.name` : e-mails de notification, page de paiement, onglet du navigateur, factures) | probablement Nid Rangé, à vérifier | **Petite Truffe** | Paramètres > Détails de la boutique (ou Paramètres > Général) > Nom de la boutique |

Adresse e-mail d'expéditeur et de contact : Paramètres > Détails de la boutique / Notifications : contact@atelierpetitetruffe.fr. Nom de l'expéditeur : Petite Truffe.

Logo : `/home/user/site/lancement/marque/logo.png` (fond clair) et `logo-blanc.png` ; favicon : `marque/favicon-32.png`. Paramètres du thème > Logo / Favicon.

## 2. Menu principal (handle `main-menu`)

Chemin : **Boutique en ligne > Navigation** (dans les admins récentes : **Contenu > Menus**) > Menu principal. Supprimer les anciens liens de rangement.

| Ordre | Libellé | Lien |
|---|---|---|
| 1 | Pour mon chien | Collection `pour-mon-chien` (`/collections/pour-mon-chien`) |
| 2 | Pour mon chat | Collection `pour-mon-chat` (`/collections/pour-mon-chat`) |
| 3 | Idées cadeaux | Collection `idees-cadeaux` (`/collections/idees-cadeaux`) |
| 4 | Comment ça marche | `/#comment-ca-marche` si l'ancre existe, sinon page `/pages/comment-ca-marche` |
| 5 | Questions fréquentes | `/#faq` ou page `/pages/faq` |

Garder le menu court (5 liens) pour le mobile. Pas de lien « Promotions » ni « Soldes ».

## 3. Pied de page (handle `footer`)

Chemin : même écran, menu **Pied de page** (créer un 2e menu « Aide » si le thème a deux colonnes).

**Colonne « La boutique »**

| Libellé | Lien |
|---|---|
| Pour mon chien | `/collections/pour-mon-chien` |
| Pour mon chat | `/collections/pour-mon-chat` |
| Idées cadeaux | `/collections/idees-cadeaux` |
| Comment ça marche | `/pages/comment-ca-marche` ou ancre |

**Colonne « Informations »** (politiques à copier depuis `/home/user/site/lancement/legal/`, *Brouillon, à faire relire*, dans Paramètres > Politiques)

| Libellé | Lien | Source |
|---|---|---|
| Livraison | `/policies/shipping-policy` | `legal/04-livraison.md` |
| Retours et rétractation | `/policies/refund-policy` | `legal/03-retours-retractation.md` |
| Conditions générales de vente | `/policies/terms-of-service` | `legal/02-cgv.md` |
| Mentions légales | `/policies/legal-notice` | `legal/01-mentions-legales.md` |
| Confidentialité | `/policies/privacy-policy` | `legal/05-confidentialite.md` |
| Contact | `/pages/contact` (page avec formulaire) ou `/policies/contact-information` | `legal/06-contact.md` |

Texte libre du pied de page (bloc « Texte » de la section pied de page, ou clé du fichier de langue) :
> Petite Truffe : des objets personnalisés avec la photo et le prénom de votre chien ou de votre chat, fabriqués à la demande. Une question ? contact@atelierpetitetruffe.fr

Copyright : « © 2026 Petite Truffe » (en général automatique, avec `shop.name` : d'où l'importance de changer le nom de la boutique).

Réseaux sociaux (Paramètres du thème > Réseaux sociaux) : n'ajouter `@petitetruffe` qu'après avoir créé et vérifié les comptes (disponibilité **non vérifiée**).

## 4. Titres SEO et méta-descriptions de la boutique

| Page | Titre SEO | Méta-description | Où |
|---|---|---|---|
| Accueil | Petite Truffe \| Cadeaux personnalisés pour chien et chat (56 car.) | Affiche portrait et mug au prénom de votre chien ou de votre chat, fabriqués à la demande. Livraison incluse en France métropolitaine. (134 car.) | Boutique en ligne > Préférences > Titre et méta-description de la page d'accueil |
| Produits | voir `fiches-produits.md` (colonnes SEO du CSV) | idem | Fiche produit > Aperçu du référencement |
| Collections | voir `collections.md` | idem | Fiche collection > Aperçu du référencement |
| Comment ça marche (page) | Comment personnaliser son affiche ou son mug \| Petite Truffe | Choisissez un modèle, indiquez le prénom de votre animal, envoyez sa photo : nous fabriquons votre objet à la demande. | Pages > la page > Aperçu du référencement |

Image de partage sur les réseaux (Préférences > Image de partage sur les réseaux sociaux) : `marque/icone-1080.png` en attendant une photo de produit réelle.

## 5. Textes du thème à vérifier en français (fichier de langue)

Boutique en ligne > Thèmes > … > **Modifier le contenu par défaut**, langue Français. Rechercher et corriger si besoin :

| Zone | Exemple de texte attendu |
|---|---|
| Panier | « Votre panier est vide », « Sous-total », « Taxes et frais d'expédition calculés à l'étape du paiement » → à remplacer par « Livraison incluse en France métropolitaine » si le texte est modifiable |
| Bouton d'achat | « Ajouter au panier », « Épuisé » (ne doit jamais apparaître : stock non suivi) |
| Propriétés de ligne | le panier doit afficher « Prénom de l'animal : Zoé » |
| Recherche, 404, mot de passe | « Rechercher », « Page introuvable », « Entrer avec un mot de passe » |
| Formulaire de contact | « Nom », « E-mail », « Téléphone », « Message », « Envoyer » |
| Newsletter | messages de succès et d'erreur |
| Accessibilité | « Passer au contenu », « Fermer », « Ouvrir le menu » (textes lus par les lecteurs d'écran) |
| Clés ajoutées par nous | `products.product.personalization.*`, `trust.*`, `delivery_estimate`, `bundle_offer_html` (voir `fiche-produit-elements.md`) |

Toutes les clés ajoutées doivent l'être **aussi** dans le fichier de langue par défaut (`en.default.json` si l'anglais reste la langue par défaut), sinon le thème affiche « translation missing ».

## 6. Textes qui peuvent rester en anglais côté client (à contrôler)

Ces textes **ne viennent pas du thème** : la traduction du thème ne les corrige pas.

| Zone | Où contrôler / corriger | Ce qu'il faut vérifier |
|---|---|---|
| **Langue par défaut de la boutique** | Paramètres > Langues | Français défini comme langue par défaut (sinon tout le reste suit l'anglais). Si le français est seulement « publiée » à côté de l'anglais, le visiteur peut arriver en anglais. |
| **Page de paiement (checkout)** | Paramètres > Paiement (Checkout) > Personnaliser ; textes : Paramètres > Langues > Français > Modifier la traduction > Checkout, ou app gratuite **Translate & Adapt** (Shopify) | Boutons « Payer maintenant », mentions de livraison, nom du mode d'expédition (le nommer « Livraison incluse, France métropolitaine »), champs d'adresse |
| **Noms des modes d'expédition** | Paramètres > Expédition et livraison > profil > tarif | Le nom saisi s'affiche tel quel : l'écrire en français |
| **E-mails de notification** | Paramètres > Notifications (Confirmation de commande, Expédition, Remboursement, Panier abandonné, Compte client…) | Ils ont été créés dans la langue de la boutique à sa création : ouvrir chaque modèle et vérifier l'objet et le corps. Nom de boutique : Petite Truffe. Ajouter dans la confirmation de commande la phrase sur la photo (voir `emails/photo-personnalisation.md`). |
| **Pages de compte client** | Paramètres > Comptes clients | Les nouveaux comptes clients suivent la langue de la boutique ; vérifier la connexion par code e-mail et la page « Commandes » |
| **Page de statut de commande** | Paramètres > Paiement > Page de statut de commande / scripts supplémentaires | Titres « Thank you », suivi |
| **Politiques** | Paramètres > Politiques | Les modèles proposés par Shopify sont en anglais ou génériques : coller les textes de `legal/` (*Brouillon, à faire relire*) |
| **Applications** | Printful (bordereau d'expédition / bon de livraison, si personnalisé), Shopify Email, Shopify Inbox, Search & Discovery | Textes affichés aux clients : messages de chat, bordereaux, e-mails marketing |
| **Option et variante** | Fiches produits | « Modèle » et « Modèle 1/2/3 » (déjà en français dans le CSV) ; vérifier qu'aucun « Default Title » n'apparaît |
| **Cartes cadeaux et e-mails de carte cadeau** | Paramètres > Notifications | Si utilisées plus tard |
| **Factures** | App de facturation éventuelle | Mention « TVA non applicable, art. 293 B du CGI » si franchise en base (*Brouillon, à faire relire par un comptable*) |
| **Nom de domaine et page mot de passe** | Boutique en ligne > Préférences > Protection par mot de passe | Message de la page mot de passe en français |

Méthode de contrôle (5 minutes) : passer une **commande test** (mode test de Shopify Payments ou passerelle « Bogus » de test, aucun paiement réel) depuis un téléphone, en navigation privée, et lire chaque écran et chaque e-mail reçu.
