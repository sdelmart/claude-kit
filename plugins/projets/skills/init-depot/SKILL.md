---
name: init-depot
description: Initialiser un dépôt Git propre pour un nouveau projet (gitignore adapté, Git LFS pour les fichiers lourds, README, CLAUDE.md, CREDITS.md, docs/BRIEF.md). À utiliser quand un dépôt est vide ou qu'on démarre un projet.
---

# Initialiser un dépôt

1. **Vérifier** que le dépôt est vide ou presque. Ne jamais écraser un fichier existant sans le lire.
2. **`.gitignore`** adapté à la technologie (Godot, Node, Python, Unity…). Toujours y mettre les secrets : `.env`, `*.keystore`, `*.jks`, `*.pem`, fichiers d'identifiants.
3. **`.gitattributes`** :
   - `* text=auto eol=lf` pour uniformiser les fins de ligne.
   - Git LFS pour les fichiers lourds dès qu'il y a des médias : images, modèles 3D, audio, vidéo, polices, archives (`*.png filter=lfs diff=lfs merge=lfs -text`, etc.).
   - Rappeler à l'utilisateur d'installer Git LFS sur sa machine (`brew install git-lfs`, `sudo apt install git-lfs`, ou inclus dans Git for Windows) puis `git lfs install`.
4. **`README.md`** : une phrase qui dit ce qu'est le projet, les plateformes, et comment démarrer.
5. **`CLAUDE.md`** : langue de réponse, documents à lire en premier, conventions de code, règles à ne jamais enfreindre (secrets, licences). Court et concret. Il contient d'office deux sections :
   - **Questions de contexte** : avant chaque tâche importante (nouveau système, niveau, écran), poser 1 à 2 séries de cartes (résultat attendu, cas limites, critères de validation, ce qu'il ne faut pas toucher) et noter les décisions dans `docs/`.
   - **Économie de tokens** : grep avant de lire, extraits plutôt que fichiers entiers, sorties de commandes tronquées, pas de sous-agent pour une tâche courte, ne pas relire tout le projet.
6. **`CREDITS.md`** si le projet utilise des assets externes : tableau asset / fichier / auteur / source / licence.
7. **`docs/BRIEF.md`** : produit par le skill `projets:cadrage-projet`.
8. **Activer ce kit** dans le projet : `.claude/settings.json` avec la marketplace `sdelmart-kit` et les plugins utiles (voir le README de claude-kit).
9. Commit initial en français, puis push.
