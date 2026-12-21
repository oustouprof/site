# Kit de marque — Petite Truffe (une page)

## Logo
| Fichier | Usage |
|---|---|
| `logo.svg` | Logo horizontal vectoriel, texte converti en tracés (autonome, sans police à installer) : site, impression, Canva |
| `logo.png` | 2000 px de large, fond transparent, pour fonds clairs (crème, blanc) |
| `logo-creme.png` | 2000 px, sur fond crème, prêt à l'emploi (e-mails, documents) |
| `logo-blanc.png` / `logo-blanc.svg` | Version entièrement blanche, fond transparent, pour fonds foncés (encre, photos sombres) |
| `icone.svg` / `icone-1080.png` | Truffe crème sur carré terracotta : photo de profil TikTok, Instagram, Pinterest (le recadrage rond ne coupe pas le pictogramme) |
| `favicon-32.png` / `favicon-180.png` | Favicon du site (32 px) et icône d'écran d'accueil iPhone (180 px) |
| `gen_logo.py` | Script qui régénère tous les fichiers (Python, fontTools, HarfBuzz, CairoSVG) |

**Construction :** mot-symbole « Petite Truffe » en Fraunces SemiBold, couleur encre ; à gauche, une truffe stylisée en formes simples (contour arrondi, deux narines en virgule, sillon central), couleur terracotta. Les narines sont des découpes : le fond apparaît à travers, sur n'importe quelle couleur.

**Règles :**
- Zone de protection autour du logo : au moins la hauteur du « e » minuscule de tous les côtés.
- Taille minimale : 120 px de large à l'écran pour le logo horizontal ; en dessous, utiliser l'icône seule.
- Ne pas déformer, incliner, ajouter d'ombre ou de contour, ni changer les couleurs en dehors des versions fournies.
- Ne pas poser le logo terracotta et encre sur le vert sauge (contraste 1,29:1 pour la truffe).

## Couleurs
| | Hex | RVB | Usage |
|---|---|---|---|
| Terracotta | `#C8623E` | 200, 98, 62 | Principale : truffe du logo, boutons, accents, grands titres |
| Vert sauge | `#7C9A82` | 124, 154, 130 | Secondaire : fonds de section, pastilles, décor |
| Crème | `#F7F1E8` | 247, 241, 232 | Fond principal |
| Encre | `#2B2622` | 43, 38, 34 | Texte et mot-symbole |
| *Terracotta foncé* | `#A84E2E` | 168, 78, 46 | Variante pour liens et petits textes de bouton (4,93:1 sur crème) |

Contrastes clés : encre sur crème 13,33:1 (tout texte) · terracotta sur crème 3,55:1 (grand texte et icônes seulement) · sauge sur crème 2,75:1 (jamais pour du texte). Détail complet dans `brand-profile.md`, §5.

Proportions conseillées sur un visuel : 60 % crème, 25 % encre (texte, photo), 10 % terracotta, 5 % sauge.

## Polices
- **Fraunces** (SemiBold 600) : titres, accroches de visuels, logo.
- **Inter** (Regular 400, SemiBold 600) : texte courant, boutons, prix, sous-titres vidéo.
- **Caveat** (600) : petites touches manuscrites (prénom de l'animal, flèche « c'est lui ! »), jamais pour un paragraphe.
- Toutes sous licence OFL (usage commercial libre). Dans Shopify : présence de Fraunces dans la bibliothèque **à vérifier** ; sinon Lora ou Playfair Display (présence à vérifier), ou import `@font-face`.
- Les fichiers Fraunces et Caveat installés ne contiennent pas le « œ » : écrire « coeur » ou composer le mot en Inter.

## Exemples d'usage
- **Bannière du site :** fond crème, titre Fraunces encre « Son prénom, sa photo, son style » (texte retenu dans `boutique/page-accueil.md`), photo réelle de l'affiche portrait une fois l'échantillon reçu (le plaid est écarté par le tableau des marges), bouton terracotta foncé « Créer son affiche » (libellé de `page-accueil.md`) en Inter SemiBold blanc.
- **Visuel TikTok/Instagram (9:16) :** fond crème ou photo ; accroche Fraunces encre en haut (zone sûre), prénom de l'animal en Caveat terracotta, petit logo blanc ou encre en bas à droite.
- **Fiche produit :** nom du produit en Fraunces, description et prix en Inter encre, pastille sauge « Imprimé à la demande en Europe » avec texte encre (4,85:1) (impression en Espagne ou en Lettonie ; mug vierge fabriqué en Chine, papier fabriqué au Japon ; à vérifier dans Printful). Ne jamais écrire « fabriqué en Europe ».
- **E-mail :** en-tête `logo-creme.png` (largeur 200 px), texte Inter encre sur blanc, bouton terracotta foncé.
- **Étiquette ou carte du coffret :** fond crème, icône terracotta, message en Caveat encre, « Petite Truffe » en Fraunces.

## Voix en trois mots
Complice · Tendre sans être mièvre · Clair et honnête. Tutoiement sur les réseaux, vouvoiement sur le site et dans les e-mails. Jamais d'allégation santé, de fausse urgence ni de faux avis (liste complète : `brand-profile.md`, §8).
