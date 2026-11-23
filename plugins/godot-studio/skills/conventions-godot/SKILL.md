---
name: conventions-godot
description: Conventions de code et d'organisation pour les projets Godot 4 en GDScript typé. À utiliser avant d'écrire, modifier ou relire du code dans un projet Godot (fichiers .gd, .tscn, .tres, project.godot).
---

# Conventions Godot 4

## GDScript
- **Typage statique partout** : `var vitesse: float = 5.0`, `func prendre_degats(montant: int) -> void:`. Activer dans les réglages du projet les avertissements « untyped declaration » et « unsafe » (`debug/gdscript/warnings/untyped_declaration = 1`).
- `class_name` pour les classes réutilisées. Un script = une responsabilité.
- Noms : fichiers et dossiers en `snake_case`, classes en `PascalCase`, constantes en `MAJUSCULES`, signaux au passé (`health_changed`, `item_picked_up`). Code en anglais, commentaires en français.
- `@export` pour ce qui se règle dans l'éditeur, avec `@export_range`, `@export_group` pour garder l'inspecteur lisible.
- `@onready var` pour les nœuds enfants. Préférer les **noms uniques** (`%Lampe`) aux chemins longs (`$A/B/C`).
- **Signaux** pour remonter l'information (enfant → parent), appels directs pour descendre (parent → enfant). Pas de `get_parent().get_parent()`.
- Autoloads (singletons) seulement pour les services globaux : sauvegarde, réglages, audio, événements, gestion des scènes. Pas de logique de gameplay dedans.

## Données
- Données de jeu en **Resources** (`class_name ItemData extends Resource`) enregistrées en `.tres` : objets, armes, ennemis, recettes, dialogues. Jamais de tableaux de données en dur dans le code.
- Valeurs d'équilibrage (vitesses, dégâts, durées) dans des Resources ou des `@export`, jamais en nombres magiques.

## Organisation des dossiers
```
addons/kit_commun/   systèmes réutilisables entre les jeux
assets/              modèles, textures, sons, polices (Git LFS)
data/                Resources .tres du jeu
localization/        traductions FR/EN
scenes/              scènes par domaine (player/, enemies/, levels/, ui/)
scripts/             scripts non attachés à une scène précise
tests/               tests automatisés
docs/                BRIEF, GDD, ARCHITECTURE
```

## Performance (à chaque écriture)
- Rien de coûteux dans `_process` / `_physics_process` : pas de `get_node`, `find_child`, chargement ou allocation à chaque image. Mettre en cache.
- `preload` pour les petites ressources connues, `ResourceLoader.load_threaded_request` pour les grosses.
- Désactiver le traitement des nœuds hors de vue (`process_mode`, `VisibleOnScreenNotifier3D`).
- Toujours penser au rendu **Mobile** (voir `godot-studio:rendu-pc-mobile`).

## Règles du jeu
- Aucun texte affiché en dur : `tr("CLE")` (voir `godot-studio:localisation-fr-en`).
- Chaque action fonctionne au tactile, à la manette et au clavier/souris (voir `godot-studio:controles-multi`).
