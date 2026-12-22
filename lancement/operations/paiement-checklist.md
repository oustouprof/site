# Paiement : activer un moyen de paiement qui marche vraiment

> Préparé le 21/12/2026 pour l'ouverture prévue le 22/12/2026.
> **Le parcours se teste gratuitement** avec le paiement de test de Shopify (`commande-test.md`) : le fondateur ne veut rien dépenser en produits. Le vrai paiement se vérifie à la première vente ; pour le vérifier avant, on peut payer une commande soi-même puis la rembourser, mais les frais de paiement (environ 1 €) peuvent rester perdus : facultatif.

**Limite de ce document.** Les pages officielles de Shopify (shopify.com) et de PayPal (paypal.com) n'ont **pas pu être ouvertes directement** depuis l'environnement de Claude le 21/12/2026 : ces sites sont bloqués par les réglages réseau de la session. Les chiffres ci-dessous viennent des **extraits de ces pages officielles affichés par un moteur de recherche**, lus le 21/12/2026. Ils sont donc tous marqués « à vérifier » : le chiffre qui fait foi est celui que Shopify et PayPal t'affichent dans ton propre compte.

---

## 1. Les pièces à avoir sous la main (avant d'ouvrir Paramètres > Paiements)

Prépare tout dans un dossier de ton ordinateur. Ne les envoie à personne d'autre que Shopify ou PayPal, et jamais par e-mail.

