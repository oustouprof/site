"""Assemble page/index.html : les textes prêts (../*.html) dans le formulaire (modele.html)."""
import json, pathlib, re
ici = pathlib.Path(__file__).parent; T = ici.parent
P = "Paramètres > Politiques > "
DOCS = [
 ("Coordonnées", "coordonnees", P+"Coordonnées", []),
 ("Politique d'expédition", "politique-d-expedition", P+"Politique d'expédition", [
  "Livraison « au plus tard 25 jours ouvrés » : c'est un engagement ferme. Il additionne les maximums annoncés par Printful, 5 jours de fabrication et 20 jours de transport.",
  "Le point de départ du délai pour les produits avec photo : la validation de l'aperçu.",
  "La réexpédition payante quand le client s'est trompé d'adresse."]),
 ("Politique de remboursement", "politique-de-remboursement", P+"Politique de remboursement", [
  "Le formulaire de rétractation : le comparer au modèle officiel sur Légifrance (annexe à l'article R221-1)."]),
 ("Mentions légales", "mentions-legales", P+"Mentions légales", [
  "« Inscription en cours » : à remplacer par la ville du greffe et le numéro dès que le greffe a validé.",
  "L'adresse de Shopify : elle a changé en 2026. Le téléphone est celui du groupe au Canada, je n'en ai trouvé aucun pour la société irlandaise.",
  "Le fabricant affiché, c'est toi : c'est la consigne de Printful pour un vendeur installé dans l'Union européenne.",
  "La bannière cookies n'est pas encore activée. Quand elle le sera, il faudra citer son lien ici."]),
 ("Conditions générales de vente", "conditions-generales-de-vente", P+"Conditions générales de vente", [
  "Article 4.4 : imprimer sans réponse du client. C'est ta règle actuelle, mais elle peut être jugée abusive. Plus sûr : sans réponse, annuler et rembourser.",
  "Article 6 : la liste des moyens de paiement. Elle suppose que Shopify Payments est bien activé.",
  "Article 7.1 : le délai maximum de 25 jours ouvrés.",
  "Article 9 : le texte sur les garanties est identique à celui de grandes enseignes. Le comparer une fois à Légifrance (annexe à l'article D211-2)."]),
 ("Ajout à la confidentialité", "confidentialite-ajout", P+"Politique de confidentialité. Colle ce texte tout en bas, sans rien effacer.", [
  "La durée de conservation des photos : 6 mois au plus."]),
]
d = []
for titre, f, ou, relire in DOCS:
    h = (T/f"{f}.html").read_text()
    h = re.sub(r" (?=[:;?!»])", "\u00a0", h).replace("« ", "«\u00a0")  # espaces insécables
    assert not re.search(r"\[|Brouillon|À CONFIRMER", h), f
    d.append(dict(titre=titre, ou=ou, relire=relire, html=h))
(ici/"index.html").write_text((ici/"modele.html").read_text().replace("__DATA__", json.dumps(d, ensure_ascii=False).replace("<", "\\u003c")))
print("ok", len(d))
