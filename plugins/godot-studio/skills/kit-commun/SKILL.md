---
name: kit-commun
description: Créer, faire évoluer et synchroniser addons/kit_commun/, l'ensemble de systèmes partagés entre les jeux Godot de la série (contrôleur FPS, contrôles, menus, réglages, sauvegarde, traduction). À utiliser quand on touche à un système réutilisable ou qu'on copie le kit dans un autre jeu.
---

# Kit commun

## Contenu
`addons/kit_commun/` contient uniquement ce qui sert à **plusieurs** jeux :
- `player/` : contrôleur à la première personne de base (déplacement, saut, accroupi, regard, casque/bob réglable), extensible par héritage ou composants.
- `input/` : autoload `InputDevice`, joystick virtuel, zone de regard tactile, boutons contextuels, menu de remappage.
- `settings/` : autoload `Settings` (graphismes et préréglages PC/mobile, audio, contrôles, langue, accessibilité), écran d'options.
- `save/` : sauvegarde versionnée dans `user://` (JSON ou `ConfigFile`), avec migration des anciennes versions.
- `ui/` : menu principal, pause, écran de chargement, thème de base, sous-titres.
- `localization/` : clés communes (`KIT_*`) en FR/EN.

## Règles
- **Aucune dépendance** vers le code d'un jeu précis. Le jeu étend ou configure le kit, jamais l'inverse.
- Configuration par **Resources** et `@export` (vitesses, sensibilités, thème), pas par des constantes.
- Un fichier `addons/kit_commun/VERSION` (ex. `1.2.0`) et `addons/kit_commun/CHANGELOG.md`.
- Le kit de référence vit dans le **premier jeu** de la série (`asile-horreur-`) tant qu'il n'a pas son propre dépôt.

## Modules à la carte
Chaque jeu ne prend que les modules dont il a besoin. Le kit les décrit dans `addons/kit_commun/modules.json` :
```json
{
  "toujours": ["plugin.cfg", "kit_commun_plugin.gd", "VERSION", "CHANGELOG.md", "README.md", "modules.json"],
  "modules": {
    "socle":  {"obligatoire": true, "description": "…", "chemins": ["core", "settings", "localization"], "autoloads": ["Settings"], "requiert": []},
    "player": {"description": "…", "chemins": ["player", "tests/player"], "autoloads": [], "requiert": ["socle", "input"]}
  }
}
```
Règles pour qu'un module soit vraiment détachable :
- **Dépendances déclarées** : un module n'utilise que les classes des modules de son `requiert`. Le reste passe par des groupes, des signaux ou `has_method` (points d'accroche sans dépendance).
- **Autoloads par module** : le plugin n'enregistre que les autoloads des modules présents (il lit `modules.json` ou teste l'existence du script).
- **Tests par module** : `tests/<module>/`, copiés avec lui ; aucun test ne charge un module absent.
- **Un test de contrôle** vérifie que chaque `requiert` est respecté (aucune référence à une classe d'un module non déclaré).
- Un nouveau système part dans un module existant ou un nouveau module, jamais « en vrac ».

## Synchroniser vers un autre jeu
1. Comparer les fichiers `VERSION` des deux projets et relire le `CHANGELOG.md`.
2. Copier seulement les modules utiles avec `scripts/copier_kit_commun.py` de `claude-kit` (skill `installer-kit`) : `lister`, puis `copier <jeu_de_référence> <jeu> <modules…>`, ou `--memes` pour une mise à jour. Sans `modules.json`, le script copie tout le kit.
3. Adapter le jeu aux changements incompatibles.
4. Lancer `tools/verifier.sh`, puis committer « Met à jour le kit commun en x.y.z ».

Si une amélioration est faite dans un jeu, la reporter dans le projet de référence avec une nouvelle version.
