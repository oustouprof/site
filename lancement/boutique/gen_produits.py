# -*- coding: utf-8 -*-
"""Génère produits-import.csv et fiches-produits.md à partir des mêmes données,
pour que le HTML soit strictement identique dans les deux fichiers."""
import csv, io, json, sys

OUT = "/home/user/site/lancement/boutique/"
MAXLEN = 14  # longueur max du prénom (identique au snippet Liquid)

HEADERS = ["Handle", "Title", "Body (HTML)", "Vendor", "Product Category", "Type", "Tags",
           "Published", "Option1 Name", "Option1 Value", "Option2 Name", "Option2 Value",
           "Variant SKU", "Variant Grams", "Variant Inventory Tracker", "Variant Inventory Policy",
           "Variant Fulfillment Service", "Variant Price", "Variant Compare At Price",
           "Variant Requires Shipping", "Variant Taxable", "Image Src", "Image Position",
           "Image Alt Text", "Gift Card", "SEO Title", "SEO Description", "Status"]

PHOTO_CONSEILS = (
    "<h3>Conseils pour la photo</h3>\n"
    "<ul>\n"
    "<li>Lumière du jour, sans flash.</li>\n"
    "<li>Photo nette, mise au point sur les yeux.</li>\n"
    "<li>Au moins 1 500 pixels de côté : l'original de votre téléphone est idéal (évitez les captures d'écran et les photos reçues par messagerie, souvent compressées).</li>\n"
    "<li>Votre animal bien cadré, sans oreilles coupées.</li>\n"
    "</ul>\n")

RETOURS = (
    "<h3>Livraison et retours</h3>\n"
    "<p>Livraison incluse en France métropolitaine. Ce produit est fabriqué spécialement pour vous, avec le prénom et, selon le modèle, la photo que vous nous donnez : "
    "le droit de rétractation ne s'applique donc pas pour un simple changement d'avis (article L221-28, 3° du Code de la consommation). "
    "Vos garanties légales restent entières : un produit défectueux, abîmé ou différent de votre commande est remplacé ou remboursé. "
    "<a href=\"/policies/refund-policy\">Voir la politique de retours</a>.</p>\n")

DELAI = (
    "<h3>Délais</h3>\n"
    "<p>Fabrication à la demande : comptez 2 à 5 jours ouvrés de fabrication à partir de la réception de votre photo (ou de la commande pour un modèle sans photo), "
    "puis 4 à 10 jours ouvrés de livraison, soit environ 6 à 15 jours ouvrés au total [À CONFIRMER avant publication]. "
    "Les délais peuvent être plus longs en période de fêtes.</p>\n")


ORIGINE_AFFICHE = "imprimée en Europe (Espagne ou Lettonie), papier fabriqué au Japon"
ORIGINE_MUG = "imprimé en Europe (Espagne ou Lettonie), mug vierge fabriqué en Chine"
ORIGINE_COFFRET = "affiche et mug imprimés en Europe (Espagne ou Lettonie) ; papier de l'affiche fabriqué au Japon, mug vierge fabriqué en Chine"


def gpsr(origine, extra=""):
    return ("<h3>Informations sur la sécurité du produit</h3>\n"
            "<p>Fabricant : [À COMPLÉTER depuis l'app Printful : réglages GPSR de la boutique]<br>\n"
            "Personne responsable dans l'UE : Petite Truffe, [NOM], [ADRESSE], contact@atelierpetitetruffe.fr<br>\n"
            "Origine : " + origine
            + extra + "</p>\n")


def perso(etape_photo):
    return ("<h3>Comment se passe la personnalisation</h3>\n"
            "<ol>\n"
            f"<li>Choisissez le modèle et indiquez le prénom de votre animal ({MAXLEN} caractères maximum, espaces compris).</li>\n"
            f"<li>{etape_photo}</li>\n"
            "<li>Nous préparons le fichier d'impression. Si la photo risque de donner un résultat flou, nous vous prévenons avant impression.</li>\n"
            "</ol>\n")


