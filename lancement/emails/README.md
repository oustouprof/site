# E-mails Petite Truffe : où et comment les configurer

Tous les e-mails sont en vouvoiement, courts et lisibles sur téléphone. Chaque fichier contient : 2 objets, pré-en-tête, corps, bouton, moment d'envoi, condition de sortie.
Les intitulés de menus Shopify ci-dessous sont ceux connus à ce jour : **[À VÉRIFIER dans l'interface]**, ils changent parfois.
Mentions juridiques et RGPD : **Brouillon, à faire relire.**

## Gamme et prix utilisés dans les e-mails

D'après le tableau des marges (`lancement/produits/selection.md`), livraison incluse en France métropolitaine, fournisseur Printful :

| Handle Shopify | Produit | Prix TTC | Personnalisation |
|---|---|---|---|
| `affiche-portrait-animal` | Affiche portrait de l'animal, 21 x 30 cm, papier mat, sans cadre | 34,90 € | Prénom sur la fiche + photo par e-mail après la commande |
| `mug-maman-de` | Mug « Maman de [prénom] » 11 oz | 29,90 € | Prénom sur la fiche |
| `coffret-affiche-mug` | Coffret affiche portrait + mug « Maman de [prénom] » | 57,90 € (6,90 € de moins que séparément, remise permanente, sans prix barré) | Prénom sur la fiche + photo par e-mail |

- Délai indicatif repris dans les e-mails : production 2 à 5 jours ouvrés + livraison 4 à 10 jours ouvrés, soit **environ 6 à 15 jours ouvrés après réception de la photo, à confirmer** dans le tableau de bord Printful.
- Origine : les e-mails disent « imprimé(e) à la demande en Europe par notre partenaire d'impression » (impression en Espagne ou en Lettonie ; mug vierge fabriqué en Chine, papier fabriqué au Japon (à vérifier dans Printful, champ « Fulfilled in », avant activation)). Ne jamais écrire « fabriqué en Europe » : seule l'impression y est faite.
- Coffret : deux colis possibles, sans emballage cadeau [À CONFIRMER : envoi groupé].
- Prix en ligne : 34,90 € et 29,90 € depuis le 21/12/2026 au soir, coffret à 57,90 € depuis le 22/12/2026, calculés avec les coûts relevés sur printful.com le 21/12/2026 (TTC, livraison Europe ; livraison du coffret estimée, à vérifier). Aucun prix de repli n'est prévu.
- Aucun autre produit n'est cité dans les e-mails.

## Vue d'ensemble

| Fichier | Type | Moment | Où le configurer dans Shopify | Sortie |
|---|---|---|---|---|
| bienvenue-1.md | Marketing | Immédiat après inscription | Marketing > Automatisations > modèle « Accueillir les nouveaux abonnés » (Shopify Email) | Commande, désinscription |
| bienvenue-2.md | Marketing | J+2 | Même automatisation : étape « Attendre 2 jours » puis condition « n'a pas commandé » | Commande, désinscription |
| bienvenue-3.md | Marketing | J+5 | Même automatisation : « Attendre 3 jours » + condition « n'a pas commandé » | Fin de séquence |
| panier-abandonne-1.md | Marketing (relance) | 1 h | Marketing > Automatisations > « Récupérer les paiements abandonnés » (ou « paniers abandonnés ») | Commande |
| panier-abandonne-2.md | Marketing (relance) | 24 h | Même automatisation : 2e e-mail après « Attendre 23 heures » + condition « n'a pas commandé » | Commande ; fin dans tous les cas |
| photo-personnalisation.md | Transactionnel | Juste après chaque commande contenant une affiche ou un coffret | Paramètres > Notifications > Notifications client > « Confirmation de commande » (bloc conditionnel) + Shopify Flow (étiquette) | Photo reçue |
| apres-achat.md | Relation client | Livraison + 5 jours | Application d'avis (ex. Judge.me, à vérifier) ou Marketing > Automatisations (abonnés seulement) | Avis ou photo reçus |

Ordre de mise en place conseillé : 1) remise BIENVENUE10 dans **Remises** (validée par le tableau des marges avec les coûts réels du 21/12/2026) ; 2) case newsletter ; 3) séquence de bienvenue ; 4) bloc « envoyez-nous la photo » dans la confirmation de commande ; 5) relance panier ; 6) après-achat une fois l'application d'avis choisie.

