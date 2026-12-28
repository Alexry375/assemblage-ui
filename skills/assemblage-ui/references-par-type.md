# Points de départ par type d'interface

Des couples qui ont déjà servi et donné des écrans acceptés. Ce sont des **points de départ** : les produits changent, donc on recapture et on remesure les pages publiques le jour même, et on change de couple si un meilleur se présente. Les noms servent à trouver les pages ; rien de ces produits (logo, image, icône, texte, nom) ne va dans le rendu.

| Type | Interface | Parcours | Ce qu'on garde |
|---|---|---|---|
| Réservation de rendez-vous ou de créneau (salon, cabinet, cours) | Planity | Fresha | ligne « prestation · durée · prix [Choisir] », créneaux en boutons gris identiques rangés par jour, fil d'étapes, récapitulatif collant avec total et un seul bouton |
| Fidélité, carte à tampons | Planity pour le cadre | Loopy Loyalty, Stamp Me | grille de 10 cases, chiffre en très grand, le commerçant valide le passage |
| Commande de repas ou de produits de proximité | Wolt | Wolt, Sweetgreen | bandeau photo du commerce, catégories collantes, cartes « texte à gauche, photo à droite, + », panier latéral avec total dans le bouton |
| Boutique en ligne | Allbirds | Rhode | fond crème, cartes blanches, produits détourés, fiche « photos à gauche, carte d'achat à droite », barre d'achat collante |
| Place de marché entre particuliers ou de services | Airbnb ; Finn.no pour les petites annonces | Airbnb ; guide en étapes d'Uber pour publier | recherche « où, quand, qui », cartes photo, annonce en mosaïque 1 + 4 avec carte de demande collante |
| Club ou association | Meetup | Meetup | en-tête « visuel, nom, membres », onglets du club, cartes d'événement, date et lieu à icônes |
| Événements, formations | Luma | Luma ; Maven pour un catalogue | agenda en fil par jour, page d'événement en deux colonnes avec carte d'inscription |
| Gestion, tableau de bord | tableau de bord d'exemple de shadcn/ui (code libre) ; Linear pour les listes | Linear | barre latérale, 4 chiffres avec une phrase, un graphique, un tableau |
| Choisir entre quelques options qui ont un prix | configurateur Polestar | réservation Airbnb (« aucun montant débité à cette étape ») | deux tailles de texte, une seule graisse, une couleur vive réservée au choix, aucun arrondi ni ombre |
| Parcours pas à pas avec prix annoncé | Polestar ou Planity | guide en étapes d'Uber | une étape par écran, repère discret, prix connu avant de s'engager |
| Rapport, audit, diagnostic (document long) | article d'ingénierie d'Anthropic (papier chaud, corps serif, sommaire numéroté) | rapport d'évaluation GOV.UK (le résultat d'abord) | encadré de résultat sous le titre, ligne de constat dépliable, plan d'actions en colonnes |
| Incident, chronologie | même base que le rapport | post-mortem du blog de Cloudflare ; historique de githubstatus | tableau « heure, étape, ce qui s'est passé », frise verticale au téléphone |
| Preuve qu'un fichier a changé | même base que le rapport | vue de comparaison de fichiers de GitHub | gouttières de numéros, signe « + » dans sa colonne, ajouts sur un fond discret sans vert ni rouge |
| Sport, course, suivi d'activité | récapitulatif de course de Nike Run Club ; fiche d'itinéraire de Komoot | Zombies, Run! (chapitres débloqués en courant) | un chiffre géant, une grille de trois valeurs, la carte au-dessus |
| Catalogue de jeux, concours | GOG (seule grande boutique de jeux sur fond clair) | SweepWidget | images 16:9, compteurs en haut, participation en un clic |
| Vitrine d'artisan ou de petite entreprise | Poilâne | modèle Squarespace Suffolk | photo du geste plein écran, produits détourés sur crème, devanture puis histoire |

## Ce qui manque souvent

- **Paiement et validation** : presque tous les écrans de paiement demandent un compte. Reprendre un récapitulatif collant avec total et un seul bouton.
- **Publication d'une annonce, adhésion, cotisation** : parcours derrière connexion. Reprendre un guide public en étapes.
- **Versions téléphone** de certains tableaux de bord : la référence ne montre qu'une image réduite. Composer soi-même à partir des listes de Linear au téléphone.

## Changer pour ne pas copier

- Couleur d'action prise dans le métier, jamais celle de la référence.
- Police libre la plus proche quand la référence utilise une police propriétaire (Inter, Manrope, Instrument Sans, Source Serif 4, Plus Jakarta Sans, Archivo, JetBrains Mono pour le code).
- Textes, noms, icônes et illustrations à nous.