AFFICHE_HTML = (
    "<p><strong>Votre chien ou votre chat, en portrait, au mur.</strong> Vous choisissez le modèle, vous nous donnez son prénom "
    "et votre photo préférée : nous composons l'affiche, puis elle est imprimée à la demande, rien que pour vous.</p>\n"
    "<h3>Ce que vous recevez</h3>\n"
    "<ul>\n"
    "<li>Une affiche 21 x 30 cm sur papier mat.</li>\n"
    "<li>La photo de votre animal et son prénom, dans le modèle choisi.</li>\n"
    "<li>Livrée sans cadre.</li>\n"
    "</ul>\n"
    "<h3>Les 3 modèles</h3>\n"
    "<ul>\n"
    "<li><strong>Modèle 1 : Arche</strong> : photo dans une arche, prénom en grandes lettres à empattements, petite phrase en lettres de style manuscrit (« notre petite truffe adorée »), fond blanc.</li>\n"
    "<li><strong>Modèle 2 : Médaillon</strong> : photo dans un médaillon rond, prénom sur un ruban blanc aux pointes rose poudré, petite phrase en capitales (« petit coeur à quatre pattes »), fond bleu nuit.</li>\n"
    "<li><strong>Modèle 3 : Géométrique</strong> : photo dans un cadre carré, prénom en capitales, formes bleu nuit et rose poudré, petits motifs et petite phrase en lettres de style manuscrit (« petit nom, grand coeur »), fond blanc.</li>\n"
    "</ul>\n"
    + perso("Après la commande, envoyez-nous votre photo en répondant à l'e-mail que nous vous adressons.")
    + PHOTO_CONSEILS + DELAI +
    "<h3>Entretien</h3>\n"
    "<p>À conserver à l'abri de l'humidité et de la lumière directe du soleil. [À CONFIRMER avec la fiche Printful]</p>\n"
    + RETOURS + gpsr(ORIGINE_AFFICHE))

MUG_HTML = (
    "<p><strong>Pour le café du matin, avec le prénom de celui qui vous réveille.</strong> Un mug « Maman de [prénom] » "
    "pour vous ou pour une personne qui ne parle que de son chien ou de son chat. Fabriqué à la demande, à son prénom.</p>\n"
    "<h3>Ce que vous recevez</h3>\n"
    "<ul>\n"
    "<li>Un mug en céramique blanc brillant, 11 oz (environ 33 cl).</li>\n"
    "<li>Le texte « Maman de » suivi du prénom de votre animal, dans le modèle choisi.</li>\n"
    "</ul>\n"
    "<h3>Les 3 modèles</h3>\n"
    "<ul>\n"
    "<li><strong>Modèle 1 : Classique</strong> : « Maman de » en lettres de style manuscrit rose soutenu, prénom en grandes lettres bleu nuit à empattements, petites pattes et un coeur.</li>\n"
    "<li><strong>Modèle 2 : Badge et pattes</strong> : « MAMAN DE » et le prénom dans un grand badge rond bleu nuit, petites empreintes de pattes sur le reste du tour du mug.</li>\n"
    "<li><strong>Modèle 3 : Étoiles</strong> : « MAMAN DE » en capitales et prénom en bleu nuit, petites étoiles, coeurs, os et poissons.</li>\n"
    "</ul>\n"
    "<p>Le mug porte uniquement du texte : aucune photo à envoyer. Modèles 1 et 3 : le motif est imprimé deux fois, de chaque côté du mug. Modèle 2 : un seul badge.</p>\n"
    + perso("Aucune photo à envoyer pour le mug : le prénom saisi sur cette page suffit.")
    + DELAI +
    "<h3>Entretien</h3>\n"
    "<p>[À CONFIRMER avec la fiche Printful : passage au lave-vaisselle et au micro-ondes]</p>\n"
    + RETOURS + gpsr(ORIGINE_MUG, "<br>\nMatériau au contact des aliments : céramique. Conformité : [À VÉRIFIER auprès de Printful]"))

