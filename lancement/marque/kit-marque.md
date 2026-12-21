# Kit de marque — Petite Truffe (une page)

## Logo
| Fichier | Usage |
|---|---|
| `logo.svg` | Logo horizontal vectoriel, texte converti en tracés (autonome, sans police à installer) : site, impression, Canva |
| `logo.png` | 2000 px de large, fond transparent, truffe rose poudré et texte bleu nuit, pour fonds clairs (blanc, rose pâle) |
| `logo-fond-blanc.png` | 2000 px, sur fond blanc, prêt à l'emploi (e-mails, documents). Remplace `logo-creme.png` |
| `logo-blanc.png` / `logo-blanc.svg` | Version entièrement blanche, fond transparent, pour fond bleu nuit ou photo sombre |
| `icone.svg` / `icone-1080.png` | Truffe rose poudré sur carré bleu nuit : photo de profil TikTok, Instagram, Pinterest (le recadrage rond ne coupe pas le pictogramme) |
| `favicon-32.png` / `favicon-180.png` | Favicon du site (32 px) et icône d'écran d'accueil iPhone (180 px), même rendu que l'icône |
| `logo-creme-ancien.png` | Ancien logo sur fond crème (palette abandonnée), gardé pour l'historique : ne plus l'utiliser |
| `gen_logo.py` | Script qui régénère tous les fichiers (Python, fontTools, HarfBuzz, CairoSVG) |
| `palettes/truffes-variantes.png` | Planche des 3 variantes de truffe testées le 22/12/2026 (256 px et 32 px) ; script `palettes/planche_truffes.py` |

**Construction :** mot-symbole « Petite Truffe » en Fraunces SemiBold, couleur bleu nuit ; à gauche, une truffe (nez de chien ou de chat vu de face) en formes simples : contour large et arrondi, deux narines en virgule, sillon central qui entaille le bas (deux lobes). Couleur rose poudré. Les narines et le sillon sont des découpes : le fond apparaît à travers, sur n'importe quelle couleur. Variante retenue le 22/12/2026 parmi trois (voir la planche) : c'est celle qui reste lisible comme un nez à 32 px.

**Icône :** truffe rose poudré sur bleu nuit, plutôt que bleu nuit sur rose pâle : le contraste (6,85:1) est plus fort, et le carré foncé se détache mieux dans un fil d'abonnements à fond blanc.

**Règles :**
- Zone de protection autour du logo : au moins la hauteur du « e » minuscule de tous les côtés.
- Taille minimale : 120 px de large à l'écran pour le logo horizontal ; en dessous, utiliser l'icône seule.
- Ne pas déformer, incliner, ajouter d'ombre ou de contour, ni changer les couleurs en dehors des versions fournies.
- Ne pas poser le logo couleur sur un fond rose poudré (la truffe disparaît) : utiliser alors le logo bleu nuit sur blanc ou `logo-blanc` sur bleu nuit.

## Couleurs (palette A, depuis le 22/12/2026)
| | Hex | RVB | Usage |
|---|---|---|---|
| Blanc | `#FFFFFF` | 255, 255, 255 | Fond principal |
| Bleu nuit | `#1B2A4A` | 27, 42, 74 | Texte, titres, mot-symbole, boutons, bandeaux |
| Rose poudré | `#E8A0B4` | 232, 160, 180 | Accent : truffe du logo, icône, pastilles, décor. Jamais de texte rose sur blanc |
| Rose très pâle | `#FCEFF3` | 252, 239, 243 | Fonds de cartes, encarts |
| Gris texte | `#5B6475` | 91, 100, 117 | Texte secondaire, mentions, notes |
| Rose soutenu (designs imprimés) | `#B84A70` | 184, 74, 112 | Petites phrases et « Maman de » des designs imprimés, **sur blanc seulement** (4,94:1) ; pas sur rose pâle (4,42:1) ni sur bleu nuit (2,88:1) |

