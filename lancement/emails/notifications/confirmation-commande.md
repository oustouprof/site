# Notification « Confirmation de commande » : bloc Petite Truffe

> **Préparation, version 3 du 22/12/2026** (v3 : le client peut ajouter sa photo sur la fiche produit ; si elle est déjà là, l'e-mail ne la redemande pas. v2 : aperçu envoyé à chaque commande avec photo). **Si la version 2 est déjà collée, la remplacer entièrement par ce bloc.** À coller dans Shopify par le fondateur, puis à tester avec une vraie commande test (journal de bord, point 5.7).
> Textes juridiques : **brouillon, à faire relire.**
> Ton : vouvoiement (règle de la marque : vouvoiement sur le site et dans les e-mails). Aucun émoji, aucune promotion : c'est un e-mail transactionnel.

## Ce que fait le bloc

| Cas | Ce qui s'affiche |
|---|---|
| Toujours | Le ou les prénoms saisis (« Prénom de l'animal »), le délai honnête, le rappel sur les retours et les garanties légales, le lien « Renoncer au contrat » |
| Commande avec au moins un produit **avec photo** (affiches, toile, mug portrait, coffrets ; housse et plaid : en brouillon depuis le 21/12) **dont la photo n'a pas été ajoutée sur le site** | En plus : la demande de photo en réponse à l'e-mail, le guide photo en 5 points et l'annonce de l'aperçu envoyé avant impression ; le délai de fabrication démarre à la validation de l'aperçu |
| Commande avec photo **déjà ajoutée sur le site** (propriété de ligne « Photo ») | « Bien reçu, merci pour la photo », puis l'annonce de l'aperçu ; pas de demande de photo |
| Commande **sans photo** (mug « Maman de », duo de mugs, tote brodé ; bandana : en brouillon depuis le 21/12) | Pas de demande de photo ; le délai démarre à la commande |
| Commande passée du 10 au 31 décembre | Une phrase honnête : pas de livraison avant Noël |

Détection d'un produit avec photo, dans cet ordre :
1. le tag produit `photo-par-email` (vérifié le 22/12/2026 : il est sur les 9 produits avec photo, et absent du mug « Maman de », du duo de mugs, du tote et du bandana) ;
2. à défaut, le handle du produit ;
3. à défaut, l'identifiant du produit (section 10 du journal de bord).

## Le bloc à coller (version par défaut)

```liquid
{%- comment -%}
  PETITE TRUFFE : bloc prénom + photo + aperçu + délais + retours. Version 3 (22/12/2026).
  À coller juste après la ligne <p>{{ email_body }}</p>. Voir la procédure dans confirmation-commande.md.
{%- endcomment -%}
{%- assign pt_handles_photo = "affiche-portrait-animal,toile-portrait-animal,mug-portrait-animal,coffret-affiche-mug,coffret-toile-mug,affiche-portrait-animal-30x40,housse-coussin-portrait-animal,plaid-portrait-animal,affiche-souvenir-animal" | split: "," -%}
{%- assign pt_ids_photo = "15663690842451,15664476094803,15664478650707,15663692415315,15664483762515,15664933470547,15664933503315,15664933568851,15664933601619" | split: "," -%}
{%- assign pt_photo = false -%}
{%- assign pt_photo_manquante = false -%}
{%- assign pt_souvenir = false -%}
{%- assign pt_noms_photo = "" -%}
{%- assign pt_noms_tous = "" -%}
{%- for line in line_items -%}
  {%- assign pt_ligne_photo = false -%}
  {%- assign pt_pid = line.product_id | append: "" -%}
  {%- if line.product.tags contains "photo-par-email" -%}
    {%- assign pt_ligne_photo = true -%}
  {%- elsif line.product.handle and pt_handles_photo contains line.product.handle -%}
    {%- assign pt_ligne_photo = true -%}
  {%- elsif pt_ids_photo contains pt_pid -%}
    {%- assign pt_ligne_photo = true -%}
  {%- endif -%}
  {%- if pt_ligne_photo -%}{%- assign pt_photo = true -%}{%- endif -%}
  {%- if line.product.tags contains "souvenir" or line.product.handle == "affiche-souvenir-animal" -%}{%- assign pt_souvenir = true -%}{%- endif -%}
  {%- assign pt_ligne_recue = false -%}
  {%- for p in line.properties -%}
    {%- assign pt_cle = p.first | downcase -%}
    {%- assign pt_val = p.last | strip | escape -%}
    {%- if pt_cle == "photo" and pt_val != blank -%}{%- assign pt_ligne_recue = true -%}{%- endif -%}
    {%- if pt_cle contains "nom de l" and pt_val != blank -%}
      {%- assign pt_noms_tous = pt_noms_tous | append: pt_val | append: "|" -%}
      {%- if pt_ligne_photo -%}{%- assign pt_noms_photo = pt_noms_photo | append: pt_val | append: "|" -%}{%- endif -%}
    {%- endif -%}
  {%- endfor -%}
  {%- if pt_ligne_photo and pt_ligne_recue == false -%}{%- assign pt_photo_manquante = true -%}{%- endif -%}
{%- endfor -%}
{%- assign pt_liste_tous = pt_noms_tous | split: "|" | uniq -%}
{%- assign pt_liste_photo = pt_noms_photo | split: "|" | uniq -%}
{%- capture pt_tous -%}{%- for n in pt_liste_tous -%}{%- if forloop.last and forloop.length > 1 %} et {% elsif forloop.index > 1 %}, {% endif -%}<strong>{{ n }}</strong>{%- endfor -%}{%- endcapture -%}
{%- capture pt_avec_photo -%}{%- for n in pt_liste_photo -%}{%- if forloop.last and forloop.length > 1 %} et {% elsif forloop.index > 1 %}, {% endif -%}<strong>{{ n }}</strong>{%- endfor -%}{%- endcapture -%}
{%- assign pt_date = created_at | default: "now" -%}
{%- assign pt_mmjj = pt_date | date: "%m%d" | plus: 0 -%}

<div style="margin: 24px 0; line-height: 1.55;">

{%- if pt_liste_tous.size > 0 %}
  <p>On a bien noté {% if pt_liste_tous.size > 1 %}les prénoms{% else %}le prénom{% endif %} : {{ pt_tous }}. Une faute de frappe ? Répondez vite à cet e-mail, avant la fabrication, et on corrige.</p>
{%- endif %}

{%- if pt_photo and pt_photo_manquante == false %}
  <h3 style="margin: 24px 0 8px;">Bien reçu, merci pour la photo</h3>
  <p>Vous avez ajouté la photo de votre compagnon sur notre site : nous l'avons bien. Si elle ne convient pas pour l'impression (trop petite, floue), nous vous le dirons avant de lancer quoi que ce soit.</p>
{%- endif %}

{%- if pt_photo_manquante %}
  <h3 style="margin: 24px 0 8px;">Il nous manque une chose : la photo</h3>
{%- if pt_liste_photo.size > 1 %}
  <p>Pour préparer les portraits de {{ pt_avec_photo }}, <strong>répondez simplement à cet e-mail avec leurs plus belles photos en pièce jointe</strong>, et dites-nous quelle photo va avec quel prénom.</p>
{%- else %}
  <p>Pour préparer le portrait de {% if pt_liste_photo.size > 0 %}{{ pt_avec_photo }}{% else %}votre compagnon{% endif %}, <strong>répondez simplement à cet e-mail avec sa plus belle photo en pièce jointe</strong>. Si vous avez commandé plusieurs portraits, dites-nous quelle photo va avec quel prénom.</p>
{%- endif %}
  <p><strong>Le guide photo, en 5 points :</strong></p>
  <ol style="padding-left: 20px; margin: 0 0 16px;">
    <li>Lumière du jour, sans flash.</li>
    <li>Les yeux bien nets.</li>
    <li>La tête entière, oreilles comprises.</li>
    <li>La photo originale, sans filtre ni capture d'écran, d'au moins 1 500 px.</li>
    <li>Un fond simple, si possible.</li>
  </ol>
  <p>Pas sûr de votre photo ? Envoyez-la quand même : si elle ne convient pas pour l'impression, on vous le dit avant de lancer quoi que ce soit.</p>
{%- endif %}

{%- if pt_photo %}
  <p><strong>Avant l'impression, on vous envoie un aperçu par e-mail.</strong> Vous vérifiez le cadrage et l'orthographe du prénom, puis vous répondez « C'est parfait » ou vous nous dites ce qu'il faut changer. On lance l'impression après votre accord, et le délai de fabrication démarre à ce moment-là. Sans réponse de votre part, on vous fait signe deux jours plus tard ; si l'on n'a toujours pas de nouvelles 3 jours ouvrés après ce rappel, on imprime votre commande telle que sur l'aperçu.{% if pt_souvenir %} Pour l'affiche souvenir, nous attendons toujours votre accord écrit avant d'imprimer, sans exception.{% endif %}</p>
{%- endif %}

  <h3 style="margin: 24px 0 8px;">Les délais, honnêtement</h3>
  <p>Fabrication : 2 à 5 jours ouvrés {% if pt_photo %}à partir de votre validation de l'aperçu{% else %}à partir de votre commande{% endif %}. Livraison : 4 à 10 jours ouvrés le plus souvent, incluse en France métropolitaine. Ces délais sont indicatifs ; vous recevez un e-mail avec le suivi dès l'expédition.</p>
{%- if pt_mmjj >= 1218 and pt_mmjj <= 1231 %}
  <p><strong>Votre commande arrivera après Noël, en janvier.</strong> On préfère vous le dire tout de suite.</p>
{%- elsif pt_mmjj >= 1210 and pt_mmjj <= 1217 %}
  <p><strong>Avec ces délais, on ne peut pas vous promettre une livraison avant Noël : ne comptez pas dessus.</strong> On préfère vous le dire tout de suite.</p>
{%- endif %}

  <h3 style="margin: 24px 0 8px;">Retours et garanties</h3>
  <p>Vos objets sont fabriqués rien que pour vous, avec {% if pt_photo %}votre photo et {% endif %}le prénom que vous avez choisi. C'est pour cela que les produits personnalisés ne sont ni repris ni échangés, sauf défaut. Les garanties légales s'appliquent toujours (garantie légale de conformité et garantie des vices cachés) : un défaut d'impression, un objet abîmé ou une erreur de notre part ? Répondez à cet e-mail avec une photo du problème, on s'en occupe.</p>
  <p>Pour exercer votre droit de rétractation, lorsqu'il s'applique : <a href="{{ shop.url }}/pages/renoncer-au-contrat" style="color: #1B2A4A; text-decoration: underline;">Renoncer au contrat</a>.</p>

  <p>Une question ? Répondez à cet e-mail ou écrivez à <a href="mailto:contact@atelierpetitetruffe.fr" style="color: #1B2A4A;">contact@atelierpetitetruffe.fr</a>. C'est une vraie personne qui lit.</p>
  <p>À très vite,<br>Petite Truffe</p>
</div>
```

## Aperçu avant impression : intégré au bloc par défaut (version 2)

L'ancien paragraphe FACULTATIF A fait maintenant partie du bloc ci-dessus : il s'affiche dans le bloc photo, juste après « Pas sûr de votre photo ? », et le texte des délais dit « à partir de votre validation de l'aperçu » pour les commandes avec photo. **Ne pas le coller une deuxième fois.**

- Envoi de l'aperçu, relance à 48 h et message final avant impression : `emails/bat-apercu.md`.
- La règle « sans réponse 3 jours ouvrés après le rappel, on imprime » est **à faire relire et à inscrire dans les CGV** (proposition de clause dans `emails/bat-apercu.md`). Tant qu'elle n'est pas dans les CGV en ligne, ne pas imprimer sans accord écrit, même si cet e-mail l'annonce.
- Les relances photo (`relance-photo.md`, version 1) disent encore que la fabrication démarre à la réception de la photo : à aligner lors de leur prochaine mise à jour (avec l'aperçu, elle démarre à la validation).

## Paragraphe FACULTATIF B : carte « Votre cadeau est en préparation »

> **FACULTATIF, pas dans le bloc par défaut.** À n'ajouter qu'après avoir mis `designs/cartes/cadeau-annonce-a5.pdf` dans **Contenu > Fichiers** de Shopify, et seulement en décembre (la carte dit « Il arrive début janvier »). Remplacer `A_REMPLACER` par le lien du fichier. Se colle juste avant « Une question ? ».

```liquid
{%- assign URL_PDF_ANNONCE = "A_REMPLACER" -%}
{%- if pt_mmjj >= 1210 and pt_mmjj <= 1231 and URL_PDF_ANNONCE != "A_REMPLACER" %}
  <p>C'est un cadeau ? Pour ne pas arriver les mains vides le jour J, vous pouvez imprimer notre petite carte « Votre cadeau est en préparation » et la glisser sous le sapin : <a href="{{ URL_PDF_ANNONCE }}" style="color: #1B2A4A; text-decoration: underline;">télécharger la carte (PDF, A5)</a>.</p>
{%- endif %}
```

## Procédure pour le coller (10 minutes)

**Avant de coller :**
- la page `/pages/renoncer-au-contrat` existe et est publiée depuis le 21/12/2026 (formulaire en deux étapes) : le lien fonctionne ;
- garder une copie du code d'origine : tout sélectionner (Ctrl+A), copier (Ctrl+C), coller dans un fichier texte sur l'ordinateur.

**Étapes :**
1. Shopify : **Paramètres** (en bas à gauche) **> Notifications > Notifications client**.
2. Cliquer sur **Confirmation de commande**.
3. Cliquer sur **Modifier le code**.
4. Dans le code, chercher (Ctrl+F) : `email_body`. Le mot apparaît plusieurs fois. Aller à l'occurrence qui ressemble à `<p>{{ email_body }}</p>` (dans la partie HTML, sous `<h2>{{ email_title }}</h2>`).
5. **Insérer le bloc juste après cette ligne** `<p>{{ email_body }}</p>`, avant le bouton « Voir votre commande » (`order_status_url`). Coller tout le contenu du bloc par défaut ci-dessus, sans les lignes ```` ```liquid ```` et ```` ``` ````.
6. Facultatif, pour un ton cohérent : tout en haut du code, entre `{% capture email_title %}` et `{% endcapture %}`, remplacer le texte par `Merci pour votre commande !`. Ne pas toucher au reste des `capture` s'ils contiennent des conditions (`{% if %}`).
7. Cliquer sur **Enregistrer**.
8. **Aperçu :** l'aperçu de Shopify utilise une commande d'exemple, sans nos tags ni « Prénom de l'animal » : le bloc photo n'y apparaîtra pas. Pour le voir, ajouter **temporairement** la ligne `{%- assign pt_photo = true -%}` juste avant `<div style="margin: 24px 0;`, prévisualiser, puis **retirer la ligne** et enregistrer.
9. **Vrai test :** passer la commande test du point 5.7 (une affiche + un mug « Maman de »). Vérifier dans l'e-mail reçu : le prénom, la demande de photo, le guide en 5 points, l'annonce de l'aperçu, le délai « à partir de votre validation de l'aperçu », le lien « Renoncer au contrat ». Puis une commande avec seulement un mug « Maman de » : il ne doit **pas** y avoir de demande de photo. Enfin, une commande d'affiche **avec une photo ajoutée sur la fiche** : l'e-mail doit dire « Bien reçu, merci pour la photo » et ne pas la redemander.
10. En cas de problème : recoller le code d'origine gardé avant de commencer, et enregistrer.

## Points à vérifier [À VÉRIFIER]

- `line.product.tags`, `line.product.handle` et `line.product_id` sont des variables des notifications Shopify ; si l'une ne répond pas, les deux autres prennent le relais. Le test réel le confirmera.
- `shop.url` doit donner `https://atelierpetitetruffe.fr`. Sinon, écrire le lien en dur : `https://atelierpetitetruffe.fr/pages/renoncer-au-contrat`.
- La boîte contact@atelierpetitetruffe.fr doit bien recevoir les réponses et les pièces jointes (adresse de réponse des notifications : **Paramètres > Notifications > Expéditeur**, intitulé à vérifier).
- Si un ID produit change (produit recréé), mettre à jour la liste `pt_ids_photo`.
- Juridique, brouillon à faire relire : les produits personnalisés sont exclus du droit de rétractation (art. L221-28, 3° du Code de la consommation) ; le lien « Renoncer au contrat » reste proposé pour les cas où la rétractation s'applique. Les garanties légales (conformité, vices cachés) ne peuvent jamais être exclues.