COFFRET_HTML = (
    "<p><strong>Le cadeau complet pour quelqu'un qui aime son animal plus que tout.</strong> L'affiche portrait de son chien "
    "ou de son chat et le mug « Maman de [prénom] », avec le même prénom, dans deux modèles assortis.</p>\n"
    "<h3>Ce que contient le coffret</h3>\n"
    "<ul>\n"
    "<li>Une affiche 21 x 30 cm sur papier mat, livrée sans cadre.</li>\n"
    "<li>Un mug en céramique blanc brillant, 11 oz (environ 33 cl).</li>\n"
    "</ul>\n"
    "<p>Achetés séparément, l'affiche (39,90 €) et le mug (32,90 €) coûtent 72,80 €. Le coffret est à 70,90 €.</p>\n"
    "<p><strong>Bon à savoir</strong> : les deux objets sont fabriqués dans des ateliers qui peuvent être différents. "
    "Ils peuvent donc arriver en deux colis, à des dates différentes, dans les emballages d'expédition du fabricant (pas de boîte cadeau).</p>\n"
    "<h3>Les 3 modèles (paires assorties)</h3>\n"
    "<ul>\n"
    "<li><strong>Modèle 1</strong> : affiche Arche + mug Classique.</li>\n"
    "<li><strong>Modèle 2</strong> : affiche Médaillon + mug Badge et pattes.</li>\n"
    "<li><strong>Modèle 3</strong> : affiche Géométrique + mug Étoiles.</li>\n"
    "</ul>\n"
    + perso("Après la commande, envoyez-nous la photo (elle sert pour l'affiche ; le mug porte uniquement le prénom) en répondant à l'e-mail que nous vous adressons. Pour garder la surprise, la personne qui offre peut nous l'envoyer elle-même.")
    + PHOTO_CONSEILS + DELAI +
    "<h3>Entretien</h3>\n"
    "<p>Affiche : à l'abri de l'humidité et de la lumière directe du soleil. Mug : [À CONFIRMER avec la fiche Printful : lave-vaisselle et micro-ondes]</p>\n"
    + RETOURS + gpsr(ORIGINE_COFFRET, "<br>\nMug, matériau au contact des aliments : céramique. Conformité : [À VÉRIFIER auprès de Printful]"))

PRODUCTS = [
    dict(handle="affiche-portrait-animal", title="Affiche portrait de votre animal 21 x 30 cm",
         body=AFFICHE_HTML, origine=ORIGINE_AFFICHE, category="Home & Garden > Decor > Artwork > Posters, Prints, & Visual Artwork",
         type="Affiche", tags="chien, chat, cadeau, affiche, portrait, personnalisable, accueil, photo-par-email",
         price="39.90", sku="PT-AFF-2130",
         seo_title="Affiche portrait personnalisée de votre chien ou chat | Petite Truffe",
         seo_desc="Votre chien ou votre chat en affiche 21 x 30 cm, avec sa photo et son prénom. Fabriquée à la demande, livraison incluse en France métropolitaine.",
         supplier="Printful, Enhanced Matte Paper Poster (cm), 21 x 30 cm",
         fiche="Papier mat, 21 x 30 cm, livrée sans cadre. Grammage et finition exacts : à vérifier dans la fiche Printful.",
         entretien="Conseil générique (à l'abri de l'humidité et du soleil direct) ; consignes officielles Printful à vérifier.",
         specs="PNG/JPEG sRGB, 150 dpi minimum ; 2480 x 3543 px à 300 dpi (calculé, à confirmer avec le gabarit « File guidelines »)."),
    dict(handle="mug-maman-de", title="Mug « Maman de [prénom] » 11 oz",
         body=MUG_HTML, origine=ORIGINE_MUG, category="Home & Garden > Kitchen & Dining > Tableware > Drinkware > Mugs",
         type="Mug", tags="chien, chat, cadeau, mug, maman-de, personnalisable, accueil",
         price="32.90", sku="PT-MUG-11",
         seo_title="Mug « Maman de » au prénom de votre chien ou chat | Petite Truffe",
         seo_desc="Mug en céramique 11 oz « Maman de » suivi du prénom de votre chien ou de votre chat, 3 modèles au choix. Livraison incluse en France métropolitaine.",
         supplier="Printful, White Glossy Mug 11 oz",
         fiche="Céramique blanc brillant, 11 oz (environ 33 cl). Hauteur et diamètre : à vérifier dans la fiche Printful.",
         entretien="À vérifier (lave-vaisselle, micro-ondes) dans la fiche Printful avant publication.",
         specs="Un fichier par taille de mug, gabarit « File guidelines » ; dimensions en pixels à vérifier."),
    dict(handle="coffret-affiche-mug", title="Coffret cadeau affiche portrait + mug « Maman de [prénom] »",
         body=COFFRET_HTML, origine=ORIGINE_COFFRET, category="",
         type="Coffret cadeau", tags="chien, chat, cadeau, coffret, personnalisable, accueil, photo-par-email",
         price="70.90", sku="PT-COF-AFFMUG",
         seo_title="Coffret affiche + mug personnalisés chien ou chat | Petite Truffe",
         seo_desc="L'affiche portrait 21 x 30 cm et le mug « Maman de » au prénom de son animal, modèles assortis. 70,90 € au lieu de 72,80 € séparément. Livraison incluse.",
         supplier="Printful, Enhanced Matte Paper Poster (cm) + White Glossy Mug 11 oz",
         fiche="Affiche 21 x 30 cm papier mat + mug céramique 11 oz. Deux colis possibles, pas de boîte cadeau.",
         entretien="Voir affiche et mug.",
         specs="Les deux fichiers ci-dessus, même numéro de modèle (paire assortie) et même prénom."),
]

