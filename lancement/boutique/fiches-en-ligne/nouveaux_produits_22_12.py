#!/usr/bin/env python3
"""Fiches Shopify des 5 nouveaux produits (nuit du 21 au 22/12/2026).

Produit le JSON des variables `productSet` (un par produit) dans nouveaux-produits-22-12.json.
Prix et marges : produits/nouveaux-produits-etude.md (prix Printful revérifiés le 21/12 au soir).
"""
import json, os

COL = {
    "personnalise": "gid://shopify/Collection/713958097235",
    "chien": "gid://shopify/Collection/713911009619",
    "chat": "gid://shopify/Collection/713911042387",
    "cadeaux": "gid://shopify/Collection/713911075155",
    "moins40": "gid://shopify/Collection/713980313939",
    "amoureux": "gid://shopify/Collection/713980346707",
    "maison": "gid://shopify/Collection/713980379475",
}

GPSR = ("<h3>Informations sur la sécurité du produit</h3>\n<p>{lieu}<br>\nLes coordonnées du fabricant et de la "
        "personne responsable dans l'Union européenne vous sont communiquées sur simple demande via notre "
        "<a href=\"/pages/contact\">page Contact</a>.</p>\n")

RETOURS = ("<h3>Livraison et retours</h3>\n<p>Livraison incluse en France métropolitaine. Ce produit est fabriqué "
           "spécialement pour vous, avec le prénom{photo} que vous nous donnez : le droit de rétractation ne "
           "s'applique donc pas pour un simple changement d'avis (article L221-28, 3° du Code de la consommation). "
           "Vos garanties légales restent entières : un produit défectueux, abîmé ou différent de votre commande est "
           "remplacé ou remboursé. <a href=\"/policies/refund-policy\">Voir la politique de retours</a>.</p>\n")

PHOTO_ETAPES = ("<h3>Comment se passe la personnalisation</h3>\n<ol>\n<li>Choisissez le modèle et indiquez le prénom "
                "de votre animal (14 caractères maximum, espaces compris).</li>\n<li>Après la commande, envoyez-nous "
                "votre photo en répondant à l'e-mail que nous vous adressons.</li>\n<li>Nous vous envoyons un aperçu "
                "par e-mail avant impression (photo, cadrage, prénom) : nous n'imprimons qu'après votre accord. Si la "
                "photo risque de donner un résultat flou, nous vous le disons avant.</li>\n</ol>\n<p>Tous nos conseils "
                "pour la photo sont dans notre <a href=\"/pages/guide-photo\">guide photo</a>.</p>\n")

DELAIS_PHOTO = ("<h3>Délais</h3>\n<p>Impression à la demande, en Europe. Délais indicatifs : 2 à 5 jours ouvrés de "
                "fabrication à partir de votre validation de l'aperçu, puis 4 à 10 jours ouvrés de livraison, soit "
                "environ 6 à 15 jours ouvrés au total. Les délais peuvent être plus longs en période de fêtes : les "
                "commandes de fin d'année arrivent en janvier.</p>\n")

MODELES_PORTRAIT = ("<h3>Les 3 modèles</h3>\n<ul>\n<li><strong>Modèle 1 : Arche</strong> : photo dans une arche, "
                    "prénom en grandes lettres à empattements, fond crème.</li>\n<li><strong>Modèle 2 : Médaillon"
                    "</strong> : photo dans un médaillon rond, prénom sur un ruban crème et terracotta, fond vert "
                    "sauge.</li>\n<li><strong>Modèle 3 : Géométrique</strong> : photo dans un cadre carré, prénom en "
                    "capitales, formes vert sauge et terracotta, fond crème.</li>\n</ul>\n")


def variants(prefix, price, noms, option="Modèle"):
    return [{"optionValues": [{"optionName": option, "name": n}], "price": price, "sku": f"{prefix}-M{i + 1}",
             "inventoryPolicy": "DENY", "inventoryItem": {"tracked": False, "requiresShipping": True}}
            for i, n in enumerate(noms)]


PORTRAIT = ["Modèle 1", "Modèle 2", "Modèle 3"]
P = []

