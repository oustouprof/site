# Vérification finale (relecture adversariale)

*21/12/2026, après les contrôles n° 1 (`controle-chiffres.md`) et n° 2 (`controle-conformite.md`). Objectif : trouver ce qui serait faux ou embarrassant au réveil. Rien n'a été publié ; `JOURNAL.md` et les PNG n'ont pas été modifiés.*

## 1. Ce qui est OK

| Contrôle | Résultat |
|---|---|
| 30 scripts | `contenu/scripts/script-01.md` à `script-30.md` existent tous. Aucun ne vend un produit écarté : la seule occurrence est « sa gamelle habituelle » (la gamelle de l'animal, scripts 21 et 29), pas le produit. |
| Produits écartés ailleurs | Plaid, coussin, bandana, gamelle, tote bag, polaire n'apparaissent que dans le kit optionnel (`boutique/optionnel/`, `designs/plaid-photo-personnalise/`), les relevés fournisseurs et concurrents, le tableau des marges et des mentions « écartés ». |
| Prix | 39,90 / 32,90 / 70,90 € identiques dans le CSV (9 variantes), les fiches, `gen_produits.py`, la maquette HTML, les e-mails, les pubs, la saisonnalité, le script 13, `GUIDE-IMPORT.md`. 72,80 € et 1,90 € justes. 33,90 € et 71,90 € présentés seulement comme prix de repli conditionnels. |
| Termes interdits | « prix barré », « -50 % », « plus que », « derniers », « stock limité », « offre limitée », « anti-stress », « apaisant », « vétérinaire », « hypoallergénique », « non toxique » : n'apparaissent que dans des listes d'interdits ou au sens neutre (« le dernier plan », « dernier rappel », « plus que tout »). Aucun employé comme argument. « Vétérinaire » dans le script 24 = un mot que le chien n'aime pas entendre, pas une caution. |
| CSV | `Status = draft`, `Published = FALSE`, `Variant Compare At Price` vide partout. |
| Liens relatifs | 0 lien Markdown ou HTML cassé (vérifié par script). Les noms de fichiers cités entre guillemets inversés existent (les exceptions sont des modèles de nom, `modele-N-nom.svg`, ou des fichiers du thème Shopify, `AGENTS.md`, `main-product.liquid`). |
| Handles | `/products/affiche-portrait-animal`, `/products/mug-maman-de`, `/products/coffret-affiche-mug` = handles du CSV. `/collections/pour-mon-chien`, `/collections/pour-mon-chat`, `/collections/idees-cadeaux`, `/collections/all` = `collections.md`. Les autres `/products/...` sont des URL de concurrents ou du kit plaid optionnel. |
| « Disponible » | Jamais dit d'un nom, d'un domaine ou d'un pseudo : `noms.md`, `bios-et-lien.md`, `traductions.md` et `plan-30-jours.md` disent tous « non vérifié ». |
| Pages légales | Les 7 fichiers `legal/00` à `06` portent « **Brouillon, à faire relire par un professionnel avant publication.** » en tête. |
| « Fabriqué en Europe » | Toujours « à confirmer » dans les fichiers (scripts 08, 16, 18, e-mail panier 1, pubs, maquette, kit de marque, livraison). Voir le point 3 pour Canva. |

## 2. Ce que j'ai corrigé

| Fichier | Avant → après | Pourquoi |
|---|---|---|
| `contenu/scripts/script-27.md` (légende) | « Les deux sont personnalisés avec la photo et le prénom de son animal. » → « L'affiche porte la photo et le prénom de son animal, le mug son prénom. » | Faux : le mug porte seulement du texte. |
| `boutique/page-accueil.md` et `boutique/maquette/index.html` (Comment ça marche, étapes 2 et 3, FAQ délais) | La photo et le délai « après réception de la photo » valaient pour tout → « Pour l'affiche et le coffret… (le mug n'en demande pas) », « (ou après la commande pour le mug) », « (ou dès la commande pour le mug, qui n'en demande pas) » | Un client qui commande un mug aurait attendu qu'on lui demande une photo. |
| `boutique/fiche-produit-elements.md` (bloc délai, 2 endroits, commun aux 3 fiches) | « entre la réception de votre photo et la livraison » → « …de votre photo (ou la commande, pour un modèle sans photo)… » | Même raison, aligné sur les fiches. |
| `emails/bienvenue-2.md`, `bienvenue-3.md`, `panier-abandonne-1.md`, `panier-abandonne-2.md` (délai) | ajout « ou après la commande pour le mug » | Même raison. |
| `pubs/plan-pub.md` (règles d'honnêteté) | « le visuel est préparé à la main. Le dire » → « mis en page par nos soins » | Aligné sur la correction « fait main » du contrôle n° 2 (consigne qui aurait fait dire « à la main » en pub). |
| `marque/brand-profile.md` (vocabulaire maison) | « On dit : fabriqué à la demande en Europe » → « fabriqué à la demande (+ « en Europe » seulement après vérification…) » | La formule maison contredisait la réserve « à confirmer ». |
| `marque/noms.md` (classes INPI) | Classes 18, 20, 21, 24 (ancienne gamme), 16 « à étudier » → **16** (affiches) et **21** (mugs) en priorité, 18, 20, 24 si les produits écartés reviennent ; exemple « sur mon plaid » → « au mur » | Le produit d'appel (affiche) relève de la classe 16, qui n'était pas prioritaire. Le rapport du matin cite déjà la 16. |
| `legal/00-verifications.md` (exception de rétractation, GPSR) | liste de l'ancienne gamme → « une affiche, un mug ou un coffret (gamme de lancement ; idem pour plaid… s'ils reviennent) » ; « bandana et gamelle » marqués « produits écartés au lancement » | Cohérence avec les CGV corrigées. |
| `marque/canva.md` (checklist) | ajout : retirer « en Europe » des modèles 2 et 3 ; remettre les 3 étapes dans l'ordre réel (le mug n'a pas de photo) | Voir point 3. |
| `rapport/RAPPORT_MATIN.md` | « Partout, la mention est marquée « à confirmer », y compris dans les modèles Canva » → précision que **deux modèles Canva l'écrivent sans réserve** ; « 8 e-mails » → « 7 e-mails » ; « ils passent à 33,90 € et 71,90 € » → « il faudrait passer le mug à 33,90 € et le coffret à 71,90 € » | Deux affirmations fausses (Canva, nombre d'e-mails : il y a 7 fichiers) et une phrase ambiguë. |