JSON_PRICES = {"affiche-portrait-animal": 39.9, "mug-maman-de": 32.9, "coffret-affiche-mug": 70.9}

rows = []
for p in PRODUCTS:
    assert len(p["seo_title"]) <= 70, (p["handle"], len(p["seo_title"]))
    assert len(p["seo_desc"]) <= 160, (p["handle"], len(p["seo_desc"]))
    for i, m in enumerate(["Modèle 1", "Modèle 2", "Modèle 3"], start=1):
        r = {h: "" for h in HEADERS}
        r.update({"Handle": p["handle"], "Option1 Value": m, "Variant SKU": f"{p['sku']}-M{i}",
                  "Variant Grams": "0", "Variant Inventory Tracker": "", "Variant Inventory Policy": "deny",
                  "Variant Fulfillment Service": "manual", "Variant Price": p["price"],
                  "Variant Compare At Price": "", "Variant Requires Shipping": "TRUE", "Variant Taxable": "FALSE"})
        if i == 1:
            r.update({"Title": p["title"], "Body (HTML)": p["body"], "Vendor": "Petite Truffe",
                      "Product Category": p["category"], "Type": p["type"], "Tags": p["tags"],
                      "Published": "FALSE", "Option1 Name": "Modèle", "Gift Card": "FALSE",
                      "SEO Title": p["seo_title"], "SEO Description": p["seo_desc"], "Status": "draft"})
        rows.append(r)

