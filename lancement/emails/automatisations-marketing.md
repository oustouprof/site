# E-mails automatiques Petite Truffe : textes à coller dans Shopify Messaging

> **Version 1 du 21/12/2026 (soir), préparée par Claude Code. BROUILLONS : rien n'est envoyé ni activé, rien n'a été modifié dans Shopify.** C'est le fondateur qui colle les textes, envoie les tests et appuie lui-même sur « Activer ».
> Ce fichier regroupe les 5 automatisations marketing, avec les textes à jour (12 produits, aperçu avant impression, photo ajoutable sur la fiche, « livrées en janvier », signature « L'atelier Petite Truffe »).
> **Il remplace, pour le collage, `bienvenue-1.md`, `panier-abandonne-1.md` et `panier-abandonne-2.md`.** Ces anciens fichiers parlent encore de 7 produits, signent avec un prénom et disent « début janvier ».
> Les e-mails liés à une commande restent dans `notifications/` (confirmation, expédition) et les e-mails envoyés à la main dans `notifications/relance-photo.md`, `bat-apercu.md` et `notifications/livraison-avis.md`. **Ce fichier ne les remplace pas.**
> Les intitulés de menus viennent de l'aide Shopify. Ils changent parfois : **[à vérifier]** signale ceux dont on n'est pas sûr. Si un menu est introuvable, tapez le mot dans la barre de recherche en haut de l'administration.
> Textes juridiques et consentement : **brouillon, à faire relire.**

---

## 0. Vue d'ensemble

| # | Automatisation | Où dans l'admin Shopify | Déclencheur | Délai | Conditions | Sortie |
|---|---|---|---|---|---|---|
| 1 | Bienvenue + BIENVENUE10 | Marketing > Automatisations > modèle « Accueillir les nouveaux abonnés » | Le client s'abonne au marketing par e-mail | Immédiat (après la confirmation, si le double opt-in est actif) | 0 commande | Fin après l'e-mail |
| 2a | Paiement abandonné, 1/2 | Marketing > Automatisations > modèle « Récupérer les paiements abandonnés » | Paiement commencé, non terminé | +1 h | Abonné, paiement toujours pas terminé | Commande passée |
| 2b | Paiement abandonné, 2/2 | Même automatisation, 2e e-mail | | +24 h après l'abandon (attente de 23 h) | Toujours pas de commande | Fin dans tous les cas |
| 3 | Merci après l'achat (+ rappel photo si elle manque) | Marketing > Automatisations > créer une automatisation (Commande créée) | Commande créée | +1 jour | Abonné ; pas une commande souvenir ; 2 versions selon la photo | Fin après l'e-mail |
| 4 | Demande d'avis honnête | Marketing > Automatisations > créer une automatisation (Événement d'expédition) | Statut de livraison « Livré » | +3 jours après la livraison | Abonné ; **tous** les colis livrés ; aucun problème signalé ; pas une commande souvenir | Fin après l'e-mail |
| 5 | 60 jours : idée cadeau pour son anniversaire | Marketing > Automatisations > créer une automatisation (Commande créée) | Commande créée | +60 jours | Abonné ; aucune autre commande depuis ; pas de souvenir ni de problème | Fin après l'e-mail |

**Ce qui part à tous les clients, abonnés ou non** (déjà prêt, ne rien recréer ici) :
- confirmation de commande avec la demande de photo : `notifications/confirmation-commande.md` (version 3) ;
- relances photo à 48 h et 5 jours, **à la main** : `notifications/relance-photo.md` ;
- aperçu avant impression : `bat-apercu.md` ;
- expédition : `notifications/expedition.md` ;
- demande d'avis à la main pour les clients **non abonnés** : `notifications/livraison-avis.md`.

**Pourquoi seulement les abonnés pour les e-mails 1 à 5 :** Shopify Messaging n'envoie ses e-mails d'automatisation qu'aux clients abonnés au marketing par e-mail [à vérifier]. C'est aussi le choix le plus prudent en France : la CNIL classe les relances commerciales par e-mail dans la prospection, qui demande en principe le consentement (section 6).

### Schéma

```
INSCRIPTION ──> [1] Bienvenue (immédiat, si 0 commande) ──> fin

PAIEMENT ABANDONNÉ ──> +1 h ──> commande ? ── oui ──> sortie
                                    │ non
                                    v
                                 [2a] ──> +23 h ──> commande ? ── oui ──> sortie
                                                       │ non
                                                       v
                                                    [2b] ──> fin (pas de 3e e-mail)

COMMANDE CRÉÉE ──┬──> (tous) confirmation + relances photo manuelles [déjà prêt]
                 ├──> +1 j ──> souvenir ? ── oui ──> rien
                 │                 │ non
                 │                 v
                 │       photo manquante ? ── oui ──> [3A] merci + rappel photo
                 │                 │ non
                 │                 v
                 │               [3B] merci
                 └──> +60 j ──> autre commande depuis, souvenir ou problème ? ── oui ──> rien
                                   │ non
                                   v
                                 [5] idée cadeau anniversaire

COLIS LIVRÉ (tous les colis) ──> +3 j ──> problème ou souvenir ? ── oui ──> rien
                                              │ non
                                              v
                                            [4] avis honnête
```

---

## 0.1 Avant de coller quoi que ce soit (une seule fois, 30 minutes)