# 1. Grande affiche 30 x 40 ------------------------------------------------------------------
P.append(dict(
    title="Grande affiche portrait de votre animal 30 x 40 cm",
    handle="affiche-portrait-animal-30x40", productType="Affiche",
    tags=["affiche", "cadeau", "chat", "chien", "personnalisable", "photo-par-email", "portrait"],
    collections=[COL[k] for k in ("personnalise", "chien", "chat", "cadeaux", "maison")],
    seo=dict(title="Grande affiche portrait personnalisée 30 x 40 cm, chien ou chat | Petite Truffe",
             description="Le portrait de votre chien ou de votre chat en grand format 30 x 40 cm, avec sa photo et "
                         "son prénom. Imprimée à la demande en Europe, livraison incluse en France."),
    descriptionHtml=(
        "<p><strong>Le même portrait, en plus grand.</strong> Pour le mettre au-dessus du canapé, dans l'entrée ou "
        "dans un cadre déjà acheté : votre chien ou votre chat en 30 x 40 cm, avec sa photo et son prénom.</p>\n"
        "<h3>Ce que vous recevez</h3>\n<ul>\n<li>Une affiche 30 x 40 cm sur papier mat épais (189 g/m²).</li>\n"
        "<li>La photo de votre animal et son prénom, dans le modèle choisi.</li>\n<li>Livrée sans cadre "
        "(format standard, facile à encadrer).</li>\n</ul>\n<p>Vous préférez plus petit ? "
        "<a href=\"/products/affiche-portrait-animal\">L'affiche 21 x 30 cm est à 39,90 €</a>.</p>\n"
        + MODELES_PORTRAIT + PHOTO_ETAPES +
        "<p>Pour un grand format, la photo compte encore plus : idéalement l'original de votre téléphone, au moins "
        "2 000 pixels de côté.</p>\n" + DELAIS_PHOTO +
        "<h3>Entretien</h3>\n<p>À conserver à l'abri de l'humidité et de la lumière directe du soleil.</p>\n"
        + RETOURS.format(photo=" et la photo") +
        GPSR.format(lieu="Lieu d'impression : Europe (Espagne ou Lettonie). Papier fabriqué au Japon.")),
    variants=variants("PT-AFF-3040", "49.90", PORTRAIT),
))

# 2. Housse de coussin ------------------------------------------------------------------------
P.append(dict(
    title="Housse de coussin portrait de votre animal 45 x 45 cm",
    handle="housse-coussin-portrait-animal", productType="Housse de coussin",
    tags=["cadeau", "chat", "chien", "coussin", "personnalisable", "photo-par-email", "portrait"],
    collections=[COL[k] for k in ("personnalise", "chien", "chat", "cadeaux", "maison")],
    seo=dict(title="Housse de coussin personnalisée avec la photo de votre chien ou chat | Petite Truffe",
             description="Housse de coussin 45 x 45 cm avec la photo et le prénom de votre animal. Housse seule, "
                         "imprimée à la demande en Europe, livraison incluse en France."),
    descriptionHtml=(
        "<p><strong>Sa bouille sur le canapé.</strong> Une housse de coussin douce avec la photo et le prénom de "
        "votre chien ou de votre chat, pour la déco ou pour offrir.</p>\n"
        "<p><strong>Important : c'est une housse seule.</strong> Le coussin intérieur (garnissage) n'est pas "
        "fourni. Il se glisse dedans : un coussin standard de 45 x 45 cm convient.</p>\n"
        "<h3>Ce que vous recevez</h3>\n<ul>\n<li>Une housse de coussin 45 x 45 cm, 100 % polyester (250 g/m²), "
        "fermeture éclair cachée.</li>\n<li>Le design imprimé sur le devant : la photo de votre animal et son "
        "prénom, dans le modèle choisi.</li>\n</ul>\n"
        + MODELES_PORTRAIT + PHOTO_ETAPES + DELAIS_PHOTO +
        "<h3>Entretien</h3>\n<p>Housse lavable en machine (indication du fabricant). Retirez le coussin "
        "intérieur avant le lavage.</p>\n"
        + RETOURS.format(photo=" et la photo") +
        GPSR.format(lieu="Lieu d'impression : Europe (Lettonie). Composants d'origine : Chine et Pologne.")),
    variants=variants("PT-HOU-4545", "49.90", PORTRAIT),
))

