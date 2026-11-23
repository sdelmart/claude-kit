---
name: controles-multi
description: Gérer les trois types de contrôles dans un jeu Godot 4 à la première personne (tactile avec joystick virtuel, manette, clavier/souris), avec bascule automatique et remappage. À utiliser pour toute nouvelle action, le contrôleur joueur ou l'interface de jeu.
---

# Contrôles tactile / manette / clavier-souris

## Principe
Le gameplay ne lit **que des actions** de l'Input Map (`Input.get_vector("move_left", "move_right", "move_forward", "move_back")`, `Input.is_action_just_pressed("jump")`). Il ne sait jamais d'où vient l'entrée. Le tactile **injecte** les mêmes actions.

## Clavier / souris
- Souris capturée en jeu : `Input.mouse_mode = Input.MOUSE_MODE_CAPTURED`, relâchée dans les menus.
- Regard avec `InputEventMouseMotion.relative` × sensibilité, dans `_unhandled_input`.
- Prévoir AZERTY et QWERTY : utiliser les **touches physiques** (`physical_keycode`), pour que ZQSD et WASD soient au même endroit.

## Manette
- Regard avec un axe analogique (`look_left/right/up/down`), courbe de réponse (exposant ~2) et zone morte réglable.
- Assistance à la visée si le jeu a du tir : ralentissement près des cibles, réglable ou désactivable.
- Vibrations : `Input.start_joy_vibration`, désactivables dans les options.

## Tactile
- **Joystick virtuel** à gauche : un `Control` qui suit le premier doigt posé dans la moitié gauche (joystick dynamique). Il convertit la position en `Input.action_press("move_forward", force)` et `action_release`.
- **Regard** à droite : `InputEventScreenDrag` dans la moitié droite, hors boutons, × sensibilité tactile.
- **Boutons** : `TouchScreenButton` liés à une action (`action = "jump"`), placés à droite, assez grands (≥ 64 px logiques), avec marges de sécurité (encoches, bords).
- **Boutons contextuels** : n'afficher « Interagir », « Se cacher », « Grimper » que quand c'est possible, pour ne pas surcharger l'écran.
- Multi-touch : suivre chaque doigt par son `index`.
- Disposition et taille des boutons réglables dans les options.

## Bascule automatique
- Un autoload `InputDevice` écoute `_input` : un `InputEventScreenTouch` → tactile, un `InputEventJoypadButton/Motion` (au-delà de la zone morte) → manette, un `InputEventKey/MouseMotion` → clavier. Il émet `device_changed(device)`.
- L'interface tactile s'affiche seulement en mode tactile. Les icônes d'aide (« Appuyez sur [A] / [E] ») suivent le périphérique actif.

## Remappage
- Menu de remappage clavier et manette, sauvegardé dans `user://settings.cfg` (`InputMap.action_erase_events` / `action_add_event`). Bouton « Réinitialiser ».

## Checklist pour toute nouvelle action
- [ ] Action dans l'Input Map avec touche clavier et bouton manette
- [ ] Bouton ou geste tactile (permanent ou contextuel)
- [ ] Icône d'aide pour les 3 périphériques
- [ ] Remappable
- [ ] Testée sur tablette
