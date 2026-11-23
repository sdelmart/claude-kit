---
name: tests-godot
description: Écrire et lancer des tests automatisés dans un projet Godot 4 (GUT ou gdUnit4, mode headless) et une checklist de test manuel sur tablette. À utiliser après l'écriture d'un système (inventaire, sauvegarde, besoins, IA, armes…) ou pour corriger un bug.
---

# Tests Godot

## Outil
- **GUT** (Godot Unit Test), installé dans `addons/gut/` depuis l'Asset Library ou GitHub, version compatible avec la version de Godot du projet. (gdUnit4 est une alternative valable : garder celle déjà présente.)
- Tests dans `tests/unit/` et `tests/integration/`, fichiers `test_<système>.gd` qui étendent `GutTest`.

## Lancer en ligne de commande
```bash
godot --headless --path . -s addons/gut/gut_cmdln.gd -gdir=res://tests -ginclude_subdirs -gexit
```
Si Godot n'est pas installé dans l'environnement, le dire et donner la commande à l'utilisateur plutôt que de prétendre que les tests passent.

## Quoi tester en priorité
- **Logique pure** : inventaire, craft, besoins vitaux, dégâts localisés, balistique, économie, conditions de fin.
- **Sauvegarde** : sauvegarder → charger → état identique. Compatibilité avec les anciennes sauvegardes.
- **Données** : chaque Resource `.tres` se charge, aucune valeur invalide, chaque clé de traduction existe en FR et EN.
- **Bugs corrigés** : un test qui reproduit le bug avant la correction.

Séparer la logique (classes testables sans scène) de l'affichage pour pouvoir tester sans lancer le jeu.

## Test manuel sur tablette (avant chaque jalon)
- [ ] 60 FPS stables en préréglage Moyen, pas de chauffe excessive après 20 min
- [ ] Contrôles tactiles : toutes les actions accessibles, pas de bouton masqué par les bords
- [ ] Manette et clavier/souris connectés en Bluetooth sur la tablette
- [ ] Pause et reprise de l'appli (passage en arrière-plan) sans crash
- [ ] Textes FR et EN lisibles, rien de coupé
