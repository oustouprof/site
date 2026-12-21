# Contrôle qualité n°2 : conformité et langue

*21/12/2026, vers 05h00 (heure de Paris). Relecture de tous les fichiers texte de `lancement/` (Markdown, CSV, Liquid, HTML de la maquette). Les PNG n'ont pas été modifiés.*

Méthode : recherche systématique des termes à risque (allégations santé et sécurité, urgence, stock, prix barré, avis, « disponible », « fabriqué en Europe », « fait main », marques protégées, données personnelles), contrôle croisé des textes de rétractation et des délais entre CGV, page retours, FAQ, fiches et e-mails, correcteur orthographique Hunspell français (installé cette nuit, gratuit) sur tous les mots, contrôle des guillemets et du tutoiement ou vouvoiement par canal, comparaison visuelle des descriptions de modèles avec les aperçus de design.

## 1. Problèmes trouvés et corrigés

### 1.1 Honnêteté : descriptions de modèles qui ne correspondaient pas aux designs (le plus important)

Les fiches décrivaient des modèles qui n'existent pas. Le client aurait reçu autre chose que ce qui était annoncé. Corrigé dans `boutique/gen_produits.py`, puis `produits-import.csv` et `fiches-produits.md` ont été régénérés par le script (CSV vérifié : 9 lignes, 28 colonnes). `maquette/produit.html` a aussi été corrigé.

