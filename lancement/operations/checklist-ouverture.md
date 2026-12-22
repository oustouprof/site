# Checklist d'ouverture : avant de retirer le mot de passe

> Les points cochés ont été vérifiés par Claude en lisant la boutique (API) le 21/12/2026 ; tous les autres restent à faire. Chaque point indique **qui le vérifie** :
> - **API** : Claude peut le vérifier en lisant la boutique par l'API Shopify (l'accès technique qui lui permet de lire et modifier la boutique) ;
> - **Fondateur** : seul toi peux le vérifier (réglage que Claude ne voit pas, compte à ton nom, ou test à faire à la main).
>
> **Le mot de passe se retire en dernier, par toi**, quand tous les points sont cochés. Un seul point non coché dans les sections 1 à 3 = on n'ouvre pas.
> Les points juridiques sont des brouillons : à faire relire.

## 1. Paiement

- [ ] Shopify Payments **ou** PayPal Professionnel est activé, hors mode test (Paramètres > Paiements). **Fondateur**
- [ ] La réponse écrite du support Shopify (et de PayPal si besoin) sur l'absence de SIRET est gardée en capture. **Fondateur**
- [ ] La commande test **gratuite** (fausse carte) est réussie, photo comprise (`commande-test.md`), et le paiement de test « Bogus Gateway » est **désactivé**. **Fondateur**
- [ ] Le paiement test apparaît dans Finances > Virements ou dans l'activité PayPal. **Fondateur**
- [ ] Le libellé sur le relevé bancaire du client est « PETITE TRUFFE » ou équivalent reconnaissable. **Fondateur**
- [ ] Les frais réellement affichés dans le compte (Shopify Payments ou PayPal) sont notés et envoyés à Claude pour recalculer les marges. **Fondateur**

## 2. Légal (à faire relire)

- [ ] Les 5 politiques (Mentions légales, CGV, Remboursement, Expédition, Coordonnées) sont en ligne, **sans le mot « Brouillon »** et **sans aucun crochet** « [ … ] ». **API**
- [ ] Les politiques Remboursement et Expédition ne contiennent plus de code HTML parasite visible. **API**
- [ ] Les mentions légales donnent : nom et prénom suivis de « EI », adresse publique, téléphone, e-mail, formule provisoire sur le SIRET, hébergeur. À faire relire. **API**
- [ ] Le médiateur de la consommation est souscrit (`mediateur.md`). **Fondateur**
- [ ] Nom, adresse et site du médiateur figurent dans les mentions légales et les CGV. À faire relire. **API**
- [x] Aucun lien vers l'ancienne plateforme européenne RLL/ODR (ec.europa.eu/consumers/odr) nulle part. **API** *(vérifié par Claude via l'API le 21/12/2026)*
- [ ] La mention « TVA non applicable, art. 293 B du CGI » figure dans les CGV et sur le site. À faire relire. **API**
- [ ] Les CGV indiquent clairement, avant la commande, que le droit de rétractation **peut** être exclu pour les produits personnalisés, et dans quels cas. À faire relire. **API**
- [ ] L'encadré sur les garanties légales et le formulaire type de rétractation sont recopiés depuis Légifrance (texte officiel). À faire relire. **Fondateur**
- [x] La page **« Renoncer au contrat ici »** existe, avec son formulaire, et elle est publiée. À faire relire. **API** *(vérifié par Claude via l'API le 21/12/2026)*
- [x] Le lien « Renoncer au contrat ici » est dans le **pied de page** de toutes les pages. **API** *(vérifié par Claude via l'API le 21/12/2026)*
- [ ] Le lien « Renoncer au contrat ici » est dans l'**e-mail de confirmation de commande** (vérifié sur l'e-mail reçu lors du test). **Fondateur**
- [ ] La politique de confidentialité mentionne les photos des clients : usage (fabrication seulement), transmission à Printful, durée de conservation. À faire relire. **API**

## 3. Sécurité produit (GPSR)

Le GPSR est le règlement européen sur la sécurité des produits (UE 2023/988) : chaque fiche doit dire qui fabrique le produit et qui en répond dans l'Union européenne.

- [ ] Les informations fabricant et personne responsable dans l'UE ont été relevées dans l'app Printful (nom, adresse postale, e-mail). **Fondateur**
- [ ] Les 7 fiches affichent ces informations (et non plus « coordonnées … sur simple demande »). À faire relire. **API**
- [ ] Les 7 fiches affichent les avertissements de sécurité fournis par Printful, en français. **API**
- [x] Aucune fiche de mug n'affirme « lave-vaisselle », « micro-ondes » ou « contact alimentaire » sans certificat archivé. **API** *(vérifié par Claude via l'API le 21/12/2026)*

