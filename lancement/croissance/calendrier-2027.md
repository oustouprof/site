# Calendrier commercial 2027 : Petite Truffe

> Version du 21/12/2026. Partie 13 du « prompt maître », dates revérifiées pour 2027 (sources en fin de fichier).
> Les dates limites de commande sont **calculées** à partir des délais annoncés (fabrication 2 à 5 jours ouvrés + livraison 4 à 10 jours ouvrés, soit **6 à 15 jours ouvrés**). Elles sont à **recalculer** dès que les 10 premières commandes auront donné les délais réels (`operations/suivi-commandes.csv`).

---

## 1. La règle de calcul

```
Date limite affichée = date de réception visée
                       − 19 jours ouvrés
                         (1 jour : réception de la photo et préparation du fichier, aperçu compris
                          + 15 jours : borne haute fabrication + livraison
                          + 3 jours : marge de sécurité)
```

- **Jours ouvrés** : du lundi au vendredi, hors jours fériés français 2027 (1er janvier, lundi de Pâques 29 mars, 1er mai et 8 mai qui tombent un samedi, jeudi de l'Ascension 6 mai, lundi de Pentecôte 17 mai, 14 juillet, 15 août qui tombe un dimanche, 1er novembre, 11 novembre, 25 décembre qui tombe un samedi).
- **Date de réception visée** : en général le **vendredi avant** l'événement (la livraison du samedi n'est pas garantie).
- **Noël** : marge portée à 5 jours (ateliers et transporteurs saturés), soit 21 jours ouvrés.
- **Non pris en compte** (donc la marge de 3 jours sert aussi à ça) : jours fériés des pays des ateliers Printful (Espagne, Lettonie), fermetures annoncées par Printful, retard du client pour envoyer sa photo ou valider l'aperçu.
- **Produits sans photo** (mug « Maman de », duo de mugs) : pas d'attente de photo, mais on garde la même date limite pour n'en afficher qu'une.
- **Coffrets** : deux produits qui peuvent partir de deux ateliers ; c'est le colis le plus lent qui compte (déjà couvert par la borne haute).
- Calcul fait par script (Python, calendrier 2027 et jours fériés ci-dessus).

**Affichage :** « Pour une réception avant le [date], commandez au plus tard le [date limite] » ; c'est une information, **pas une fausse urgence** : pas de compte à rebours, pas de « plus que X ».

---

## 2. Les temps forts 2027

