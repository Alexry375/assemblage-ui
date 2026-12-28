# Règles de style qui ont fait leurs preuves

Ces règles viennent de rendus jugés à l'œil, écran par écran. Elles valent par défaut ; une référence mesurée qui fait autrement l'emporte si elle est vraiment la meilleure de son type.

## Ce qu'on fait

- **Fond clair.** Blanc, papier chaud ou gris très clair. Un fond sombre se justifie seulement si la référence du même type l'impose (lecteur vidéo, outil de montage).
- **Une seule couleur d'action**, prise dans le métier (terre cuite pour un salon, vert sauge pour un cabinet, bleu ardoise pour du sport). Tout le reste est neutre. Pour un sujet grand public, la couleur peut couvrir de plus grandes surfaces.
- **Un état se dit par un mot et sa place**, pas par une couleur : « Compromis », « En attente », « Validé », en graisse ou en taille, au bon endroit.
- **Vraies photos** pour un produit, un lieu, une personne : libres de droits (domaine public, CC0, CC BY), réduites à la taille d'affichage (WebP ou JPEG, 200 Ko au plus), source et licence notées dans `CREDITS.md`. Photos homogènes en lumière et en cadrage ; une seule photo sombre suffit à faire faible.
- **Dessins en code (SVG)** seulement pour les icônes, les schémas et les cartes épurées (contour, eau, bois, étiquettes).
- **Police libre embarquée**, chargée et vérifiée. Couper les ligatures dans le code affiché (`font-variant-ligatures: none`), sinon `!==` devient un seul symbole.
- **En-tête en mots courants** qui décrivent l'écran (« Votre studio », « Diagnostic après piratage »).
- **Pied de page discret** : « Démonstration, données fictives » quand c'est une démo.
- **S'ouvre en double-clic**, sans serveur ni réseau. Une bibliothèque libre est copiée dans le dossier, jamais chargée depuis un CDN.
- **Coupures propres au téléphone** : un chemin ou une adresse se coupe après une barre oblique, jamais au milieu d'un mot.

## Ce qu'on ne fait pas

Ce qui suit fait « généré » au premier regard :

- points de couleur devant un libellé, pastilles, badges ou pilules d'état colorés ;
- dégradés, ombres décoratives, cartes arrondies à ombre empilées ;
- fond sombre par défaut ;
- émojis dans l'interface, systèmes de points ou de succès ;
- police de repli (Arial, Liberation Sans, la police système faute de mieux) ;
- **nom de marque inventé** (un mot-marque fabriqué « fait IA ») ;
- dessin en code qui se veut réaliste pour un produit, un lieu ou une personne ;
- carte dessinée à la main avec des limites calculées et des rues inventées (« traits emmêlés ») ;
- barre d'outils de développeur, sélecteur de rôle ou de mode visible en haut de l'écran ;
- six onglets d'étapes visibles en permanence, panneaux latéraux de seize lignes, tableaux affichés d'office ;
- petit texte gris au même niveau partout ;
- phrases de brochure ;
- **tiret long (U+2014) et demi-cadratin (U+2013)** dans le texte visible, titre d'onglet compris : c'est une signature d'écriture automatique. Utiliser une virgule, « · », ou « à » pour un intervalle.

## Données fictives crédibles

- Noms de domaines en `.example`, adresses IP des plages de documentation (192.0.2.x, 198.51.100.x, 203.0.113.x).
- Personnes : prénoms courants, initiales dans un rond plutôt qu'un visage inventé.
- Chiffres cohérents entre eux, calculés par le code, qui se répondent d'une section à l'autre (une date d'entrée dans le résumé = la même date dans la chronologie).
- Aucun nom réel de personne, d'entreprise ou de commanditaire dans le rendu.