## 4. Livraison et délais

- [ ] Zone France : **un seul tarif actif**, « Livraison standard (incluse) » à 0 € ; les tarifs « Standard » à 7,99 € et « gratuit dès 65 € » sont supprimés ou désactivés. **API**
- [ ] Lors de la commande test, **un seul choix** de livraison à 0 € a été proposé. **Fondateur**
- [x] Seule la France métropolitaine est ouverte à la vente ; les autres marchés restent en brouillon. **API** *(vérifié par Claude via l'API le 21/12/2026)*
- [x] **Aucune promesse de livraison avant Noël** : ni sur l'accueil, ni dans les fiches, ni dans les bandeaux, ni dans les e-mails, ni dans les métadonnées Google. **API** *(vérifié par Claude via l'API le 21/12/2026)*
- [x] Un bandeau ou une phrase honnête indique les délais réels (fabrication 2 à 5 jours ouvrés + livraison 4 à 10 jours ouvrés, soit une livraison en janvier pour une commande de fin décembre). **API** *(vérifié par Claude via l'API le 21/12/2026)*
- [ ] La politique d'expédition donne les mêmes délais que les fiches. **API**

## 5. Fiches produits, images et prix

- [ ] Exactement **11 produits actifs** (tous Printful) ; le plaid et la housse de coussin sont en brouillon depuis le 21/12 au soir ; le bandana est revenu en vente le 22/12, à 29,90 € ; les 6 produits Bien-être restent en brouillon ; la gamelle reste archivée. **API** *(à revérifier : la gamme a changé le 21/12 au soir)*
- [ ] Les prix sont : affiche 21×30 34,90 €, affiche 30×40 44,90 €, affiche souvenir 34,90 € / 44,90 €, mug « Maman de » 29,90 €, mug portrait 29,90 €, duo de mugs 54,90 €, toile 54,90 €, tote brodé 39,90 €, bandana 29,90 €, coffret affiche + mug 57,90 €, coffret toile + mug 77,90 € (nouveaux prix du 22/12 après-midi). **API** *(à revérifier : les prix ont changé après la dernière vérification)*
- [x] Aucun prix barré, aucun faux stock, aucune fausse urgence (compte à rebours, « plus que 2 »…). **API** *(vérifié par Claude via l'API le 21/12/2026)*
- [ ] Aucun crochet « [À COMPLÉTER] » ou « [À VÉRIFIER] » visible sur les 7 fiches, l'accueil et les collections. **API**
- [x] Chaque fiche a ses 3 photos (maquettes Printful) avec la mention « Maquette : photo du produit Printful + notre design (prénom d'exemple) ». **API** *(vérifié par Claude via l'API le 21/12/2026)*
- [x] Chaque modèle (variante) est relié à la bonne photo. **API** *(vérifié par Claude via l'API le 21/12/2026)*
- [x] La taille de la toile (8 × 10 pouces, environ 20 × 25 cm) est indiquée sur la fiche toile et sur la fiche coffret toile + mug. **API** *(vérifié par Claude via l'API le 21/12/2026)*
- [x] La fiche mug portrait explique honnêtement le rendu sur le mug noir (zone imprimée blanche : les couleurs claires ressortent ; le noir imprimé peut différer très légèrement). **API** *(vérifié par Claude via l'API le 21/12/2026)*
- [x] Le champ « Prénom de l'animal » est présent et **obligatoire** sur les 7 fiches, limité à 14 caractères. **API** *(vérifié par Claude via l'API le 21/12/2026)*
- [ ] Sur le duo de mugs, le client peut saisir clairement les deux textes (Maman de / Papa de). **Fondateur**
- [x] Partout, « imprimé en Europe », jamais « fabriqué en Europe ». **API** *(vérifié par Claude via l'API le 21/12/2026)*
- [ ] Les descriptions Google (titre et description pour les moteurs de recherche) des 10 produits ont les bons prix. **API** *(à revérifier : les prix ont changé le 21/12 au soir)*

## 6. Liens, navigation et e-mails

- [x] Menu principal : Personnalisé, Pour mon chien, Pour mon chat, Idées cadeaux, Contact (pas « Bien-être »). **API** *(vérifié par Claude via l'API le 21/12/2026)*
- [ ] Pied de page : Mentions légales, CGV, Livraison, Retours, Renoncer au contrat ici, Contact, Gérer mes cookies. **API**
- [ ] Aucun lien cassé (page introuvable) dans les menus, le pied de page et les fiches. **API**
- [x] L'encart « Pour offrir » de la fiche toile renvoie vers le **coffret toile + mug** (et non le coffret affiche + mug). **API** *(vérifié par Claude via l'API le 21/12/2026)*
- [ ] L'adresse de la boutique (Paramètres > Général) est l'adresse publique choisie : elle apparaît dans tous les e-mails. **Fondateur**
- [ ] L'e-mail de confirmation contient la demande de photo et le numéro de commande. **Fondateur**
- [ ] La boîte contact@atelierpetitetruffe.fr reçoit les e-mails des clients **avec les pièces jointes** (testé avec une photo). **Fondateur**
- [ ] Les e-mails de la boutique n'arrivent pas dans les indésirables (domaine d'envoi authentifié si possible). **Fondateur**

## 7. Mobile et paiement rapide

- [ ] Accueil, fiche, panier et paiement vérifiés **sur un téléphone** : rien ne déborde, les boutons sont cliquables, le prénom s'affiche dans le panier. **Fondateur**
- [ ] Les boutons de paiement rapide (Shop Pay, PayPal, Apple Pay, Google Pay) **ne permettent pas** de commander sans prénom ; sinon ils sont masqués. **Fondateur**

## 8. Cookies et taxes

- [ ] La bannière cookies est activée (Paramètres > Confidentialité des clients), avec **« Tout refuser » au même niveau que « Tout accepter »**. À faire relire. **Fondateur**
- [ ] Le lien « Gérer mes cookies » est présent sur toutes les pages. **API**
- [ ] Aucun pixel publicitaire (Meta, TikTok, Pinterest) ne se déclenche avant le consentement. **Fondateur**
- [ ] Taxes : **aucune TVA collectée** (franchise en base, art. 293 B du CGI) ; vérifié lors de la commande test. À faire relire. **Fondateur**

## 9. Printful

- [ ] Une carte bancaire est enregistrée dans Printful (Billing). **Fondateur**
- [ ] Les ateliers de secours hors Union européenne sont désactivés (Settings > Orders > Order fulfillment centers). **Fondateur**
- [ ] Les commandes sont en **confirmation manuelle** (rien ne part en impression tout seul). **Fondateur**
- [ ] La commande test a été créée dans Printful jusqu'à l'écran de confirmation, et le **coût réel** (produits, port, TVA, devise) est relevé. **Fondateur**
- [x] Le script d'impression gère les **7 produits** (vérifier avec `python3 petite_truffe_designs.py --help` : toile, mug portrait, coffret toile + mug en cours d'ajout). **API** *(vérifié par Claude via l'API le 21/12/2026)*
- [ ] `traitement-commande.md` et `suivi-commandes.csv` sont prêts sur ton ordinateur. **Fondateur**

## 10. Code promo et dernières vérifications

- [x] BIENVENUE10 est actif : −10 %, une fois par client, non cumulable. **API** *(vérifié par Claude via l'API le 21/12/2026)*
- [ ] Lors du test, BIENVENUE10 s'est appliqué **une seule fois** et a été refusé à la deuxième tentative. **Fondateur**
- [ ] **Dernier geste : retirer le mot de passe** (Boutique en ligne > Préférences > Protection par mot de passe). **Fondateur**
- [ ] Juste après l'ouverture : ouvrir le site en navigation privée pour vérifier qu'il s'affiche sans mot de passe. **Fondateur**
