# Assemblage : article technique d'Anthropic + rapport d'évaluation GOV.UK

Usage interne. Rien de ce fichier n'est dans le rendu. Les captures des références ne sont pas dans ce dépôt (droit d'auteur) : seules les valeurs mesurées le sont.

## Pourquoi ce couple

Le propriétaire de deux sites piratés a trois questions : que s'est-il passé, à quel point c'est grave, que faire d'abord. Il recevra un document long et technique qu'il doit pouvoir lire d'une traite, puis consulter par morceaux.

- **Interface de l'article d'ingénierie d'Anthropic** (« Building effective agents ») : un des meilleurs documents techniques longs du web. Papier chaud, corps serif, titres sans empattement, sommaire numéroté à gauche, métadonnées « libellé, valeur » à droite.
- **Parcours du rapport d'évaluation GOV.UK** (Service Standard Report) : le résultat d'abord, dans un encadré sous le titre, puis chaque point avec sa décision et son « parce que ». Il répond à « à quel point c'est grave » et « que faire » dès le premier écran.
- **Trois références ajoutées pour ce qui est propre à un piratage** :
  - le tableau de chronologie d'un post-mortem du blog de Cloudflare, pour raconter l'attaque heure par heure ;
  - la vue de comparaison de fichiers de GitHub, la forme que tout le monde reconnaît pour « ce fichier a été modifié, voici les lignes ajoutées », même sans lire le code ;
  - la frise d'historique de githubstatus, pour la chronologie au téléphone.
- **Lignes de constat** : la ligne dépliable d'OpenSSF Scorecard (note, nom, une phrase, déplier) et la fiche d'avis de sécurité de GitHub (composant, versions, description, extrait).
- **Écartés** : la lettre annuelle de Stripe (la page n'est qu'une couverture), la documentation sécurité de Stripe (trop « documentation produit »), le guide sécurité d'Apple (capturé, moins fort pour la lecture longue).

## Règles mesurées, base du document

| Règle | Valeur mesurée | Mesurée sur | Dans notre écran |
|---|---|---|---|
| Fond | rgb(250, 249, 245) | article, pipette | #f8f7f2, légèrement décalé |
| Texte | rgb(20, 20, 19) | article, body | #161614 |
| Texte secondaire | rgb(94, 93, 89) | article, numéros et valeurs | #64625b |
| Filets | rgb(222, 220, 209), 1 px | article, pipette | #dcd9ce, 1 px |
| Corps de texte | serif 16,69 / 25,53 px à 1440 ; 16 / 24,48 à 390 | article, p | Source Serif 4, 17 / 26 et 16 / 25 |
| Titre de section | sans 26,1 / 31,3 px, graisse 700, marge haute 48, basse 24 | article, h2 | Instrument Sans 30 / 36, 600, marge basse 24 |
| Titre de page | sans 32,5 / 37,1 px, 700 à 1440 ; 25 / 30 à 390 | article, h1 | 46 / 50 et 32 / 36, volontairement plus grand : c'est une couverture |
| Sommaire | 13 / 20 px, approche 0,13 px ; numéros en chasse fixe 13 px gris ; filet entre lignes ; x = 80, largeur 198 | article | 13 / 20, numéros JetBrains Mono 12,5 ; x = 80, largeur 200 |
| Colonne de texte | x = 400, largeur 625 | article | x = 400, texte 640 au plus, tableaux 960 |
| Métadonnées | colonne droite x = 1148, largeur 198 ; libellé 13 px encre, valeur 13 px gris ; filets | article, dl | x = 1148, largeur 212 ; libellé 12 gris, valeur 14 encre |
| Barre de section au téléphone | numéro en chasse fixe, titre de section, chevron, filets haut et bas | article, 390 | même principe, 52 px de haut |
| Résultat d'abord | encadré de résultat sous le titre | rapport d'évaluation, 1440 | encadré « État des deux sites » : état en un mot, heure, trois chiffres, porte d'entrée, gravité |
| Ligne de constat | note à gauche, nom 16 px 600, description 12 à 14 px grise, flèche à droite, ligne entière dépliable | Scorecard | numéro, gravité en mot, titre 17 / 600, phrase serif 15 gris, type de preuve, chevron |
| Fiche de défaut | libellés 12 px 600 gris, valeurs 16 px ; description puis extraits de code | avis de sécurité | fichier, nombre de lignes ajoutées, version comparée ; « À faire » et renvoi au plan |

## Règles mesurées, ajouts propres au piratage

| Règle | Valeur mesurée | Mesurée sur | Dans notre écran |
|---|---|---|---|
| Chronologie, colonnes | « Heure, État, Description », 74 / 218 / 421 px sur 715 | post-mortem, table | Date, Site, Étape, Ce qui s'est passé : 112 / 104 / 176 / reste, sur 960 |
| Chronologie, texte | 14,4 / 21,6 px, marge intérieure 12 px, filet bas 1 px rgb(212, 212, 212) | post-mortem, td | 14 à 15,5 / 22 à 24 px, marges 13 et 14, filet 1 px #dcd9ce |
| Chronologie, en-tête | 14,4 px 600 sur fond rgb(246, 246, 247) | post-mortem, th | 12 px 500 gris, sans fond, filet encre dessous : le bandeau gris alourdissait |
| Étapes marquantes | en tête de ligne, même couleur | post-mortem | entrée, passage, découverte en graisse 650 et encre, les autres en gris |
| Comparaison, lignes | chasse fixe 12 / 20 px | comparaison, code | JetBrains Mono 12,5 / 20, ligatures coupées |
| Comparaison, gouttières | deux colonnes de numéros de 50 px, marges 0 10 px | comparaison | 44 + 44 px, puis 20 px pour le signe « + » |
| Comparaison, bloc | ligne d'en-tête de bloc de 28 px, marges 4 10 4 22 | comparaison | « Lignes 208 à 225 » sur 28 px, fond papier foncé |
| Comparaison, couleurs | ajout rgb(218, 251, 225), gouttière rgb(172, 238, 187), pipette | comparaison | pas de vert : beige #e2dfd3 et #d6d2c3 ; la place et le « + » suffisent |
| Comparaison au téléphone | le code passe à la ligne, la gouttière garde 50 px | comparaison, 390 | une seule colonne de numéros (34 px), le code passe à la ligne, bloc bord à bord |
| Historique | frise verticale, date à gauche, événement à droite | historique d'état | chronologie au téléphone, date et heure à gauche sur 62 px |

## Ce qu'on a changé pour ne rien copier

Polices libres (Instrument Sans, Source Serif 4, JetBrains Mono) au lieu des polices des références ; pas de vert ni de rouge de comparaison ; pas de bandeau gris d'en-tête ; aucune illustration ; aucun nom, texte, logo ou icône des références ; couleurs décalées ; l'état (compromis, critique, élevé) se dit par un mot et sa place, jamais par une couleur. Les fichiers montrés sont inventés et ne viennent d'aucun projet réel.