## 1. Séquence de bienvenue (bienvenue-1 à 3)

1. **Remises > Créer une remise** : code `BIENVENUE10`, 10 % sur la commande, « une utilisation par client », clients sans commande si possible, non cumulable, **sans date de fin** (pas de date limite artificielle). Marges après remise, avec les prix du 21/12/2026 au soir et les cotisations : affiche 35,7 %, mug 38,2 %, coffret 35,0 % (seuil 30 %).
2. **Marketing > Automatisations > Créer une automatisation** > modèle d'accueil des nouveaux abonnés (Shopify Email). Déclencheur : « Client abonné au marketing par e-mail ».
3. Coller les textes, régler les attentes (0, 2 j, 3 j), ajouter avant les e-mails 2 et 3 une condition « Nombre de commandes = 0 ».
4. Vérifier que le lien de désinscription est bien présent dans le pied de page (Shopify Email l'ajoute ; ne pas le supprimer).
5. Envoyer un test à contact@atelierpetitetruffe.fr et l'ouvrir sur téléphone avant d'activer.

## 2. Relance de panier (panier-abandonne-1 et 2)

- **Marketing > Automatisations** > modèle de paiement abandonné. Shopify Email n'envoie ces automatisations qu'aux **abonnés marketing** [À VÉRIFIER] : c'est le choix le plus prudent en France.
- Il existe aussi un e-mail système dans **Paramètres > Notifications > Paiement abandonné**, réglable dans **Paramètres > Paiement** (envoi auto aux abonnés seulement ou à tous). Recommandation : **abonnés seulement**, et ne pas activer les deux en même temps (doublon).
- Point juridique [Brouillon, à faire relire] : la CNIL considère les relances commerciales par e-mail comme de la prospection ; envoyer à une personne non abonnée suppose une base légale solide. Dans le doute : abonnés uniquement.
- Pas de code promo automatique, pas de « stock limité », pas de compte à rebours (produits fabriqués à la demande).

## 3. Envoi de la photo de personnalisation (photo-personnalisation.md)

Il n'y a **pas d'outil de personnalisation photo** sur le site (Printful ne le gère pas sur Shopify) : le prénom se saisit sur la fiche produit, la photo s'envoie par e-mail après la commande. Le fichier est ensuite préparé à la main, puis la commande est validée dans Printful. Shopify Email ne gère pas bien les e-mails transactionnels conditionnels. Deux options :

**Option A (recommandée, automatique)** : dans **Paramètres > Notifications > Notifications client > Confirmation de commande > Modifier le code**, ajouter un bloc qui ne s'affiche que si la commande contient un produit avec photo (étiquette produit `photo-par-email` sur l'affiche et le coffret) [CODE À TESTER] :

```liquid
{% assign photo_attendue = false %}
{% for line in line_items %}
  {% if line.product.tags contains "photo-par-email" %}
    {% assign photo_attendue = true %}
  {% endif %}
{% endfor %}
{% if photo_attendue %}
  <!-- Coller ici le texte de photo-personnalisation.md (à partir de « Pour préparer l'affiche portrait… ») -->
{% endif %}
```

Prévoir l'étiquette produit `photo-par-email` sur `affiche-portrait-animal` et `coffret-affiche-mug` (pas sur `mug-maman-de`, qui n'a besoin que du prénom) [À VÉRIFIER]. Tester avec une commande test (mode test du paiement, aucun vrai paiement).

**Option B (manuelle)** : **Shopify Flow** (application gratuite) : déclencheur « Commande créée » > condition « un produit porte l'étiquette photo-par-email » > action « Ajouter l'étiquette photo-attendue à la commande » + e-mail interne à contact@atelierpetitetruffe.fr. Le fondateur envoie ensuite le texte depuis la commande (bouton « Contacter le client »).