## 3. Ce qui reste (à faire ou à trancher par toi)

1. **Canva, modèles 2 et 3** : corrigé après coup vers 05h15 (étapes remises dans l’ordre, mention « en Europe » retirée) ; voir `marque/canva.md`.
2. **Captures de la maquette** : régénérées vers 05h15 avec `captures.js`, sans débordement.
3. **Contrôle n° 1, points 3 et 4 de « Reste à vérifier »** (mug modèles 2 et 3 avec photo, délai du mug modèle 1) : **dépassés**. Le contrôle n° 2 a aligné les textes sur les designs (le mug n'a aucune photo) et le délai du mug part maintenant de la commande partout.
4. **« Nos prix sont les mêmes toute l'année »** (idée dans `produits/concurrents.md`) et « Le coffret est à 70,90 €, toute l'année » (fiche du coffret) : vrai aujourd'hui, mais incompatible avec l'option « petite remise datée » de `saisonnalite.md`, et avec le passage possible à 71,90 € si les frais de paiement sont à 2,9 %. Choisir l'un ou l'autre avant publication.
5. **« 70,90 € au lieu de 72,80 € »** (fiche coffret, bloc « Pour offrir », méta-description) : c'est la somme réelle et permanente des deux prix, pas un prix barré. À retirer ou recalculer dès qu'un prix change.
6. **Script 09** (variante d'accroche) : « Vous me demandez le papier » est un vouvoiement pluriel (plusieurs personnes), à garder seulement si plusieurs personnes l'ont vraiment demandé (note déjà présente).
7. **Scripts 13 et 28** : « Papa », « Tata » ne sont à montrer que si la fiche permet de changer « Maman » (la fiche actuelle ne le propose pas : « Maman de » est fixe). Notes déjà présentes.
8. `selection.md` cite encore « variante possible : mug avec la photo de l'animal » : c'est une piste, pas une promesse, mais il n'existe aucun design de mug avec photo.
9. Collection saisonnière « Valentin à quatre pattes » : toujours sans handle dans `collections.md` (déjà noté au contrôle n° 1).
10. Liens externes (Printful, Gelato, concurrents) : non vérifiés en ligne (sites bloqués cette nuit).
