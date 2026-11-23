---
name: localisation-fr-en
description: Traduction français/anglais dans Godot 4 (clés tr(), fichiers CSV, choix de la langue, polices, textes dynamiques). À utiliser pour tout texte affiché au joueur.
---

# Traduction FR / EN

- **Aucun texte en dur.** Les `Label`/`Button` contiennent une **clé** (`MENU_PLAY`) que Godot traduit automatiquement. Dans le code : `tr("HUD_BATTERY_LOW")`.
- **Fichier** : `localization/textes.csv`, séparateur virgule, encodage UTF-8 :
  ```
  keys,fr,en
  MENU_PLAY,Jouer,Play
  HUD_BATTERY,Batterie : {pct} %,Battery: {pct}%
  ```
  Godot génère les `.translation` à l'import. Les déclarer dans Projet → Paramètres → Localisation → Traductions.
- **Clés** en `MAJUSCULES_AVEC_PREFIXE` par domaine : `MENU_`, `HUD_`, `OPT_`, `ITEM_`, `NOTE_`, `DLG_`, `TUTO_`.
- **Variables** : `tr("HUD_BATTERY").format({"pct": 42})`. Ne jamais concaténer des morceaux de phrase : l'ordre des mots change selon la langue.
- **Pluriels** : clés séparées (`ITEM_COUNT_ONE`, `ITEM_COUNT_MANY`) ou `tr_n` avec des fichiers PO si le besoin grandit.
- **Typographie française** : espace insécable avant `: ; ! ?` et dans `42 %` (caractère U+00A0 ou U+202F).
- **Langue** : par défaut celle du système (`OS.get_locale_language()`), réglable dans les options, sauvegardée. Changement à chaud : `TranslationServer.set_locale("en")`.
- **Textes longs** (notes, enregistrements, journal) : clés `NOTE_<id>_TITLE` / `NOTE_<id>_BODY`, ou un fichier par langue si c'est très long.
- **Interface** : prévoir ~30 % de longueur en plus pour le français. Utiliser l'auto-ajustement des conteneurs, pas de tailles fixes serrées.
- **Polices** : vérifier les accents (é, è, à, ç, œ, É majuscule). Licence de la police compatible commercial (OFL, par exemple).
- **Contrôle** : un script ou un test qui vérifie que chaque clé a une valeur FR et EN non vide.
