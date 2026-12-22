# Relances « photo pas encore reçue » (envoi manuel)

> **Préparation, version 2 du 21/12/2026 (soir) : ajout de l’aperçu avant impression.** Deux e-mails à envoyer **à la main** pour l'instant, depuis la boîte contact@atelierpetitetruffe.fr, quand la photo d'une commande avec photo (affiche, toile, mug portrait, coffrets) n'est pas arrivée.
> Ton : vouvoiement (règle de la marque : vouvoiement sur le site et dans les e-mails). Chaleureux, aucune pression, aucune fausse urgence, aucun émoji. Remplacer les `[crochets]` avant l'envoi.

## Le suivi, en 1 minute par jour

1. Chaque matin, dans Shopify : **Commandes**, repérer les nouvelles commandes avec photo (affiches, toile, mug portrait, coffrets ; housse et plaid : en brouillon depuis le 21/12). **Si la ligne du produit affiche déjà une propriété « Photo » (le client l'a ajoutée sur le site), pas de relance** : passer directement à l'aperçu.
2. Leur ajouter l'étiquette (tag) de commande `photo-attendue`.
3. Quand la photo arrive : retirer `photo-attendue`, ajouter `photo-recue`, préparer le fichier d’impression puis **envoyer l’aperçu** (e-mails dans `emails/bat-apercu.md`, étiquette `apercu-envoye`). La fabrication ne part qu’après la validation de l’aperçu.
4. Filtrer les commandes par l'étiquette `photo-attendue` et regarder la date :
   - **48 h** après la commande, sans photo : envoyer la **relance 1**, ajouter l'étiquette `relance-1` ;
   - **5 jours** après la commande, toujours rien : envoyer la **relance 2**, ajouter l'étiquette `relance-2`.
5. **Avant chaque relance :** chercher le numéro de commande et l'adresse du client dans la boîte de réception **et dans les spams**. Une photo peut aussi arriver d'une autre adresse ou par un lien de partage.
6. **Comment envoyer :** répondre dans le fil de l'e-mail de confirmation si le client a déjà écrit, sinon écrire un nouvel e-mail à son adresse (visible dans la commande, encadré Client).

Après la relance 2 : pas d'autre relance automatique. Si rien n'arrive, un dernier message personnel quelques jours plus tard, ou un appel si un numéro a été donné, puis décision avec le client (voir la note en bas).

---

## Relance 1 : 48 h après la commande

**Objet (au choix) :**
- A : Petite question pour la commande [n° de commande]
- B : On attend la photo de [prénom de l'animal]

**Texte :**

Bonjour [prénom du client],

Petit message de l'atelier : votre commande [n° de commande] est bien enregistrée, mais on n'a pas encore reçu la photo de [prénom de l'animal]. Si vous l'avez déjà envoyée, pardon pour ce message : dites-le-nous, on vérifie qu'elle ne s'est pas perdue.

Pour nous l'envoyer, répondez simplement à cet e-mail avec la photo en pièce jointe. Un lien de partage (Google Photos, iCloud, WeTransfer) marche aussi.

Le guide photo, en 5 points :
1. Lumière du jour, sans flash.
2. Les yeux bien nets.
3. La tête entière, oreilles comprises.
4. La photo originale, sans filtre ni capture d'écran, d'au moins 1 500 px.
5. Un fond simple, si possible.

Pas sûr de votre photo ? Envoyez-la quand même : on regarde, et on vous dit si elle convient.

Dès réception, on vous envoie un aperçu par e-mail. La fabrication (2 à 5 jours ouvrés) démarre quand vous l’avez validé, puis la livraison prend 4 à 10 jours ouvrés environ.

À très vite,
[prénom du fondateur], pour Petite Truffe
contact@atelierpetitetruffe.fr

---

## Relance 2 : 5 jours après la commande

**Objet (au choix) :**
- A : Votre commande [n° de commande] attend toujours sa photo
- B : On n'a pas oublié [prénom de l'animal]

**Texte :**

Bonjour [prénom du client],

On revient vers vous pour votre commande [n° de commande] : la photo de [prénom de l'animal] n'est toujours pas arrivée chez nous. Rien de grave, votre commande vous attend tranquillement. On ne peut simplement pas lancer l'impression sans elle.

Quelques pistes, si ça coince :
- **La photo est trop lourde pour l'e-mail ?** Envoyez un lien de partage (Google Photos, iCloud, WeTransfer).
- **C'est une surprise et vous n'avez pas encore la photo ?** Dites-le-nous, on attend. Vous pouvez aussi nous envoyer plusieurs photos : on vous aide à choisir la meilleure.
- **Vous n'êtes plus sûr de vouloir la commande ?** Répondez-nous, on en parle. [À DÉCIDER par le fondateur : proposer l'annulation et le remboursement complet tant que rien n'a été fabriqué ; si oui, écrire ici : « Tant que rien n'est fabriqué, on peut annuler et vous rembourser entièrement. »]

[À garder seulement pour une commande passée en décembre :] Pour un cadeau : avec ces délais, une commande de fin décembre arrive en janvier. On préfère vous le redire.

Pour l'envoyer : répondez à cet e-mail avec la photo en pièce jointe (lumière du jour, yeux nets, tête entière, photo originale d'au moins 1 500 px).

Merci, et à bientôt,
[prénom du fondateur], pour Petite Truffe
contact@atelierpetitetruffe.fr

---

## Notes

- Pas de date limite inventée, pas de « dernier jour », pas de menace d'annulation : la commande attend la photo. C'est volontaire (aucune fausse urgence).
- Les conditions d'annulation et de remboursement d'une commande sans photo doivent être fixées par le fondateur et alignées avec les CGV (brouillon, à faire relire) avant d'être écrites dans un e-mail.
- Plus tard, ces relances pourront être automatisées avec Shopify Flow (déclencheur « Commande créée », attente, condition sur l'étiquette `photo-attendue`) ; à tester avant d'activer.
- Les photos reçues servent uniquement à fabriquer la commande et sont transmises à Printful pour l'impression (politique de confidentialité).
