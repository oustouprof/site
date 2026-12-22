"""Quel article Printful imprime chaque produit de la boutique (clé = SKU Shopify)."""
AFF2130, AFF3040, MUG, MUG_NOIR, MUG_ROSE, TOILE, TOTE = 8947, 8948, 1320, 9323, 12578, 19293, 49323
MOD_PORTRAIT = {1: "1 · Arche", 2: "2 · Médaillon", 3: "3 · Géométrique"}
MOD_MUG = {1: "1 · Classique", 2: "2 · Badge et pattes", 3: "3 · Étoiles"}
MOD_TOTE = {1: "1 · Chien", 2: "2 · Chat", 3: "3 · Pattes"}
MOD_SOUV = {1: "1 · Étoiles", 2: "2 · Arc discret"}
# préfixe du SKU : (variante Printful, taille du fichier, nom, modèles)
GAMMES = {
    "PT-AFF-2130": (AFF2130, (2480, 3543), "Affiche 21 × 30 cm", MOD_PORTRAIT),
    "PT-AFF-3040": (AFF3040, (3543, 4724), "Grande affiche 30 × 40 cm", MOD_PORTRAIT),
    "PT-MUG-11": (MUG, (2700, 1050), "Mug « Maman de »", MOD_MUG),
    "PT-TOI": (TOILE, (2400, 3000), "Toile 20 × 25 cm", MOD_PORTRAIT),
    "PT-MUGP-COUL": (MUG_ROSE, (2700, 1050), "Mug photo, intérieur rose", MOD_PORTRAIT),
    "PT-MUGP-NOIR": (MUG_NOIR, (2700, 1050), "Mug photo noir", MOD_PORTRAIT),
    "PT-SOUV-2130": (AFF2130, (2480, 3543), "Affiche souvenir 21 × 30 cm", MOD_SOUV),
    "PT-SOUV-3040": (AFF3040, (3543, 4724), "Affiche souvenir 30 × 40 cm", MOD_SOUV),
    "PT-TOTE": (TOTE, (1200, 1200), "Tote bag brodé", MOD_TOTE),
}
ARTICLES = {f"{p}-M{m}": {"variante": v, "taille": t, "nom": n, "modele": mod}
            for p, (v, t, n, mods) in GAMMES.items() for m, mod in mods.items()}
# Un produit Shopify ne peut être relié qu'à UN article Printful : ceux-ci en contiennent deux.
A_LA_MAIN = ("PT-COF-", "PT-DUO-")
BRODERIE = {TOTE: {"type": "embroidery_apparel_front", "fils": ["#CC3366", "#333366"]}}