1. **Domaine d'envoi authentifié** : `operations/authentification-domaine-ionos.md`. Sans cela, les e-mails partent avec une adresse Shopify et finissent plus souvent en courrier indésirable.
2. **Adresse d'expéditeur** : Paramètres > Notifications > **E-mail de l'expéditeur** [intitulé à vérifier] = `contact@atelierpetitetruffe.fr`. Les réponses des clients (photos, avis) arrivent alors dans cette boîte.
3. **Adresse de la boutique** : Paramètres > Général > Adresse de la boutique. Shopify la met en pied de page des e-mails marketing : c'est obligatoire. Mettre l'adresse **publique** choisie pour les mentions légales, jamais une adresse inventée.
4. **Shopify Messaging** (l'application anciennement appelée « Shopify Email ») : gratuite jusqu'à 10 000 e-mails par mois sur le forfait Basic (`sequences-a-configurer.md`, §1). Si Shopify propose de l'installer en ouvrant Marketing > Automatisations, accepter.
5. **Shopify Flow** (gratuit) : nécessaire pour les automatisations 3, 4 et 5, qui partent d'un modèle vide [à vérifier : les automatisations personnalisées de Marketing s'ouvrent dans l'éditeur de Flow].
6. **Consentement** : case non pré-cochée et double opt-in, section 6.
7. Le code **BIENVENUE10** existe déjà dans Remises (−10 %, une fois par client, sans minimum, sans date de fin, non cumulable). **Ne pas en créer d'autre.**

## 0.2 Règles de saisie, valables pour tous les e-mails

- **Prénom du client** : là où le texte dit `[Prénom]`, utilisez le bouton de personnalisation de l'éditeur (« Personnaliser » > « Prénom du client ») et réglez la **valeur par défaut** sur `à vous` [à vérifier]. Résultat : « Bonjour Camille, » ou « Bonjour à vous, » (jamais « Bonjour , »).
- **Bouton** : fond terracotta foncé `#A84E2E`, texte blanc en gras (contraste 5,53:1, `marque/brand-profile.md` §5). Pas de terracotta clair `#C8623E` sous un petit texte.
- **Signature** : toujours « L'atelier Petite Truffe ». Aucun prénom, aucune donnée personnelle du fondateur.
- **Pied de page** : celui de Shopify Messaging (nom de la boutique, adresse, lien de désinscription). **Ne jamais retirer le lien de désinscription.** Ajouter au-dessus, si l'éditeur le permet : « Une question ? Écrivez à contact@atelierpetitetruffe.fr. »
- **Aucun émoji, aucun point d'exclamation en série, aucune majuscule pour crier.**
- **Bloc de fin d'année** : là où il est indiqué, le garder **jusqu'au 15/01/2027 inclus**, puis le supprimer. Cette date suit `pubs/campagne-bienvenue10.md` et le bandeau du site ; elle remplace le « 1er janvier » de `sequences-a-configurer.md` §6. Texte unique : « **Commandes de fin d'année livrées en janvier.** Une commande passée maintenant n'arrivera pas avant Noël : on préfère vous le dire tout de suite. »
- **Délais**, toujours les mêmes mots : 2 à 5 jours ouvrés de fabrication à partir de la validation de l'aperçu (à partir de la commande pour le mug « Maman de », le duo de mugs et le tote brodé), puis 4 à 10 jours ouvrés de livraison, incluse en France métropolitaine. Délais indicatifs, jamais une date promise.
- **Origine** : « imprimé à la demande en Europe par notre partenaire d'impression ». Jamais « fabriqué en Europe ».
- **Interdit dans ces e-mails** : fausse urgence (« plus que », « expire », compte à rebours), faux stock, prix barré, faux avis ou faux chiffre de clients, allégation de santé ou de sécurité pour l'animal, promesse de livraison avant Noël.
- **Brouillon** : enregistrer chaque automatisation **sans l'activer**. Ne cliquer sur « Activer » qu'après les tests de la section 7.

---

## 1. Bienvenue après l'inscription à la newsletter (code BIENVENUE10)

### 1.1 Bloc d'inscription du pied de page

**Où :** Boutique en ligne > Thèmes > **Personnaliser** > sélecteur de page en haut, n'importe quelle page > colonne de gauche, groupe **Pied de page** > bloc **« Inscription par e-mail »** (« Email signup ») [intitulés du thème Horizon à vérifier]. S'il n'existe pas : « Ajouter un bloc » > Inscription par e-mail.

| Champ | Texte à coller |
|---|---|
| Titre | Des nouvelles de Petite Truffe |
| Texte | Nouveautés, idées cadeaux et conseils pour une belle photo de votre compagnon. Pour commencer, recevez par e-mail le code BIENVENUE10 : −10 %, une fois par client, non cumulable. |
| Texte du champ (placeholder) | Votre adresse e-mail |
| Bouton | Je m'inscris |
| Mention sous le champ (paragraphe ou bloc texte juste en dessous) | En vous inscrivant, vous acceptez de recevoir nos e-mails, [au maximum deux par mois : fréquence à confirmer par le fondateur]. Désinscription en un clic dans chaque e-mail. Voir notre [politique de confidentialité](/policies/privacy-policy). |
| Message après inscription (fichier de langue, clé `newsletter.success` ou proche, à vérifier) | Merci, c'est noté. Votre code arrive par e-mail (pensez à regarder dans les courriers indésirables). |
| Variante si le double opt-in est actif | Merci. Pour confirmer votre inscription, cliquez sur le lien que nous venons de vous envoyer par e-mail. Votre code arrivera juste après. |

**Le code n'est pas affiché sur le site** : il arrive par l'e-mail 1. Ainsi, seule une adresse valide (et confirmée, avec le double opt-in) reçoit le code.

**Case à cocher dans le pied de page (facultatif) :** le formulaire du pied de page ne sert qu'à s'inscrire ; taper son adresse puis cliquer sur « Je m'inscris », avec la mention ci-dessus, est un acte positif clair. Si le fondateur veut aussi une case, il faut toucher au code du thème. **Claude ne l'a pas fait.** À faire sur une **copie** du thème (Thèmes > « … » > Dupliquer), dans le fichier du bloc d'inscription, juste avant le bouton [à tester] :

```html
<label style="display:flex;gap:8px;align-items:flex-start;font-size:14px;margin:8px 0;">
  <input type="checkbox" required>
  <span>J'accepte de recevoir les e-mails de Petite Truffe. Désinscription en un clic à tout moment.</span>
</label>
```

La case n'est **pas** cochée au départ, et le navigateur bloque l'envoi tant qu'elle ne l'est pas. Tester sur la copie, puis publier la copie.

### 1.2 Fenêtre d'inscription (facultatif, sans fausse urgence)

**Outil :** application gratuite **Shopify Forms** (Applications > Shopify App Store > « Shopify Forms ») [gratuité et intitulés à vérifier]. L'installer est une décision du fondateur. Puis : Applications > Shopify Forms > **Créer un formulaire** > type **Fenêtre contextuelle** (pop-up).

**Réglages conseillés** [noms des options à vérifier] :
- apparition **après 20 secondes** ou **après 50 % de défilement**, jamais dès l'arrivée ;
- **une seule fois par visiteur** ; ne plus s'afficher après une fermeture ou une inscription ;
- jamais sur le panier ni le paiement ;
- sur téléphone : petite fenêtre ou bandeau en bas, qui ne cache pas la page ;
- **pas de compte à rebours, pas de minuteur, pas de « offre du jour »** ;
- remise : **ne pas créer de nouveau code** ; ne pas afficher le code dans la fenêtre, il arrive par l'e-mail 1 ;
- consentement : si l'outil propose une case « recevoir des e-mails marketing », elle doit être **non cochée** par défaut.

| Élément | Texte à coller |
|---|---|
| Titre | −10 % pour commencer |
| Texte | Inscrivez-vous à notre lettre d'information : nous vous envoyons le code BIENVENUE10 par e-mail. Une fois par client, sans minimum, non cumulable. Ensuite, des nouveautés et des idées cadeaux, [au maximum deux e-mails par mois : à confirmer]. |
| Champ | Votre adresse e-mail |
| Bouton principal | Recevoir mon code |
| Bouton de refus (même taille de texte, bien visible) | Non merci |
| Mention légale | En vous inscrivant, vous acceptez de recevoir nos e-mails. Désinscription en un clic dans chaque e-mail. [Politique de confidentialité](/policies/privacy-policy). |
| Message de réussite | Merci. Votre code arrive par e-mail dans quelques minutes (pensez aux courriers indésirables). |
| Message de réussite, double opt-in actif | Merci. Cliquez sur le lien de confirmation que nous venons de vous envoyer : votre code arrivera juste après. |

Pas de refus culpabilisant (« Non, je n'aime pas les bonnes affaires »). Pas de case cochée d'avance.

### 1.3 L'e-mail de bienvenue

**Où :** Marketing > **Automatisations** > **Créer une automatisation** (ou « Voir les modèles ») > modèle **« Accueillir les nouveaux abonnés »** (en anglais « Welcome new subscribers ») [intitulé à vérifier].

**Réglages :**
1. Déclencheur : **Le client s'abonne au marketing par e-mail** (déjà réglé dans le modèle). Avec le double opt-in, l'abonnement compte au moment où le client clique sur le lien de confirmation.
2. Juste après le déclencheur, ajouter une **condition** : « Nombre de commandes du client = 0 » [libellé à vérifier]. Sinon → fin. Ainsi, un client qui s'abonne au moment de payer ne reçoit pas « −10 % » juste après avoir payé plein tarif.
3. Si le modèle contient une 2e ou une 3e étape (e-mails suivants), **les supprimer** pour l'instant. `bienvenue-2.md` et `bienvenue-3.md` sont à mettre à jour avant de servir (section 8).
4. Cliquer sur l'e-mail > **Modifier l'e-mail**, coller les textes ci-dessous.
5. **Enregistrer, ne pas activer.**

**Objet (au choix, test A/B possible plus tard) :**
- A : Bienvenue chez Petite Truffe, et −10 % pour commencer
- B : Votre code de bienvenue est là

**Pré-en-tête :** Le code BIENVENUE10, et comment on fait le portrait de votre compagnon.

**Corps :**

> Bonjour [Prénom],
>
> Merci de nous avoir rejoints. Chez Petite Truffe, la photo ou le prénom de votre chien ou de votre chat devient un objet du quotidien : une affiche, une toile, un mug, un coussin, un plaid ou un tote brodé.
>
> **Comment ça marche, en trois étapes**
> 1. Vous choisissez votre objet et vous tapez le prénom de votre compagnon.
> 2. Pour un portrait, vous ajoutez sa plus belle photo sur la fiche produit, ou vous nous l'envoyez après la commande, en répondant à l'e-mail de confirmation.
> 3. Vous recevez un **aperçu par e-mail avant l'impression**. On imprime après votre accord.
>
> Chaque objet est imprimé à la demande en Europe par notre partenaire d'impression. La livraison est incluse en France métropolitaine.
>
> **Votre code de bienvenue**
> **BIENVENUE10**
> −10 % sur votre commande
>
> <small>Valable une fois par client, sur toute la boutique, sans minimum d'achat, non cumulable avec un autre code.</small>
>
> [Bloc de fin d'année, jusqu'au 15/01/2027 inclus]
> **Commandes de fin d'année livrées en janvier.** Une commande passée maintenant n'arrivera pas avant Noël : on préfère vous le dire tout de suite.
>
> Une question sur votre photo avant de commander ? Répondez simplement à cet e-mail : une vraie personne la regarde avec vous.
>
> À très vite,
> L'atelier Petite Truffe
> contact@atelierpetitetruffe.fr

**Bouton :** **Découvrir les créations** → `https://atelierpetitetruffe.fr/discount/BIENVENUE10?redirect=/collections/personnalise`
(Ce lien applique le code au panier. Le tester une fois en navigation privée avant d'activer.)

**Lien secondaire (texte, sous le bouton) :** Comment réussir sa photo → `https://atelierpetitetruffe.fr/pages/guide-photo`

**Notes :**
- Ne pas écrire « réservé aux nouveaux clients » : Shopify limite le code à une utilisation par client, mais ne le réserve pas aux nouveaux clients (journal de bord, §7).
- Pas de date de fin, donc aucune urgence à annoncer. Si un jour le fondateur fixe une date de fin, il la règle d'abord dans Remises, puis il l'écrit.

---

## 2. Paiement abandonné (2 e-mails : +1 h et +24 h)

**Où :** Marketing > **Automatisations** > modèle **« Récupérer les paiements abandonnés »** (en anglais « Recover abandoned checkout ») [intitulé à vérifier].
Il existe aussi un modèle « panier abandonné » (le client a ajouté au panier sans commencer le paiement). **N'en activer qu'un** : celui du paiement abandonné, qui ne touche que les personnes ayant saisi leur adresse e-mail.

**Réglages :**
1. Déclencheur : **Le client abandonne son paiement** (déjà réglé).
2. **Attendre 1 heure** (remplacer le délai du modèle s'il est différent).
3. Condition : le paiement n'est **pas terminé** (déjà dans le modèle) → **e-mail 2a**.
4. **Attendre 23 heures**, même condition → **e-mail 2b**.
5. Pas de troisième e-mail. Supprimer toute étape supplémentaire du modèle.
6. Destinataires : **abonnés au marketing seulement** (comportement de Shopify Messaging) [à vérifier dans le résumé de l'automatisation].
7. **Éviter le doublon** avec l'e-mail « système » de paiement abandonné : Paramètres > Paiement > **E-mails de paiement abandonné** et Paramètres > Notifications > **Paiement abandonné** [intitulés à vérifier]. Si l'automatisation est utilisée, désactiver l'envoi automatique de l'e-mail système.
8. Garder le **bloc produits** et le **bouton** fournis par le modèle : ils contiennent le panier du client et le lien pour le reprendre. Changer seulement le texte du bouton.
9. **Enregistrer, ne pas activer.**

### 2a. Une heure après : les réponses aux questions qui font hésiter

**Objet :**
- A : Votre création vous attend
- B : Une question avant de valider ?

**Pré-en-tête :** Votre panier est gardé. Voici les réponses aux questions qu'on nous pose le plus.

**Corps :**

> Bonjour [Prénom],
>
> Vous avez commencé une commande chez Petite Truffe. Votre panier est enregistré : vous pouvez le reprendre quand vous voulez.
>
> [BLOC PRODUITS DU MODÈLE SHOPIFY : à laisser]
>
> Si vous hésitiez, voici ce qu'on nous demande souvent.
>
> **Comment envoyer la photo ?** Vous pouvez l'ajouter directement sur la fiche produit, avec le bouton « Choisir sa photo ». Sinon, après la commande, répondez simplement à l'e-mail de confirmation avec la photo en pièce jointe. Vous voulez être sûr(e) avant ? Envoyez-la en réponse à cet e-mail : on vous dit si elle convient.
>
> **Et si le rendu ne me plaît pas ?** Pour chaque portrait, vous recevez un aperçu par e-mail avant l'impression. Vous nous dites ce qu'il faut changer (cadrage, photo, prénom), et on imprime après votre accord.
>
> **Quand vais-je le recevoir ?** 2 à 5 jours ouvrés de fabrication à partir de la validation de l'aperçu (à partir de la commande pour le mug « Maman de », le duo de mugs et le tote brodé), puis 4 à 10 jours ouvrés de livraison, incluse en France métropolitaine. Ces délais sont indicatifs.
>
> **Et s'il arrive abîmé ?** Répondez à l'e-mail d'expédition avec une photo du problème : on s'en occupe. Les garanties légales s'appliquent toujours.
>
> [Bloc de fin d'année, jusqu'au 15/01/2027 inclus]
> **Commandes de fin d'année livrées en janvier.** Une commande passée maintenant n'arrivera pas avant Noël : on préfère vous le dire tout de suite.
>
> Une autre question ? Répondez à cet e-mail : une vraie personne vous lit.
>
> L'atelier Petite Truffe
> contact@atelierpetitetruffe.fr

**Bouton :** **Reprendre ma commande** → lien du paiement fourni par le modèle (ne pas le remplacer).

### 2b. Vingt-quatre heures après : un coup de main, puis on s'arrête

**Objet :**
- A : On regarde votre photo avec vous ?
- B : Besoin d'un conseil pour choisir ?

**Pré-en-tête :** Photo, choix de l'objet : on vous répond, sans engagement.

**Corps :**

> Bonjour [Prénom],
>
> Choisir la bonne photo ou le bon objet, ce n'est pas toujours évident, surtout pour un cadeau. Si ça peut aider :
>
> - **Envoyez-nous votre photo** en réponse à cet e-mail : on vous dit si elle donnera un beau portrait, et sur quel objet elle rendra le mieux.
> - **Vous hésitez entre une affiche, un mug, un coussin ou un plaid ?** Dites-nous à qui c'est destiné : on vous conseille, franchement.
> - **Pas encore la photo ?** Vous pouvez commander et nous l'envoyer plus tard. On l'attend, et rien n'est imprimé avant que vous ayez validé l'aperçu.
>
> Votre panier est toujours là :
>
> [BLOC PRODUITS DU MODÈLE SHOPIFY : à laisser]
>
> [Bloc de fin d'année, jusqu'au 15/01/2027 inclus]
> **Commandes de fin d'année livrées en janvier.** Une commande passée maintenant n'arrivera pas avant Noël.
>
> C'est notre dernier message à propos de ce panier. Merci d'avoir pensé à Petite Truffe.
>
> L'atelier Petite Truffe
> contact@atelierpetitetruffe.fr

**Bouton :** **Revoir mon panier** → lien du paiement fourni par le modèle.

**À ne pas faire dans les deux e-mails :**
- pas de « dernières pièces », « stock limité », « votre panier expire » : tout est fabriqué à la demande, rien ne s'épuise ;
- pas de code promo automatique (on n'apprend pas aux clients à abandonner leur panier pour obtenir une remise) ;
- pas de délai de réponse promis (« sous 24 h ») tant qu'il n'est pas tenable.

---

## 3. Après l'achat : merci, et rappel de la photo si elle manque

**Ce qui existe déjà et ne change pas :**
- la **confirmation de commande** demande déjà la photo quand elle manque (`notifications/confirmation-commande.md`, version 3) ;
- les **relances photo à 48 h et à 5 jours** sont dans `notifications/relance-photo.md`. Elles s'envoient **à la main**, sur rappel du **flux 1** de Shopify Flow (`sequences-a-configurer.md` §5). **Ne pas créer d'autre relance photo automatique** : l'e-mail 3A ci-dessous renvoie à la confirmation, il ne remplace pas ces relances.

L'e-mail 3 ne contient **aucune promotion** (ni code, ni produit recommandé) : juste après un achat, on remercie et on explique la suite.

**Où :** Marketing > **Automatisations** > **Créer une automatisation** > **Partir de zéro** (ou « Créer une automatisation personnalisée ») [intitulé à vérifier]. Si le modèle « Remercier les clients après l'achat » existe, on peut partir de lui et remplacer ses étapes par celles-ci.

**Réglages (éditeur de Flow) :**
1. Déclencheur : **Commande créée**.
2. **Attendre 1 jour.**
3. Condition « souvenir » : si **au moins un** article de la commande a un produit qui porte l'étiquette `souvenir` (ou dont le handle est `affiche-souvenir-animal`) → **fin, aucun e-mail** (la confirmation suffit ; un deuil n'appelle pas d'e-mail marketing).
4. Condition : la commande n'est **pas annulée** → sinon fin.
5. Condition « photo manquante » [champs à vérifier dans Flow] :
   - **au moins un** article a un produit qui porte l'étiquette `photo-par-email`,
   - **et** cet article n'a **pas** d'attribut personnalisé (propriété de ligne) nommé `Photo`,
   - **et** la commande n'a **pas** l'étiquette `photo-recue`.
   - Si oui → **e-mail 3A**. Si non → **e-mail 3B**.
6. Action dans chaque branche : **Envoyer un e-mail marketing** (Shopify Messaging). Envoi aux abonnés seulement.
7. **Enregistrer, ne pas activer.**

Une commande avec plusieurs portraits dont une seule photo a été ajoutée sur le site peut recevoir 3B au lieu de 3A. Ce n'est pas grave : la confirmation et les relances manuelles s'en chargent.

### 3A. Merci, et il nous manque la photo

**Objet :**
- A : Merci pour votre commande, il ne manque que la photo
- B : Merci, et à vous la photo de votre compagnon

**Pré-en-tête :** Répondez à l'e-mail de confirmation avec sa photo : on s'occupe du reste.

**Corps :**

> Bonjour [Prénom],
>
> Merci pour votre commande. Nous avons hâte de faire le portrait de votre compagnon.
>
> **Il nous manque une chose : sa photo.** Le plus simple : répondez à l'e-mail de confirmation de commande (ou à celui-ci) avec la photo en pièce jointe. Un lien de partage (Google Photos, iCloud, WeTransfer) marche aussi. Si vous l'avez déjà envoyée, merci, et ne tenez pas compte de ce message : nous la regardons.
>
> Le guide photo, en 5 points :
> 1. Lumière du jour, sans flash.
> 2. Les yeux bien nets.
> 3. La tête entière, oreilles comprises.
> 4. La photo originale, sans filtre ni capture d'écran, d'au moins 1 500 px.
> 5. Un fond simple, si possible.
>
> **Et ensuite ?** On prépare le fichier, puis on vous envoie un **aperçu par e-mail**. On imprime après votre accord. Fabrication : 2 à 5 jours ouvrés à partir de cette validation, puis 4 à 10 jours ouvrés de livraison.
>
> [Bloc de fin d'année, jusqu'au 15/01/2027 inclus]
> Pour une commande de fin d'année, la livraison aura lieu en janvier.
>
> À très vite,
> L'atelier Petite Truffe
> contact@atelierpetitetruffe.fr

**Bouton :** **Voir le guide photo** → `https://atelierpetitetruffe.fr/pages/guide-photo`

### 3B. Merci, voici la suite

**Objet :**
- A : Merci pour votre commande
- B : Votre commande est entre de bonnes mains

**Pré-en-tête :** Ce qui se passe maintenant, étape par étape.

**Corps :**

> Bonjour [Prénom],
>
> Merci pour votre commande, et merci de faire confiance à une toute petite marque.
>
> **Ce qui se passe maintenant**
> - **Pour un portrait** : nous préparons le fichier à partir de votre photo, puis nous vous envoyons un **aperçu par e-mail**. On imprime après votre accord. Si la photo ne convient pas pour l'impression, nous vous le disons avant.
> - **Pour un mug « Maman de », le duo de mugs ou le tote brodé** : la fabrication part avec le prénom saisi. Une faute de frappe ? Répondez vite à cet e-mail, avant la fabrication.
> - **Dès l'expédition**, vous recevez un e-mail avec le numéro de suivi. Si votre commande contient plusieurs objets, ils peuvent arriver dans des colis séparés.
>
> Délais indicatifs : 2 à 5 jours ouvrés de fabrication, puis 4 à 10 jours ouvrés de livraison.
>
> [Bloc de fin d'année, jusqu'au 15/01/2027 inclus]
> Pour une commande de fin d'année, la livraison aura lieu en janvier.
>
> Une question ? Répondez à cet e-mail : une vraie personne vous lit.
>
> L'atelier Petite Truffe
> contact@atelierpetitetruffe.fr

**Bouton :** **Suivre ma commande** → lien « statut de la commande » si l'éditeur le propose [à vérifier] ; sinon, pas de bouton.

---

## 4. Demande d'avis honnête, après la livraison

**Règles (reprises de `notifications/livraison-avis.md`, qui donne les sources juridiques) :**
- **Jamais avant la réception.** L'e-mail part seulement quand le transporteur a indiqué **« Livré » pour tous les colis** de la commande. On n'utilise jamais « expédié + X jours » comme substitut.
- **Aucune contrepartie** : ni code, ni réduction, ni cadeau contre un avis. Jamais de récompense réservée aux avis positifs, jamais de « laissez 5 étoiles ».
- On demande un avis **honnête**, même mitigé, et **tout le monde** reçoit le même bouton (pas de tri des clients contents).
- Pas d'envoi si un problème est signalé et pas réglé, ni pour une commande souvenir (variante sobre à la main, si le fondateur le juge approprié).
- Aucun avis n'est publié sans l'accord du client ; publication mot pour mot ; page « Comment nous gérons les avis » à rédiger **avant** de publier le premier avis.

**Où :** Marketing > **Automatisations** > **Créer une automatisation** > **Partir de zéro** [intitulé à vérifier].

**Réglages (éditeur de Flow) [champs à vérifier] :**
1. Déclencheur : **Événement d'expédition créé** (« Fulfillment event created »).
2. Condition : le statut de l'événement est **Livré** (`DELIVERED`).
3. Condition : **tous** les traitements de la commande (`order.fulfillments`) ont le statut **Livré**, et la commande est entièrement traitée. (Un coffret peut voyager en deux colis : on attend le dernier.)
4. Condition : le client est **abonné** au marketing par e-mail.
5. Condition : la commande n'a **aucune** de ces étiquettes : `avis-programme`, `probleme`, `souvenir`, et aucun article n'a un produit étiqueté `souvenir`. La commande n'est pas remboursée.
6. Action : **Ajouter l'étiquette** `avis-programme` à la commande (évite un 2e envoi si un autre événement de livraison arrive).
7. **Attendre 3 jours.**
8. Condition : la commande n'a toujours **pas** l'étiquette `probleme` (un client a pu écrire entre-temps).
9. Action : **Envoyer un e-mail marketing** (texte ci-dessous).
10. **Enregistrer, ne pas activer.**

**À ajuster dans le flux 3 existant** (rappel interne de `sequences-a-configurer.md` §5) : après son attente de 3 jours, ajouter la condition « la commande n'a pas l'étiquette `avis-programme` ». Le rappel ne concerne alors que les clients non abonnés, à qui l'avis est demandé à la main avec `notifications/livraison-avis.md`.

**Si le statut « Livré » ne remonte pas** (transporteur non suivi par Shopify, numéro de suivi collé à la main sans transporteur), cette automatisation ne part pas. Dans ce cas : suivi à la main dans `operations/suivi-commandes.csv` et e-mail de `notifications/livraison-avis.md`. C'est voulu : mieux vaut pas d'e-mail qu'un e-mail avant la réception.

**Objet :**
- A : Alors, votre commande vous plaît ?
- B : Votre avis honnête, même s'il est mitigé

**Pré-en-tête :** Deux minutes pour nous dire ce que vous en pensez vraiment.

**Corps :**

> Bonjour [Prénom],
>
> Votre commande Petite Truffe est arrivée il y a quelques jours. On espère qu'elle vous plaît, et que votre compagnon a donné son approbation (ou au moins l'a reniflée).
>
> **Un souci ?** Impression, couleur, prénom, objet abîmé : répondez simplement à cet e-mail avec une photo, on s'en occupe. C'est le plus important.
>
> **Votre avis nous aiderait beaucoup.** Ravi, mitigé ou déçu : dites-nous ce que vous en pensez vraiment. Les avis aident les prochains clients à choisir, et nous à nous améliorer.
>
> Pour le donner, répondez simplement à cet e-mail. Si vous êtes d'accord pour que nous le publiions sur le site, ajoutez « J'accepte que mon avis soit publié ». Nous le publierons alors mot pour mot, avec votre prénom et l'initiale de votre nom. Sans cette phrase, il reste entre nous.
>
> Merci d'avoir fait confiance à une toute petite marque,
> L'atelier Petite Truffe
> contact@atelierpetitetruffe.fr
>
> <small>Aucune contrepartie n'est offerte pour un avis, positif ou négatif.</small>

**Bouton :** **Donner mon avis** → `mailto:contact@atelierpetitetruffe.fr?subject=Mon%20avis%20sur%20ma%20commande`

**Plus tard, avec une application d'avis** (choix et installation : décision du fondateur) : remplacer le lien du bouton par la page d'avis de l'application, ou désactiver cette automatisation et coller ce texte dans l'e-mail de l'application. Désactiver toute option « ne demander qu'aux clients satisfaits » et toute récompense liée à la note.

**Garder la preuve** : la réponse du client et son accord, avec la date (dossier de la commande).

---

## 5. Relance 60 jours : une idée cadeau pour l'anniversaire de son compagnon

**Où :** Marketing > **Automatisations** > modèle **« Reconquérir les clients »** (« Win back customers ») s'il existe, en changeant le délai, sinon **Partir de zéro** [intitulé à vérifier].

**Réglages (éditeur de Flow) [champs à vérifier] :**
1. Déclencheur : **Commande créée**.
2. Condition : aucun article de la commande n'a un produit étiqueté `souvenir`, et la commande n'a ni l'étiquette `souvenir` ni `probleme`. Sinon → fin.
3. **Attendre 60 jours.**
4. Conditions :
   - le client est **abonné** au marketing par e-mail ;
   - le client n'a **pas passé d'autre commande** depuis : la dernière commande du client (`customer.lastOrder`) est **cette** commande ;
   - la commande n'est ni annulée ni remboursée, et n'a pas l'étiquette `probleme` ;
   - le client n'a pas l'étiquette client `souvenir` (voir ci-dessous).
5. Action : **Envoyer un e-mail marketing** (texte ci-dessous).
6. **Enregistrer, ne pas activer.**

Chaque nouvelle commande relance le compteur de 60 jours ; grâce à la condition « dernière commande », un client ne reçoit qu'un seul de ces e-mails à la fois.

**Petit flux complémentaire, conseillé** (Flow > Créer un flux de travail) : déclencheur **Commande créée** > condition « un article a un produit étiqueté `souvenir` » > action **Ajouter des étiquettes au client** : `souvenir`. Ainsi, une personne qui a commandé un portrait souvenir ne reçoit jamais un e-mail « anniversaire de votre compagnon », même pour une autre commande plus tard.

**Objet :**
- A : Son anniversaire, c'est quand ?
- B : Une idée pour fêter son jour à lui

**Pré-en-tête :** Anniversaire, date d'adoption : quelques idées, sans pression.

**Corps :**

> Bonjour [Prénom],
>
> Il y a quelques semaines, vous avez commandé chez Petite Truffe. Merci encore.
>
> Petite question : vous connaissez la date d'anniversaire de votre compagnon ? Ou le jour de son arrivée à la maison ? Beaucoup de familles fêtent l'un ou l'autre, avec une friandise de plus et une photo de trop.
>
> Si vous cherchez une idée pour marquer le coup, ou pour faire plaisir à un proche qui adore son animal :
> - le **mug « Maman de »** à son prénom (32,90 €), pour le café du matin ;
> - la **grande affiche 30 × 40** (49,90 €), pour avoir sa bouille au mur ;
> - la **housse de coussin** (49,90 €) ou le **plaid** (82,90 €), pour le coin canapé ;
> - le **tote brodé « Maman de »** (49,90 €), pour l'emmener partout.
>
> Livraison incluse en France métropolitaine. Pour une date précise, prévoyez environ trois semaines : le temps de la photo et de l'aperçu, 2 à 5 jours ouvrés de fabrication, puis 4 à 10 jours ouvrés de livraison.
>
> Vous voulez reprendre la photo de votre dernière commande ? Dites-le-nous en commandant : si nous l'avons encore, on vous propose un aperçu avec elle ; sinon, on vous la redemande.
>
> Et si ce n'est pas le moment, aucun souci : on se retrouve une prochaine fois.
>
> L'atelier Petite Truffe
> contact@atelierpetitetruffe.fr

**Bouton :** **Voir les idées cadeaux** → `https://atelierpetitetruffe.fr/collections/idees-cadeaux`

**Notes :**
- Prix repris du journal de bord (§3) : **les revérifier dans la boutique avant d'activer**, et à chaque changement de prix.
- Aucun code ici : BIENVENUE10 ne sert qu'une fois par client et la plupart l'auront déjà utilisé. Pas de nouveau code sans décision du fondateur.
- Aucune date inventée (« son anniversaire approche ») : on ne connaît pas la date. Ne jamais demander la date de naissance de l'animal dans un formulaire sans mettre à jour la politique de confidentialité.
- Les premiers envois auront lieu fin février 2027 (commandes de fin décembre + 60 jours) : pas de bloc de fin d'année ici. En décembre 2027, ajouter si besoin une phrase honnête sur les délais avant Noël.
- La durée de conservation des photos n'est pas encore fixée (`legal/05-confidentialite.md`) : d'où « si nous l'avons encore ».

---

## 6. Consentement RGPD [brouillon, à faire relire]

1. **Case non pré-cochée au paiement** : Paramètres > **Paiement** > section **Marketing par e-mail** (« Afficher une case à cocher pour l'abonnement aux e-mails au moment du paiement ») : afficher la case, **ne pas** activer « pré-cocher la case » [intitulés à vérifier]. Même règle pour la fenêtre d'inscription (1.2) et, si elle est ajoutée, la case du pied de page (1.1).
2. **Information au moment de l'inscription** : à côté de chaque formulaire, la phrase « En vous inscrivant, vous acceptez de recevoir nos e-mails. Désinscription en un clic dans chaque e-mail. » + lien vers la politique de confidentialité, qui doit mentionner la newsletter (finalité, base légale : consentement, durée de conservation).
3. **Double opt-in (confirmation de l'inscription)** : recommandé, il prouve le consentement et filtre les fausses adresses. Paramètres > Notifications > Notifications client > **Confirmation de l'abonnement au marketing par e-mail** [intitulé à vérifier ; sinon chercher « double » ou « confirmation d'abonnement » dans la barre de recherche]. Une fois actif, l'e-mail 1 ne part qu'après le clic de confirmation.
4. **Désinscription en un clic** : Shopify Messaging ajoute un lien de désinscription en pied de chaque e-mail marketing, sans connexion au compte [à vérifier aussi : en-tête de désinscription en un clic pour Gmail et Yahoo]. **Ne jamais le retirer ni le cacher.** Une désinscription arrête toutes les automatisations 1 à 5.
5. **Preuve du consentement** : Shopify garde pour chaque client l'état d'abonnement, la date et la source (fiche client > Abonnement marketing) [à vérifier]. Ne rien effacer à la main.
6. **Pas d'import de contacts** sans consentement prouvé : pas de liste achetée, pas de proches ajoutés à la main, pas d'adresses récupérées sur les réseaux. Les messages au « premier cercle » (`pubs/campagne-bienvenue10.md` §3.6) restent des messages personnels, jamais une inscription.
7. **Clients non abonnés** : ils ne reçoivent que les e-mails liés à leur commande (confirmation, photo, aperçu, expédition), sans aucune promotion. L'exception du Code des postes et des communications électroniques (art. L34-5) pour des « produits analogues » vendus au même client existe, mais elle demande une information et un droit d'opposition dès la collecte : ne pas s'en servir sans relecture juridique.
8. **Code contre inscription** : offrir BIENVENUE10 en échange de l'inscription est courant ; le code doit rester utilisable dans les conditions annoncées, et l'inscription reste libre (bouton « Non merci » visible). À faire relire.
9. **Durée** : ne pas garder indéfiniment des abonnés qui n'ouvrent plus rien. Repère CNIL pour la prospection : 3 ans à partir du dernier contact venant de la personne. À fixer dans la politique de confidentialité.
10. Source à lire : CNIL, « La prospection commerciale par courrier électronique », https://www.cnil.fr/fr/la-prospection-commerciale-par-courrier-electronique

**À faire relire** : textes des sections 1.1, 1.2 et 6, politique de confidentialité (partie newsletter), usage de l'exception « produits analogues ».

---

## 7. Tests avant d'activer (par le fondateur)

Pour chaque automatisation, dans l'éditeur d'e-mail : **Envoyer un test** à `contact@atelierpetitetruffe.fr`, puis sur téléphone :
- [ ] l'objet et le pré-en-tête s'affichent en entier ;
- [ ] « Bonjour [Prénom], » donne bien le prénom, ou « Bonjour à vous, » ;
- [ ] le bouton est lisible (terracotta foncé, texte blanc) et chaque lien marche : `/discount/BIENVENUE10` applique le code, `/pages/guide-photo` et `/collections/idees-cadeaux` s'ouvrent ;
- [ ] le pied de page montre l'adresse de la boutique et le lien de désinscription ;
- [ ] le bloc de fin d'année est présent avant le 15/01/2027, absent après ;
- [ ] aucun crochet `[...]` ne reste dans le texte envoyé.

Puis, avec la commande test (`operations/commande-test.md`) et une adresse abonnée :
- [ ] inscription dans le pied de page → e-mail de confirmation (double opt-in) → e-mail 1 ;
- [ ] paiement commencé puis abandonné → e-mail 2a une heure après ;
- [ ] commande d'une affiche **sans** photo → e-mail 3A le lendemain ; **avec** photo ajoutée sur la fiche → 3B ;
- [ ] les automatisations 4 et 5 ne peuvent pas être testées vite (livraison réelle, 60 jours) : vérifier leurs conditions dans **Flow > Activité récente** au premier vrai passage.

Ensuite seulement : **Activer**, une automatisation à la fois. Une fois par semaine : Marketing > Automatisations (ouvertures, clics, désinscriptions) et Flow > Activité récente (un flux qui ne se déclenche pas ne prévient pas). Aucun objectif chiffré n'est fixé : il n'y a pas encore de données pour cette boutique.

---

## 8. Ce qui reste à décider ou à mettre à jour

| Point | Qui |
|---|---|
| Fréquence de la newsletter (proposition : deux e-mails par mois au maximum), à écrire dans 1.1 et 1.2 | Fondateur |
| Installer ou non Shopify Forms pour la fenêtre d'inscription | Fondateur |
| Activer le double opt-in | Fondateur (conseillé) |
| `bienvenue-2.md` et `bienvenue-3.md` : avant de les ajouter à la séquence de bienvenue, les aligner (12 produits et prix du journal §3, signature « L'atelier Petite Truffe », « livrées en janvier », carte cadeau au futur seulement) | Claude, sur demande |
| `bienvenue-1.md`, `panier-abandonne-1.md`, `panier-abandonne-2.md` : à marquer « remplacé par `automatisations-marketing.md` » | Claude, sur demande |
| Application d'avis (section 4) et page « Comment nous gérons les avis » | Fondateur, puis Claude |
| Durée de conservation des photos et des abonnés dans la politique de confidentialité | Fondateur, relecture juridique |
| Retirer les blocs de fin d'année le 16/01/2027 (e-mails 1, 2a, 2b, 3A, 3B) | Fondateur |
