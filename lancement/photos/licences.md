# Registre des images et des licences

> Tenu à jour à chaque nouvelle image publiée (fiche, réseaux, pub, e-mail). Créé le 21/12/2026.
> **Brouillon, à faire relire** pour la partie juridique (conditions Printful, modèle d'autorisation). Rien ici n'est un avis juridique.

## 1. Registre

| Images | Source | Licence / droit d'usage | Conditions et limites |
|---|---|---|---|
| **Photos des produits vierges Printful** (mug blanc 11 oz, mug noir, mug blanc intérieur rose, toile 8 × 10 po, affiche 21 × 30 cm) utilisées dans `designs/maquettes-printful/` (v1 et v2) et `designs/souvenir/*-maquette-printful.jpg` | Catalogue public Printful : champ « image » des variantes, `https://api.printful.com/products/{19,300,403,3,268}` (fichiers `files.cdn.printful.com/products/...`), téléchargées le 21/12/2026 par `designs/outils/maquettes_printful.py` | Conditions d'utilisation Printful (« Terms of Service », version du 15/09/2026), section 4 « Use of Services », point 6 « **Digital Items** » : les éléments numériques (« mockups, templates, images and other design assets ») restent la propriété de Printful et **ne peuvent être utilisés que pour la publicité, la promotion, l'offre et la vente des produits Printful**, pas pour d'autres usages ni avec des produits d'autres fabricants. Page : https://www.printful.com/policies/terms-of-service (PDF : https://www.printful.com/policies/download/terms-of-service). La page du générateur de maquettes indique aussi que les maquettes sont « completely free to download and use in your online store or marketing materials » : https://www.printful.com/mockup-generator | 1) Usage **uniquement pour vendre des produits fabriqués par Printful**. Si une commande passe un jour chez Gelato (fournisseur de repli), il faut **retirer ces images** des produits concernés. 2) Pas de revente ni de cession des images. 3) **Nom « Printful »** : nos mentions disent « photo du produit Printful ». Le même texte (section 4, point 3 « Follow Brand Guidelines ») permet de dire que Printful fournit les produits, mais demande d'attribuer la marque si on l'utilise et interdit tout usage trompeur : **à faire relire** (ajouter par exemple « Printful est une marque de Printful, Inc. » dans les mentions légales, ou remplacer « Printful » par « photo du fabricant » sur les images). 4) Les conditions peuvent changer : relire la section avant chaque nouvelle campagne |
| **Maquettes** (produit Printful + notre design) : 21 images v1, 27 images v2, 2 maquettes souvenir | Créées par Petite Truffe avec `maquettes_printful.py`, `visuels_fiches_v2.py`, `souvenir.py` | Notre design : création maison. Photo du produit : voir ligne précédente | Mention « Maquette » sur chaque image tant que ce n'est pas une vraie photo |
| **Designs** (affiche, mug, toile, plaid, souvenir), icônes de l'infographie, cartes A5 | Dessinés en code par Petite Truffe (`designs/outils/*.py`) : typographie, formes simples (pattes, os, cœurs, étoiles, arcs) | Création maison, aucune marque, aucun personnage, aucune image IA | Les auteurs du code (Claude Code pour le compte du fondateur) n'ont pas de droit à revendiquer ; à confirmer à la relecture des CGV / mentions légales (« sauf mention contraire, visuels propriété de … ») |
| **Animaux illustrés** : chien « Biscuit », chat « Caramel » | Dessinés en code dans `designs/outils/illustrations_animaux.py` (21/12/2026), formes vectorielles écrites à la main | Création maison. **Pas une photo, pas une image IA**, pas inspirés d'un personnage existant | Toujours présentés comme « Exemple illustré » ou « animal illustré » : le client reçoit un portrait fait avec **sa** photo, pas un dessin |
| **Logo, icône, favicons** | `marque/` (`gen_logo.py`) | Création maison | — |
| **Police Fraunces** (titres, logo) | Google Fonts : https://fonts.google.com/specimen/Fraunces ; fichiers dans `boutique/maquette/fonts/` et `~/.fonts` | **SIL Open Font License 1.1** (texte : `boutique/maquette/fonts/OFL-Fraunces.txt`) | Usage commercial libre, y compris dans les produits imprimés vendus et le logo. Interdit : vendre le fichier de police seul. D'après `marque/brand-profile.md` |
| **Police Inter** (textes, infographies) | https://fonts.google.com/specimen/Inter ; paquet Debian `fonts-inter` | **SIL Open Font License 1.1** (`boutique/maquette/fonts/LICENCE-Inter.txt`) | Idem |
| **Police Caveat** (touches manuscrites, phrase souvenir) | https://fonts.google.com/specimen/Caveat | **SIL Open Font License 1.1** (d'après `marque/brand-profile.md`) | Idem. **Le texte de la licence de Caveat n'est pas dans le dépôt** : à ajouter (`OFL-Caveat.txt`) |
| **Photos d'animaux réels** | Aucune à ce jour | — | Seulement ton animal, ou celui d'un client / d'un proche **avec l'autorisation écrite ci-dessous**. Aucune photo trouvée sur internet, aucune banque d'images sans licence vérifiée et notée ici |
| **Vraies photos des produits** (guide : `guide-prise-de-vue.md`) | À venir (fondateur) | Photos du fondateur : droits du fondateur | Noter ici chaque photo publiée : date, produit, animal visible, autorisation n° |

### Journal des autorisations reçues

| N° | Date | Animal (prénom) | Personne (prénom + initiale) | Usages autorisés (cases cochées) | Fichier de l'accord | Retrait (date) |
|---|---|---|---|---|---|---|
| — | — | — | — | — | — | — |

Ranger chaque accord signé (ou l'e-mail de réponse) dans `photos/autorisations/` **hors du dépôt public** (dossier privé ou Drive) : il contient le nom et le contact de la personne. Ne garder dans ce tableau que le prénom et l'initiale.

---

## 2. Modèle d'autorisation : utiliser la photo d'un animal

> **À FAIRE RELIRE** (droit à l'image des personnes visibles, RGPD, droit d'auteur du photographe). Brouillon du 21/12/2026.
> Principe : une autorisation **simple, gratuite, précise et révocable**. On demande le minimum de données. Si une personne est reconnaissable sur la photo, il faut aussi son accord à elle (et celui des parents pour un enfant mineur : le plus simple est de recadrer ou de ne pas utiliser la photo).
> Peut être envoyée par e-mail : la réponse « J'accepte » avec les cases recopiées vaut accord écrit. Ne jamais pré-cocher.

---

**Autorisation d'utiliser la photo de mon animal**

Je soussigné(e) : **[prénom et nom]**
Joignable à : **[adresse e-mail]**

déclare être le ou la propriétaire de l'animal **[prénom de l'animal]**, ou avoir le droit d'autoriser l'usage de ses photos, et être l'auteur de la ou des photos suivantes (ou avoir l'accord de leur auteur) :
**[description ou nom des fichiers, nombre de photos]**