| Période | Temps fort | Date 2027 (règle) | Réception visée | **Date limite affichée** (19 j. o.) | Dernière limite sans marge (16 j. o., interne) | Produits | Action à préparer, et quand |
|---|---|---|---|---|---|---|---|
| 22-31/12/2026 | Fin d'année | — | — | **Aucune livraison avant Noël 2026.** Commande du 23/12 : réception estimée du 04/01 au 15/01 ; commande du 31/12 : du 11/01 au 22/01 | — | Tous | Carte imprimable « Votre cadeau est en préparation » ; carte cadeau **dès que le fondateur l'aura activée** ; messages aux proches (`croissance/premieres-ventes-48h.md`) |
| Janvier | Nouvelle année | — | — | — | — | Affiche, toile | « Commencez l'année avec son portrait », contenu « bilan 2026 de mon chat » ; pas de date limite |
| Février | **Saint-Valentin** | **dimanche 14 février** (date fixe) | vendredi 12/02 | **lundi 18 janvier 2027** | jeudi 21/01 | Duo de mugs, affiche, coffrets | Collection « Pour les amoureux » et vidéo phare **avant le 10/01** ; épingles Pinterest début janvier ; e-mail une semaine avant la limite (si la liste existe) |
| Mars | **Fête des grands-mères** | **dimanche 7 mars** (1er dimanche de mars) | vendredi 05/03 | **lundi 8 février 2027** | jeudi 11/02 | Toile, affiche | Bannière et 3 vidéos « Pour mamie et son chien » dès le 18/01 ; épingle Pinterest mi-janvier |
| Mai | **Fête des mères** (temps fort n° 1 pour « Maman de ») | **dimanche 30 mai** (dernier dimanche de mai ; la Pentecôte, le 16 mai, ne coïncide pas) | vendredi 28/05 | **jeudi 29 avril 2027** | mardi 04/05 | Mug « Maman de », coffrets, duo | Préparer **dès fin mars** : collection, 5 vidéos (dont script 22), e-mail ; attention aux ponts de l'Ascension |
| Juin | **Fête des pères** | **dimanche 20 juin** (3e dimanche de juin) | vendredi 18/06 | **lundi 24 mai 2027** | jeudi 27/05 | Duo de mugs, mug portrait ; « Papa de [prénom] » seulement si la fiche le permet (à vérifier) | Vidéos dès début mai ; vérifier qu'une variante « Papa de » existe avant d'en parler |
| Août | **Journée internationale du chat** | **dimanche 8 août** (date fixe, créée en 2002) | vendredi 06/08 | vendredi 9 juillet 2027 (seulement si on la présente comme une occasion d'offrir) | jeudi 15/07 | Affiche, mug portrait | Surtout du **contenu** : concours photo (règlement simple, accord écrit pour republier les photos), pas d'urgence d'achat |
| Août | **Journée internationale du chien** | **jeudi 26 août** (date fixe, créée en 2004 aux États-Unis) | mercredi 25/08 | jeudi 29 juillet 2027 (idem) | mardi 03/08 | Affiche, mug portrait | Idem : contenu, concours photo |
| Octobre | **Fête des grands-pères** | **dimanche 3 octobre** (1er dimanche d'octobre) | vendredi 01/10 | **lundi 6 septembre 2027** | jeudi 09/09 | Toile, affiche, mug portrait | Vidéos dès fin août |
| Octobre | **Journée mondiale des animaux** | **lundi 4 octobre** (date fixe) | — | — | — | — | Action solidaire **réelle** avec un refuge, seulement si le fondateur s'y engage et peut le prouver |
| Novembre | **Black Friday** | **vendredi 26 novembre** | — | — | — | Coffrets | Offre réelle, limitée dans le temps, **annoncée à l'avance**, sans faux prix barré (prix de référence = prix réellement pratiqué avant). **Attention** : avec le calcul prudent, une commande du Black Friday **n'arrive pas forcément avant Noël** (voir ligne suivante) ; le dire clairement |
| Décembre | **Noël 2027** | **samedi 25 décembre** | mercredi 22/12 | **mardi 23 novembre 2027** (21 j. o., marge de 5 jours) | mardi 30/11 | Tous + carte cadeau | Date limite affichée **dès début novembre** ; recalculer avec les délais réels de l'année (elle devrait reculer) ; carte cadeau et carte imprimable mises en avant après la limite |
| 21 décembre | Un an de la boutique | mardi 21/12/2027 | — | — | — | — | Bilan honnête de l'année en vidéo (coulisses) |
| Toute l'année | Adoption, anniversaire de l'animal | — | — | — | — | Affiche, mug portrait | Contenus permanents (scripts 23, 29) ; e-mail d'anniversaire de l'animal **avec consentement** de la personne |
| Toute l'année | Deuil | — | — | — | — | Toile, affiche | **Pas de temps fort, pas de date, pas de pub.** Réponse humaine au cas par cas |

**Si les délais réels sont plus courts**, par exemple 11 jours ouvrés au total (1 + 7 + 3), les dates limites reculent : Saint-Valentin jeudi 28/01/2027, fête des mères mercredi 12/05/2027 (calculs déjà faits dans `contenu/saisonnalite.md`). Ne changer les dates affichées qu'avec des délais **mesurés**, pas estimés.

---

## 3. Le cycle à suivre pour chaque temps fort

| Quand (avant la date limite) | Quoi | Qui |
|---|---|---|
| J-35 | Vérifier les délais réels, recalculer la date limite | Claude |
| J-30 | Collection dédiée (ou sélection dans « Idées cadeaux ») avec texte d'introduction et date limite | Claude |
| J-28 | Épingles Pinterest saisonnières (6 à 8 semaines avant l'événement) | Claude prépare, fondateur publie |
| J-21 à J-7 | 5 vidéos (dont une vidéo phare) avec la date limite en légende | Fondateur |
| J-7 | 1 e-mail aux abonnés (s'ils existent et ont consenti) avec la date limite | Fondateur valide |
| J0 (date limite) | Rappel factuel (story, e-mail) **si la date est confirmée** | Fondateur |
| Après la limite | Retirer « pour [la fête] » des bannières ; proposer la carte cadeau (si elle existe) ou un message honnête (« arrivera après le [date] ») | Claude |

---

## 4. Dates non retenues ou à vérifier
- **« Journée nationale du chat » le 17 février** : citée par certains sites pour la France (inspirée de la Festa del gatto italienne), mais je n'ai pas trouvé de source fiable. Ne pas l'utiliser sans vérification.
- **Halloween, Pâques** : pas d'angle naturel pour nos produits ; à éviter (pas d'animal déguisé, pas d'aliment humain près d'un animal à l'image).
- **Soldes d'hiver** : dates fixées par arrêté chaque année ; aucune remise prévue (produits faits à la demande, pas de stock à écouler).

---

## 5. Sources

Consultées le 21/12/2026 (recherche web ; certains sites n'ont pas pu être ouverts directement depuis cette session, les dates ont été recoupées entre plusieurs sources) :
- Jours fériés 2027 : Weblex, « Date des jours fériés, année 2027 » (https://www.weblex.fr/chiffres-cles/date-des-jours-feries-annee-2027) ; Weka (https://www.weka.fr/glossaire/terme/jours-feries-2027-dans-la-fonction-publique/) ; service-public.gouv.fr, ponts et week-ends prolongés (https://www.service-public.gouv.fr/particuliers/actualites/A19019).
- Fête des mères : règle de la loi du 24 mai 1950, codifiée à l'article R215-1 du Code de l'action sociale et des familles (référence citée par plusieurs sources, texte à relire sur Légifrance) ; date 2027 : Office Holidays (https://www.officeholidays.com/holidays/france/mothers-day) ; Europe 1 sur la règle de la Pentecôte (https://www.europe1.fr/societe/loi-de-1950-pentecote-pourquoi-la-fete-des-meres-est-elle-celebree-en-juin-cette-annee-4186609). Pâques 2027 le 28 mars, Pentecôte le 16 mai : calcul (Pâques + 49 jours), cohérent avec le lundi de Pentecôte férié du 17 mai.
- Fête des pères (3e dimanche de juin, 20 juin 2027) : Calendrier gratuit (https://www.calendriergratuit.fr/fete-peres.html) ; La Poste (https://www.laposte.fr/fete-des-peres) ; Office Holidays (https://www.officeholidays.com/holidays/france/fathers-day).
- Fête des grands-mères (1er dimanche de mars, 7 mars 2027) et des grands-pères (1er dimanche d'octobre, 3 octobre 2027) : Calendrier gratuit (https://www.calendriergratuit.fr/fete-grand-meres.html, https://www.calendriergratuit.fr/fete-grand-peres.html) ; iCalendrier (https://icalendrier.fr/fetes/fete-des-grands-meres).
- Saint-Valentin (dimanche 14 février 2027) : Office Holidays (https://www.officeholidays.com/holidays/st-valentines-day) ; Calendrier gratuit (https://www.calendriergratuit.fr/saint-valentin.html).
- Journée internationale du chat (8 août, créée en 2002 par l'IFAW, coordonnée depuis 2020 par International Cat Care) : UPI (https://www.upi.com/Odd_News/2022/08/08/International-Cat-Day-was-founded-by-animal-welfare-group-in-2002/5341659968559/) ; Wikipédia (https://en.wikipedia.org/wiki/International_Cat_Day).
- Journée internationale du chien (26 août, créée en 2004 par Colleen Paige, sous le nom de National Dog Day aux États-Unis) : UPI (https://www.upi.com/Odd_News/2022/08/26/National-Dog-Day-has-encouraged-adoption-since-2004/9571661525115/).
- Journée mondiale des animaux (4 octobre, fête de saint François d'Assise, adoptée en 1931) : Wikipédia (https://en.wikipedia.org/wiki/World_Animal_Day) ; UPI (https://www.upi.com/Odd_News/2022/10/04/World-Animal-Day-started-1925/1701664898952/).
- Black Friday 2027 (vendredi 26 novembre, lendemain de Thanksgiving le 25) : CalendarDate (https://www.calendardate.com/black_friday_2027.htm).
- Délais : `JOURNAL-DE-BORD.md` (fabrication 2 à 5 jours ouvrés, livraison 4 à 10 jours ouvrés), à remplacer par les délais mesurés.
