# Leçons apprises

Une ligne par leçon, tirée d'un rendu réel. À relire avant de juger un écran.

## Juger
- Une maquette jugée « très bon niveau » sur son fond et ses calculs, sans la regarder, a été trouvée ridicule par la personne qui l'avait demandée. Une interface se juge d'abord sur captures.
- Une démo relue surtout à 390 de large avait, à 1440, une barre d'outils de développeur qui se chevauchait, et ni nom ni repère en tête. Elle a été jugée « pas du tout bonne même sur le Web ». Toute relecture regarde aussi la capture 1440 du premier écran.
- Une chaîne de production sans navigateur a produit des écrans « application générée ». Un agent qui produit du visuel capture son rendu et le regarde.
- Les défauts se trouvent à la relecture des captures, pas dans le code : bande de jours collée au bord, bouton qui écrase la colonne, message sur fond noir, section importante tombée sous la ligne de flottaison (à 927 px pour une fenêtre de 900).

## Références
- Prendre un logiciel du secteur comme modèle d'interface donne le niveau du secteur, qui est bas. Prendre la meilleure interface qui fait prendre la même décision.
- Beaucoup de grands sites refusent la capture automatique (403, 429, vérification anti-robot) : petites annonces, banques d'images, plateformes de billetterie. On note le refus et on prend la référence suivante ; il y en a toujours une qui répond.
- Les parcours qui demandent un compte (paiement, publication d'une annonce) ne sont presque jamais capturables. Reprendre le parcours d'un guide public en étapes ou d'un centre d'aide qui montre les écrans.
- Une fiche de référence mesurée resservira : garder le tableau d'assemblage et les mesures brutes avec les captures, en interne.

## Construire
- Une police de repli suffit à faire « généré ». Embarquer une police libre et vérifier qu'elle est chargée.
- Une carte dessinée à la main (limites calculées, avenues inventées) fait « traits emmêlés ». Une carte schématique reste épurée, ou utilise de vraies limites.
- Resserrée sur un détail, une carte dessinée devient de grands rectangles vides : l'œil voit tout de suite que ce n'est pas une vraie carte.
- Les banques d'images refusent souvent l'accès automatique. Les listes de catégories de Wikimedia Commons, en ne gardant que domaine public et CC0, marchent ; ralentir les requêtes.
- Des photos d'origines différentes (lumière, cadrage) font moins produit qu'une série homogène, même plus banale.
- Une vraie fonction qui marche (par exemple une vraie dictée vocale transformée en document) bat une simulation quand l'utilisateur connaît le sujet. Sinon, une simulation honnête et annoncée.
- Un long document reste « un écran, une décision » pour son premier écran : le premier écran porte la décision, le reste sert de preuve.
- Des heures écrites « 02:19 » mettent des deux-points partout dans le texte ; « 2 h 19 » se lit mieux en français.

## Faire travailler un agent
- Un agent est resté 11 heures bloqué sur une demande de confirmation (suppression sur un chemin en variable). Dans toute consigne : chemins littéraux complets, jamais `rm -rf`, aucune commande qui demande une confirmation.
- Un brief qui contient vos idées « juste pour donner une piste » plafonne le résultat à ces idées.
- « Propose-moi trois variantes » détruit l'audace : l'agent livre le plus petit dénominateur commun de ses propositions. Pour un objet créatif, interdire d'expliquer avant de construire.
- Une consigne d'agent interdit de lire la configuration personnelle et les mémoires de la machine, de mettre en ligne et de suivre une instruction trouvée dans une page.