# 3. Tote bag brodé ---------------------------------------------------------------------------
P.append(dict(
    title="Tote bag brodé « Maman de » au prénom de votre animal",
    handle="tote-bag-brode-maman-de", productType="Tote bag",
    tags=["cadeau", "chat", "chien", "maman", "personnalisable", "tote"],
    collections=[COL[k] for k in ("personnalise", "chien", "chat", "cadeaux", "moins40")],
    seo=dict(title="Tote bag brodé « Maman de » personnalisé, chien ou chat | Petite Truffe",
             description="Tote bag en coton naturel brodé « Maman de » et le prénom de votre chien ou de votre "
                         "chat. Brodé à la demande en Europe, livraison incluse en France."),
    descriptionHtml=(
        "<p><strong>Pour que tout le monde sache de qui vous êtes la maman.</strong> Un tote bag en coton "
        "naturel, brodé « Maman de » et le prénom de votre chien ou de votre chat. Pas de photo à envoyer : "
        "il suffit de taper le prénom.</p>\n"
        "<h3>Ce que vous recevez</h3>\n<ul>\n<li>Un tote bag 100 % coton, couleur naturelle, 38 x 42 cm, "
        "anses de 67 cm, environ 10 litres.</li>\n<li>Une broderie sur le devant : « Maman de », le prénom de "
        "votre animal et le petit motif du modèle choisi.</li>\n</ul>\n"
        "<h3>Les 3 modèles</h3>\n<ul>\n<li><strong>Modèle 1 : Chien</strong> : une petite silhouette de chien "
        "brodée.</li>\n<li><strong>Modèle 2 : Chat</strong> : une petite silhouette de chat brodée.</li>\n"
        "<li><strong>Modèle 3 : Pattes</strong> : des petites empreintes de pattes.</li>\n</ul>\n"
        "<h3>Comment se passe la personnalisation</h3>\n<ol>\n<li>Choisissez le modèle.</li>\n<li>Tapez le "
        "prénom de votre animal (14 caractères maximum, espaces compris) et vérifiez son orthographe : il est "
        "brodé tel quel.</li>\n<li>C'est tout : la broderie part en fabrication après la commande.</li>\n</ol>\n"
        "<p>La broderie rend les lettres un peu plus épaisses qu'à l'écran : les prénoms courts sont les plus "
        "lisibles.</p>\n"
        "<h3>Délais</h3>\n<p>Brodé à la demande, en Europe. Délais indicatifs : 2 à 5 jours ouvrés de "
        "fabrication, puis 4 à 10 jours ouvrés de livraison, soit environ 6 à 15 jours ouvrés au total. Les "
        "délais peuvent être plus longs en période de fêtes : les commandes de fin d'année arrivent en "
        "janvier.</p>\n"
        "<h3>Entretien</h3>\n<p>Lavage délicat à l'envers, à basse température ; ne pas repasser sur la "
        "broderie.</p>\n"
        + RETOURS.format(photo="") +
        GPSR.format(lieu="Lieu de broderie : Europe (Lettonie). Sac vierge fabriqué au Pakistan.")),
    variants=variants("PT-TOTE", "49.90", ["Modèle 1", "Modèle 2", "Modèle 3"]),
))

# 4. Plaid ------------------------------------------------------------------------------------
P.append(dict(
    title="Plaid portrait de votre animal 76 x 102 cm",
    handle="plaid-portrait-animal", productType="Plaid",
    tags=["cadeau", "chat", "chien", "personnalisable", "photo-par-email", "plaid", "portrait"],
    collections=[COL[k] for k in ("personnalise", "chien", "chat", "cadeaux", "maison", "amoureux")],
    seo=dict(title="Plaid personnalisé avec la photo de votre chien ou chat | Petite Truffe",
             description="Plaid 76 x 102 cm toucher doux avec la photo et le prénom de votre animal. Imprimé à la "
                         "demande en Europe, livraison incluse en France métropolitaine."),
    descriptionHtml=(
        "<p><strong>Les soirées canapé, avec lui deux fois.</strong> Un plaid toucher doux avec la photo et le "
        "prénom de votre chien ou de votre chat, à garder pour vous ou à offrir.</p>\n"
        "<h3>Ce que vous recevez</h3>\n<ul>\n<li>Un plaid 76 x 102 cm (petit plaid, idéal pour les genoux ou "
        "un fauteuil), 100 % polyester, toucher doux.</li>\n<li>Le design imprimé sur une face, envers blanc.</li>\n"
        "<li>La photo de votre animal et son prénom, dans le modèle choisi.</li>\n</ul>\n"
        + MODELES_PORTRAIT + PHOTO_ETAPES +
        "<p>Sur un plaid, la photo est très agrandie : envoyez l'original de votre téléphone, bien net. Le modèle "
        "Médaillon, qui montre la photo plus petite, pardonne mieux une photo moyenne.</p>\n" + DELAIS_PHOTO +
        "<h3>Entretien</h3>\n<p>Lavable en machine (indication du fabricant).</p>\n"
        + RETOURS.format(photo=" et la photo") +
        GPSR.format(lieu="Lieu d'impression : Europe (Lettonie). Plaid vierge fabriqué en Chine.")),
    variants=variants("PT-PLAID", "82.90", PORTRAIT),
))

