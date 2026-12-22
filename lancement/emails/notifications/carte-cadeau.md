# Notification « Carte-cadeau créée » : texte Petite Truffe

> **PRÉPARATION : la carte cadeau n'est pas en vente.** Aucun produit carte-cadeau n'existe dans la boutique au 21/12/2026. Ce texte et le PDF (`designs/cartes/carte-cadeau-a5.pdf`) sont prêts pour le jour où le fondateur décidera de la proposer. Ne rien annoncer avant.
> Ton : vouvoiement (règle de la marque : vouvoiement sur le site et dans les e-mails). Aucun émoji, aucune promotion. Version 1 du 21/12/2026.

## Le principe

La personne qui achète la carte cadeau reçoit cet e-mail avec le **code** (affiché par Shopify) et un **lien vers une carte à imprimer** (A5). Elle imprime la carte, écrit le prénom, le montant, et recopie le code dans la case. Elle peut ensuite l'offrir en main propre ou la glisser sous le sapin.

## Le bloc à coller

```liquid
{%- comment -%}
  PETITE TRUFFE : carte cadeau. Version 1 (21/12/2026).
  URL_PDF_CARTE : remplacer A_REMPLACER par le lien du PDF copié dans Contenu > Fichiers.
  Tant que A_REMPLACER est là, le paragraphe « carte à imprimer » ne s'affiche pas.
{%- endcomment -%}
{%- assign URL_PDF_CARTE = "A_REMPLACER" -%}

<div style="margin: 24px 0; line-height: 1.55;">
  <p>Voici votre carte cadeau Petite Truffe{% if gift_card.initial_value %} de <strong>{{ gift_card.initial_value | money }}</strong>{% endif %}. Elle sert à commander un portrait personnalisé, sur l'objet de son choix, sur atelierpetitetruffe.fr : il suffit de saisir le code au moment du paiement. Si l'objet choisi coûte plus que la carte, on paie simplement la différence.</p>
{%- if gift_card.expires_on %}
  <p>Elle est valable jusqu'au <strong>{{ gift_card.expires_on | date: "%d/%m/%Y" }}</strong>.</p>
{%- endif %}

{%- if URL_PDF_CARTE != "A_REMPLACER" %}
  <h3 style="margin: 24px 0 8px;">Une carte à offrir en main propre</h3>
  <p>Un code dans un e-mail, c'est pratique, mais un peu léger à offrir. On vous a préparé une jolie carte à imprimer : <a href="{{ URL_PDF_CARTE }}" style="color: #1B2A4A; text-decoration: underline;">télécharger la carte (PDF, A5)</a>.</p>
  <ol style="padding-left: 20px; margin: 0 0 16px;">
    <li>Imprimez-la en « taille réelle » (100 %), sur du papier A5, ou sur du A4 puis coupez le long du cadre.</li>
    <li>Écrivez le prénom de la personne, le vôtre et le montant.</li>
    <li>Recopiez le code de la carte, donné dans cet e-mail, dans la case prévue, lettre par lettre.</li>
  </ol>
{%- endif %}

  <p>Une question ? Répondez à cet e-mail ou écrivez à <a href="mailto:contact@atelierpetitetruffe.fr" style="color: #1B2A4A;">contact@atelierpetitetruffe.fr</a>.</p>
  <p>À très vite,<br>Petite Truffe</p>
</div>
```

## Ce que le fondateur doit faire (le jour où il décide de vendre la carte)

1. **Mettre le PDF en ligne :** Shopify > **Contenu > Fichiers** > **Importer des fichiers** > choisir `lancement/designs/cartes/carte-cadeau-a5.pdf`. Une fois importé, cliquer sur l'icône **Copier le lien** à côté du fichier. Le lien ressemble à `https://cdn.shopify.com/s/files/.../carte-cadeau-a5.pdf`.
2. **Remplacer la variable :** dans le bloc ci-dessus, remplacer `A_REMPLACER` (ligne `assign URL_PDF_CARTE`) par ce lien, entre les guillemets. `{{ URL_PDF_CARTE }}` affichera alors ce lien dans l'e-mail.
3. **Régler la validité à 12 mois**, pour que l'e-mail et la carte imprimée disent la même chose : **Paramètres > Cartes-cadeaux** > date d'expiration automatique : 1 an [intitulé à vérifier]. Sans ce réglage, la mention « Valable 12 mois » de la carte serait fausse.
4. **Coller le bloc :** garder une copie du code d'origine, puis **Paramètres > Notifications > Notifications client > Carte-cadeau créée** [intitulé à vérifier] **> Modifier le code**. Chercher (Ctrl+F) `email_body`, coller le bloc juste après la ligne `<p>{{ email_body }}</p>`. **Ne pas supprimer** le bloc de Shopify qui affiche le code, le montant et le bouton de la carte : notre texte se place au-dessus. Enregistrer.
5. **Créer le produit carte-cadeau** seulement à ce moment-là : **Produits > Cartes-cadeaux > Ajouter un produit carte-cadeau** [intitulé à vérifier ; vérifier aussi que le forfait Basic le permet]. Montants proposés : à choisir par le fondateur, en tenant compte des prix réels (32,90 € pour le mug portrait, le moins cher des objets avec photo ; 34,90 € pour l'affiche).
6. **Tester :** émettre une carte cadeau test depuis l'administration (Produits > Cartes-cadeaux > Émettre une carte-cadeau, envoyée à sa propre adresse), vérifier l'e-mail, le lien du PDF et la date de validité, puis désactiver la carte test.

## Notes

- Le PDF n'est pas modifiable en ligne : le montant et le code s'écrivent à la main. Pour régénérer la carte : `python3 lancement/designs/outils/cartes_cadeaux.py`.
- Le code n'est jamais imprimé par nous : seul l'acheteur le connaît (sécurité de la carte).
- La carte cadeau est un moyen de paiement : la commande passée avec elle suit le parcours normal (photo par e-mail, délais, mêmes conditions de retour).
- [À VÉRIFIER] `gift_card.initial_value` et `gift_card.expires_on` sont des variables standard de l'objet carte-cadeau Shopify ; si l'aperçu affiche une erreur, retirer les lignes qui les utilisent.
- Juridique, brouillon à faire relire : durée de validité, conditions d'utilisation de la carte à ajouter aux CGV avant la mise en vente.