- [ ] **Le récépissé du guichet unique** (le document qui prouve que ta déclaration de micro-entreprise a bien été déposée le 21/12/2026). Il se télécharge dans ton espace sur le guichet unique (formalites.entreprises.gouv.fr), en PDF.
- [ ] **Ta pièce d'identité** en cours de validité (carte d'identité recto verso ou passeport), en photo nette et en couleur. Shopify demande aussi en principe **un selfie** (une photo de toi tenant la pièce) : prévois un endroit bien éclairé.
- [ ] **Un justificatif de domicile** récent (facture d'électricité, d'internet ou avis d'impôt). Shopify le demande séparément de la pièce d'identité, d'après son aide (source en section 2).
- [ ] **Un IBAN à ton nom** (l'IBAN est le numéro de compte bancaire international, celui qui commence par FR76). Le nom du titulaire du compte doit être **exactement le même** que celui que tu déclares à Shopify. Un compte personnel à ton nom convient en général pour un micro-entrepreneur au début ; un compte séparé est recommandé mais pas obligatoire tout de suite (à faire relire).
- [ ] **Ton numéro fiscal de référence** (13 chiffres, en haut à gauche de ta déclaration de revenus ou de ton avis d'impôt).
- [ ] **Un téléphone** qui reçoit les SMS (code de vérification) et le numéro que tu veux donner comme téléphone professionnel.
- [ ] **L'adresse que tu as déclarée** au guichet unique, écrite exactement de la même façon (majuscules, abréviations, espaces).
- [ ] **Le SIRET** (numéro à 14 chiffres qui identifie ton entreprise). Tu ne l'as pas encore : c'est le point bloquant (voir section 2).

## 2. Le problème du SIRET, en clair

D'après l'aide officielle de Shopify pour la France (extrait de recherche, lu le 21/12/2026, à vérifier) :
- un micro-entrepreneur **qui a un SIRET** choisit le type « Entreprise individuelle » (en anglais *sole proprietorship*) et doit donner : nom enregistré, SIRET à 14 chiffres, numéro de TVA s'il en a un, téléphone professionnel, adresse officielle. Les banques partenaires de Shopify comparent ces informations au registre officiel des entreprises : elles doivent correspondre **exactement** ;
- **sans SIRET**, l'aide indique de choisir le type « Particulier » (en anglais *Individual*) ;
- les documents d'entreprise acceptés cités sont l'extrait Kbis, l'extrait K, l'extrait du répertoire SIREN et l'extrait D1. **Le récépissé du guichet unique n'est pas cité.**

Ce que ça veut dire pour toi :
- Choisir « Particulier » pourrait permettre d'avancer aujourd'hui, mais tu vends en tant qu'entreprise : il faudra sans doute **changer le type** quand le SIRET arrivera, et ce changement peut relancer une vérification. **Ne le choisis pas sans la réponse écrite du support** (message en section 3). À faire relire.
- Ne mets **jamais** un faux numéro ou un numéro « provisoire » dans le champ SIRET.

Source : https://help.shopify.com/en/manual/payments/shopify-payments/supported-countries/france/requirements (lu via moteur de recherche le 21/12/2026, à vérifier).

Source sur la vérification d'identité (selfie, justificatif de domicile) et l'IBAN : même page.

## 3. Activer Shopify Payments : le chemin et quoi répondre

**Chemin :** dans l'administration Shopify, en bas à gauche, **Paramètres** (roue dentée) > **Paiements** > bouton **Activer Shopify Payments** (ou **Terminer la configuration du compte**).

Les intitulés exacts peuvent changer un peu. Voici quoi répondre à chaque champ :

| Champ (intitulé approximatif) | Quoi répondre |
|---|---|
| Pays de l'entreprise | France |
| Type d'entreprise | « Entreprise individuelle » **si tu as le SIRET**. Sans SIRET : **attendre la réponse du support** avant de choisir « Particulier » (voir section 2) |
| Nom légal de l'entreprise | Ton nom et prénom tels qu'ils sont déclarés, suivis de « EI » si le formulaire l'accepte (à vérifier avec le support) |
| Nom commercial / nom de la boutique | Petite Truffe |
| SIRET | Tes 14 chiffres, sans espaces. Laisser vide tant que tu ne l'as pas, ne rien inventer |
| Numéro de TVA | **Laisser vide** : tu es en franchise de TVA (art. 293 B du CGI, tu ne factures pas de TVA). À faire relire |
| Adresse de l'entreprise | Celle déclarée au guichet unique, écrite exactement pareil |
| Téléphone professionnel | Ton numéro professionnel |
| Site web | https://atelierpetitetruffe.fr |
| Description de l'activité / catégorie | Vente en ligne d'objets personnalisés pour propriétaires d'animaux (affiches, toiles, mugs), imprimés à la demande |
| Informations personnelles (représentant) | Tes nom, prénom, date de naissance, adresse personnelle, nationalité, exactement comme sur ta pièce d'identité |
| Numéro fiscal | Ton numéro fiscal de référence (13 chiffres), s'il est demandé |
| Vérification d'identité | Photo de la pièce d'identité + selfie + justificatif de domicile |
| Compte bancaire (IBAN) | Ton IBAN, compte **à ton nom** |
| Libellé sur le relevé bancaire du client | PETITE TRUFFE (le client doit reconnaître l'achat sur son relevé, sinon il risque de contester le paiement) |
| Produits ou services vendus | Produits physiques, personnalisés, livrés en 6 à 15 jours ouvrés environ |

**Après l'envoi :**
- [ ] Note ce que Shopify affiche : « Vérification en cours », « Informations supplémentaires requises », « Virements suspendus »…
- [ ] Fais une capture d'écran de **Paramètres > Paiements** (sans les numéros bancaires) et envoie-la à Claude.
- [ ] Note les **taux de frais affichés dans ton compte** : ce sont eux qui font foi, pas ce document.

## 4. Message prêt à envoyer au support Shopify

**Où :** dans l'administration Shopify, icône **?** ou **Aide** > **Contacter le support** (chat ou e-mail). Garde une copie de la réponse (capture d'écran) : elle sert de preuve.

> Bonjour,
>
> Je viens de créer ma micro-entreprise (entreprise individuelle) en France. Ma déclaration a été déposée le 21/12/2026 sur le guichet unique (INPI). J'ai le récépissé de dépôt, mais mon numéro SIRET n'est pas encore attribué (l'INSEE l'envoie en général sous 1 à 4 semaines).
>
> Ma boutique est czitmg-q1.myshopify.com (domaine atelierpetitetruffe.fr), forfait Basic. Je voudrais ouvrir mes ventes dès maintenant.
>
> Mes questions :
> 1. Puis-je activer Shopify Payments dès aujourd'hui en tant qu'entreprise individuelle, avec le récépissé de dépôt à la place du SIRET ?
> 2. Si ce n'est pas possible : votre aide indique de choisir le type « Particulier » quand on n'a pas de SIRET. Est-ce la bonne option dans mon cas ? Pourrai-je passer ensuite au type « Entreprise individuelle » quand j'aurai le SIRET, sans perdre les paiements déjà reçus ni bloquer mes virements ?
> 3. Sinon, à partir de quand pourrai-je l'activer (dès réception du SIRET, ou plus tard) ?
> 4. Si l'activation est possible avant la fin de la vérification : pourrai-je encaisser des paiements tout de suite, et les virements vers mon compte bancaire n'arriveront-ils qu'après la vérification complète ? Y a-t-il un délai ou un plafond à connaître ?
> 5. Pouvez-vous me confirmer les frais de Shopify Payments pour mon forfait (cartes européennes) et les frais de transaction supplémentaires si j'utilise PayPal seul en attendant ?
>
> Merci beaucoup pour votre aide.
> [Ton prénom], boutique Petite Truffe

## 5. Solution de repli : PayPal Professionnel

À ouvrir **en parallèle**, sans attendre la réponse de Shopify.

**Ce que dit PayPal (extraits de recherche, lus le 21/12/2026, à vérifier) :** pour ouvrir un compte professionnel, PayPal demande notamment « le numéro d'immatriculation de votre entreprise » et un compte bancaire. Un modérateur du forum PayPal (source non officielle) dit qu'on peut ouvrir un compte professionnel en choisissant l'option « individuelle ». Ce n'est pas tranché : il faut demander par écrit.
- https://www.paypal.com/fr/business/open-business-account
- https://www.paypal-community.com/t5/G%C3%A9rer-les-abonnements-et/Paiements-pro-sur-compte-perso/td-p/2135256

**Étapes :**
1. Ouvrir le compte sur paypal.com/fr > **Professionnel** > **Ouvrir un compte**, type « Entrepreneur individuel » ou « Particulier / individuel » selon ce que PayPal propose sans SIRET.
2. Relier ton IBAN (à ton nom) et confirmer ton adresse e-mail.
3. Dans Shopify : **Paramètres** > **Paiements** > **PayPal** > **Activer** (ou **Connecter**), puis se connecter avec le compte PayPal Professionnel.
4. Faire la commande test (voir `commande-test.md`), gratuite, avec la fausse carte.

**Message prêt à envoyer au service client PayPal** (sur paypal.com/fr, rubrique **Aide** > **Nous contacter**, par messagerie) :

> Bonjour,
>
> Je viens de créer ma micro-entreprise (entreprise individuelle) en France. Ma déclaration a été déposée le 21/12/2026 sur le guichet unique, et mon numéro SIRET n'est pas encore attribué. J'ai le récépissé de dépôt.
>
> Je veux vendre en ligne (boutique Shopify « Petite Truffe », objets personnalisés pour propriétaires d'animaux) et utiliser PayPal Professionnel.
>
> Mes questions :
> 1. Puis-je ouvrir un compte PayPal Professionnel en entreprise individuelle sans SIRET, avec le récépissé de dépôt ?
> 2. Sinon, quelle option dois-je choisir en attendant (compte individuel ?), et pourrai-je ajouter le SIRET plus tard sans bloquer le compte ?
> 3. Pourrai-je recevoir des paiements tout de suite, et virer l'argent vers mon compte bancaire seulement après la vérification ? Y a-t-il une période de retenue des fonds pour un nouveau vendeur ?
> 4. Pouvez-vous me confirmer les frais applicables à mes ventes en France (transactions commerciales nationales) ?
>
> Merci pour votre réponse.
> [Ton prénom], boutique Petite Truffe

## 6. Les frais (forfait Basic, ventes en France)

| Frais | Montant | Source officielle | Lu le | Statut |
|---|---|---|---|---|
| **Shopify Payments**, carte d'un pays européen (Espace économique européen), forfait Basic | **1,5 % + 0,25 €** par paiement | https://www.shopify.com/fr/tarifs (page inaccessible depuis la session) ; chiffre lu dans les extraits de https://www.shopify.com/fr/blog/taux-de-commission-carte-bancaire et https://www.shopify.com/fr/blog/prix-site-e-commerce | 21/12/2026 | **À vérifier** dans Paramètres > Paiements |
| **PayPal**, tarif commerçant France, transaction commerciale nationale (client en France qui paie avec PayPal) | **2,90 % + 0,35 €** par paiement | https://www.paypal.com/fr/business/paypal-business-fees (extrait de recherche) | 21/12/2026 | **À vérifier** dans ton compte PayPal |
| **Frais de transaction Shopify en plus** quand on n'utilise **pas** Shopify Payments (PayPal seul, par exemple), forfait Basic | **2 %** du montant de la commande, en plus des frais PayPal | https://help.shopify.com/en/manual/payments/third-party-providers et extraits des pages tarifs de shopify.com/fr | 21/12/2026 | **À vérifier** |
| Les mêmes frais Shopify de 2 % quand Shopify Payments **est** activé et que le client paie avec PayPal | En principe **0 %** (PayPal est exonéré quand Shopify Payments est actif, avec quelques exceptions) | https://help.shopify.com/en/manual/payments/shopify-payments/using-shopify-payments-with-a-third-party-provider | 21/12/2026 | **À vérifier** |
| Abonnement Shopify Basic | Non compté dans les marges ci-dessous | https://www.shopify.com/fr/tarifs | 21/12/2026 | **À vérifier** (les extraits trouvés ne concordent pas) |

Les frais de PayPal peuvent varier selon l'éligibilité ou un contrat personnalisé (PayPal le précise sur sa page).

## 7. Impact sur la marge nette de chaque produit

**Formule du journal de bord :** marge nette = prix − coût livré − frais de paiement − 12,4 % de cotisations URSSAF (les cotisations sociales du micro-entrepreneur, calculées sur le prix encaissé).
- **Shopify Payments :** frais = 1,5 % × prix + 0,25 €.
- **PayPal seul :** frais = 2,90 % × prix + 0,35 € (PayPal) **+ 2 % × prix (Shopify)**, soit 4,90 % × prix + 0,35 €.
- Coûts livrés : journal de bord, section 3 (jamais vérifiés sur une vraie facture Printful).
- Règle de la boutique : marge nette ≥ 40 % **et** ≥ 10 €.

### Au prix normal

> Recalculé avec les prix en ligne depuis le 22/12/2026 après-midi (4 prix de ce tableau baissés : la règle des 40 % n'est plus tenue pour eux, choix du fondateur). Coûts livrés inchangés.

| Produit | Prix | Coût livré | Frais Shopify Payments | Marge avec Shopify Payments | Frais PayPal + 2 % Shopify | Marge avec PayPal | Écart |
|---|---|---|---|---|---|---|---|
| Affiche portrait 21×30 | 34,90 € | 15,58 € | 0,77 € | 14,22 € (40,7 %) | 1,36 + 0,70 = 2,06 € | 12,93 € (**37,1 %**) | −1,29 € |
| Mug « Maman de » | 29,90 € | 12,65 € | 0,70 € | 12,84 € (43,0 %) | 1,22 + 0,60 = 1,82 € | 11,73 € (**39,2 %**) | −1,12 € |
| Coffret affiche + mug | 57,90 € | 28,23 € | 1,12 € | 21,37 € (36,9 %) | 2,03 + 1,16 = 3,19 € | 19,30 € (33,3 %) | −2,07 € |
| Toile 8×10 po | 54,90 € | 24,95 € | 1,07 € | 22,07 € (40,2 %) | 1,94 + 1,10 = 3,04 € | 20,10 € (36,6 %) | −1,97 € |
| Mug portrait | 29,90 € | 14,90 € | 0,70 € | 10,59 € (35,4 %) | 1,22 + 0,60 = 1,82 € | 9,48 € (31,7 %) | −1,12 € |
| Duo de mugs Maman/Papa | 54,90 € | 21,61 € | 1,07 € | 25,41 € (46,3 %) | 1,94 + 1,10 = 3,04 € | 23,44 € (42,7 %) | −1,97 € |
| Coffret toile + mug | 77,90 € | 37,60 € | 1,42 € | 29,22 € (37,5 %) | 2,61 + 1,56 = 4,17 € | 26,47 € (34,0 %) | −2,75 € |

### Avec le code BIENVENUE10 (−10 %)

| Produit | Prix payé | Marge avec Shopify Payments | Marge avec PayPal | Écart |
|---|---|---|---|---|
| Affiche portrait 21×30 | 31,41 € | 11,21 € (35,7 %) | 10,05 € (32,0 %) | −1,17 € |
| Mug « Maman de » | 26,91 € | 10,27 € (38,2 %) | 9,25 € (34,4 %) | −1,01 € |
| Coffret affiche + mug | 52,11 € | 16,39 € (31,4 %) | 14,51 € (27,9 %) | −1,87 € |
| Toile 8×10 po | 49,41 € | 17,34 € (35,1 %) | 15,56 € (31,5 %) | −1,78 € |
| Mug portrait | 26,91 € | 8,02 € (29,8 %) | 7,00 € (26,0 %) | −1,01 € |
| Duo de mugs Maman/Papa | 49,41 € | 20,68 € (41,9 %) | 18,90 € (38,3 %) | −1,78 € |
| Coffret toile + mug | 70,11 € | 22,51 € (32,1 %) | 20,03 € (28,6 %) | −2,48 € |

**Ce qu'il faut retenir** (écrit avant la baisse du 22/12 ; pour le mug photo, la toile et les coffrets, lire les tableaux) **:**
- Avec PayPal seul, on perd **1,1 à 2,9 € par commande** au prix normal.
- Avec PayPal seul, **5 produits sur 7 passent sous la règle des 40 %** au prix normal : l'affiche, les deux mugs et les deux coffrets. Ils restent au-dessus de 10 €. Seuls la toile et le duo de mugs restent à 40 % ou plus.
- Avec BIENVENUE10 **et** PayPal, **aucun produit** ne reste à 40 %, et les deux mugs passent sous 10 € (9,25 € et 9,24 €). Même avec Shopify Payments, seul le duo de mugs reste au-dessus de 40 % avec le code.
- Décision à prendre par le fondateur si PayPal est le seul moyen de paiement au départ : accepter ces marges quelques semaines, ou ne pas appliquer BIENVENUE10 à certains produits (déjà proposé dans `questions-fondateur.md`, question 6). Tous ces chiffres sont à recalculer avec les vrais frais affichés dans les comptes et la vraie facture Printful.

## 8. La règle : aucune ouverture sans paiement réel réussi

- [ ] Un moyen de paiement est activé (Shopify Payments **ou** PayPal), **pas en mode test**.
- [ ] La commande test gratuite (`commande-test.md`) est réussie, puis « Bogus Gateway » est désactivé.
- [ ] La commande apparaît dans Shopify avec le statut **« Payée »**.
- [ ] Le paiement apparaît côté Shopify Payments (Finances > Virements) ou côté PayPal (Activité), même si le virement vers ta banque est encore en attente.

Si une seule case n'est pas cochée : **le mot de passe de la boutique reste en place.**
