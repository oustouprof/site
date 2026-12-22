# Notification « Confirmation d'expédition » : texte Petite Truffe

> **Préparation, version 1 du 21/12/2026.** À coller dans Shopify par le fondateur.
> Ton : vouvoiement (règle de la marque : vouvoiement sur le site et dans les e-mails). Aucun émoji, aucune promotion (e-mail transactionnel).

## Important : quand cet e-mail part-il ?

Les commandes sont créées **à la main** dans Printful : Printful ne prévient donc pas Shopify de l'expédition. L'e-mail part quand le fondateur, dans Shopify, ouvre la commande, clique sur **Traiter les articles** (ou « Marquer comme traité ») [intitulé à vérifier], colle le **numéro de suivi** donné par Printful, choisit le transporteur, laisse cochée la case **Envoyer une notification au client**, puis valide.

Pour un coffret envoyé en deux colis par Printful : traiter chaque article avec son propre numéro de suivi. Le client reçoit alors deux e-mails, ce que le texte prévoit.

## Le bloc à coller

```liquid
{%- comment -%} PETITE TRUFFE : texte d'expédition. Version 1 (21/12/2026). À coller après <p>{{ email_body }}</p>. {%- endcomment -%}
{%- assign pt_noms = "" -%}
{%- for line in fulfillment.fulfillment_line_items -%}
  {%- for p in line.line_item.properties -%}
    {%- assign pt_cle = p.first | downcase -%}
    {%- assign pt_val = p.last | strip | escape -%}
    {%- if pt_cle contains "nom de l" and pt_val != blank -%}
      {%- assign pt_noms = pt_noms | append: pt_val | append: "|" -%}
    {%- endif -%}
  {%- endfor -%}
{%- endfor -%}
{%- assign pt_liste = pt_noms | split: "|" | uniq -%}
{%- capture pt_qui -%}{%- for n in pt_liste -%}{%- if forloop.last and forloop.length > 1 %} et {% elsif forloop.index > 1 %}, {% endif -%}<strong>{{ n }}</strong>{%- endfor -%}{%- endcapture -%}

<div style="margin: 24px 0; line-height: 1.55;">
  <p>{% if pt_liste.size > 0 %}Le colis de {{ pt_qui }} a quitté l'atelier d'impression.{% else %}Votre colis a quitté l'atelier d'impression.{% endif %} Il est entre les mains du transporteur, et nous, on a déjà un peu hâte que vous l'ouvriez.</p>

  <h3 style="margin: 24px 0 8px;">Quand arrive-t-il ?</h3>
  <p>Comptez le plus souvent 4 à 10 jours ouvrés de livraison (les week-ends et jours fériés ne comptent pas), en France métropolitaine. Le suivi ci-dessous se met à jour au fil du trajet ; il peut rester muet un jour ou deux au début, c'est normal.</p>
  <p>Si votre commande contient plusieurs objets, ils peuvent voyager dans des colis séparés et arriver à quelques jours d'écart. Vous recevez alors un e-mail comme celui-ci pour chaque colis.</p>

  <h3 style="margin: 24px 0 8px;">À la réception</h3>
  <p>Ouvrez le colis assez vite et jetez un œil à l'objet. Un défaut d'impression, un objet abîmé pendant le transport ou une erreur de notre part ? Répondez à cet e-mail avec une photo du problème : on s'en occupe. Les garanties légales s'appliquent toujours.</p>

  <p>À très vite,<br>Petite Truffe</p>
</div>
```

## Procédure pour le coller

1. Garder une copie du code d'origine (Ctrl+A, Ctrl+C, coller dans un fichier texte).
2. Shopify : **Paramètres > Notifications > Notifications client > Confirmation d'expédition > Modifier le code**.
3. Chercher (Ctrl+F) `email_body`, aller à la ligne `<p>{{ email_body }}</p>` (sous `<h2>{{ email_title }}</h2>`) et **coller le bloc juste après**. Ne pas toucher au bloc de suivi de Shopify (numéro et bouton de suivi), qui reste affiché sous notre texte.
4. Facultatif, pour un ton cohérent : en haut du code, remplacer le texte entre `{% capture email_title %}` et `{% endcapture %}` par `Votre colis est en route`.
5. **Enregistrer**, puis faire l'essai lors de la commande test (point 5.7 du journal de bord).

## Notes

- L'aperçu Shopify n'a pas de « Prénom de l'animal » : il affichera « Votre colis a quitté l'atelier d'impression ». C'est le texte de repli prévu.
- [À VÉRIFIER] `fulfillment.fulfillment_line_items` et `line.line_item.properties` sont les variables standard de cette notification ; le test réel le confirmera. En cas d'erreur, supprimer tout ce qui est avant `<div` : le texte de repli s'affichera.
- Rien sur l'entretien du mug (lave-vaisselle, micro-ondes) : aucune affirmation tant que Printful n'a pas fourni sa déclaration de conformité (journal de bord, section 7).
