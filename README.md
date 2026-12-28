# assemblage-ui

Une méthode et trois outils pour qu'un agent de code (Claude Code, Codex, Cursor…) produise une interface dont l'UI et l'UX sont justes du premier coup, au lieu d'une « application générée ».

L'idée : l'agent n'invente pas l'interface. Il prend l'interface d'un produit réel et le parcours d'un autre, les capture et les mesure dans le navigateur, construit avec ces mesures, puis capture son propre rendu à 1440 et 390 de large et le regarde avant de rendre.

Le dépôt est écrit pour les agents : `AGENTS.md` contient toute la procédure.

## Installer dans un projet

Cloner le dépôt à côté ou dans le projet, puis au choix :

- **Claude Code** : copier `skills/assemblage-ui/` dans `.claude/skills/` du projet. Le skill se charge dès qu'on demande une interface.
- **Codex, Cursor, autres** : ajouter une ligne à l'`AGENTS.md` (ou aux règles) du projet :
  « Pour toute interface, suis `assemblage-ui/AGENTS.md`. »

Outils (Python 3.10 ou plus) :

```
python3 -m pip install -r skills/assemblage-ui/outils/requirements.txt
python3 -m playwright install chromium
bash skills/assemblage-ui/outils/essai.sh    # quatre « OK » attendus
```

## Lancer

Demander simplement l'interface à l'agent, par exemple : « Fais l'écran de réservation d'un atelier de céramique, en suivant assemblage-ui. »

Pour déléguer à un agent en tâche de fond, remplir `skills/assemblage-ui/patrons/consigne-interface.md` et le lui donner avec un seul message : « Lis CONSIGNE.md et exécute-la entièrement, jusqu'à bilan.md. »

## Ce qu'il y a dedans

- `AGENTS.md` : la procédure pas à pas pour l'agent.
- `skills/assemblage-ui/` : le skill, la méthode, les règles de style, les leçons, des couples de références par type d'application, les patrons de consigne et les outils.
  - `outils/capturer.py` : captures à 1440 × 900 et 390 × 844 et relevé des styles calculés, sur une page publique ou un fichier local.
  - `outils/mesurer.py` : styles calculés d'éléments précis, et pipette sur une capture.
  - `outils/verifier.py` : contrôle du rendu (police de repli, débordement, erreurs, réseau, tirets longs, pastilles, dégradés, fond sombre).
- `exemples/diagnostic-sites-pirates/` : un passage réel, avec son tableau d'assemblage et des captures du rendu.

Les captures des produits de référence ne sont jamais dans ce dépôt : chaque agent les refait lui-même sur des pages publiques, et elles restent chez lui.

## Licence

MIT, Alexis Briend. La police Instrument Sans de `skills/assemblage-ui/outils/essai/polices/` est sous licence SIL Open Font License 1.1 (fichier de licence à côté).

## In English

assemblage-ui ("UI assembly") helps coding agents build interfaces that look and flow right on the first pass.
Instead of "taking inspiration", the agent assembles: the visual interface of one real product plus the user flow of another.
Both are captured today on public pages with Playwright and measured with getComputedStyle and a color picker.
Every value in the assembly table must be measured, never guessed.
The agent then screenshots its own render at 1440 × 900 and 390 × 844 and looks at it.
Two questions decide: can you understand the screen in 5 seconds, and does it look like a 2026 product or a generated app?
Three tools are included: capturer.py (screenshots and style survey), mesurer.py (targeted computed styles and color picker), verifier.py (fallback fonts, overflow, console errors, network, dashes, colored dots and pills).
Style rules learned the hard way: light backgrounds, one action color, states as words not colors, real photos, embedded free fonts.
Start with AGENTS.md. The docs are in French.