Dans les deux cas, ajouter une étiquette `photo-recue` quand la photo arrive, pour suivre le délai de [X] jours ouvrés [À DÉFINIR].

## 4. Après achat (apres-achat.md)

- Le plus simple : l'**application d'avis** (par exemple Judge.me, offre gratuite [À VÉRIFIER]) envoie elle-même la demande d'avis X jours après la livraison : coller le texte dans son modèle d'e-mail, régler le délai sur 5 jours après livraison.
- Sinon : **Marketing > Automatisations** (modèle de remerciement après achat), mais cela ne touche que les abonnés marketing.
- La notification **Paramètres > Notifications > Livraison effectuée** existe mais part le jour même : ne pas y mettre la demande d'avis.
- Consentement photo : formulaire avec case **non pré-cochée** (application de formulaires gratuite ou Google Forms [À CHOISIR]) ; conserver la preuve (date + réponse). Aucune contrepartie liée à un avis positif.

## 5. Consentement RGPD et désinscription [Brouillon, à faire relire]

- **Case newsletter non pré-cochée**, partout : pied de page, fenêtre d'inscription, page de paiement (**Paramètres > Paiement > Marketing par e-mail** : afficher la case, **ne pas** activer « pré-cocher ») [INTITULÉS À VÉRIFIER].
- Texte près de la case : « Je souhaite recevoir les nouveautés et offres de Petite Truffe par e-mail. Désinscription possible à tout moment. » + lien vers la [politique de confidentialité].
- **Double opt-in** (confirmation par e-mail) recommandé : option dans **Paramètres > Notifications** (confirmation d'abonnement au marketing) [À VÉRIFIER]. Il prouve le consentement.
- **Lien de désinscription** dans chaque e-mail marketing (bienvenue, panier, après-achat s'il passe par Shopify Email), en un clic, sans connexion au compte. Shopify Email l'ajoute automatiquement : ne pas le retirer du pied de page.
- Les e-mails transactionnels (confirmation, envoi de la photo, expédition) ne contiennent **aucune promotion**.
- Pied de page de chaque e-mail : nom de la boutique, [ADRESSE], contact@atelierpetitetruffe.fr. Ne jamais inventer ces données.
- Source CNIL à lire avant lancement : https://www.cnil.fr/fr/la-prospection-commerciale-par-courrier-electronique

## Règles de contenu rappelées

- Pas de faux avis : l'emplacement `[AVIS CLIENT RÉEL À AJOUTER QUAND IL EXISTE]` reste vide tant qu'aucun avis réel n'existe (avec l'accord du client).
- Pas de fausse urgence, faux stock, faux prix barré. BIENVENUE10 : « code valable une fois par client, sur la première commande », non cumulable, sans date de fin.
- Aucune affirmation de santé ou de bien-être animal.
- Délais de fabrication et livraison : environ 6 à 15 jours ouvrés après réception de la photo, **à vérifier** dans le tableau de bord Printful avant activation.
- Origine : « imprimé en Europe » seulement, jamais « fabriqué en Europe » (impression en Espagne ou en Lettonie ; mug vierge fabriqué en Chine, papier fabriqué au Japon (à vérifier dans Printful, champ « Fulfilled in », avant activation)).

## Mesures à suivre (après lancement)

Taux d'ouverture, taux de clic, désinscriptions par e-mail ; taux d'utilisation de BIENVENUE10 ; commandes récupérées par la relance panier ; délai moyen entre la commande et la réception de la photo, et part des commandes sans photo après [X] jours (si elle est élevée, envisager plus tard une application de personnalisation avec téléversement sur la page produit ; prix à vérifier). Pas d'objectif chiffré fixé ici : aucune donnée de référence vérifiée pour cette boutique.

Tests A/B possibles plus tard (avec assez d'abonnés) : les deux objets proposés dans chaque fichier.
