---
name: nouveau-projet-godot
description: Créer et configurer un nouveau projet Godot 4 prêt pour PC et Android (rendu Forward+/Mobile, entrées, traduction, structure, exports). À utiliser quand un dépôt de jeu n'a pas encore de project.godot.
---

# Nouveau projet Godot 4

1. **Vérifier la version** de Godot installée (`godot --version`) ou demander celle de l'utilisateur. Utiliser la dernière version stable de Godot 4.
2. **`project.godot`** (créé par l'éditeur ou à la main), réglages clés :
   ```ini
   [application]
   config/name="Nom du jeu"
   run/main_scene="res://scenes/main.tscn"

   [rendering]
   renderer/rendering_method="forward_plus"
   renderer/rendering_method.mobile="mobile"
   textures/vram_compression/import_etc2_astc=true

   [display]
   window/handheld/orientation=0   ; paysage

   [debug]
   gdscript/warnings/untyped_declaration=1
   ```
   L'ETC2/ASTC est indispensable pour les textures sur Android.
3. **Structure des dossiers** : celle de `godot-studio:conventions-godot`.
4. **Input Map** : créer les actions (`move_forward`, `move_back`, `move_left`, `move_right`, `jump`, `sprint`, `crouch`, `interact`, `pause`…) avec clavier ET manette. Le tactile passe par l'interface (voir `godot-studio:controles-multi`).
5. **Traduction** : `localization/textes.csv` avec les colonnes `keys,fr,en`, importé par Godot, puis déclaré dans Projet → Paramètres → Localisation (voir `godot-studio:localisation-fr-en`).
6. **Autoloads de base** : `Settings` (réglages graphiques, audio, contrôles, langue, sauvegardés dans `user://settings.cfg`), `SceneLoader` (chargement asynchrone avec écran de chargement), `Events` (bus de signaux globaux).
7. **Préréglages graphiques** Bas / Moyen / Haut / Ultra dans `Settings` (voir `godot-studio:rendu-pc-mobile`).
8. **Préréglages d'export** : Windows, macOS, Linux, Android (format AAB pour Google Play, APK pour tester). Les identifiants de signature restent hors du dépôt.
9. **Scène de test** en blocs gris (CSG ou MeshInstance3D simples) pour valider le contrôleur avant tout asset.
10. Vérifier que le projet s'ouvre sans erreur (`godot --headless --path . --quit` si Godot est disponible), puis commit.
