# claude-kit

Agents et skills Claude Code de **sdelmart**, sous forme de marketplace de plugins, pour tous les projets.

## Les plugins

### `projets` : pour tous les projets

| Type | Nom | Rôle |
|---|---|---|
| Agent | `cadreur-projet` | Cadre un projet ou une fonctionnalité : questions en cartes de choix, puis brief. |
| Agent | `relecteur-code` | Relit un diff ou une PR et rapporte les vrais bugs, classés par gravité. |
| Agent | `redacteur-doc` | Rédige et met à jour la documentation à partir du code réel. |
| Agent | `comptable-tokens` | Bilan des tokens d'une conversation et de ses agents. |
| Skill | `cadrage-projet` | Méthode de questions (cartes, option recommandée) et rédaction du brief. |
| Skill | `init-depot` | Dépôt propre : gitignore, Git LFS, README, CLAUDE.md, CREDITS.md. |
| Skill | `commits-fr` | Commits et branches en français, petits et fréquents. |
| Skill | `revue-code` | Grille de revue centrée sur les vrais bugs. |

### `godot-studio` : jeux Godot 4

| Type | Nom | Rôle |
|---|---|---|
| Agent | `game-designer` | Questions de conception, GDD, mécaniques, équilibrage chiffré. |
| Agent | `architecte-godot` | Architecture des systèmes, `docs/ARCHITECTURE.md`. |
| Agent | `dev-godot` | Implémente en GDScript typé, avec tests. |
| Agent | `relecteur-godot` | Revue spécialisée Godot : performances mobiles, contrôles, traduction, licences. |
| Agent | `optimiseur-mobile` | Tenir 60 FPS sur tablette sans dégrader le PC. |
| Agent | `testeur-godot` | Tests automatisés (GUT/gdUnit4) et checklists de test sur tablette. |
| Agent | `traducteur` | Clés et traductions FR/EN. |
| Agent | `gardien-assets` | Licences, `CREDITS.md`, Git LFS, réglages d'import. |
| Agent | `level-designer` | Niveaux, parcours et zones en blocs gris, cotés à partir des métriques du GDD. |
| Agent | `regleur-gameplay` | Ressenti de jeu : mesure et règle mouvement, caméra, armes et retours. |
| Agent | `concepteur-ia` | IA des PNJ : perception, états, navigation, coordination, difficulté. |
| Agent | `scenariste` | Histoire, missions, dialogues et lore courts, en clés de traduction. |
| Agent | `concepteur-audio` | Bus audio, musique dynamique en couches, bruitages, mixage PC/tablette. |
| Skill | `conventions-godot` | GDScript typé, Resources, organisation, performance. |
| Skill | `nouveau-projet-godot` | Projet prêt pour PC et Android. |
| Skill | `controles-multi` | Tactile + manette + clavier/souris, bascule automatique, remappage. |
| Skill | `rendu-pc-mobile` | Forward+ sur PC, Mobile sur tablette, préréglages et budgets. |
| Skill | `gdd-jeu` | Plan et règles du Game Design Document. |
| Skill | `localisation-fr-en` | Traduction FR/EN dans Godot. |
| Skill | `licences-assets` | Assets utilisables dans un jeu vendu, crédits. |
| Skill | `tests-godot` | Tests automatisés et test manuel sur tablette. |
| Skill | `publication-stores` | Sortie sur Steam et Google Play. |
| Skill | `kit-commun` | Systèmes partagés entre les jeux (`addons/kit_commun/`). |

## Installation

### Pour vous, dans tous vos projets (sur votre ordinateur)

Dans Claude Code :
```
/plugin marketplace add sdelmart/claude-kit
/plugin install projets@sdelmart-kit
/plugin install godot-studio@sdelmart-kit
```

### Pour un projet précis (indispensable pour les sessions cloud)

Les sessions cloud de Claude Code chargent les agents et skills **du dépôt** (`.claude/agents/`, `.claude/skills/`), mais n'installent pas les plugins d'une marketplace externe. Copiez-les donc dans le projet :

```bash
git clone https://github.com/sdelmart/claude-kit.git ~/claude-kit
```
```bash
~/claude-kit/scripts/installer-dans-projet.sh ~/chemin/du/projet projets godot-studio
```

Pour un projet qui n'est pas un jeu Godot, n'indiquez que `projets`. Le fichier `.claude/KIT_VERSION` du projet indique la version copiée. Relancez le script après une mise à jour du kit.

### Bilan des tokens (agent `comptable-tokens`)

À la fin d'un projet ou d'un jalon, demandez « fais le bilan des tokens ». L'agent lance `tools/bilan_tokens.py` (copié dans le projet par `installer-dans-projet.sh`), qui lit les journaux de la conversation et de ses agents et donne :
- les tokens **mesurés** (bruts, et pondérés selon les prix de l'API : plus proche du quota consommé) ;
- une **estimation** de ce qu'aurait coûté la conversation sans agents et sans le mode économique.

Pour l'estimation « sans mode économique », notez dans le `CLAUDE.md` du projet la date d'activation : `Mode économique activé le AAAA-MM-JJTHH:MM:SS+00:00`. Les journaux sont ceux de la machine où tourne la session : dans une session cloud, faites le bilan dans la session elle-même.

### Mettre à jour

```
/plugin marketplace update sdelmart-kit
```

## Économie de tokens

Tous les agents ont une section « Économie de tokens (obligatoire) » : lecture ciblée (`grep` puis extraits), sorties de commandes filtrées, rapports courts, vérifications par `tools/verifier.sh`. Les agents de routine tournent sur Sonnet avec un effort bas ou moyen ; la conception et le code sur Opus (`model` et `effort` dans l'en-tête de chaque agent). Dans chaque projet, le `CLAUDE.md` reprend ces règles dans une section « Économie de tokens » et note la date d'activation du mode économique.

## Utilisation

- Les **skills** se déclenchent automatiquement selon la tâche. On peut aussi les appeler : `/godot-studio:controles-multi`.
- Les **agents** sont appelés par Claude quand la tâche correspond, ou à la demande : « Utilise l'agent game-designer pour… », « Fais relire par relecteur-godot ».
- `/agents` liste les agents disponibles.

## Ajouter un agent ou un skill

- Agent : un fichier `plugins/<plugin>/agents/<nom>.md` (en-tête `name`, `description`, `tools`, `model`, puis les instructions).
- Skill : un dossier `plugins/<plugin>/skills/<nom>/SKILL.md` (en-tête `name`, `description`, puis le contenu).
- Augmenter `version` dans `plugins/<plugin>/.claude-plugin/plugin.json`, vérifier avec `claude plugin validate .`, puis commit et push.