J'autorise Petite Truffe ([nom du fondateur] EI, atelierpetitetruffe.fr) à utiliser ces photos, **gratuitement**, pour les usages que je coche ci-dessous :

- [ ] sur les pages du site atelierpetitetruffe.fr (fiches produits, galerie « Vos compagnons ») ;
- [ ] dans des publications sur les réseaux sociaux de Petite Truffe (Instagram, TikTok, Facebook, Pinterest) ;
- [ ] dans des **publicités payantes** sur ces réseaux ;
- [ ] dans les e-mails et la newsletter de Petite Truffe.

Le prénom de mon animal peut être cité : [ ] oui [ ] non.
Mon prénom peut être cité : [ ] oui [ ] non (jamais mon nom de famille, mon adresse ni mon e-mail).

Petite Truffe s'engage à :
- utiliser les photos telles quelles ou recadrées, sans modifier l'animal ni le présenter comme un autre ;
- ne pas les vendre ni les donner à un tiers (sauf l'outil technique qui les héberge) ;
- ne jamais faire croire que je suis un client si ce n'est pas le cas, ni m'attribuer un avis que je n'ai pas écrit.

**Durée et retrait.** Cette autorisation vaut à partir de la signature, **jusqu'à ce que je la retire**. Je peux la retirer à tout moment, sans motif, par simple e-mail à contact@atelierpetitetruffe.fr. Petite Truffe retire alors les photos du site et de ses comptes sous **[7] jours** ; les publications déjà partagées par d'autres personnes peuvent rester visibles. Une publicité déjà lancée est arrêtée dans le même délai.

**Mes données.** Petite Truffe garde seulement mon nom, mon e-mail et cette autorisation, pour prouver l'accord, pendant la durée d'utilisation des photos puis [3] ans après leur retrait. Je peux y accéder, les corriger ou demander leur suppression à la même adresse (voir la politique de confidentialité du site).

Fait le **[date]**, à **[ville]**
Signature (ou réponse « J'accepte » par e-mail) :

---

**À retenir pour le fondateur :**
- un client qui envoie une photo **pour sa commande** n'autorise **pas** pour autant sa publication : il faut cette autorisation en plus (prompt maître 8.4) ;
- publication organique et publicité payante sont deux autorisations distinctes (cases séparées) ;
- récompense possible (ex. bon de réduction) pour l'**envoi** d'une photo, jamais conditionnée à un avis positif ;
- souvenir (animal disparu) : ne jamais demander cette autorisation dans le même message que l'aperçu ; attendre que le client en parle, ou ne pas demander.
