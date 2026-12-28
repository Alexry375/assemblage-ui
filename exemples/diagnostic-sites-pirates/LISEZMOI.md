# Exemple travaillé : diagnostic de deux sites piratés

Un passage réel de la méthode, de bout en bout, en une passe d'agent. Toutes les données du rendu sont fictives.

## Le besoin

Le propriétaire de deux petits sites (une menuiserie, site vitrine, et une boutique de thé de 62 produits, sur le même hébergement mutualisé) voit qu'ils sont piratés et veut un diagnostic. Il n'est pas technicien. Il a trois questions : que s'est-il passé, à quel point c'est grave, que faire d'abord.

La forme choisie : le rendu est **l'objet qu'il recevra**, un exemple de rapport de diagnostic interactif, en mieux. Pas des écrans d'application.

## L'assemblage

**Interface de l'article d'ingénierie d'Anthropic + parcours du rapport d'évaluation GOV.UK**, plus trois références pour ce qui est propre à un piratage (chronologie d'un post-mortem, vue de comparaison de fichiers, frise d'historique). Le tableau mesuré complet est dans `assemblage.md`.

Le parcours « résultat d'abord » répond à « à quel point c'est grave » et « que faire » dès le premier écran. Le post-mortem répond à « que s'est-il passé ». La vue de comparaison prouve qu'un fichier a été modifié, d'une façon que même quelqu'un qui ne lit pas le code reconnaît.

## Ce que montre le rendu

- **Synthèse** (premier écran) : une phrase dit ce qui s'est passé. Deux cartes, une par site, avec le mot « Compromis » et l'heure, trois chiffres, la porte d'entrée probable, la gravité des constats. Puis les quatre premières actions dans l'ordre, avec leur durée totale. À 1440, tout tient dans le premier écran.
- **Chronologie** : trois chiffres (20 jours entre le correctif et l'intrusion, 9 minutes pour passer d'un site à l'autre, 39 jours avant que ça se voie), puis douze étapes datées.
- **Un chapitre par site** : treize constats, chacun avec sa gravité en mot, un titre, une phrase et le type de preuve, dépliable sur la preuve (comparaison ligne à ligne avec la version officielle, extrait de journal) et « À faire ».
- **Plan de nettoyage** : quinze actions en trois colonnes (le jour même, dans la semaine, ensuite), chacune avec sa durée et ses constats liés.
- **Annexes** : ce qui a été vérifié, les fichiers suspects avec leur empreinte, les extraits de code neutralisés, les lignes de journaux.

Tous les totaux (durées, décomptes, jours entre deux dates) sont calculés depuis les données. Domaines en `.example`, adresses IP des plages de documentation, empreintes aléatoires, code malveillant inventé et neutralisé. Un bouton imprime le tout en A4.

## Captures de notre rendu

| Capture | Ce qu'on y juge |
|---|---|
| `captures/1440-01-synthese.png` | Le premier écran à l'ordinateur : comprend-on l'état des deux sites et la première action en 5 secondes ? |
| `captures/390-01-synthese.png` | Le même écran composé pour le téléphone : l'état, puis les chiffres, puis les métadonnées. |
| `captures/1440-03-chronologie.png` | La chronologie : trois chiffres en grand, puis le tableau reconstitué. |

## Ce que la relecture des captures a corrigé

C'est la partie la plus utile de l'exemple : aucun de ces défauts ne se voyait dans le code.

- La carte d'un site datait la compromission au repérage au lieu de l'entrée, en contradiction avec la phrase du haut.
- À 1440, « À faire d'abord » commençait à 927 px, sous la ligne de flottaison. Synthèse resserrée, il commence à 767 px.
- La ligature de la police de code transformait `!==` en un seul symbole.
- Une ligne de code longue était coupée à droite au lieu de passer à la ligne.
- Des heures écrites « 02:19 » sont devenues « 2 h 19 ».
- Au téléphone, les chemins se coupaient au milieu d'un mot. Ils se coupent maintenant après une barre oblique.
- Au téléphone, la gravité des constats était masquée dans la synthèse. Elle est affichée.
- À l'impression, une page ne contenait qu'une phrase (15 pages ramenées à 14).

Vérifications faites sur la version finale : aucune erreur de console, les trois polices chargées, aucun débordement horizontal à 390, aucun tiret long dans le texte visible, aucun nom de référence dans les sources, aucun appel réseau.

## Le jugement honnête de l'agent

Bon niveau éditorial, proche des références pour ce qu'elles apportent. Le premier écran se comprend en cinq secondes. La chronologie et les comparaisons de fichiers sont les parties les plus convaincantes : elles ressemblent à un vrai rapport d'incident.

Limites qu'il a vues lui-même :
- c'est un long document, pas un écran par décision ; le premier écran porte la décision, le reste sert de preuve ;
- l'encadré des deux sites, avec ses chiffres en grand, frôle le « tableau de bord » ;
- « Compromis » répété deux fois en grand n'apporte rien la seconde fois ;
- le sommaire de gauche laisse une grande colonne vide une fois passé le haut de page.

Un bilan qui nomme ses propres faiblesses avec cette précision est le signe que l'agent a vraiment regardé ses captures.
