# Le brief à liberté créative

Le second patron, pour l'inverse de l'assemblage : un **objet créatif original** (page d'accueil, film, présentation, univers de marque) plutôt qu'une interface de produit. Ici on n'impose pas de référence à mesurer. On impose de la **matière** et on retire les garde-fous.

Si l'ouvrage mélange les deux (le site d'un produit avec une page d'accueil et des écrans d'application), on prend un patron par partie : ce brief pour la page d'accueil, `methode.md` pour les écrans.

Origine : un défi public de page d'accueil pour une marque de luxe fictive, construit autour de quatre images imposées, a produit des pages nettement plus originales que les briefs habituels. Le patron a ensuite servi pour un film d'ouverture d'événement.

## Pourquoi ça marche : quatre mécanismes

### 1. Le brief tient en une phrase, le reste est de la permission

Une seule ligne dit quoi faire. Les trois quarts du texte servent à **retirer les garde-fous** que le modèle s'imposerait seul. Un brief court produit du prudent, parce que le modèle comble le vide avec ses conventions par défaut. La longueur ne précise pas la cible : elle élargit l'espace permis.

### 2. La matière est imposée, l'idée ne l'est pas

Des images (ou des textes, des sons), et **aucune indication de ce qu'il faut en faire**.

- Sans matière imposée, le modèle produit du générique : il n'a rien à quoi se confronter.
- Avec une idée imposée, il illustre votre idée, et le résultat plafonne à elle.
- Avec de la matière et pas d'idée, il doit d'abord regarder, puis inventer.

Si vous avez des idées, **taisez-les**. Elles deviendraient le plafond.

### 3. Les interdictions sont concrètes

Pas « sois original », mais « ne pose pas les images dans des sections rectangulaires ordinaires en considérant la page finie », « évite l'esthétique des bibliothèques de composants ». Un anti-exemple précis vaut dix adjectifs : le modèle peut se relire et constater s'il obéit.

Pour les trouver, se demander : quelle est la version paresseuse mais défendable de ce livrable ? Et l'interdire nommément.

### 4. Interdire d'expliquer avant de construire

« N'explique pas le design avant de le construire. » Cette phrase supprime la phase où le modèle propose trois variantes, demande validation et livre le plus petit dénominateur commun de ses propres propositions. Une idée forte survit rarement à sa présentation en liste à puces. Ne pas l'adoucir : l'interdiction reste une interdiction.

## Trois ajouts quand le livrable est ancré dans le réel

| Ajout | Pourquoi | Exemple de formulation |
|---|---|---|
| `<contexte>` | Un modèle qui conçoit dans le vide optimise l'objet, pas son effet. | Qui regarde, où, dans quel état d'attention, ce qui se passe juste avant et juste après. « Ce film n'est pas une vidéo qui se suffit à elle-même. C'est le moment qui décide si la salle va écouter les personnes qui montent sur scène juste après. » |
| contrainte de vérité | Les gens existent. Un chiffre inventé en public est un désastre. | Orthographe exacte des noms imposée, interdiction d'inventer un fait, un chiffre ou une date. |
| `<le-desequilibre>` | Si la matière est inégale, le modèle la « rééquilibre » par du remplissage. | « Trouve la forme qui fait de ce déséquilibre une intention. Ce qui n'est pas encore montré peut devenir une promesse, une tension, un rendez-vous. Ne t'excuse jamais à l'écran. » |

Deux ajouts qui se généralisent :

- **L'obligation de regarder son propre rendu** : « Rends des images fixes et ouvre-les réellement. Itère jusqu'à ce que ce soit réellement bien, pas jusqu'à ce que ça marche. » Sans elle, un modèle valide « le code produit un fichier » et s'arrête.
- **Le harnais fourni, testé et interdit à la modification** quand il y a une chaîne technique : l'énergie va dans l'objet, pas dans la plomberie.

## Le squelette

Le squelette à remplir est dans `patrons/consigne-creative.md`.

## Erreurs à ne pas refaire

- Glisser ses propres idées « juste pour donner une piste ».
- Adoucir les anti-exemples en recommandations (« évite plutôt de… » ne produit rien).
- Oublier le contexte de réception parce qu'il « va de soi ». Il ne va de soi que pour vous.
- Formuler un manque comme un manque : le modèle le comble par du remplissage poli.
- Laisser une porte ouverte à la négociation : un seul « propose-moi » et le mécanisme 4 tombe.

## Comparer deux réglages sur ce patron

Ce patron n'a pas de solution unique, c'est donc un bon terrain pour comparer deux modèles ou deux niveaux d'effort :

1. deux dossiers strictement identiques (vérifiés par `diff -r` juste avant le lancement) ;
2. même brief, même matière, même harnais, une seule variable ;
3. le réglage passé au lancement, pas en cours de session ;
4. un message initial unique et identique (« Lis BRIEF.md et exécute-le entièrement. »), puis plus rien ;
5. comparer à l'aveugle (« version A, version B »), et à volume égal s'il y a du son.
