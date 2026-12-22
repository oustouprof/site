# Authentifier le domaine d'envoi des e-mails (Shopify + IONOS)

> **Pour le fondateur, environ 30 minutes, plus l'attente de la propagation.** Version 1 du 21/12/2026.
> Rien n'a été modifié, ni dans Shopify ni chez IONOS : tout se fait à la main, par toi.
> **Pourquoi :** sans authentification, Shopify n'envoie pas les e-mails sous contact@atelierpetitetruffe.fr mais sous une adresse technique Shopify (les réponses des clients arrivent quand même sur contact@, grâce à l'adresse de réponse). Les e-mails ont alors l'air moins sérieux et finissent plus souvent dans les courriers indésirables, y compris l'e-mail de confirmation qui demande la photo.

## Ce qu'on va faire, en clair

| Enregistrement | Où | À quoi il sert |
|---|---|---|
| **CNAME** fournis par Shopify (en général plusieurs, dont ceux de **DKIM**) | Zone DNS IONOS | Prouvent que Shopify a le droit d'envoyer des e-mails pour atelierpetitetruffe.fr (signature DKIM et alignement SPF) |
| **SPF** (un seul enregistrement TXT `v=spf1 …`) | Zone DNS IONOS | Liste les serveurs autorisés à envoyer pour le domaine. **On n'en crée pas un deuxième.** |
| **DMARC** (TXT `_dmarc`) avec `p=none` | Zone DNS IONOS | Dit aux messageries quoi faire d'un e-mail mal authentifié. `p=none` : on observe seulement, on ne bloque rien |

## Avant de commencer (5 minutes)

1. **Savoir qui gère la boîte contact@atelierpetitetruffe.fr** : une boîte e-mail IONOS, une redirection IONOS vers une autre adresse, ou un autre service (Gmail, Outlook…) ? Cela change l'enregistrement SPF (étape 3). Dans IONOS : **Menu > E-mail** ; si la boîte y apparaît, c'est une messagerie IONOS.
2. **Faire une capture d'écran de la zone DNS actuelle** chez IONOS (étape 2.1 ci-dessous, sans rien modifier). En cas de problème, on pourra tout remettre comme avant.
3. **Ne toucher à aucun enregistrement existant** du site : la ligne **A** (`@` vers 23.227.38.65) et le **CNAME `www`** (vers `shops.myshopify.com`) font marcher la boutique. **N'ajouter aucune ligne AAAA** (journal, 21/12 : elle désactiverait les lignes Shopify). Ne pas modifier les lignes **MX** (elles font arriver le courrier).

---

## Étape 1. Dans Shopify : choisir l'adresse et obtenir les enregistrements

1. Administration Shopify > **Paramètres** (en bas à gauche) > **Notifications**.
2. Section **E-mail de l'expéditeur** (en anglais « Sender email ») [intitulé à vérifier] : vérifier que l'adresse est **contact@atelierpetitetruffe.fr**. Sinon, cliquer sur **Modifier**, la saisir, enregistrer.
3. Shopify affiche un message proposant d'**authentifier votre domaine** (« authenticate your domain »). Cliquer dessus.
4. Le domaine étant chez IONOS (et non acheté chez Shopify), Shopify affiche une **liste d'enregistrements CNAME** à ajouter chez ton fournisseur de domaine : pour chacun, un **nom** (hôte) et une **valeur** (cible). Selon les sources, il y en a en général **quatre** (dont trois pour DKIM) ; c'est la liste affichée chez toi qui compte.
5. **Laisser cette page ouverte** dans un onglet : on va recopier chaque ligne, sans rien inventer. Ne pas copier les valeurs d'un autre site ou d'un tutoriel : elles sont propres à chaque boutique.

## Étape 2. Chez IONOS : ajouter les CNAME

### 2.1 Ouvrir la zone DNS

1. Se connecter sur ionos.fr > **Menu** > **Domaines & SSL**.
2. Sur la ligne **atelierpetitetruffe.fr**, cliquer sur la **roue dentée** (colonne « Actions ») > **DNS**.
3. La liste des enregistrements s'affiche. Capture d'écran (voir « Avant de commencer »).

### 2.2 Ajouter chaque CNAME (à répéter pour chaque ligne de Shopify)