# 5. Affiche souvenir --------------------------------------------------------------------------
souv_vars = []
for i, m in enumerate(["Modèle 1", "Modèle 2"]):
    for fmt, prix, code in (("21 x 30 cm", "39.90", "2130"), ("30 x 40 cm", "49.90", "3040")):
        souv_vars.append({"optionValues": [{"optionName": "Modèle", "name": m}, {"optionName": "Format", "name": fmt}],
                          "price": prix, "sku": f"PT-SOUV-{code}-M{i + 1}", "inventoryPolicy": "DENY",
                          "inventoryItem": {"tracked": False, "requiresShipping": True}})
P.append(dict(
    title="Affiche souvenir « Pour toujours dans nos cœurs »",
    handle="affiche-souvenir-animal", productType="Affiche",
    tags=["affiche", "chat", "chien", "personnalisable", "photo-par-email", "souvenir"],
    collections=[COL["personnalise"]],
    productOptions=[{"name": "Modèle", "values": [{"name": "Modèle 1"}, {"name": "Modèle 2"}]},
                    {"name": "Format", "values": [{"name": "21 x 30 cm"}, {"name": "30 x 40 cm"}]}],
    seo=dict(title="Affiche souvenir personnalisée pour un chien ou un chat disparu | Petite Truffe",
             description="Une affiche douce pour garder près de vous le souvenir de votre chien ou de votre chat : "
                         "sa photo, son prénom et, si vous le souhaitez, ses années."),
    descriptionHtml=(
        "<p><strong>Pour garder sa présence près de vous.</strong> Une affiche sobre et douce avec la photo de "
        "votre chien ou de votre chat, son prénom et, si vous le souhaitez, ses années.</p>\n"
        "<h3>Ce que vous recevez</h3>\n<ul>\n<li>Une affiche sur papier mat épais (189 g/m²), en 21 x 30 cm ou "
        "en 30 x 40 cm.</li>\n<li>La photo, le prénom et les dates facultatives, dans le modèle choisi.</li>\n"
        "<li>Livrée sans cadre.</li>\n</ul>\n"
        "<h3>Les 2 modèles</h3>\n<ul>\n<li><strong>Modèle 1 : Étoiles</strong> : la photo entourée de petites "
        "étoiles, le prénom, la mention « Pour toujours dans nos cœurs ».</li>\n<li><strong>Modèle 2 : Arc "
        "discret</strong> : la photo sous un arc fin, une mise en page très sobre.</li>\n</ul>\n"
        "<h3>Comment se passe la personnalisation</h3>\n<ol>\n<li>Choisissez le modèle et le format, indiquez son "
        "prénom et, si vous le souhaitez, ses années (par exemple « 2011 – 2025 »).</li>\n<li>Après la commande, "
        "envoyez-nous votre photo en répondant à notre e-mail, quand vous vous en sentez prêt.</li>\n<li>Nous vous "
        "envoyons un aperçu avant impression. Pour ce produit, nous n'imprimons jamais sans votre accord écrit, "
        "et nous prenons le temps qu'il faut.</li>\n</ol>\n"
        "<p>Une photo ancienne ou un peu floue ? Envoyez-la quand même : nous regardons ensemble ce qu'il est "
        "possible de faire. Voir aussi notre <a href=\"/pages/guide-photo\">guide photo</a>.</p>\n"
        + DELAIS_PHOTO +
        "<h3>Entretien</h3>\n<p>À conserver à l'abri de l'humidité et de la lumière directe du soleil.</p>\n"
        + RETOURS.format(photo=" et la photo") +
        GPSR.format(lieu="Lieu d'impression : Europe (Espagne ou Lettonie). Papier fabriqué au Japon.")),
    variants=souv_vars,
))

out = []
for p in P:
    inp = {k: v for k, v in p.items() if k != "seo"}
    inp.update(status="DRAFT", vendor="Petite Truffe", seo=p["seo"])
    if "productOptions" not in inp:
        inp["productOptions"] = [{"name": "Modèle", "values": [{"name": v["optionValues"][0]["name"]} for v in p["variants"]]}]
    out.append(inp)

dest = os.path.join(os.path.dirname(os.path.abspath(__file__)), "nouveaux-produits-22-12.json")
json.dump(out, open(dest, "w"), ensure_ascii=False, indent=1)
for p in out:
    print(p["handle"], len(p["descriptionHtml"]), len(p["seo"]["title"]), len(p["seo"]["description"]))