| Fichier | Avant → après |
|---|---|
| Affiche, modèle 1 | « photo de votre animal et prénom en grandes lettres, fond crème » → « **Modèle 1 : Arche** : photo dans une arche, prénom en grandes lettres et petite phrase manuscrite, fond crème » |
| Affiche, modèle 2 | « photo dans une arche, fond terracotta, prénom en dessous » → « **Modèle 2 : Médaillon** : photo dans un médaillon rond, prénom sur un ruban terracotta, fond vert sauge » |
| Affiche, modèle 3 | « photo et prénom écrit à la main, fond vert sauge » → « **Modèle 3 : Géométrique** : photo dans un cadre carré, prénom en capitales, formes vert sauge et terracotta, fond crème » |
| Mug, modèles 1 à 3 | « 1 : texte seul… 2 : texte et photo de votre animal. 3 : texte écrit à la main et photo » → « 1 : Classique », « 2 : Badge et pattes », « 3 : Étoiles », avec la phrase « Le mug porte uniquement du texte : aucune photo à envoyer. Le motif est imprimé deux fois, de chaque côté du mug. » (les 3 designs de mug n'ont **aucune zone photo**, comme le prévoient `designs/README.md` et `emails/README.md`) |
| Mug, étape de personnalisation | « Modèles 2 et 3 : après la commande, envoyez-nous votre photo… » → « Aucune photo à envoyer pour le mug : le prénom saisi sur cette page suffit. » |
| Mug, méta-description | « …avec ou sans photo » → « …3 modèles au choix » |
| Mug, tableau de fiche | « photo envoyée par e-mail après la commande » → « aucune photo (le mug porte uniquement du texte) » |
| Coffret, modèles | « 1 : fond crème… 2 : arche terracotta… 3 : prénom écrit à la main » → « 1 : affiche Arche + mug Classique », « 2 : affiche Médaillon + mug Badge et pattes », « 3 : affiche Géométrique + mug Étoiles » ; « même modèle » → « deux modèles assortis » ; la photo « sert pour l'affiche ; le mug porte uniquement le prénom » |
| `fiche-produit-elements.md` (clé `photo_note`) | « Le modèle 1 du mug n'en a pas besoin. » → « Le mug n'en a pas besoin : il porte uniquement du texte. » (et version anglaise de secours alignée) |

### 1.2 « Écrit à la main », « préparé à la main » (risque de faire croire à du fait main)

Le prénom est composé avec la police Caveat, il n'est pas écrit à la main. Le profil de marque interdit déjà « fait main ».

| Fichier | Avant → après |
|---|---|
| Fiches, CSV, maquette (affiche, mug, coffret) | « écrit à la main » → descriptions ci-dessus (« petite phrase manuscrite » = style de police) |
| `contenu/scripts/script-07.md` | « B : écrit à la main » / « La B, comme écrite à la main » / « B écrit à la main » → « B : style manuscrit » / « La B, style manuscrit » / « B style manuscrit » |
| `pubs/plan-pub.md` (textes et scripts publicitaires) | « on prépare le visuel à la main » → « on met en page le visuel nous-mêmes » ; « On prépare le portrait à la main » → « On met en page le portrait nous-mêmes » ; « Préparée à la main, imprimée à la demande » → « Mise en page par nos soins, imprimée à la demande » ; « On prépare son portrait à la main » (2 fois) → « On met en page son portrait nous-mêmes » |
| `boutique/fiche-produit-elements.md`, `maquette/produit.html` (argument de confiance) | « Fichier préparé à la main avec votre photo » → « Fichier mis en page par nos soins, avec votre photo » |

### 1.3 Rétractation (L221-28, 3°) : cohérence CGV, retours, FAQ, fiches

| Fichier | Avant → après |
|---|---|
| `legal/02-cgv.md` (art. 1) | « (plaids, coussins, bandanas, gamelles, mugs, tote bags, coffrets) » → « (au lancement : affiches portrait, mugs et coffrets affiche + mug) » |
| `legal/02-cgv.md` (art. 8.1) | exemples « plaid ou coussin… bandana ou gamelle… mug ou tote bag » → « affiche portrait avec la photo et le prénom de votre animal, mug « Maman de [prénom] » avec le prénom de votre animal, coffret affiche + mug » |
| `legal/03-retours-retractation.md` (section 2) | même mise à jour de la gamme ; « **le droit de rétractation ne s'applique pas** » → « **le droit de rétractation ne peut donc pas être exercé** » (formulation du texte de loi, alignée sur les CGV) |
| Fiches, CSV, `gen_produits.py`, maquette, `page-accueil.md` (FAQ), `optionnel/plaid-import.csv` | « Ce produit est fabriqué avec le prénom et la photo que vous nous donnez » (faux pour le mug) → « Ce produit est fabriqué spécialement pour vous, avec le prénom et, selon le modèle, la photo que vous nous donnez » |
| `page-accueil.md` et `maquette/index.html` (FAQ) | « nous le remplaçons ou vous remboursons » → « nous le remplaçons ou, à défaut, nous vous remboursons » (aligné sur la page retours : remplacement ou réparation, à défaut remboursement) |

Résultat : partout la même idée, « pas de rétractation pour un simple changement d'avis, garanties légales intactes », avec renvoi à l'article L221-28, 3°. Les CGV gardent le titre prudent « exception possible » et la note « en cas de doute, accorder le droit de rétractation ».

### 1.4 Délais et livraison

| Fichier | Avant → après |
|---|---|
| `legal/04-livraison.md` (tableau) | 6 lignes de l'ancienne gamme (plaid, coussin, bandana, gamelle, mug/tote, coffret 2 produits) → 3 lignes : affiche portrait 21 x 30 cm, mug « Maman de [prénom] », coffret affiche + mug (délais toujours « [DÉLAI À CONFIRMER] ») |
| `legal/04-livraison.md` (titre 1) | « Fabriqué à la demande, en Europe » → « …en Europe [À CONFIRMER produit par produit] » |
| `legal/04-livraison.md` (point de départ du délai) | « Il court à partir de la confirmation de votre paiement. » (contradictoire avec les fiches, qui comptent à partir de la photo) → ajout : « pour un produit avec photo, la fabrication démarre à la réception de votre photo, que nous vous demandons par e-mail juste après la commande [À CONFIRMER : point de départ exact du délai, à faire relire] » |
| Fiches, CSV, maquette (bloc Délais) | « à partir de la réception de votre photo » → « …(ou de la commande pour un modèle sans photo) » |
| `boutique/fiche-produit-elements.md` | note « elle liste encore l'ancienne gamme » → « mise à jour avec la gamme retenue… ; les délais y restent « à confirmer » » |

### 1.5 Marque et allégations

| Fichier | Avant → après |
|---|---|
| `marque/brand-profile.md` (phrase d'identité) | gamme d'origine (plaid, coussin, bandana, gamelle, mug, tote bag) « fabriqués à la demande en Europe » → gamme retenue, autres produits « écartés pour l'instant », « [À CONFIRMER produit par produit] » |
| `marque/brand-profile.md` (différence n°3) | « moins de transport qu'un envoi depuis l'Asie, et pas de surproduction » (allégation environnementale non prouvée) → « on ne fabrique que ce qui est commandé, donc pas de stock invendu. Ne pas en faire un argument environnemental… ces allégations sont encadrées par la loi et demandent des preuves. » |
| `marque/brand-profile.md` | « Ta boule de poils, en plaid. » → « …en affiche. » ; « photo → plaid » → « photo → affiche » ; « On a fait un plaid avec sa tête » → « une affiche » ; #plaidpersonnalisé → #affichepersonnalisée |
| `marque/kit-marque.md` | pastille « Fabriqué à la demande en Europe » → ajout « [à n'utiliser qu'après vérification… ; en attendant : « Fabriqué à la demande, rien que pour vous »] » |
| `contenu/plan-30-jours.md` | « en réserve… 10 (coussin), 16 et 26 (plaid), 19 (coussin) » (faux : ces scripts ont été adaptés à l'affiche) → « 10, 16, 19 et 26 (adaptés à l'affiche, mais tournables seulement avec l'affiche réelle reçue…) » |
| `emails/bienvenue-3.md` | « [AVIS CLIENT RÉEL À AJOUTER QUAND IL EXISTE] » → ajout « mot pour mot et avec l'accord écrit du client ; sinon, supprimer cette ligne avant activation » |

### 1.6 Langue

| Fichier | Avant → après |
|---|---|
| `emails/bienvenue-1.md` (pied de page, vu par le client) | « inscrit(e) à notre newsletter » → « …à notre lettre d'information » |
| `legal/05-confidentialite.md` | « Newsletter et offres par e-mail » → « Lettre d'information et offres par e-mail » ; « inscrit à la newsletter » → « inscrit à notre lettre d'information » ; « Chaque e-mail de newsletter » → « Chaque lettre d'information » |
| `legal/06-contact.md` (case de consentement) | « recevoir la newsletter de Petite Truffe » → « recevoir la lettre d'information de Petite Truffe » |
| Scripts 18, 22, 24, 25, 27 | guillemets droits imbriqués dans des « » (\"mon bébé\", \"promenade\", \"bain\", \"Maman de Mochi\", \"coffret\"…) → guillemets français de second niveau “ ” (8 occurrences) |

Orthographe : Hunspell français n'a trouvé **aucune faute** dans les textes clients (les mots signalés sont des noms propres, des noms de fichiers, des termes de plateforme ou des jeux de mots voulus comme « adoptiversaire »). Les accords et la ponctuation ont été relus sur les fichiers modifiés. Typographie : les fichiers Markdown utilisent une espace simple avant « : ; ! ? » et la maquette HTML une espace insécable ; les deux conventions sont respectées de façon cohérente dans chaque fichier. Tutoiement : aucun « vous » dans les scripts, accroches et bios ; vouvoiement partout sur le site, dans les pages légales et dans les e-mails (le « tu » de `GUIDE-IMPORT.md` et `APPLIQUER-AVEC-CLAUDE.md` s'adresse au fondateur, c'est normal).

## 2. Problèmes non corrigés (décision ou vérification du fondateur)

1. **Mug avec photo ou sans photo** : j'ai aligné les textes sur les designs existants (mug = texte seul). Si vous voulez un mug avec photo, il faut d'abord créer le design, puis remettre la phrase photo et le tag `photo-par-email` sur le mug.
2. **Longueur du prénom** : 14 caractères sur la fiche, le snippet et la FAQ ; `designs/README.md` recommande 17. Pas un problème de conformité (14 est plus prudent, notamment pour le mug modèle 2), mais à aligner.
3. **Mentions « [À CONFIRMER avant publication] » dans les descriptions** (délais, entretien, conformité contact alimentaire du mug, GPSR) : volontaires. Les produits sont en brouillon ; **ne rien publier tant qu'un crochet reste visible**.
4. **Coffret** : `designs/README.md` prévoit 2 options (9 variantes) alors que le CSV a une seule option « Modèle » (3 variantes assorties). Les textes décrivent maintenant les 3 paires du CSV. À trancher.
5. **« Fabriqué en Europe »** : toujours signalé « à confirmer » (champ « Fulfilled in » de Printful). Les scripts, pubs, Canva et e-mails portent cette réserve. Ne pas retirer la réserve avant vérification.
6. **« Paiement sécurisé »** (argument de confiance) et **« Nous publions tous les avis »** (`emails/apres-achat.md`) : vrais seulement si Shopify Payments est actif et si la politique de modération des avis est rédigée et appliquée.
7. **« Pour un proche qui a perdu son compagnon »** (`emails/bienvenue-3.md`) : sujet délicat, déjà marqué « ton à valider ».
8. **Termes anglais restants côté client** : « 11 oz » (unité du fournisseur, avec la conversion « environ 33 cl ») ; « design » est admis en français. Rien d'autre côté client.
9. **Formulaire type de rétractation et encadré des garanties** : à recopier mot pour mot depuis Légifrance (déjà signalé dans les pages légales).
10. `boutique/optionnel/plaid-import.csv` : la phrase de rétractation a été alignée ; le reste du kit plaid n'a pas été relu en détail (produit écarté).

## 3. Confirmation règle par règle (10 règles absolues)

| # | Règle | Statut | Justification |
|---|---|---|---|
| 1 | Aucun paiement, achat, compte créé, publication, envoi ou contact | **Respectée** | Aucun fichier ne décrit une action faite cette nuit : CSV en `draft` / `Published = FALSE`, pubs « rien n'a été lancé », créateurs « aucun contacté », e-mails non activés, comptes « à créer à la main par toi ». Ce contrôle n'a rien publié ni envoyé. |
| 2 | Aucun faux avis ni faux témoignage | **Respectée** | Aucun avis, note ou étoile. Les seuls emplacements sont des crochets « avis réel… quand il existe » (renforcé, voir 1.5). Les scripts interdisent les témoignages inventés (scripts 18, 22). |
| 3 | Aucun faux stock, compteur, fausse urgence | **Respectée** | Aucun « plus que », « dernières pièces », « stock limité », compte à rebours. Les dates limites saisonnières sont conditionnées à un calcul réel (`saisonnalite.md`) ; aucune promesse de livraison avant Noël. |
| 4 | Aucun faux prix barré | **Respectée** | Colonne `Variant Compare At Price` vide dans les deux CSV. La remise du coffret (1,90 €) est réelle, permanente et présentée sans prix barré. BIENVENUE10 : sans date de fin, non créé. |
| 5 | Aucune allégation santé ou sécurité animale non vérifiée | **Respectée** | Aucun « apaisant », « anti-stress », « hypoallergénique », « non toxique », « vétérinaire » côté client : ces mots n'apparaissent que dans des listes d'interdits. Le contact alimentaire du mug est marqué « [À VÉRIFIER auprès de Printful] ». Allégation environnementale retirée du profil de marque (1.5). |
| 6 | Aucune marque, personnage, logo ou oeuvre protégée | **Respectée** | Designs 100 % originaux (typographie et formes dessinées en code, polices OFL). Aucune marque ou personnage trouvé. Les noms cités sont des plateformes ou des fournisseurs (Shopify, Printful, TikTok, Commercial Music Library). |
| 7 | Aucune promesse de vente ou de revenu | **Respectée** | Aucune promesse de ventes ou de revenus ; les budgets publicitaires sont présentés comme des tests avec règles d'arrêt. |
| 8 | Aucun chiffre inventé | **À surveiller** | Les chiffres sont sourcés ou marqués « à vérifier » (contrôle n°1). Restent à confirmer : coûts Printful réels, délais (2-5 + 4-10 jours ouvrés), budgets minimum publicitaires. |
| 9 | Mention « Brouillon, à faire relire » sur tout le juridique | **Respectée** | Présente en tête des 7 fichiers `legal/` ; aussi dans la FAQ rétractation de la page d'accueil, `programme-createurs.md`, `plan-pub.md`, `emails/README.md`. |
| 10 | Pas de données personnelles inventées, pas de visage du fondateur, pas de nom « disponible » | **Respectée** | Uniquement des emplacements [NOM], [SIRET], [ADRESSE], [EMAIL], [TÉLÉPHONE] ; aucun numéro, adresse ou SIRET réel. Les scripts cadrent mains, écran et animal. `marque/noms.md` dit explicitement qu'un profil vide « ne garantit pas que le pseudo est libre » ; aucune affirmation de disponibilité trouvée. |

Exception de rétractation (L221-28, 3°) : **cohérente** entre CGV, page retours, FAQ, fiches, CSV et maquette après les corrections du point 1.3. Honnêteté des scripts : aucun script ne montre un produit fini avant l'échantillon (scripts 01 à 03 et 06-07 utilisent des aperçus annoncés comme tels ; ceux qui exigent l'échantillon sont marqués [ÉCH] et placés à partir de J17). Tous les aperçus de design portent « Visuel de design, ce n'est pas une photo du produit ».