1. **Ajouter un enregistrement** > type **CNAME**.
2. **Nom d'hôte** : recopier **seulement la partie avant** `.atelierpetitetruffe.fr`. IONOS ajoute lui-même le nom du domaine à la fin.
   - Exemple fictif : si Shopify affiche `abc123._domainkey.atelierpetitetruffe.fr`, taper `abc123._domainkey`.
   - **Erreur la plus fréquente** : coller le nom complet. IONOS fabrique alors `abc123._domainkey.atelierpetitetruffe.fr.atelierpetitetruffe.fr`, et Shopify ne trouve rien. Après l'enregistrement, relire le nom affiché par IONOS.
3. **Pointe vers** (ou « Valeur », « Cible ») : coller la valeur de Shopify **en entier**, sans espace avant ou après.
4. **TTL** : laisser la valeur par défaut (une heure, par exemple).
5. **Enregistrer**. Si IONOS signale un conflit avec un enregistrement existant pour le **même nom d'hôte**, s'arrêter et ne rien supprimer : faire une capture et demander de l'aide.

### 2.3 Vérifier dans Shopify

1. Revenir sur l'onglet Shopify (Paramètres > Notifications > E-mail de l'expéditeur) et cliquer sur **Vérifier** (ou « Vérifier les enregistrements ») [intitulé à vérifier].
2. La propagation prend souvent quelques minutes, parfois **jusqu'à 48 heures**. Si Shopify dit que les enregistrements ne sont pas encore trouvés, réessayer plus tard. Si l'erreur persiste, comparer **caractère par caractère** le nom et la valeur de chaque ligne dans IONOS avec ceux de Shopify.
3. Quand c'est bon, Shopify indique que le domaine est **authentifié** [libellé à vérifier].
4. Shopify ajoute parfois d'autres CNAME nécessaires à Shopify Messaging (e-mails marketing) : **ne pas les supprimer** plus tard.

## Étape 3. SPF : un seul enregistrement, et ne pas l'abîmer

D'après l'aide Shopify et plusieurs guides de délivrabilité, **les CNAME de Shopify suffisent pour les e-mails envoyés par Shopify** : il n'est **pas** nécessaire d'ajouter Shopify dans l'enregistrement SPF du domaine. N'ajouter `include:shops.shopify.com` **que si** Shopify l'affiche lui-même dans la liste de l'étape 1.

Le SPF du domaine sert surtout à **ta messagerie** (les e-mails que tu envoies toi-même depuis contact@, par exemple les aperçus) :

1. Dans la zone DNS IONOS, chercher les lignes de type **TXT** dont la valeur commence par `v=spf1`.
2. Selon ce que tu trouves :
   - **Une seule ligne `v=spf1`** : ne rien faire. Si ta boîte est chez IONOS, elle contient en général un mécanisme `include:` vers les serveurs IONOS (IONOS le gère souvent automatiquement).
   - **Aucune ligne `v=spf1`** et ta boîte est chez IONOS : se connecter à IONOS > E-mail, ou demander au support IONOS la valeur SPF exacte de ta messagerie, puis ajouter **un** enregistrement TXT (nom d'hôte `@`). Ne pas recopier une valeur d'un tutoriel : elle dépend de la région IONOS.
   - **Deux lignes `v=spf1` ou plus** : c'est une erreur (un domaine ne doit avoir qu'un seul SPF, sinon il est considéré comme invalide). Les **fusionner** en une seule ligne qui reprend tous les `include:`, puis supprimer l'autre. Faire une capture avant.
   - Boîte chez un **autre service** (Gmail, Outlook…) : utiliser la valeur SPF indiquée par ce service, dans **une** seule ligne.
3. Une ligne SPF se termine par `~all` (ou `-all`) : ne pas mettre `+all`.

## Étape 4. DMARC en mode « observation » (p=none)

1. Dans la zone DNS IONOS, vérifier qu'il n'existe **pas déjà** une ligne TXT avec le nom d'hôte `_dmarc`. S'il y en a une, **la modifier** au lieu d'en créer une deuxième (deux DMARC = DMARC invalide, et Shopify réécrit alors l'adresse d'expéditeur).
2. **Ajouter un enregistrement** > type **TXT**.
3. **Nom d'hôte** : `_dmarc` (IONOS ajoute `.atelierpetitetruffe.fr`).
4. **Valeur** :
   ```
   v=DMARC1; p=none; rua=mailto:contact@atelierpetitetruffe.fr
   ```
   - `p=none` : aucun e-mail n'est bloqué, on observe seulement. C'est le réglage de départ conseillé.
   - `rua=` : l'adresse qui recevra, une fois par jour environ, des rapports automatiques (fichiers joints peu lisibles). Si tu préfères ne pas les recevoir sur la boîte des clients, créer chez IONOS un alias `dmarc@atelierpetitetruffe.fr` et le mettre à la place, ou retirer `; rua=…` (DMARC fonctionne aussi sans).
