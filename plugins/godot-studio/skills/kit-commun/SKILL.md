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

## Synchroniser vers un autre jeu
1. Comparer les fichiers `VERSION` des deux projets.
2. Copier le dossier `addons/kit_commun/` du projet de référence (le cloner si besoin).
3. Relire le `CHANGELOG.md` pour les changements incompatibles et adapter le jeu.
4. Lancer le jeu et les tests, puis committer « Met à jour le kit commun en x.y.z ».

Si une amélioration est faite dans un jeu, la reporter dans le projet de référence avec une nouvelle version.