**Règles de contraste :** texte en bleu nuit sur blanc ou rose pâle (14,22:1 et 12,72:1), ou blanc sur bleu nuit (14,22:1). Sur une pastille rose poudré, texte bleu nuit (6,85:1). **Jamais de texte rose poudré sur blanc** (2,08:1) ; le seul rose autorisé pour du texte est le rose soutenu `#B84A70`, sur blanc (4,94:1). Gris sur blanc 5,96:1 (texte secondaire). Détail complet dans `brand-profile.md`, §5.

Proportions conseillées sur un visuel : 60 % blanc, 25 % bleu nuit (texte, bandeaux), 10 % rose pâle (cartes), 5 % rose poudré (accents).

**Historique :** l'ancienne palette (fond crème `#F7F1E8`, terracotta `#C8623E` / `#A84E2E`, vert sauge `#7C9A82`, encre `#2B2622`) a été **abandonnée le 22/12/2026, trop proche de l'identité de Claude**. Les designs imprimés (affiches, mugs, toile, housse, plaid, tote, souvenir) ont été recolorés le même jour en palette A, avec leurs fichiers d'impression : fonds blanc ou bleu nuit, prénoms bleu nuit (ou blanc sur bleu nuit), petites phrases en **rose soutenu `#B84A70`** (4,94:1 sur blanc, seulement sur blanc), formes en rose poudré ; tote brodé en fils Printful 1966 Navy et 1910 Flamingo. Détail : `palettes/REBRAND-22-12.md`.

## Polices
- **Fraunces** (SemiBold 600) : titres, accroches de visuels, logo.
- **Inter** (Regular 400, SemiBold 600) : texte courant, boutons, prix, sous-titres vidéo.
- **Caveat** (600) : petites touches manuscrites (prénom de l'animal, flèche « c'est lui ! »), jamais pour un paragraphe.
- Toutes sous licence OFL (usage commercial libre). Dans Shopify : présence de Fraunces dans la bibliothèque **à vérifier** ; sinon Lora ou Playfair Display (présence à vérifier), ou import `@font-face`.
- Les fichiers Fraunces et Caveat installés ne contiennent pas le « œ » : écrire « coeur » ou composer le mot en Inter.

## Exemples d'usage
- **Bannière du site :** fond blanc, titre Fraunces bleu nuit « Son prénom, sa photo, son style » (texte retenu dans `boutique/page-accueil.md`), photo réelle de l'affiche portrait une fois l'échantillon reçu (le plaid est écarté par le tableau des marges), bouton bleu nuit « Créer son affiche » (libellé de `page-accueil.md`) en Inter SemiBold blanc.
- **Visuel TikTok/Instagram (9:16) :** fond blanc ou photo ; accroche Fraunces bleu nuit en haut (zone sûre), prénom de l'animal en Caveat bleu nuit, petit logo blanc ou bleu nuit en bas à droite ; touches de rose poudré en décor seulement.
- **Fiche produit :** nom du produit en Fraunces, description et prix en Inter bleu nuit, pastille bleu nuit « Imprimé à la demande en Europe » avec texte blanc (impression en Espagne ou en Lettonie ; mug vierge fabriqué en Chine, papier fabriqué au Japon ; à vérifier dans Printful). Ne jamais écrire « fabriqué en Europe ».
- **E-mail :** en-tête `logo-fond-blanc.png` (largeur 200 px), texte Inter bleu nuit sur blanc, bouton bleu nuit à texte blanc.
- **Étiquette ou carte du coffret :** fond blanc ou rose pâle, icône rose poudré, message en Caveat bleu nuit, « Petite Truffe » en Fraunces bleu nuit.

## Voix en trois mots
Complice · Tendre sans être mièvre · Clair et honnête. Tutoiement sur les réseaux, vouvoiement sur le site et dans les e-mails. Jamais d'allégation santé, de fausse urgence ni de faux avis (liste complète : `brand-profile.md`, §8).