5. **Enregistrer**.
6. Plus tard (après quelques semaines sans problème dans les rapports), on pourra passer à `p=quarantine`. **Pas maintenant**, et pas sans avoir vérifié que tous tes envois (Shopify et ta propre messagerie) passent.

## Étape 5. Tester (10 minutes)

1. Shopify > Paramètres > Notifications > **Confirmation de commande** > **Envoyer un e-mail test** [intitulé à vérifier] à une adresse **Gmail** personnelle.
2. Dans Gmail, ouvrir l'e-mail > menu **⋮** > **Afficher l'original**. En haut, Gmail indique **SPF**, **DKIM** et **DMARC** : les trois doivent être « PASS ».
3. Vérifier l'expéditeur : il doit afficher **contact@atelierpetitetruffe.fr**, sans mention « via shopify… ».
4. Répondre à l'e-mail test avec une photo en pièce jointe : elle doit arriver sur la boîte contact@ (point de la checklist d'ouverture).
5. Envoyer aussi un e-mail **depuis** ta boîte contact@ vers la même adresse Gmail, et faire la même vérification : c'est ce qui comptera pour les aperçus et les relances envoyés à la main.

## Si quelque chose ne marche pas

| Symptôme | Cause probable | Que faire |
|---|---|---|
| Shopify ne trouve pas les enregistrements après 48 h | Nom d'hôte doublé (`….atelierpetitetruffe.fr.atelierpetitetruffe.fr`) ou valeur incomplète | Corriger le nom (étape 2.2), recomparer la valeur |
| Gmail : DKIM « FAIL » ou absent | Un CNAME manque ou a une faute | Revoir chaque CNAME de la liste Shopify |
| Gmail : DMARC « FAIL » alors que DKIM passe | Deux enregistrements `_dmarc`, ou une faute dans la valeur | N'en garder qu'un, recopier la valeur de l'étape 4 |
| Les e-mails envoyés depuis contact@ arrivent en indésirables | SPF absent, doublé ou incomplet pour ta messagerie | Étape 3 ; demander la bonne valeur au support IONOS |
| Le site ne s'affiche plus | Un enregistrement A, `www` ou AAAA a été modifié | Remettre la zone comme sur la capture d'écran ; ne jamais ajouter de AAAA |

## Sources (à relire si l'interface a changé)

Ces pages n'ont pas pu être ouvertes directement depuis l'environnement de Claude (accès réseau bloqué vers help.shopify.com et ionos.fr le 21/12/2026) : les étapes ci-dessus viennent de leurs extraits dans les résultats de recherche et de guides spécialisés. **Les intitulés exacts sont donc à vérifier à l'écran.**

- Shopify, « Configurer votre e-mail » (adresse d'expéditeur, authentification par CNAME) : https://help.shopify.com/fr/manual/intro-to-shopify/initial-setup/setup-your-email
- Shopify, « Afficher l'adresse e-mail d'expéditeur de votre boutique » (réécriture de l'adresse quand le domaine n'est pas authentifié, sans DMARC ou avec plusieurs DMARC) : https://help.shopify.com/fr/manual/intro-to-shopify/initial-setup/email-rewrites
- Shopify, configuration de Shopify Messaging (CNAME supplémentaires à ne pas supprimer) : https://help.shopify.com/en/manual/promoting-marketing/create-marketing/shopify-messaging/email/setup
- IONOS, « Paramètres DNS » (ajout d'enregistrements CNAME et TXT) : https://www.ionos.fr/assistance/domaines/parametres-dns
- IONOS, « Configuring a DMARC Record for a Domain » (version anglaise ; chercher l'équivalent français dans l'assistance IONOS) : https://www.ionos.co.uk/help/domains/configuring-mail-servers-and-other-related-records/configuring-a-dmarc-record-for-a-domain/
- Guides tiers consultés pour les recoupements (SPF non nécessaire pour Shopify, un seul DMARC) : https://www.suped.com/learn/dmarc/how-to-set-up-dmarc-dkim-spf-for-shopify et https://community.shopify.com/t/why-your-shopify-emails-land-in-spam-and-the-3-dns-records-that-fix-it/675091