with open(OUT + "produits-import.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=HEADERS, quoting=csv.QUOTE_MINIMAL)
    w.writeheader()
    w.writerows(rows)

# ---- Vérification : relecture avec le module csv ----
with open(OUT + "produits-import.csv", encoding="utf-8", newline="") as f:
    back = list(csv.DictReader(f))
assert len(back) == 9
for r in back:
    assert abs(float(r["Variant Price"]) - JSON_PRICES[r["Handle"]]) < 1e-9, r["Handle"]
    assert r["Variant Compare At Price"] == ""
    assert r["Status"] in ("draft", "")
    assert r["Published"] in ("FALSE", "")
for p in PRODUCTS:
    first = [r for r in back if r["Handle"] == p["handle"]][0]
    assert first["Body (HTML)"] == p["body"]
    assert first["Status"] == "draft" and first["Published"] == "FALSE"
print("CSV OK :", len(back), "lignes,", len(HEADERS), "colonnes")

# ---- fiches-produits.md ----
md = io.StringIO()
md.write("# Fiches produits : Petite Truffe\n\n")
md.write("*Généré le 21/12/2026 à partir du même script que `produits-import.csv` : le HTML ci-dessous est identique, caractère pour caractère, à la colonne « Body (HTML) » du CSV.*\n\n")
md.write("> **Avant de passer un produit en « Actif »** : chercher `[À` dans sa description (Ctrl+F) et remplacer chaque marqueur `[À CONFIRMER]`, `[À COMPLÉTER]`, `[À VÉRIFIER]`, `[NOM]`, `[ADRESSE]`, `[EMAIL]`. Tant qu'il en reste un, le produit reste en brouillon.\n\n")
md.write("Produits écartés par le tableau des marges (plaid, coussin, bandana, gamelle, tote bag) : **non importés**. Voir `/home/user/site/lancement/produits/selection.md`.\n\n")
md.write("Réglages communs aux 3 produits : statut Brouillon ; non publié ; aucun prix barré ; option « Modèle » (Modèle 1, Modèle 2, Modèle 3) au même prix ; stock non suivi (impression à la demande, aucun stock affiché) ; « Taxable » = non (franchise en base de TVA, *Brouillon, à faire relire par un comptable*) ; poids 0 g en attendant la synchronisation Printful ; pas d'image (à ajouter après réception des échantillons, voir `GUIDE-IMPORT.md`).\n\n")
for n, p in enumerate(PRODUCTS, start=1):
    md.write(f"---\n\n## {n}. {p['title']}\n\n")
    md.write("| Champ | Valeur |\n|---|---|\n")
    md.write(f"| Handle (URL) | `/products/{p['handle']}` |\n")
    md.write(f"| Prix | {p['price'].replace('.', ',')} € (livraison incluse, identique au tableau des marges) |\n")
    md.write(f"| Variantes | Modèle 1, Modèle 2, Modèle 3 (SKU `{p['sku']}-M1` à `-M3`) |\n")
    md.write(f"| Type / catégorie | {p['type']} / {p['category'] or 'vide (catégorie à choisir dans l’admin)'} |\n")
    md.write(f"| Tags | {p['tags']} |\n")
    md.write(f"| Fournisseur | {p['supplier']} |\n")
    md.write(f"| Matière et dimensions (fiche fournisseur) | {p['fiche']} |\n")
    md.write(f"| Entretien | {p['entretien']} |\n")
    md.write("| Délai | Production 2-5 j ouvrés + livraison UE 4-10 j ouvrés (centre d'aide Printful), **à confirmer** |\n")
    md.write(f"| Fichier d'impression | {p['specs']} |\n")
    md.write(f"| Champ de personnalisation | « Prénom de l'animal », obligatoire, {MAXLEN} caractères max. (snippet `personnalisation-snippet.liquid`) ; {'aucune photo (le mug porte uniquement du texte)' if p['handle'] == 'mug-maman-de' else 'photo envoyée par e-mail après la commande'} |\n")
    md.write(f"| SEO, titre ({len(p['seo_title'])} car.) | {p['seo_title']} |\n")
    md.write(f"| SEO, méta-description ({len(p['seo_desc'])} car.) | {p['seo_desc']} |\n\n")
    md.write("### Bloc GPSR (à compléter)\n\n")
    md.write("- Fabricant : [À COMPLÉTER depuis l'app Printful], réglages GPSR de la boutique (Printful indique qu'un vendeur établi dans l'UE utilise ses propres coordonnées comme personne responsable).\n")
    md.write("- Personne responsable dans l'UE : Petite Truffe, [NOM], [ADRESSE], contact@atelierpetitetruffe.fr.\n")
    md.write(f"- Origine : {p['origine']} (à vérifier dans Printful, champ « Fulfilled in »). Écrire « imprimé en Europe », jamais « fabriqué en Europe ».\n")
    md.write("- Source : https://support.printful.com/hc/en-us/articles/41396590225297-How-do-I-make-my-products-compliant-with-the-GPSR-requirements (non consultable cette nuit, réseau bloqué ; repris de `produits/fournisseur-printful.md`).\n\n")
    md.write("### Description (HTML, identique au CSV)\n\n```html\n" + p["body"] + "```\n\n")
md.write("---\n\nSources des données produit : `/home/user/site/lancement/produits/fournisseur-printful.md` (centre d'aide Printful : délais « How long does fulfillment take? », livraison UE « What are the delivery details on my Etsy store? », entretien https://help.printful.com/hc/en-us/articles/360014066579-Care-Instructions) et `/home/user/site/lancement/produits/selection.md` (prix). Retours : `/home/user/site/lancement/legal/03-retours-retractation.md` (*Brouillon, à faire relire*).\n")
with open(OUT + "fiches-produits.md", "w", encoding="utf-8") as f:
    f.write(md.getvalue())
print("fiches-produits.md OK")
